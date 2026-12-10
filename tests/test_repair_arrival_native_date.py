"""Fecha nativa F6 para una recepción inequívoca y precedencia de la excepción."""

from datetime import timedelta

from odoo.exceptions import UserError
from odoo.tests import TransactionCase, tagged

from .test_customer_commitment_browser import prepare_f3_case
from .test_repair_lead_time import arrival_wizard, receive_rov


@tagged("post_install", "-at_install", "repair_lead_time")
class TestRepairArrivalNativeDate(TransactionCase):
    """El mismo movimiento puede acreditar tanto el flujo operativo como el KPI."""

    def test_external_rov_requires_receipt_and_reuses_native_form(self):
        warehouse = self.env["stock.warehouse"].search(
            [("company_id", "=", self.env.company.id)], limit=1
        )
        repair, _outgoing, _attachment = prepare_f3_case(
            self.env, warehouse, "Recepción pendiente", outgoing=False
        )
        repair.lot_id.mc_propietario_id = repair.company_id.partner_id
        self.assertFalse(repair.mc_receipt_needed_to_start)
        repair.lot_id.mc_propietario_id = repair.partner_id
        warning = repair.action_validate()
        self.assertEqual(warning["res_model"], "stock.warn.insufficient.qty.repair")
        self.env[warning["res_model"]].with_context(**warning["context"]).create({}).action_done()
        self.assertTrue(repair.mc_receipt_needed_to_start)
        with self.assertRaisesRegex(UserError, "recepción"):
            repair.action_repair_start()
        self.assertEqual(repair.state, "confirmed")
        receipt = receive_rov(self.env, warehouse, repair)
        repair.picking_id = receipt
        self.assertFalse(repair.mc_receipt_needed_to_start)
        action = repair.action_mc_open_custody_receipt()
        self.assertEqual((action["res_model"], action["res_id"]), ("stock.picking", receipt.id))
        repair.action_repair_start()
        self.assertEqual(repair.state, "under_repair")

    def test_native_date_then_effective_date_without_duplicate_evidence(self):
        warehouse = self.env["stock.warehouse"].search(
            [("company_id", "=", self.env.company.id)], limit=1
        )
        repair, outgoing, _attachment = prepare_f3_case(self.env, warehouse, "F6 nativa")
        receipt = receive_rov(self.env, warehouse, repair)
        native = self.env["mc.rov.repair.arrival.wizard"]
        service = self.env["mc.rov.repair.lead.time.kpi"]
        self.assertFalse(native._native_arrival_date(repair))
        repair.picking_id = outgoing
        self.assertFalse(native._native_arrival_date(repair))
        repair.picking_id = receipt
        self.assertEqual(native._native_arrival_date(repair), receipt.date_done)
        companies = [repair.company_id.id]
        self.assertEqual(service._arrivals([repair.id], companies), {repair.id: receipt.date_done})
        ledger = self.env["mc.rov.repair.arrival"].sudo()
        self.assertFalse(ledger.search([("repair_id", "=", repair.id)]))

        actual = receipt.date_done - timedelta(hours=2)
        arrival_wizard(
            repair, receipt, delayed=True, arrived_at=actual, reason="Validación posterior QA"
        ).action_apply()
        evidence = ledger.search([("repair_id", "=", repair.id)]).ensure_one()
        self.assertEqual(service._arrivals([repair.id], companies), {repair.id: actual})
        self.assertEqual(evidence.validated_at, receipt.date_done)
