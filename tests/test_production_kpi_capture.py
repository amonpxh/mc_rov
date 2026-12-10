"""Hechos reales e inmutables para volumen y observaciones, con políticas apagadas."""

from unittest.mock import patch

from odoo import Command, fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged
from odoo.tests.common import new_test_user

from ..models.customer_commitment import _CAPTURE, _KEY
from .acceptance_activity_common import AcceptanceActivityCommon


@tagged("post_install", "-at_install", "production_kpi_capture")
class TestProductionKPICapture(AcceptanceActivityCommon):
    """La evidencia sigue al negocio; ni importar estados ni reconfirmar crea hechos."""

    # Una misma matriz comprueba el contrato completo de captura y sus fronteras.
    # pylint: disable=too-many-public-methods

    def _feature(self):
        self.assertTrue("mc.rov.production.event" in self.env.registry.models, "Falta captura KPI")
        self.assertIn("mc_detected_at", self.env["mc.rov.revision.hallazgo"]._fields)

    def _events(self, kind, **domain):
        return (
            self.env["mc.rov.production.event"]
            .sudo()
            .search([("kind", "=", kind), *[(key, "=", value) for key, value in domain.items()]])
        )

    def _repair(self, **values):
        self._feature()
        return self.env["repair.order"].create(
            {
                "product_id": self.product.id,
                "product_qty": 1,
                "product_uom": self.product.uom_id.id,
                "lot_id": self.lot.id,
                "company_id": self.env.company.id,
                "tipo_intervencion_ids": [
                    Command.set(self.env.ref("mc_rov.tipo_reparacion_correctiva").ids)
                ],
                **values,
            }
        )

    def _finding(self, dated=True):
        self._feature()
        revision = self._revision(tipo="reparacion", motivo="otro")
        self._corrida_completa(revision)
        self._responder_todo(revision)
        self._responder_sellos(revision)
        finding = self.env["mc.rov.revision.hallazgo"].create(
            {
                "revision_id": revision.id,
                "componente_id": self.env.ref("mc_rov.comp_motor").id,
                "hallazgo_id": self.env.ref("mc_rov.hallazgo_corrosion").id,
                "severidad": "informativo",
                "mc_detected_at": "2026-11-10 13:00:00" if dated else False,
            }
        )
        return revision, finding

    def _promise_for_close(self, order):
        self.env["mc.rov.customer.commitment"].sudo().with_context(**{_KEY: _CAPTURE}).create(
            {
                "repair_id": order.id,
                "product_id": order.product_id.id,
                "lot_ids": [Command.set(order.lot_id.ids)],
                "company_id": order.company_id.id,
                "quantity": 1,
                "promised_date": fields.Date.today(),
                "agreed_at": fields.Datetime.now(),
                "evidence": "Compromiso ficticio de este ensayo",
                "actor_id": self.env.uid,
            }
        )

    def _approve_for_close(self, order):
        order.action_validate()
        order.action_repair_start()
        action = order.action_repair_done()
        revision = self.env["mc.rov.revision"].browse(action["res_id"])
        revision.responsable_id = self.empleado
        self._corrida_completa(revision)
        self._responder_todo(revision)
        self._responder_sellos(revision)
        revision.action_confirmar()
        return revision

    def test_promised_close_requires_approved_final_and_cannot_bypass_native_action(self):
        order = self._repair()
        self._promise_for_close(order)
        order.action_validate()
        order.action_repair_start()
        diagnostic = order.revision_ids.ensure_one()
        self.assertEqual(diagnostic.mc_acceptance_purpose, "diagnostic")
        diagnostic.responsable_id = self.empleado
        self._corrida_completa(diagnostic)
        self._responder_todo(diagnostic)
        self._responder_sellos(diagnostic)
        diagnostic.action_confirmar()
        action = order.action_repair_done()
        self.assertEqual(action["res_model"], "mc.rov.revision")
        final = self.env["mc.rov.revision"].browse(action["res_id"])
        self.assertEqual(final.repair_id, order)
        self.assertEqual(final.lot_id, order.lot_id)
        self.assertEqual((final.mc_acceptance_purpose, final.motivo), ("final", "retest"))
        self.assertEqual(final.estado, "borrador")
        self.assertNotEqual(final, diagnostic)
        self.assertFalse(final._acceptance_attempts())
        self.assertEqual(order.action_repair_done()["res_id"], final.id)
        with self.assertRaises(UserError), self.env.cr.savepoint():
            order.write({"state": "done"})
        self.assertEqual(order.state, "under_repair")
        self.assertFalse(self._events("repair_done", repair_id=order.id))

    def test_failed_final_opens_new_revision_and_keeps_first_attempt(self):
        order = self._repair()
        self._promise_for_close(order)
        order.action_validate()
        order.action_repair_start()
        action = order.action_repair_done()
        failed = self.env["mc.rov.revision"].browse(action["res_id"])
        failed.responsable_id = self.empleado
        self._corrida_completa(failed)
        self._responder_todo(failed, "no_ok")
        self._responder_sellos(failed)
        failed.action_confirmar()
        attempt = failed._acceptance_attempts().ensure_one()
        self.assertEqual(attempt.verdict_snapshot, "rechazado")
        retry = order.action_repair_done()
        self.assertNotEqual(retry["res_id"], failed.id)
        self.assertEqual(order.action_repair_done()["res_id"], retry["res_id"])
        self.assertEqual(failed._acceptance_attempts(), attempt)
        self.assertEqual(order.state, "under_repair")

    def test_promised_close_requires_pdf_and_seals_it_once(self):
        order = self._repair()
        self._promise_for_close(order)
        revision = self._approve_for_close(order)
        reports = type(self.env["ir.actions.report"])
        with (
            patch.object(reports, "_render_qweb_pdf", return_value=(b"", "pdf")),
            self.assertRaises(UserError),
        ):
            order.action_repair_done()
        self.assertNotEqual(order.state, "done")
        self.assertFalse(self._events("repair_done", repair_id=order.id))
        with patch.object(
            reports, "_render_qweb_pdf", return_value=(b"%PDF-1.4 ficha QA", "pdf")
        ) as render:
            order.action_repair_done()
            order.action_repair_done()
        render.assert_called_once_with("mc_rov.action_report_ficha", revision.ids)
        event = self._events("repair_done", repair_id=order.id).ensure_one()
        self.assertTrue(event.payload["ready_for_delivery"])
        self.assertEqual(event.payload["ficha_revision_id"], revision.id)
        attachment = self.env["ir.attachment"].browse(event.payload["ficha_attachment_id"])
        self.assertEqual(attachment.raw, b"%PDF-1.4 ficha QA")
        self.assertEqual((attachment.res_model, attachment.res_id), ("repair.order", order.id))

    def test_native_repair_closure_records_first_event(self):
        order = self._repair()
        order.action_repair_done()
        event = self._events("repair_done", repair_id=order.id)
        self.assertEqual(len(event), 1)
        self.assertEqual(event.lot_id, self.lot)
        self.assertTrue(event.at)
        self.assertEqual(event.payload["customer_id"], order.partner_id.id)

    def test_reclose_keeps_first_event(self):
        order = self._repair()
        order.action_repair_done()
        before = self._events("repair_done", repair_id=order.id).read(["at", "payload"])
        order.write({"state": "under_repair"})
        order.action_repair_done()
        self.assertEqual(
            self._events("repair_done", repair_id=order.id).read(["at", "payload"]), before
        )

    def test_import_done_does_not_invent_closure(self):
        order = self._repair(state="done")
        self.assertFalse(self._events("repair_done", repair_id=order.id))

    def test_direct_state_write_does_not_invent_native_closure(self):
        order = self._repair()
        order.state = "done"
        self.assertFalse(self._events("repair_done", repair_id=order.id))

    def test_edit_delivery_date_does_not_move_closure(self):
        order = self._repair()
        order.action_repair_done()
        event = self._events("repair_done", repair_id=order.id)
        original = event.at
        order.fecha_entrega_real = "2020-01-01"
        self.assertEqual(event.at, original)

    def test_failed_transaction_rolls_back_event_and_stock(self):
        order = self._repair()
        with self.assertRaisesRegex(UserError, "Rollback QA"), self.env.cr.savepoint():
            order.action_repair_done()
            self.assertTrue(self._events("repair_done", repair_id=order.id))
            raise UserError("Rollback QA")
        self.assertNotEqual(order.state, "done")
        self.assertFalse(self._events("repair_done", repair_id=order.id))

    def test_real_manufacture_records_serial_unit(self):
        self._feature()
        production = self._finished_production()
        event = self._events("manufactured", production_id=production.id)
        self.assertEqual(len(event), 1)
        self.assertEqual(event.lot_id, production.lot_producing_ids)
        self.assertEqual(event.payload["production_group_id"], production.production_group_id.id)

    def test_two_serials_are_two_manufactured_units(self):
        self._feature()
        production = self._finished_production(2)
        events = self._events("manufactured", production_id=production.id)
        self.assertEqual(len(events), 2)
        self.assertEqual(events.lot_id, production.lot_producing_ids)

    def test_draft_manufacturing_creates_no_event(self):
        self._feature()
        production = self._production()
        self.assertFalse(self._events("manufactured", production_id=production.id))

    def test_confirmed_finding_records_detection_not_registration(self):
        revision, finding = self._finding()
        revision.action_confirmar()
        event = self._events("observation", revision_id=revision.id)
        self.assertEqual(len(event), 1)
        self.assertEqual(event.at, finding.mc_detected_at)
        self.assertEqual(event.payload["finding_id"], finding.hallazgo_id.id)

    def test_unknown_detection_stays_unknown(self):
        revision, _finding = self._finding(False)
        revision.action_confirmar()
        event = self._events("observation", revision_id=revision.id)
        self.assertEqual(len(event), 1)
        self.assertFalse(event.at)

    def test_reconfirmation_does_not_duplicate_observation(self):
        revision, _finding = self._finding()
        revision.action_confirmar()
        revision.action_volver_a_borrador()
        revision.action_confirmar()
        self.assertEqual(len(self._events("observation", revision_id=revision.id)), 1)

    def test_history_rejects_direct_changes(self):
        order = self._repair()
        order.action_repair_done()
        event = self._events("repair_done", repair_id=order.id)
        with self.assertRaises(UserError):
            event.write({"at": "2020-01-01 00:00:00"})
        with self.assertRaises(UserError):
            event.unlink()

    def test_rpc_context_cannot_forge_event(self):
        self._feature()
        with self.assertRaises(UserError):
            self.env["mc.rov.production.event"].sudo().with_context(
                mc_production_event_capability=True
            ).create({"kind": "repair_done", "identity": "forged", "payload": {}})

    def test_internal_user_cannot_query_private_ledger(self):
        self._feature()
        user = new_test_user(self.env, login="qa_private_production", groups="base.group_user")
        with self.assertRaises(AccessError):
            self.env["mc.rov.production.event"].with_user(user).search([])
