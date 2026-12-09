"""Comprueba la unicidad de la relación y su motivo de retorno en PostgreSQL."""

import concurrent.futures
from threading import Barrier, Event

from psycopg2.errors import DeadlockDetected, SerializationFailure

from odoo import SUPERUSER_ID, api
from odoo.exceptions import UserError


class RevertReturn(Exception):
    """Revierte una relación para comprobar que la segunda se conserva."""


def _race(registry, context, actors, wizards, phase):
    barrier = Barrier(2, timeout=20)
    written = Event()

    def worker(index):
        for attempt in range(1, 5):
            try:
                with registry.cursor() as cursor:
                    cursor.execute("SET LOCAL lock_timeout='20s'")
                    cursor.execute("SET LOCAL statement_timeout='40s'")
                    env = api.Environment(cursor, actors[index], context)
                    wizard = env["mc.rov.repair.return.wizard"].browse(wizards[index])
                    if attempt == 1:
                        wizard.read(["return_id", "original_id", "reason"])
                        cursor.execute("SELECT pg_backend_pid()")
                        pid = cursor.fetchone()[0]
                        barrier.wait()
                    if phase == "rollback" and index == 1:
                        assert written.wait(timeout=20), "El primer actor no llegó a registrar"
                    wizard.action_link()
                    if phase == "rollback" and index == 0:
                        written.set()
                        raise RevertReturn()
                    cursor.commit()
                    return pid, attempt, "committed"
            except RevertReturn:
                return pid, attempt, "rolled_back"
            except (SerializationFailure, DeadlockDetected):
                if attempt == 4:
                    raise
            except UserError as exc:
                if phase != "competing_reasons" or "ya tiene una relación" not in str(exc):
                    raise
                return pid, attempt, "rejected"
        raise AssertionError("Se agotaron los reintentos de Q2")

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        jobs = [pool.submit(worker, index) for index in range(2)]
        return [job.result(timeout=180) for job in jobs]


def _dispatch_operator(registry, context, company):
    # El auxiliar nativo de Odoo solo se carga tras abrir el registro de la copia.
    # pylint: disable=import-outside-toplevel
    from odoo.tests.common import new_test_user

    with registry.cursor() as cursor:
        env = api.Environment(cursor, SUPERUSER_ID, context)
        operator = new_test_user(
            env,
            login="qa_q2_race_dispatch",
            company_id=company,
            groups="stock.group_stock_user,mc_rov.group_customer_commitment_supervisor",
        ).id
        cursor.commit()
    return operator


def _prepare(registry, context, fixture, dispatch_operator, phase):
    # pylint: disable=import-outside-toplevel
    from odoo.addons.mc_rov.tests.test_repair_returns import prepare_q2_case

    with registry.cursor() as cursor:
        env = api.Environment(cursor, SUPERUSER_ID, context)
        workshop = env["res.users"].browse(fixture["users"][0])
        original, returned = prepare_q2_case(
            env,
            env["stock.warehouse"].browse(fixture["warehouse"]),
            phase,
            workshop,
            env["res.users"].browse(dispatch_operator),
        )
        model = env["mc.rov.repair.return.wizard"]
        actors = [workshop.id, workshop.id] if phase == "same_operator_retry" else fixture["users"]
        reasons = [
            "Falla relacionada QA Q2",
            (
                "Fundamento de relación alternativo QA Q2"
                if phase in {"competing_reasons", "rollback"}
                else "Falla relacionada QA Q2"
            ),
        ]
        wizards = [
            model.with_user(actor)
            .create({"return_id": returned.id, "original_id": original.id, "reason": reason})
            .id
            for actor, reason in zip(actors, reasons)
        ]
        cursor.commit()
        return {
            "original": original.id,
            "returned": returned.id,
            "lot": original.lot_id.id,
            "actors": actors,
            "wizards": wizards,
            "reasons": reasons,
        }


def _verify(registry, context, case, workers):
    committed = [index for index, worker in enumerate(workers) if worker[2] == "committed"]
    with registry.cursor() as cursor:
        env = api.Environment(cursor, SUPERUSER_ID, context)
        row = (
            env["mc.rov.repair.return"].search([("return_id", "=", case["returned"])]).ensure_one()
        )
        assert row.original_id.id == case["original"]
        assert row.lot_id.id == case["lot"]
        assert row.arrival_id.repair_id == row.return_id
        assert row.original_id in row.dispatch_id.repair_ids
        assert row.relation == "confirmed" and row.decided_at
        assert row.linked_by == row.decided_by
        assert (row.linked_by.id, row.reason) in [
            (case["actors"][index], case["reasons"][index]) for index in committed
        ]
        return row.relation


def run_repair_return_races(registry, context, fixture):
    """Ejecuta cuatro carreras y verifica su evidencia desde una tercera conexión."""
    dispatch_operator = _dispatch_operator(registry, context, fixture["company"])
    reports = []
    for phase, expected in (
        ("same_relation", ["committed", "committed"]),
        ("same_operator_retry", ["committed", "committed"]),
        ("competing_reasons", ["committed", "rejected"]),
        ("rollback", ["committed", "rolled_back"]),
    ):
        case = _prepare(registry, context, fixture, dispatch_operator, phase)
        workers = _race(registry, context, case["actors"], case["wizards"], phase)
        assert len({worker[0] for worker in workers}) == 2
        assert sorted(worker[2] for worker in workers) == expected, (phase, workers)
        relation = _verify(registry, context, case, workers)
        reports.append(
            {
                "phase": phase,
                "workers": workers,
                "links": 1,
                "relation": relation,
                "evidence_and_actors_verified": True,
            }
        )
    return reports
