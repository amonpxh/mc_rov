"""Registro explícito de hechos F2 desde una única orden."""

from odoo import _, api, fields, models
from odoo.exceptions import AccessError, ValidationError

from ..models.detention_history import CAUSE_LABELS
from ..models.production_kpi_event import lock_source


class DetentionWizard(models.TransientModel):
    """Solicita causa, responsable o intervalo según la decisión del operador."""

    _name = "mc.rov.detention.wizard"
    _description = "Registrar inicio o reanudación de trabajo ROV"

    repair_id = fields.Many2one("repair.order", readonly=True)
    production_id = fields.Many2one("mrp.production", readonly=True)
    work_line_id = fields.Many2one("mc.rov.linea.falla", readonly=True, string="Trabajo")
    company_id = fields.Many2one("res.company", compute="_compute_company")
    decision = fields.Selection([("start", "Inicio"), ("finish", "Reanudación")], required=True)
    cause = fields.Selection(list(CAUSE_LABELS.items()), string="Causa")
    responsible_employee_id = fields.Many2one(
        "hr.employee.public", string="Responsable de destrabar"
    )
    explanation = fields.Text(string="Explicación")
    interval_key = fields.Char()
    option_ids = fields.One2many("mc.rov.detention.wizard.option", "wizard_id")
    option_id = fields.Many2one("mc.rov.detention.wizard.option", string="Detención")

    @api.depends("repair_id.company_id", "production_id.company_id")
    def _compute_company(self):
        for wizard in self:
            wizard.company_id = wizard.repair_id.company_id or wizard.production_id.company_id

    def action_apply(self):
        self.ensure_one()
        self.check_access("write")
        if bool(self.repair_id) == bool(self.production_id):
            raise ValidationError(_("Seleccione una única orden."))
        order = self.repair_id or self.production_id
        service = self.env["mc.rov.detention.service"]
        source = service._source(order._name, order.id, "write")
        line = self.work_line_id
        if line and line._mc_work_access() != source:
            raise AccessError(_("El trabajo no corresponde a la orden de la detención."))
        lock_source(source)
        if self.decision == "start":
            self._register_start(service, source, line)
        else:
            self._register_resume(service, source, line)
        return {"type": "ir.actions.act_window_close"}

    def _register_start(self, service, source, line):
        line = line or source._detention_active_work_line()
        if line and line._mc_active_work_segment().line_id.id != line.id:
            raise ValidationError(_("El cronómetro de ese trabajo ya no está en curso."))
        service._start_detention(
            source,
            self.cause,
            self.responsible_employee_id.id,
            self.explanation or "",
            line,
        )
        if line:
            line.action_mc_pause_work_clock()
            line.invalidate_recordset(["mc_clock_blocked"])

    def _register_resume(self, service, source, line):
        if self.option_id and self.option_id.wizard_id != self:
            raise AccessError(_("La detención no pertenece a este asistente."))
        key = self.option_id.interval_key if self.option_id else self.interval_key
        if not key or not key.isascii() or not key.isdecimal() or len(key) > 20:
            raise ValidationError(_("Seleccione una detención."))
        identity = int(key)
        candidates = service._rows(source)
        row = candidates.filtered(lambda item: item.id == identity)
        if not row or (
            line and (row.work_line_id.id != line.id or row.actor_id.id != self.env.uid)
        ):
            raise AccessError(_("La detención no pertenece a esta orden."))
        if row.ended_at:
            return
        service.finish_detention(identity, self.explanation or "")
        if not line and row.actor_id.id == self.env.uid:
            own_line = row.work_line_id.with_env(self.env)
            if own_line and own_line.has_access("write"):
                line = own_line
        if line:
            line.invalidate_recordset(["mc_clock_blocked"])
            if (
                not any(not item.ended_at for item in candidates)
                and not line._mc_active_work_segment()
            ):
                line.action_mc_start_work_clock()


class DetentionWizardOption(models.TransientModel):
    """Proyecta las causas pendientes sin conceder lectura directa del historial."""

    _name = "mc.rov.detention.wizard.option"
    _description = "Opción de detención abierta"

    wizard_id = fields.Many2one("mc.rov.detention.wizard", required=True, ondelete="cascade")
    name = fields.Char(required=True)
    interval_key = fields.Char(required=True)
