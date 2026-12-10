"""Q2 registra en Taller una relación fundada con una reparación anterior."""

from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import TransactionCase, tagged
from odoo.tests.common import new_test_user

from .test_customer_commitment_browser import dispatch_wizard, prepare_f3_case
from .test_repair_lead_time import arrival_wizard, receive_rov


def prepare_q2_case(env, warehouse, label, workshop, supervisor):
    """Genera visitas de la misma serie con salida F3 y llegada F6 válidas."""
    original, outgoing, attachment = prepare_f3_case(env, warehouse, label)
    returned = env["repair.order"].create(
        {
            field: original[field].id
            for field in ("company_id", "product_id", "product_uom", "lot_id", "partner_id")
        }
    )
    receipt = receive_rov(env, warehouse, returned)
    dispatch_wizard(
        outgoing.with_user(supervisor),
        original,
        attachment,
        fields.Datetime.now() - timedelta(days=2),
    ).action_apply()
    arrival_wizard(returned.with_user(workshop), receipt).action_apply()
    return original, returned


@tagged("post_install", "-at_install", "repair_returns")
class TestRepairReturns(TransactionCase):
    """Visitas, movimientos y actores ficticios con los permisos nativos."""

    def _case(self):
        warehouse = self.env["stock.warehouse"].search(
            [("company_id", "=", self.env.company.id)], limit=1
        )
        base_groups = "stock.group_stock_manager,mc_rov.group_work_assignment_team"
        operator = new_test_user(self.env, login="qa_q2_taller", groups=base_groups)
        supervisor = new_test_user(
            self.env,
            login="qa_q2_supervisor",
            groups=base_groups + ",mc_rov.group_customer_commitment_supervisor",
        )
        original, returned = prepare_q2_case(self.env, warehouse, "Q2", operator, supervisor)
        return original, returned.with_user(operator)

    def _wizard(self, returned, **values):
        return returned.env["mc.rov.repair.return.wizard"].create(
            {"return_id": returned.id, **values}
        )

    def test_workshop_records_relation_and_reason_once(self):
        original, returned = self._case()
        self.assertFalse(returned.env.user.has_group("mc_rov.group_repair_return_supervisor"))
        self.assertFalse(returned.mc_return_relation)
        link = self._wizard(returned, original_id=original.id, reason="Misma falla documentada")
        link.action_link()
        link.action_link()
        self.assertEqual(returned.mc_return_relation, "confirmed")
        entry = self.env["mc.rov.repair.return"].sudo().search([("return_id", "=", returned.id)])
        self.assertEqual(entry.linked_by, returned.env.user)
        self.assertEqual(entry.decided_by, returned.env.user)
        self.assertEqual(entry.reason, "Misma falla documentada")
        self.assertTrue(entry.decided_at)

    def test_requires_distinct_visits_and_documented_reason(self):
        original, returned = self._case()
        with self.assertRaises(UserError):
            self._wizard(
                returned, original_id=returned.id, reason="Visita incorrecta"
            ).action_link()
        with self.assertRaises(UserError):
            self._wizard(returned, original_id=original.id, reason=" ").action_link()
        self._wizard(returned, original_id=original.id, reason="Sellado previo").action_link()
        with self.assertRaises(UserError):
            self._wizard(returned, original_id=original.id, reason="Otro fundamento").action_link()
        report = returned.env["mc.rov.repair.return"].get_summary()
        self.assertEqual(report["observed_related_returns"], 1)
        self.assertNotIn("value", report)

    def test_workshop_requires_read_access_to_original_visit(self):
        original, returned = self._case()
        self._wizard(returned, original_id=original.id, reason="Misma falla").action_link()
        self.env["ir.rule"].create(
            {
                "name": "QA Q2 restringe la visita original",
                "model_id": self.env["ir.model"]._get_id("repair.order"),
                "domain_force": repr([("id", "!=", original.id)]),
            }
        )
        self.assertFalse(original.with_env(returned.env).has_access("read"))
        self.assertFalse(returned.mc_return_relation)
        with self.assertRaises(AccessError):
            self._wizard(returned, original_id=original.id, reason="Misma falla").action_link()
        self.assertEqual(returned.env["mc.rov.repair.return"].get_summary()["observed_returns"], 0)
