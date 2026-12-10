"""Permite corregir y revisar tramos desde la tarea que los originó."""

from odoo import _, api, fields, models
from odoo.exceptions import UserError
from odoo.tools.misc import format_datetime


class RepairWorkTimeWizard(models.TransientModel):
    """Registra una corrección de HH sin editar el original."""

    _name = "mc.rov.repair.work.time.wizard"
    _description = "Corregir o revisar horas de reparación"

    line_id = fields.Many2one("mc.rov.linea.falla", string="Trabajo", required=True, readonly=True)
    review = fields.Boolean(readonly=True)
    item = fields.Char(string="Tramo", required=True)
    item_options = fields.Json(compute="_compute_item_options")
    started_at = fields.Datetime(string="Inicio", required=True)
    ended_at = fields.Datetime(string="Fin", required=True)
    proposal = fields.Text(string="Ajuste de Taller", compute="_compute_proposal")
    reason = fields.Text(string="Motivo")

    def _candidate_rows(self):
        self.ensure_one()
        self.line_id._mc_work_access(supervisor=self.review)
        segments, adjustments = self.line_id._mc_work_time_rows()
        if self.review:
            return adjustments.filtered(lambda row: not row.approved_at)
        return segments.filtered(lambda row: row.user_id.id == self.env.uid and row.ended_at)

    @api.depends("line_id", "review")
    @api.depends_context("uid", "company", "lang", "tz")
    def _compute_item_options(self):
        # Las opciones pertenecen al registro del asistente, no a los metadatos de la vista.
        for wizard in self:
            wizard.item_options = []
            if wizard.line_id:
                options = (
                    [] if wizard.review else [("manual", _("Agregar tramo que no se cronometró"))]
                )
                wizard.item_options = options + [
                    (
                        str(row.id),
                        _(
                            "%(start)s a %(end)s",
                            start=format_datetime(self.env, row.started_at),
                            end=format_datetime(self.env, row.ended_at),
                        ),
                    )
                    for row in wizard._candidate_rows()
                ]

    def _selected_item(self):
        self.ensure_one()
        if not self.line_id or not self.item or not self.item.isdecimal():
            return False
        return self._candidate_rows().filtered(lambda row: str(row.id) == self.item)

    @api.depends("item", "line_id", "review")
    def _compute_proposal(self):
        for wizard in self:
            row = wizard._selected_item() if wizard.review else False
            wizard.proposal = False
            if row:
                original = row.segment_id
                prior = (
                    _(
                        "%(start)s a %(end)s",
                        start=format_datetime(self.env, original.started_at),
                        end=format_datetime(self.env, original.ended_at),
                    )
                    if original
                    else _("Tramo omitido")
                )
                wizard.proposal = _(
                    "%(user)s · Original: %(prior)s\nMotivo: %(reason)s",
                    user=row.user_id.name,
                    prior=prior,
                    reason=row.reason,
                )

    @api.onchange("item")
    def _onchange_item(self):
        row = self._selected_item()
        self.started_at = row.started_at if row else False
        self.ended_at = row.ended_at if row else False

    def action_apply(self):
        self.ensure_one()
        self.check_access("write")
        manual = self.item == "manual" and not self.review
        selected = self._selected_item()
        if not manual and not selected:
            raise UserError(_("Seleccione un tramo disponible de este trabajo."))
        if self.review:
            self.line_id._mc_approve_work_adjustment(
                selected.id, self.started_at, self.ended_at, self.reason or ""
            )
        else:
            self.line_id._mc_request_work_adjustment(
                selected.id if selected else False,
                self.started_at,
                self.ended_at,
                self.reason or "",
            )
        return {"type": "ir.actions.act_window_close"}
