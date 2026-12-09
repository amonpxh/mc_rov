"""Ensayo del cronómetro y ajustes de HH con Taller y Supervisor."""

from datetime import timedelta

from odoo import fields
from odoo.exceptions import UserError
from odoo.tests import HttpCase, tagged
from odoo.tests.common import new_test_user

from .test_customer_commitment_browser import prepare_f3_case
from .test_repair_rework import prepare_q3_order


@tagged("post_install", "-at_install", "kpi_dashboard_browser", "repair_rework_browser")
class TestRepairReworkBrowser(HttpCase):
    """El ajuste debe ser visible, trazable y revisado antes del cierre."""

    def test_operational_work_hours_in_close(self):
        company = self.env["res.company"].create({"name": "QA Operativa HH"})
        env = self.env(context={**self.env.context, "allowed_company_ids": company.ids})
        warehouse = env["stock.warehouse"].search([("company_id", "=", company.id)], limit=1)
        source, _, _ = prepare_f3_case(env, warehouse, "HH", outgoing=False)
        order = prepare_q3_order(env, source.product_id, source.lot_id)
        order.linea_falla_ids.write({"horas": 0})
        env["stock.quant"]._update_available_quantity(
            order.product_id, warehouse.lot_stock_id, 1, lot_id=order.lot_id
        )
        order.action_repair_start()
        groups = "stock.group_stock_user,mc_rov.group_work_assignment_team"
        workshop = new_test_user(
            env, login="qa_hh_taller", company_id=company.id, lang="en_US", groups=groups
        )
        supervisor = new_test_user(
            env,
            login="qa_hh_supervisor",
            company_id=company.id,
            lang="en_US",
            groups=groups + ",mc_rov.group_repair_rework_supervisor",
        )
        self.browser_js(
            f"/odoo/repair.order/{order.id}",
            """
            (async () => {
                const until = async (read) => {
                    for (let n = 0; n < 250; n++) {
                        const value = read();
                        if (value) return value;
                        await new Promise(resolve => setTimeout(resolve, 100));
                    }
                    throw Error('El cronómetro de la cabecera no llegó al estado esperado');
                };
                const clock = () => document.querySelector('.mc_repair_clock');
                const primary = (label) => {
                    const button = clock()?.querySelector('.mc_repair_clock_primary button');
                    return button?.textContent.trim() === label && !button.disabled ? button : null;
                };
                const start = await until(() => primary('Comenzar'));
                start.click();
                const pause = await until(() => primary('Pausar'));
                await until(() => clock()?.textContent.includes('En curso'));
                pause.click();
                await until(() => primary('Reanudar') && clock()?.textContent.includes('En pausa'));
                console.log('test successful');
            })().catch(error => console.error(error));
            """,
            login=workshop.login,
            timeout=90,
        )
        env.invalidate_all()
        line = order.linea_falla_ids[0]
        segment = line._mc_work_time_rows()[0]
        segment.ensure_one()
        self.assertEqual(segment.user_id, workshop)
        self.assertTrue(segment.ended_at)
        original = (segment.started_at, segment.ended_at)
        start = fields.Datetime.now() - timedelta(hours=3)
        end = start + timedelta(minutes=75)
        line.with_user(workshop)._mc_request_work_adjustment(segment.id, start, end, "Ajuste QA")
        self.assertIn("Motor", order.with_user(workshop).mc_aviso_cierre)
        self.assertIn("Cierre", order.with_user(workshop).mc_aviso_cierre)
        with self.assertRaisesRegex(UserError, "Supervisor debe revisar.*Motor"):
            order.action_repair_done()
        adjustment = line._mc_work_time_rows()[1]
        line.with_user(supervisor)._mc_approve_work_adjustment(adjustment.id, start, end, "")
        self.assertEqual((segment.started_at, segment.ended_at), original)
        self.assertEqual(adjustment.approved_by, supervisor)
        self.assertAlmostEqual(line.horas, 1.25, places=1)
        self.assertNotIn(
            "Supervisor debe revisar", order.with_user(workshop).mc_aviso_cierre or ""
        )
        order.action_repair_done()
        self.assertEqual(order.state, "done")
