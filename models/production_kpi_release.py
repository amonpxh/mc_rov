"""Aceptación por protocolo y liberación explícita son evidencias independientes."""

from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError

from .new_acceptance_start import _lock_rows
from .production_kpi_event import append_event, lock_source, unit_design


class AcceptedUnitCapture(models.AbstractModel):
    """Una aprobación formal conjunta acredita aceptación, no despacho ni liberación."""

    _inherit = "mc.rov.new.acceptance"

    @api.model
    def start_attempt(self, production_id, lot_id, rnd_id, trn_id):
        result = super().start_attempt(production_id, lot_id, rnd_id, trn_id)
        attempt = (
            self.env["mc.rov.new.acceptance.attempt"]
            .sudo()
            .search(
                [
                    ("rnd_id", "=", rnd_id),
                    ("trn_id", "=", trn_id),
                    ("company_id", "in", self.env.companies.ids),
                ],
                limit=1,
            )
        )
        if attempt.ordinal > 1:
            production = self.env["mrp.production"].browse(production_id)
            lot = self.env["stock.lot"].browse(lot_id)
            append_event(
                production,
                lot,
                "unit_movement",
                f"attempt:{attempt.id}:started",
                {
                    "effect": "invalidate_acceptance",
                    "attempt_id": attempt.id,
                    "unit_identity": f"group:{production.production_group_id.id}:lot:{lot.id}",
                    **unit_design(production, lot, production.company_id),
                },
                at=attempt.started_at,
                production_id=production.id,
            )
        return result

    def _capture_native_result(self, attempt, revision, reason=None):
        pending = attempt.state == "pending"
        result = super()._capture_native_result(attempt, revision, reason=reason)
        # Solo la transición real acredita un hito. Reconfirmar un protocolo
        # histórico no rellena evidencia ausente de una instalación anterior.
        if pending and attempt.state == "confirmed" and attempt.first_pass_snapshot == "passed":
            episode = attempt.episode_id
            append_event(
                revision,
                episode.lot_id,
                "accepted",
                f"group:{episode.production_group_id.id}:lot:{episode.lot_id.id}",
                {
                    "attempt_id": attempt.id,
                    **episode.production_id._kpi_customer_snapshot(),
                    **unit_design(revision, episode.lot_id, episode.company_id),
                },
                at=attempt.closed_at,
                production_id=episode.production_id.id,
                revision_id=revision.id,
            )
            append_event(
                revision,
                episode.lot_id,
                "unit_movement",
                f"attempt:{attempt.id}:accepted",
                {
                    "effect": "accepted",
                    "attempt_id": attempt.id,
                    "unit_identity": f"group:{episode.production_group_id.id}:lot:{episode.lot_id.id}",
                    **episode.production_id._kpi_customer_snapshot(),
                    **unit_design(revision, episode.lot_id, episode.company_id),
                },
                at=attempt.closed_at,
                production_id=episode.production_id.id,
                revision_id=revision.id,
            )
        return result


class UnitReleaseProduction(models.Model):
    """Supervisor valida evidencia real sin completar movimientos en nombre del usuario."""

    _inherit = "mrp.production"

    def _check_release_supervisor(self):
        self.ensure_one()
        if (
            self.env.user.share
            or self.env.user._is_public()
            or not self.env.user.has_group("mrp.group_mrp_manager")
        ):
            raise AccessError(_("La liberación requiere un Supervisor de Fabricación."))
        self.check_access("write")
        if self.company_id not in self.env.companies:
            raise AccessError(_("La fabricación no pertenece a una empresa autorizada."))

    def _validate_fen_release(self, fen):
        """Comprueba la aceptación vigente antes de emitir el documento."""
        lot = fen.lot_id
        if lot not in self.env["mc.rov.acceptance.activity.automation"]._produced_lots(self):
            raise UserError(_("La ficha debe corresponder a una serie fabricada por esta orden."))
        pending = fen._fen_pending_tests()
        if pending:
            raise UserError("\n".join(pending))
        accepted = (
            self.env["mc.rov.production.event"]
            .sudo()
            .search(
                [
                    ("kind", "=", "accepted"),
                    ("identity", "=", f"group:{self.production_group_id.id}:lot:{lot.id}"),
                    ("lot_id", "=", lot.id),
                    ("company_id", "=", self.company_id.id),
                ],
                limit=1,
            )
        )
        if not accepted:
            raise UserError(_("Falta aceptación conjunta formal acreditada para esta unidad."))
        attempt = (
            self.env["mc.rov.new.acceptance.attempt"]
            .sudo()
            .search(
                [
                    ("episode_id.lot_id", "=", lot.id),
                    ("company_id", "=", self.company_id.id),
                    ("episode_id.production_group_id", "=", self.production_group_id.id),
                ],
                order="ordinal desc",
                limit=1,
            )
        )
        if (
            not attempt
            or attempt.state != "confirmed"
            or attempt.first_pass_snapshot != "passed"
            or attempt.rnd_id.id != fen.rnd_id.id
            or attempt.trn_id.id != fen.trn_id.id
        ):
            raise UserError(_("La ficha debe corresponder al protocolo conjunto acreditado."))
        invalidations = (
            self.env["mc.rov.production.event"]
            .sudo()
            .search(
                [
                    ("company_id", "=", self.company_id.id),
                    ("lot_id", "=", lot.id),
                    ("kind", "=", "unit_movement"),
                    ("revision_id", "in", (attempt.rnd_id | attempt.trn_id).ids),
                ]
            )
        )
        if invalidations.filtered(
            lambda row: row.payload.get("effect") == "invalidate_acceptance"
            and row.payload.get("attempt_id") == attempt.id
        ):
            raise UserError(
                _("El protocolo fue reabierto. Complete otro intento formal y su nueva ficha.")
            )
        return attempt, accepted.identity

    def _record_fen_release(self, fen, attempt, identity):
        """Registra la liberación únicamente tras persistir el PDF definitivo."""
        if fen.estado != "emitida" or not fen.pdf_attachment_id.raw:
            raise UserError(_("No se pudo guardar el PDF de la ficha emitida."))
        lot = fen.lot_id
        append_event(
            self,
            lot,
            "released",
            identity,
            {
                "fen_id": fen.id,
                "pdf_attachment_id": fen.pdf_attachment_id.id,
                "attempt_id": attempt.id,
                **self._kpi_customer_snapshot(),
                **unit_design(self, lot, self.company_id),
            },
            at=fields.Datetime.now(),
            production_id=self.id,
        )
        # El primer hito se conserva. Una nueva validación tras reensayo vuelve a
        # establecer preparación vigente, sin contar otra unidad liberada.
        append_event(
            self,
            lot,
            "unit_movement",
            f"attempt:{attempt.id}:released:fen:{fen.id}",
            {
                "effect": "released",
                "unit_identity": identity,
                "attempt_id": attempt.id,
                "fen_id": fen.id,
                **self._kpi_customer_snapshot(),
                **unit_design(self, lot, self.company_id),
            },
            at=fields.Datetime.now(),
            production_id=self.id,
        )
        return True


class NewUnitReleaseFicha(models.Model):
    """Emite la ficha y acredita la liberación en la misma transacción."""

    _inherit = "mc.rov.ficha.equipo.nuevo"

    mc_fen_release_tracked = fields.Boolean(
        compute="_compute_fen_release_tracked", groups="mrp.group_mrp_manager"
    )

    @api.model
    def _fen_production_origins(self, lot):
        lot.check_access("read")
        events = (
            self.env["mc.rov.production.event"]
            .sudo()
            .search([("kind", "=", "manufactured"), ("lot_id", "=", lot.id)], limit=2)
        )
        if events:
            return self.env["mrp.production"].browse(events.production_id.ids)
        if not lot.es_un_rov:
            return self.env["mrp.production"]
        # Una fabricación anterior al KPI también puede conservar sus movimientos nativos.
        lines = (
            self.env["stock.move.line"]
            .sudo()
            .search(
                [
                    ("lot_id", "=", lot.id),
                    ("product_id", "=", lot.product_id.id),
                    ("move_id.state", "=", "done"),
                    ("move_id.byproduct_id", "=", False),
                    ("move_id.production_id.state", "=", "done"),
                    ("quantity", ">", 0),
                ]
            )
        )
        return self.env["mrp.production"].browse(lines.move_id.production_id.ids)

    @api.depends("lot_id")
    def _compute_fen_release_tracked(self):
        for fen in self:
            fen.mc_fen_release_tracked = bool(
                fen.lot_id and self._fen_production_origins(fen.lot_id)
            )

    def action_emitir(self):
        with self.env.cr.savepoint():
            self.ensure_one()
            self._check_fen_supervisor()
            lock_source(self)
            production = self._fen_production_origins(self.lot_id)
            if len(production) > 1:
                raise UserError(_("La serie tiene más de un origen fabricado acreditado."))
            if not production:
                # Fichas fuera del circuito de fabricación acreditan solo el documento.
                return super().action_emitir()
            production._check_release_supervisor()
            lock_source(production)
            proofs = self.rnd_id | self.trn_id
            proofs.check_access("read")
            _lock_rows(self.env, "stock_lot", self.lot_id.ids)
            _lock_rows(self.env, "mc_rov_revision", proofs.ids)
            proofs.invalidate_recordset()
            attempt, identity = production._validate_fen_release(self)
            result = super().action_emitir()
            production._record_fen_release(self, attempt, identity)
            return result


class UnitReadinessRevision(models.Model):
    """Reabrir el protocolo vigente suspende preparación, conservando hitos y PDF."""

    _inherit = "mc.rov.revision"

    def action_volver_a_borrador(self):
        previous = {revision.id: revision.estado for revision in self}
        result = super().action_volver_a_borrador()
        for revision in self:
            if previous[revision.id] != "confirmado" or revision.estado != "borrador":
                continue
            revision.check_access("write")
            lot = revision.lot_id
            company = revision.repair_id.company_id or lot.company_id or self.env.company
            latest = (
                self.env["mc.rov.new.acceptance.attempt"]
                .sudo()
                .search(
                    [
                        ("episode_id.lot_id", "=", lot.id),
                        ("company_id", "=", company.id),
                    ],
                    order="ordinal desc",
                    limit=1,
                )
            )
            if not latest or revision.id not in (latest.rnd_id.id, latest.trn_id.id):
                continue
            lock_source(lot, access="read")
            history = (
                self.env["mc.rov.production.event"]
                .sudo()
                .search(
                    [
                        ("lot_id", "=", lot.id),
                        ("company_id", "=", company.id),
                        ("kind", "=", "unit_movement"),
                    ]
                )
            )
            number = 1 + len(
                history.filtered(
                    lambda event, source=revision: event.payload.get("effect")
                    == "invalidate_acceptance"
                    and event.revision_id.id == source.id
                )
            )
            append_event(
                revision,
                lot,
                "unit_movement",
                f"reopen:{revision.id}:{number}",
                {
                    "effect": "invalidate_acceptance",
                    "attempt_id": latest.id,
                    "unit_identity": f"group:{latest.episode_id.production_group_id.id}:lot:{lot.id}",
                    **unit_design(revision, lot, company),
                },
                at=fields.Datetime.now(),
                production_id=latest.episode_id.production_id.id,
                revision_id=revision.id,
            )
        return result
