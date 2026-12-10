"""QA operativo del retorno Q2 registrado por Taller."""

import json

from odoo.tests import HttpCase, tagged
from odoo.tests.common import new_test_user

from .test_repair_returns import prepare_q2_case


@tagged("post_install", "-at_install", "kpi_dashboard_browser", "repair_return_browser")
class TestRepairReturnBrowser(HttpCase):
    """Relaciona una visita y comprueba que otra sin relación no exige un trámite."""

    def _visit(self, path, login, script, data=None):
        self.browser_js(
            path,
            """
            (async () => {
                const until = async (read, label) => {
                    for (let attempt = 0; attempt < 250; attempt++) {
                        const value = read();
                        if (value) return value;
                        await new Promise(resolve => setTimeout(resolve, 100));
                    }
                    throw Error(label);
                };
                const q = selector => document.querySelector(selector);
                const modal = selector => q('.modal ' + selector);
                const frame = () => new Promise(resolve => requestAnimationFrame(resolve));
                const showReception = async () => {
                    const reception = await until(
                        () => [...document.querySelectorAll('.o_notebook .nav-link')]
                            .find(tab => tab.textContent.trim() === 'Recepción'), 'Falta Recepción');
                    reception.click();
                };
                const data = PAYLOAD;
                CHECKS
                console.log('test successful');
            })().catch(error => console.error(error));
            """.replace(
                "PAYLOAD", json.dumps(data)
            ).replace(
                "CHECKS", script
            ),
            login=login,
            timeout=80,
        )

    def _link(self, original, returned, workshop, reason):
        self._visit(
            f"/odoo/repair.order/{returned.id}",
            workshop.login,
            """
            await showReception();
            const button = await until(() => q('button[name="action_mc_link_return"]'),
                'Falta Relacionar con reparación anterior');
            button.click();
            const input = await until(() => modal('[name="original_id"] input'),
                'Falta selector de reparación anterior');
            input.focus();
            input.click();
            input.value = data.original;
            input.dispatchEvent(new Event('input', { bubbles: true }));
            const option = await until(() => [...document.querySelectorAll('.modal [role="option"]')]
                .find(node => node.textContent.trim() === data.original), 'La visita original no aparece');
            option.click();
            const reason = await until(() => modal('[name="reason"] textarea'), 'Falta el motivo');
            reason.focus();
            reason.value = data.reason;
            reason.dispatchEvent(new Event('input', { bubbles: true }));
            reason.dispatchEvent(new Event('change', { bubbles: true }));
            reason.blur();
            await frame();
            modal('button[name="action_link"]').click();
            await until(() => !modal('button[name="action_link"]'), 'El vínculo no se guardó');
            """,
            {"original": original.display_name, "reason": reason},
        )
        self.env.invalidate_all()
        entry = (
            self.env["mc.rov.repair.return"]
            .sudo()
            .search([("return_id", "=", returned.id)])
            .ensure_one()
        )
        self.assertEqual(entry.original_id, original)
        self.assertEqual(entry.linked_by, workshop)
        self.assertEqual(entry.decided_by, workshop)
        self.assertEqual((entry.relation, entry.reason), ("confirmed", reason))
        self.assertTrue(entry.decided_at)

    def test_workshop_registers_related_return_in_one_action(self):
        company = self.env["res.company"].create({"name": "QA Operativa Q2"})
        env = self.env(context={**self.env.context, "allowed_company_ids": company.ids})
        warehouse = env["stock.warehouse"].search([("company_id", "=", company.id)], limit=1)
        groups = "stock.group_stock_user,mc_rov.group_work_assignment_team"
        workshop = new_test_user(
            env,
            login="qa_q2_browser_taller",
            company_id=company.id,
            lang="en_US",
            groups=groups,
        )
        supervisor = new_test_user(
            env,
            login="qa_q2_browser_supervisor",
            company_id=company.id,
            lang="en_US",
            groups=groups + ",mc_rov.group_customer_commitment_supervisor",
        )
        original, returned = prepare_q2_case(env, warehouse, "Q2-relation", workshop, supervisor)
        self._link(original, returned, workshop, "Falla de la reparación anterior QA")
        _original, ordinary = prepare_q2_case(env, warehouse, "Q2-normal", workshop, supervisor)
        self.assertFalse(ordinary.with_user(workshop).mc_return_relation)
        action = env.ref("mc_rov.action_kpi_dashboard")
        self._visit(
            f"/odoo/action-{action.id}",
            workshop.login,
            """
            const section = await until(() => q('[data-section="repair_returns"]'), 'Falta Retornos');
            section.click();
            const board = await until(() => q('[data-kpi-repair-returns]'), 'Falta tablero Q2');
            await until(() => [...board.querySelectorAll('.mc_kpi_value')]
                .map(node => node.textContent.trim()).join(',') === '1,1,0,0',
                'El tablero debe contar solo la relación registrada');
            if (!board.textContent.includes('Tasa pendiente de seguimiento acreditado')) {
                throw Error('El tablero no identificó la cobertura pendiente');
            }
            """,
        )
