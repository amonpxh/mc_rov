"""La aceptación conjunta, la liberación y la salida son hitos distintos."""

from unittest.mock import patch

from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged
from odoo.tests.common import new_test_user

from .acceptance_activity_common import AcceptanceActivityCommon
from .test_new_acceptance_start import TestNewAcceptanceStart
from .test_new_acceptance_events import TestNewAcceptanceEvents
from .test_production_kpi_service import TestProductionKPIService


@tagged("post_install", "-at_install", "production_kpi_capture")
class TestProductionKPIRelease(AcceptanceActivityCommon):
    """Supervisor acredita emisión y liberación en la misma acción."""

    _pause = TestNewAcceptanceStart._pause
    _unit = TestNewAcceptanceStart._unit
    _complete = TestNewAcceptanceEvents._complete

    _kpi_service = TestProductionKPIService._service

    def _accepted(self, customer=False):
        if not customer:
            production, lot, rnd, trn = self._unit()
        else:
            self._pause()
            sale = self.env["sale.order"].create({"partner_id": customer.id})
            line = self.env["sale.order.line"].create(
                {
                    "order_id": sale.id,
                    "product_id": self.product.id,
                    "product_uom_qty": 1,
                }
            )
            production = self._production(sale_line_id=line.id)
            production.action_confirm()
            lot = self._serials()
            self._finish_acceptance_production(production, lot)
            rnd = self._revision(lot_id=lot.id, tipo="rendimiento")
            trn = self._revision(lot_id=lot.id, tipo="terreno")
        self._complete(rnd | trn)
        self.env["mc.rov.new.acceptance"].start_attempt(production.id, lot.id, rnd.id, trn.id)
        rnd.action_confirmar()
        trn.action_confirmar()
        return production, lot, rnd, trn

    def _fen(self, unit):
        _production, lot, rnd, trn = unit
        fen = self.env["mc.rov.ficha.equipo.nuevo"].create(
            {
                "lot_id": lot.id,
                "rnd_id": rnd.id,
                "trn_id": trn.id,
            }
        )
        return fen

    def _events(self, kind, unit):
        return (
            self.env["mc.rov.production.event"]
            .sudo()
            .search(
                [
                    ("kind", "=", kind),
                    ("lot_id", "=", unit[1].id),
                ]
            )
        )

    def test_joint_acceptance_records_accepted_hito(self):
        unit = self._accepted()
        self.assertEqual(len(self._events("accepted", unit)), 1)
        self.assertFalse(self._events("released", unit))

    def test_saving_draft_does_not_release_unit(self):
        unit = self._accepted()
        fen = self._fen(unit)
        self.assertEqual(fen.estado, "borrador")
        self.assertFalse(self._events("released", unit))

    def test_supervisor_emits_and_releases_with_one_action(self):
        unit = self._accepted()
        fen = self._fen(unit)
        fen.action_emitir()
        event = self._events("released", unit)
        self.assertEqual(len(event), 1)
        self.assertEqual(event.payload["fen_id"], fen.id)
        self.assertEqual(event.payload["pdf_attachment_id"], fen.pdf_attachment_id.id)
        self.assertEqual(event.actor_id, self.env.user)
        self.assertFalse(self._events("outbound", unit))

    def test_missing_approved_proof_blocks_emission_and_release(self):
        unit = self._accepted()
        fen = self._fen(unit)
        unit[2].action_volver_a_borrador()
        self.assertIn("Rendimiento", fen.mc_fen_test_notice)
        self.assertNotIn("Terreno", fen.mc_fen_test_notice)
        with self.assertRaisesRegex(UserError, "confirme la prueba de Rendimiento"):
            fen.action_emitir()
        self.assertEqual(fen.estado, "borrador")
        self.assertFalse(fen.pdf_attachment_id)
        self.assertFalse(self._events("released", unit))

    def test_empty_report_rolls_back_emission_and_release(self):
        unit = self._accepted()
        fen = self._fen(unit)
        with patch.object(
            type(self.env["ir.actions.report"]), "_render_qweb_pdf", return_value=(b"", "pdf")
        ):
            with self.assertRaises(UserError):
                fen.action_emitir()
        self.assertEqual(fen.estado, "borrador")
        self.assertFalse(fen.pdf_attachment_id)
        self.assertFalse(self._events("released", unit))

    def test_retry_keeps_first_pdf_and_release_event(self):
        unit = self._accepted()
        fen = self._fen(unit)
        fen.action_emitir()
        attachment = fen.pdf_attachment_id
        before = self._events("released", unit).read(["at", "payload", "actor_id"])
        with self.assertRaises(UserError):
            fen.action_emitir()
        self.assertEqual(fen.pdf_attachment_id, attachment)
        self.assertEqual(
            self._events("released", unit).read(["at", "payload", "actor_id"]), before
        )

    def test_operator_drafts_but_cannot_emit_or_forge_issuance(self):
        unit = self._accepted()
        user = new_test_user(
            self.env,
            login="qa_no_release_supervisor",
            groups="base.group_user,stock.group_stock_user,mrp.group_mrp_user",
        )
        fen = self._fen(unit).with_user(user)
        with self.assertRaises(AccessError):
            fen.action_emitir()
        with self.assertRaises(AccessError):
            fen.write({"estado": "emitida"})
        model = self.env["mc.rov.ficha.equipo.nuevo"].with_user(user)
        with self.assertRaises(AccessError):
            model.with_context(default_estado="emitida").create({"lot_id": unit[1].id})
        self.assertEqual(fen.estado, "borrador")
        self.assertFalse(self._events("released", unit))

    def test_other_pair_of_same_unit_is_rejected(self):
        unit = self._accepted()
        other_rnd = self._revision(lot_id=unit[1].id, tipo="rendimiento")
        self._complete(other_rnd)
        other_rnd.action_confirmar()
        fen = self._fen((unit[0], unit[1], other_rnd, unit[3]))
        with self.assertRaises(UserError):
            fen.action_emitir()
        self.assertEqual(fen.estado, "borrador")

    def test_reopening_current_protocol_invalidates_current_readiness(self):
        unit = self._accepted()
        self._fen(unit).action_emitir()
        unit[2].action_volver_a_borrador()
        events = (
            self.env["mc.rov.production.event"]
            .sudo()
            .search(
                [
                    ("lot_id", "=", unit[1].id),
                    ("kind", "=", "unit_movement"),
                ]
            )
        )
        self.assertTrue(
            events.filtered(lambda row: row.payload.get("effect") == "invalidate_acceptance"),
            "Falta invalidar la preparación al reabrir el protocolo vigente",
        )
        self.assertEqual(len(self._events("released", unit)), 1)

    def test_new_approved_attempt_can_release_with_its_own_fen(self):
        unit = self._accepted()
        self._fen(unit).action_emitir()
        rnd = self._revision(lot_id=unit[1].id, tipo="rendimiento")
        trn = self._revision(lot_id=unit[1].id, tipo="terreno")
        self._complete(rnd | trn)
        self.env["mc.rov.new.acceptance"].start_attempt(unit[0].id, unit[1].id, rnd.id, trn.id)
        self.assertTrue(
            self._events("unit_movement", unit).filtered(
                lambda row: row.payload.get("effect") == "invalidate_acceptance"
            )
        )
        (rnd | trn).action_confirmar()
        renewed = unit[0], unit[1], rnd, trn
        try:
            self._fen(renewed).action_emitir()
        except UserError as error:
            self.fail(f"La liberación debe usar el protocolo vigente: {error}")
        self.assertEqual(len(self._events("released", unit)), 1)

    def test_customer_balance_replays_reopening_without_customer_metadata(self):
        service = self._kpi_service()
        customer = self.env["res.partner"].create({"name": "QA cohorte cliente"})
        unit = self._accepted(customer)
        self._fen(unit).action_emitir()
        unit[2].action_volver_a_borrador()
        balances = service.get_summary(revision="all", customer_id=customer.id)["balances"]
        self.assertEqual(balances["released_in_workshop"], 0)
        self.assertEqual(balances["manufactured_not_accepted"], 1)

    def test_restricted_acceptance_source_is_not_counted_through_mo(self):
        service = self._kpi_service()
        unit = self._accepted()
        self.env["ir.rule"].create(
            {
                "name": "QA protocolo restringido KPI",
                "model_id": self.env["ir.model"]._get_id("mc.rov.revision"),
                "domain_force": f"[('id', '!=', {unit[2].id})]",
            }
        )
        with self.assertRaises(AccessError):
            service.get_summary(revision="all")

    def test_restricted_fen_source_is_not_counted_through_mo(self):
        service = self._kpi_service()
        unit = self._accepted()
        fen = self._fen(unit)
        fen.action_emitir()
        self.env["ir.rule"].create(
            {
                "name": "QA FEN restringida KPI",
                "model_id": self.env["ir.model"]._get_id("mc.rov.ficha.equipo.nuevo"),
                "domain_force": f"[('id', '!=', {fen.id})]",
            }
        )
        with self.assertRaises(AccessError):
            service.get_summary(revision="all")

    def test_reconfirming_reopened_protocol_cannot_reuse_issued_fen(self):
        unit = self._accepted()
        fen = self._fen(unit)
        fen.action_emitir()
        unit[2].action_volver_a_borrador()
        unit[2].action_confirmar()
        with self.assertRaises(UserError):
            self._fen(unit).action_emitir()

    def test_reconfirming_historical_attempt_does_not_backfill_acceptance(self):
        # Simula un intento nativo aprobado antes de instalar esta captura,
        # sin borrar ni fabricar evidencia privada a posteriori.
        with patch("odoo.addons.mc_rov.models.production_kpi_release.append_event"):
            unit = self._accepted()
        self.assertFalse(self._events("accepted", unit))
        unit[2].action_volver_a_borrador()
        unit[2].action_confirmar()
        self.assertFalse(self._events("accepted", unit))
