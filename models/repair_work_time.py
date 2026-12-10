"""Cronómetro y ajustes de HH de los trabajos de Reparación."""

from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError
from odoo.tools import SQL

from .production_kpi_event import lock_source
from .repair_work_time_values import effective_hours, effective_seconds, overlaps


_SUPERVISOR = "mc_rov.group_repair_rework_supervisor"


class RepairWorkSegment(models.Model):
    """Tramo original del cronómetro, accesible desde la línea de trabajo."""

    _name = "mc.rov.repair.work.segment"
    _description = "Tramo de trabajo cronometrado"
    _order = "started_at, id"

    line_id = fields.Many2one("mc.rov.linea.falla", required=True, index=True, ondelete="restrict")
    user_id = fields.Many2one("res.users", required=True, index=True, ondelete="restrict")
    started_at = fields.Datetime(required=True)
    ended_at = fields.Datetime()
    finished = fields.Boolean()
    _valid_dates = models.Constraint(
        "CHECK (ended_at IS NULL OR ended_at >= started_at)", "Revise las fechas del tramo."
    )
    _only_open = models.UniqueIndex("(user_id) WHERE ended_at IS NULL")


class RepairWorkAdjustment(models.Model):
    """Solicitud y decisión de ajuste; mantiene intacto el tramo original."""

    _name = "mc.rov.repair.work.adjustment"
    _description = "Ajuste de horas de reparación"
    _order = "id"

    line_id = fields.Many2one("mc.rov.linea.falla", required=True, index=True, ondelete="restrict")
    segment_id = fields.Many2one("mc.rov.repair.work.segment", ondelete="restrict", index=True)
    user_id = fields.Many2one("res.users", required=True, index=True, ondelete="restrict")
    started_at = fields.Datetime(required=True)
    ended_at = fields.Datetime(required=True)
    reason = fields.Text(required=True)
    approved_start = fields.Datetime()
    approved_end = fields.Datetime()
    approved_by = fields.Many2one("res.users", ondelete="restrict")
    approved_at = fields.Datetime()
    decision_reason = fields.Text()


class RepairTimedWork(models.Model):
    """Registra las HH efectivas y evita que los tramos pendientes lleguen al cierre."""

    _inherit = "mc.rov.linea.falla"

    horas = fields.Float(digits=(8, 2))
    mc_clock_metrics = fields.Json(compute="_compute_mc_work_clock")
    mc_clock_start = fields.Datetime(compute="_compute_mc_work_clock")
    mc_clock_used = fields.Boolean(compute="_compute_mc_work_clock")
    mc_clock_active_elsewhere = fields.Boolean(compute="_compute_mc_work_clock")
    mc_clock_pending = fields.Boolean(compute="_compute_mc_work_clock")
    mc_clock_blocked = fields.Boolean(compute="_compute_mc_work_clock")
    mc_clock_finished = fields.Boolean(compute="_compute_mc_work_clock")

    @api.depends("repair_id.state")
    @api.depends_context("uid", "company")
    def _compute_mc_work_clock(self):
        active = (
            self.env["mc.rov.repair.work.segment"]
            .sudo()
            .search([("user_id", "=", self.env.uid), ("ended_at", "=", False)], limit=1)
        )
        blocked = (
            self.env["mc.rov.detention.interval"]
            .sudo()
            .search(
                [
                    ("work_line_id", "in", self.ids),
                    ("actor_id", "=", self.env.uid),
                    ("ended_at", "=", False),
                ]
            )
            .work_line_id.ids
        )
        sampled_at = fields.Datetime.now()
        for line in self:
            line.mc_clock_metrics = False
            line.mc_clock_start = False
            line.mc_clock_used = False
            line.mc_clock_pending = False
            line.mc_clock_blocked = line.id in blocked
            line.mc_clock_finished = False
            line.mc_clock_active_elsewhere = bool(active and active.line_id.id != line.id)
            if not isinstance(line.id, int) or not line.repair_id.has_access("read"):
                continue
            segments, adjustments = line._mc_work_time_rows()
            mine = segments.filtered(lambda row: row.user_id.id == self.env.uid)
            my_adjustments = adjustments.filtered(lambda row: row.user_id.id == self.env.uid)
            intervals = line._mc_effective_intervals(segments, adjustments)
            my_intervals = line._mc_effective_intervals(mine, my_adjustments)
            line.mc_clock_metrics = {
                "my_seconds": int(effective_seconds(my_intervals, at=sampled_at)),
                "task_seconds": int(effective_seconds(intervals, at=sampled_at)),
                "active_count": sum(not end for _, end in intervals),
            }
            line.mc_clock_used = bool(segments or adjustments)
            line.mc_clock_pending = any(not row.approved_at for row in adjustments)
            line.mc_clock_finished = bool(mine and mine[-1].finished)
            if active.line_id.id == line.id:
                line.mc_clock_start = active.started_at

    def _mc_work_time_rows(self):
        self.ensure_one()
        domain = [("line_id", "=", self.id)]
        return (
            self.env["mc.rov.repair.work.segment"].sudo().search(domain),
            self.env["mc.rov.repair.work.adjustment"].sudo().search(domain),
        )

    def _mc_effective_intervals(self, segments, adjustments):
        approved = adjustments.filtered("approved_at")
        corrected = {
            row.segment_id.id: (row.approved_start, row.approved_end)
            for row in approved
            if row.segment_id
        }
        return [corrected.get(row.id, (row.started_at, row.ended_at)) for row in segments] + [
            (row.approved_start, row.approved_end) for row in approved if not row.segment_id
        ]

    def write(self, values):
        if {"horas", "repair_id"}.intersection(values):
            for line in self:
                segments, adjustments = line._mc_work_time_rows()
                if segments or adjustments:
                    raise UserError(
                        _("Use el historial de tramos para corregir las HH del trabajo.")
                    )
        return super().write(values)

    def _mc_work_access(self, *, supervisor=False, allow_inactive=False):
        self.ensure_one()
        self.check_access("write")
        repair = self.repair_id
        repair.check_access("write")
        user = self.env.user
        group = _SUPERVISOR if supervisor else "stock.group_stock_user"
        if (
            not repair
            or repair.company_id not in self.env.companies
            or user.share
            or not user.has_group(group)
        ):
            raise AccessError(_("No tiene permiso para registrar o revisar estas horas."))
        if not allow_inactive and repair.state != "under_repair":
            raise UserError(_("La reparación debe estar en curso para registrar o revisar horas."))
        return repair

    def _mc_lock_work_user(self, user_id):
        # Serializa el tiempo de un técnico aunque cambie entre órdenes.
        self.env.cr.execute(
            SQL("UPDATE res_users SET write_date = write_date WHERE id = %s", user_id)
        )

    def _mc_active_work_segment(self):
        return (
            self.env["mc.rov.repair.work.segment"]
            .sudo()
            .search([("user_id", "=", self.env.uid), ("ended_at", "=", False)], limit=1)
        )

    def _mc_refresh_work_hours(self):
        segments, adjustments = self._mc_work_time_rows()
        hours = effective_hours(self._mc_effective_intervals(segments, adjustments))
        # La proyección de los tramos usa el write anterior al bloqueo de edición manual.
        super().write({"horas": hours})
        self.invalidate_recordset(
            [
                "mc_clock_metrics",
                "mc_clock_start",
                "mc_clock_used",
                "mc_clock_pending",
                "mc_clock_finished",
                "mc_clock_blocked",
            ]
        )
        self.repair_id.invalidate_recordset(["mc_work_clock_summary", "mc_aviso_cierre"])

    def action_mc_start_work_clock(self):
        repair = self._mc_work_access()
        lock_source(repair)
        self._mc_lock_work_user(self.env.uid)
        active = self._mc_active_work_segment()
        if active.line_id.id == self.id:
            return False
        if active:
            raise UserError(_("Ya hay otro trabajo en curso. Páuselo antes de iniciar este."))
        if (
            self.env["mc.rov.detention.service"]
            ._rows(repair)
            .filtered(
                lambda row: row.work_line_id.id == self.id
                and row.actor_id.id == self.env.uid
                and not row.ended_at
            )
        ):
            raise UserError(_("Resuelva el bloqueo antes de reanudar este trabajo."))
        self._mc_check_legacy_work_hours()
        self.env["mc.rov.repair.work.segment"].sudo().create(
            {"line_id": self.id, "user_id": self.env.uid, "started_at": fields.Datetime.now()}
        )
        self.invalidate_recordset(
            [
                "mc_clock_metrics",
                "mc_clock_start",
                "mc_clock_used",
                "mc_clock_active_elsewhere",
                "mc_clock_finished",
            ]
        )
        repair.invalidate_recordset(["mc_work_clock_summary", "mc_aviso_cierre"])
        return False

    def action_mc_pause_work_clock(self):
        return self._mc_stop_work_clock(False)

    def action_mc_finish_work_clock(self):
        return self._mc_stop_work_clock(True)

    def _mc_stop_work_clock(self, finished):
        repair = self._mc_work_access(allow_inactive=True)
        lock_source(repair)
        self._mc_lock_work_user(self.env.uid)
        active = self._mc_active_work_segment()
        if active.line_id.id == self.id:
            active.write({"ended_at": fields.Datetime.now(), "finished": finished})
            self._mc_refresh_work_hours()
        return False

    def action_mc_open_work_detention(self):
        repair = self._mc_work_access()
        if self._mc_active_work_segment().line_id.id != self.id:
            raise UserError(
                _("Inicie el cronómetro de este trabajo antes de detenerlo por bloqueo.")
            )
        return repair._open_detention("start", self)

    def action_mc_resume_work_detention(self):
        repair = self._mc_work_access()
        return repair._open_detention("finish", self)

    def _mc_check_legacy_work_hours(self):
        segments, adjustments = self._mc_work_time_rows()
        if self.horas and not segments and not adjustments:
            raise UserError(_("Este trabajo ya tiene HH históricas. Use una línea nueva."))

    def _mc_check_work_interval(self, user_id, interval, segment=None, adjustment=None):
        start, end = interval
        if not start or not end or start >= end or end > fields.Datetime.now():
            raise UserError(_("Indique un tramo válido y ya terminado."))
        domain = [("user_id", "=", user_id)]
        segments = self.env["mc.rov.repair.work.segment"].sudo().search(domain)
        corrections = self.env["mc.rov.repair.work.adjustment"].sudo().search(domain)
        segments -= segment or segments.browse()
        if adjustment:
            corrections -= adjustment
        corrections = corrections.filtered(lambda row: not segment or row.segment_id != segment)
        if any(
            overlaps(start, end, other_start, other_end)
            for other_start, other_end in self._mc_effective_intervals(segments, corrections)
        ):
            raise UserError(_("El tramo se superpone con otro trabajo del técnico."))

    def _mc_request_work_adjustment(self, segment_id, start, end, reason):
        repair = self._mc_work_access()
        lock_source(repair)
        self._mc_lock_work_user(self.env.uid)
        self._mc_check_legacy_work_hours()
        segments, adjustments = self._mc_work_time_rows()
        segment = segments.filtered(lambda row: row.id == segment_id)
        if segment_id and (
            not segment or segment.user_id.id != self.env.uid or not segment.ended_at
        ):
            raise AccessError(
                _("Solo puede corregir uno de sus tramos terminados en este trabajo.")
            )
        if segment and adjustments.filtered(
            lambda row: row.segment_id == segment and not row.approved_at
        ):
            raise UserError(_("Este tramo ya tiene un ajuste pendiente."))
        if not reason.strip():
            raise UserError(_("Explique el motivo del ajuste."))
        self._mc_check_work_interval(self.env.uid, (start, end), segment)
        self.env["mc.rov.repair.work.adjustment"].sudo().create(
            {
                "line_id": self.id,
                "segment_id": segment.id,
                "user_id": self.env.uid,
                "started_at": start,
                "ended_at": end,
                "reason": reason.strip(),
            }
        )
        self.invalidate_recordset(["mc_clock_used", "mc_clock_pending"])
        repair.invalidate_recordset(["mc_aviso_cierre"])

    def action_mc_adjust_work_time(self):
        self._mc_work_access()
        return self._mc_work_adjustment_action(False)

    def action_mc_review_work_time(self):
        self._mc_work_access(supervisor=True)
        return self._mc_work_adjustment_action(True)

    def _mc_work_adjustment_action(self, review):
        return {
            "type": "ir.actions.act_window",
            "name": _("Revisar ajuste de HH") if review else _("Corregir HH"),
            "res_model": "mc.rov.repair.work.time.wizard",
            "view_mode": "form",
            "target": "new",
            "context": {"default_line_id": self.id, "default_review": review},
        }

    def _mc_approve_work_adjustment(self, adjustment_id, start, end, reason):
        repair = self._mc_work_access(supervisor=True)
        lock_source(repair)
        _segments, adjustments = self._mc_work_time_rows()
        adjustment = adjustments.filtered(lambda row: row.id == adjustment_id)
        if not adjustment or adjustment.approved_at:
            raise UserError(_("El ajuste ya se resolvió o no pertenece a este trabajo."))
        self._mc_lock_work_user(adjustment.user_id.id)
        if (start != adjustment.started_at or end != adjustment.ended_at) and not reason.strip():
            raise UserError(_("Explique el cambio respecto del ajuste propuesto."))
        self._mc_check_work_interval(
            adjustment.user_id.id, (start, end), adjustment.segment_id, adjustment
        )
        adjustment.write(
            {
                "approved_start": start,
                "approved_end": end,
                "approved_by": self.env.uid,
                "approved_at": fields.Datetime.now(),
                "decision_reason": reason.strip(),
            }
        )
        self._mc_refresh_work_hours()


class RepairWorkTimeClose(models.Model):
    """El cierre espera a que se terminen los cronómetros y se aprueben los ajustes."""

    _inherit = "repair.order"

    mc_total_horas = fields.Float(digits=(8, 2))
    mc_active_work_elsewhere = fields.Char(compute="_compute_mc_active_work_elsewhere")
    mc_work_clock_summary = fields.Json(
        compute="_compute_mc_work_clock_summary", groups="stock.group_stock_user"
    )

    @api.depends("state", "linea_falla_ids", "linea_falla_ids.horas")
    @api.depends_context("uid", "company")
    def _compute_mc_work_clock_summary(self):
        for repair in self:
            lines = repair.linea_falla_ids.filtered(
                lambda line: isinstance(line.id, int) and line.has_access("read")
            )
            can_operate = (
                repair.state == "under_repair"
                and repair.company_id in self.env.companies
                and not self.env.user.share
                and repair.has_access("write")
            )
            tasks = []
            total = 0
            running = 0
            for line in lines:
                metrics = line.mc_clock_metrics
                if not metrics:
                    continue
                total += metrics["task_seconds"]
                running += metrics["active_count"]
                component = line.componente_id.display_name
                action = line.accion_id.display_name
                tasks.append(
                    {
                        "id": line.id,
                        "name": " / ".join(filter(None, (component, action))) or line.display_name,
                        "seconds": metrics["my_seconds"],
                        "task_seconds": metrics["task_seconds"],
                        "active_count": metrics["active_count"],
                        "running": bool(line.mc_clock_start),
                        "blocked": line.mc_clock_blocked,
                        "used": line.mc_clock_used,
                        "finished": line.mc_clock_finished,
                        "pending": line.mc_clock_pending,
                        "can_operate": (
                            can_operate
                            and not line.mc_clock_active_elsewhere
                            and line.has_access("write")
                            and (line.mc_clock_used or not line.horas)
                        ),
                    }
                )
            repair.mc_work_clock_summary = {
                "tasks": tasks,
                "total_seconds": total,
                "active_count": running,
            }

    @api.depends_context("uid", "company")
    def _compute_mc_active_work_elsewhere(self):
        line = self.env["mc.rov.linea.falla"]._mc_active_work_segment().line_id.with_env(self.env)
        visible = line and line.has_access("read") and line.repair_id.has_access("read")
        for repair in self:
            repair.mc_active_work_elsewhere = (
                _(
                    "%(task)s en %(order)s",
                    task=line.display_name,
                    order=line.repair_id.display_name,
                )
                if visible and line.repair_id != repair
                else False
            )

    def action_mc_pause_other_work(self):
        self.ensure_one()
        self.check_access("read")
        line = self.env["mc.rov.linea.falla"]._mc_active_work_segment().line_id.with_env(self.env)
        return line.action_mc_pause_work_clock() if line else False

    def _mc_work_close_requirements(self):
        """Comparte los pendientes reales entre el aviso y la acción de cierre."""
        domain = [("line_id.repair_id", "in", self.ids)]
        messages = []
        for model, criterion, label, fallback in (
            (
                "mc.rov.repair.work.adjustment",
                "approved_at",
                _("Supervisor debe revisar los ajustes de HH en %(tasks)s (pestaña Cierre)."),
                _("Supervisor debe revisar ajustes de HH pendientes en Cierre."),
            ),
            (
                "mc.rov.repair.work.segment",
                "ended_at",
                _(
                    "Pause o termine los cronómetros activos de %(tasks)s en el cronómetro de reparación."
                ),
                _("Pause o termine los cronómetros activos antes de finalizar."),
            ),
        ):
            rows = self.env[model].sudo().search(domain + [(criterion, "=", False)])
            if rows:
                lines = rows.line_id.with_env(self.env).filtered(
                    lambda line: line.has_access("read")
                )
                names = ", ".join(
                    " / ".join(
                        filter(
                            None, (line.componente_id.display_name, line.accion_id.display_name)
                        )
                    )
                    or line.display_name
                    for line in lines
                )
                messages.append(label % {"tasks": names} if names else fallback)
        return messages

    def _compute_mc_aviso_cierre(self):
        super()._compute_mc_aviso_cierre()
        for repair in self.filtered(
            lambda order: isinstance(order.id, int) and order.state == "under_repair"
        ):
            messages = repair._mc_work_close_requirements()
            if messages:
                repair.mc_aviso_cierre = " ".join(
                    filter(None, (repair.mc_aviso_cierre, *messages))
                )

    def _mc_check_work_hours_before_close(self):
        active = self.filtered(lambda order: order.state != "done")
        if active:
            lock_source(active)
            messages = active._mc_work_close_requirements()
            if messages:
                raise UserError("\n".join(messages))

    def write(self, values):
        if values.get("state") == "done":
            self._mc_check_work_hours_before_close()
        return super().write(values)

    def action_repair_done(self):
        self._mc_check_work_hours_before_close()
        return super().action_repair_done()
