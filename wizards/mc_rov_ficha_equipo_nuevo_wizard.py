"""Selección explícita de las pruebas que respaldan la ficha de equipo nuevo."""

from odoo import api, fields, models

from ..models.mc_rov_ficha_equipo_nuevo import fen_pending_tests


class McRovFichaEquipoNuevoWizard(models.TransientModel):
    """Permite revisar RND y TRN sugeridas antes de crear el documento del equipo."""

    _name = "mc.rov.ficha.equipo.nuevo.wizard"
    _description = "Preparar ficha de equipo nuevo"

    lot_id = fields.Many2one("stock.lot", string="Equipo", required=True)
    rnd_id = fields.Many2one("mc.rov.revision", string="Validación de rendimiento")
    trn_id = fields.Many2one("mc.rov.revision", string="Validación en terreno")
    mc_fen_test_notice = fields.Char(compute="_compute_mc_fen_test_notice")
    fecha_emision = fields.Date(default=fields.Date.context_today, required=True)
    responsable_id = fields.Many2one(
        "hr.employee", string="Responsable", default=lambda self: self.env.user.employee_id
    )
    observacion = fields.Text(string="Observaciones y aceptación")

    mc_fen_release_tracked = fields.Boolean(
        compute="_compute_fen_release_tracked", groups="mrp.group_mrp_manager"
    )

    @api.depends("lot_id")
    def _compute_fen_release_tracked(self):
        fichas = self.env["mc.rov.ficha.equipo.nuevo"]
        for wizard in self:
            wizard.mc_fen_release_tracked = bool(
                wizard.lot_id and fichas._fen_production_origins(wizard.lot_id)
            )

    @api.depends("rnd_id.estado", "rnd_id.resultado", "trn_id.estado", "trn_id.resultado")
    @api.depends_context("uid", "company")
    def _compute_mc_fen_test_notice(self):
        for wizard in self:
            wizard.mc_fen_test_notice = " ".join(fen_pending_tests(wizard.rnd_id, wizard.trn_id))

    def _crear_ficha(self):
        self.ensure_one()
        return self.env["mc.rov.ficha.equipo.nuevo"].create(
            {
                "lot_id": self.lot_id.id,
                "rnd_id": self.rnd_id.id,
                "trn_id": self.trn_id.id,
                "fecha_emision": self.fecha_emision,
                "responsable_id": self.responsable_id.id,
                "observacion": self.observacion,
            }
        )

    def action_guardar_borrador(self):
        """Un equipo pendiente de TRN conserva una vista previa, sin declarar aceptación."""
        ficha = self._crear_ficha()
        return {
            "type": "ir.actions.act_window",
            "name": "Ficha de equipo nuevo",
            "res_model": ficha._name,
            "res_id": ficha.id,
            "view_mode": "form",
            "target": "current",
        }

    def action_emitir(self):
        """Emite la selección visible en el asistente y entrega el binario guardado."""
        with self.env.cr.savepoint():
            return self._crear_ficha().action_emitir()
