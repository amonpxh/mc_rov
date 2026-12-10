"""Diálogo para relacionar la visita con una reparación anterior."""

from odoo import fields, models


class RepairReturnWizard(models.TransientModel):
    """Recoge la reparación y el motivo registrado por Taller."""

    _name = "mc.rov.repair.return.wizard"
    _description = "Registrar un retorno de reparación"

    return_id = fields.Many2one(
        "repair.order", required=True, readonly=True, string="Visita de retorno"
    )
    lot_id = fields.Many2one(related="return_id.lot_id", compute_sudo=False)
    company_id = fields.Many2one(related="return_id.company_id", compute_sudo=False)
    original_id = fields.Many2one("repair.order", string="Reparación anterior")
    reason = fields.Text(string="Motivo")

    def action_link(self):
        self.ensure_one()
        self.check_access("write")
        self.env["mc.rov.repair.return"]._link(self.return_id, self.original_id, self.reason)
        self.return_id.invalidate_recordset(
            ["mc_return_relation", "mc_return_original_id", "mc_return_reason"]
        )
        return {"type": "ir.actions.act_window_close"}
