"""Captura cierres y unidades solo después de sus acciones nativas completas."""

from hashlib import sha256

from odoo import _, fields, models
from odoo.exceptions import AccessError, UserError

from .production_kpi_event import append_event, lock_source, unit_design


_F3_CLOSE_KEY = "mc_rov_f3_native_closure"
_F3_CLOSE = object()


class RepairProductionCapture(models.Model):
    """Acredita el primer cierre y prepara la ficha de una reparación comprometida."""

    _inherit = "repair.order"

    def _repairs_with_delivery_promise(self):
        """Aplica el cierre acreditado a reparaciones comprometidas o recibidas en custodia."""
        repairs = self.filtered(
            lambda order: order.state != "done"
            and order.lot_id.es_un_rov
            and any(order.tipo_intervencion_ids.mapped("es_reparacion"))
        )
        if not repairs:
            return repairs
        promises = (
            self.env["mc.rov.customer.commitment"]
            .sudo()
            .search(
                [
                    ("repair_id", "in", repairs.ids),
                    ("company_id", "in", repairs.company_id.ids),
                    ("agreed_at", "<=", fields.Datetime.now()),
                ]
            )
        )
        linked = {
            (promise.repair_id.id, promise.company_id.id)
            for promise in promises
            if "cancel" not in promise.change_ids.mapped("kind")
        }
        return repairs.filtered(
            lambda order: (order.id, order.company_id.id) in linked or order.mc_arrived_at
        )

    def _check_diagnostic_close(self):
        diagnostic = self.env.ref("mc_rov.tipo_diagnostico")
        revisions = self.env["mc.rov.revision"]
        for visit in self.filtered(
            lambda order: order.lot_id.es_un_rov
            and order.mc_arrived_at
            and order.tipo_intervencion_ids == diagnostic
        ):
            if not revisions.search_count(
                [
                    ("repair_id", "=", visit.id),
                    ("lot_id", "=", visit.lot_id.id),
                    ("tipo", "=", "reparacion"),
                    ("motivo", "=", "primer_diagnostico"),
                    ("estado", "=", "confirmado"),
                    ("mc_acceptance_purpose", "!=", "final"),
                ],
                limit=1,
            ):
                raise UserError(
                    _("Confirme la revisión de diagnóstico antes de finalizar esta visita.")
                )

    def _latest_final_attempt(self):
        self.ensure_one()
        return (
            self.env["mc.rov.repair.acceptance.attempt"]
            .sudo()
            .search(
                [
                    ("repair_id", "=", self.id),
                    ("company_id", "=", self.company_id.id),
                    ("lot_id", "=", self.lot_id.id),
                ],
                order="ordinal desc, id desc",
                limit=1,
            )
        )

    def _final_revision_for_f3(self, attempt):
        """Usa solo la comprobación final vigente con evidencia de aprobación."""
        revision = attempt.revision_id.with_env(self.env)
        revision.check_access("read")
        approved = ("aprobado", "aprobado_con_observaciones")
        if (
            not attempt
            or attempt.state != "confirmed"
            or attempt.verdict_snapshot not in approved
            or attempt.correction_snapshot != "no"
            or attempt.retest_snapshot != "no"
        ):
            return self.env["mc.rov.revision"]
        if (
            revision.repair_id != self
            or revision.lot_id != self.lot_id
            or revision.product_id != self.product_id
        ):
            return self.env["mc.rov.revision"]
        if (
            revision.mc_acceptance_purpose != "final"
            or revision.estado != "confirmado"
            or revision.resultado not in approved
        ):
            return self.env["mc.rov.revision"]
        return revision

    def _open_final_revision_for_close(self, attempt):
        """Reanuda el intento pendiente o prepara un borrador para el siguiente."""
        self.ensure_one()
        revisions = self.env["mc.rov.revision"]
        if attempt.state == "pending":
            revision = attempt.revision_id.with_env(self.env)
            revision._acceptance_source_access()
            if revision.estado != "borrador" or revision.mc_acceptance_purpose != "final":
                raise UserError(_("Revise el estado de la comprobación final pendiente."))
            return self._open_technical_revision(revision, _("Comprobación final"))

        revision = (
            revisions.sudo()
            .search(
                [
                    ("repair_id", "=", self.id),
                    ("lot_id", "=", self.lot_id.id),
                    ("tipo", "=", "reparacion"),
                    ("mc_acceptance_purpose", "=", "final"),
                    ("estado", "=", "borrador"),
                    ("id", ">", attempt.revision_id.id or 0),
                ],
                order="id desc",
                limit=1,
            )
            .with_env(self.env)
        )
        if not revision:
            revision = revisions.create(
                {
                    "repair_id": self.id,
                    "lot_id": self.lot_id.id,
                    "tipo": "reparacion",
                    "motivo": "retest",
                    "mc_acceptance_purpose": "final",
                }
            )
        revision._acceptance_source_access()
        return self._open_technical_revision(revision, _("Comprobación final"))

    def _archive_repair_ficha(self, final_revision):
        self.ensure_one()
        report = self.env["ir.actions.report"].with_context(
            rov_options={"firmas": True, "sellos": True, "hallazgos": True, "diferencias": True}
        )
        content, document_type = report._render_qweb_pdf(
            "mc_rov.action_report_ficha", final_revision.ids
        )
        if document_type != "pdf" or not content or not content.startswith(b"%PDF-"):
            raise UserError(_("No se pudo generar la ficha final de reparación en PDF."))
        attachment = self.env["ir.attachment"].create(
            {
                "name": _("Ficha final de reparación - %s.pdf", self.name.replace("/", "-")),
                "type": "binary",
                "raw": content,
                "mimetype": "application/pdf",
                "res_model": self._name,
                "res_id": self.id,
            }
        )
        return {
            "ready_for_delivery": True,
            "ficha_revision_id": final_revision.id,
            "ficha_attachment_id": attachment.id,
            "ficha_sha256": sha256(content).hexdigest(),
        }

    def write(self, values):
        if values.get("state") == "done" and self.env.context.get(_F3_CLOSE_KEY) is not _F3_CLOSE:
            lock_source(self)
            self.filtered(lambda order: order.state != "done")._check_diagnostic_close()
            if self._repairs_with_delivery_promise():
                raise UserError(_("Use Finalizar reparación para verificar la ficha final."))
        return super().write(values)

    def action_repair_done(self):
        with self.env.cr.savepoint():
            lock_source(self)
            pending = self.filtered(lambda row: row.state != "done" or not row.lot_id.es_un_rov)
            if not pending:
                return True
            pending._check_diagnostic_close()
            scoped = pending._repairs_with_delivery_promise()
            historical = (
                self.env["mc.rov.production.event"]
                .sudo()
                .search([("kind", "=", "repair_done"), ("repair_id", "in", scoped.ids)])
                .repair_id.ids
            )
            final_revisions = {}
            for order in scoped - pending.browse(historical):
                attempt = order._latest_final_attempt()
                revision = order._final_revision_for_f3(attempt)
                if not revision:
                    if len(pending) == 1 and order.state == "under_repair":
                        return order._open_final_revision_for_close(attempt)
                    raise UserError(
                        _(
                            "Abra %s para completar su comprobación final antes de finalizar.",
                            order.display_name,
                        )
                    )
                final_revisions[order.id] = revision
            # El cierre nativo crea el movimiento. Un error de ficha revierte ambos.
            native = pending.with_context(**{_F3_CLOSE_KEY: _F3_CLOSE})
            result = super(RepairProductionCapture, native).action_repair_done()
            for order in pending:
                move = order.move_id
                if order.state != "done" or not order.lot_id.es_un_rov or move.state != "done":
                    continue
                if not any(
                    line.lot_id == order.lot_id and line.quantity > 0
                    for line in move.move_line_ids
                ):
                    continue
                readiness = (
                    order._archive_repair_ficha(final_revisions[order.id])
                    if order.id in final_revisions
                    else {}
                )
                append_event(
                    order,
                    order.lot_id,
                    "repair_done",
                    f"repair:{order.id}",
                    {
                        "customer_id": order.partner_id.id,
                        "customer_label": order.partner_id.display_name or False,
                        "intervention_ids": order.tipo_intervencion_ids.ids,
                        "repair": any(order.tipo_intervencion_ids.mapped("es_reparacion")),
                        "maintenance": any(order.tipo_intervencion_ids.mapped("es_mantencion")),
                        "warranty": (
                            order.under_warranty if "under_warranty" in order._fields else False
                        ),
                        **unit_design(order, order.lot_id, order.company_id),
                        **readiness,
                    },
                    at=fields.Datetime.now(),
                    repair_id=order.id,
                    move_id=move.id,
                )
            return result


class ManufacturingProductionCapture(models.Model):
    """Una salida serializada acredita unidades; no basta marcar una MO realizada."""

    _inherit = "mrp.production"

    def _kpi_customer_snapshot(self):
        self.ensure_one()
        source = self.with_user(self.env.uid)
        try:
            source.check_access("read")
            line = source.sale_line_id
            line.check_access("read")
            line.order_id.check_access("read")
            customer = line.order_id.partner_id
            customer.check_access("read")
            if line and line.order_id.company_id == source.company_id:
                return {
                    "customer_id": customer.id,
                    "customer_label": customer.display_name,
                    "customer_basis": "native_sale_line",
                }
        except AccessError:
            # La captura no puede exigir permisos de Ventas adicionales para
            # completar stock. La dimensión ausente se muestra en cobertura.
            pass
        return {"customer_id": False, "customer_label": False, "customer_basis": "unknown"}

    def button_mark_done(self):
        lock_source(self)
        previous = {production.id: production.state for production in self}
        result = super().button_mark_done()
        service = self.env["mc.rov.acceptance.activity.automation"]
        for production in self.filtered(
            lambda row: row.state == "done" and previous[row.id] != "done"
        ):
            for lot in service._produced_lots(production).filtered("es_un_rov"):
                design = dict(production.mc_design_snapshot or {})
                if design.get("bom_id") and (
                    design["bom_id"] != production.bom_id.id
                    or design.get("bom_version") != production.bom_id.version
                ):
                    design.update(revision_key=False, revision_label=False, design_conflict=True)
                append_event(
                    production,
                    lot,
                    "manufactured",
                    f"group:{production.production_group_id.id}:lot:{lot.id}",
                    {
                        "production_group_id": production.production_group_id.id,
                        **production._kpi_customer_snapshot(),
                        **design,
                    },
                    at=fields.Datetime.now(),
                    production_id=production.id,
                )
        return result
