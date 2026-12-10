"""Seal joint acceptance at real native outcomes, preserving the first failed presentation."""

# Keep outcome capture separate from the previously validated identity/start boundary.
# pylint: disable=unknown-option-value,consider-merging-classes-inherited

import copy
import hashlib
import json

from odoo import _, fields, models
from odoo.exceptions import AccessError, UserError

from .new_acceptance_start import _CAPTURE, _CAPTURE_KEY


_NATIVE = object()
_NATIVE_KEY = "mc_new_acceptance_native"


class NewAcceptanceResult(models.Model):
    """Closed outcomes remain private and independent of later source corrections."""

    _inherit = "mc.rov.new.acceptance.attempt"

    closed_at = fields.Datetime()
    finished_by_id = fields.Many2one("res.users", ondelete="restrict")
    first_pass_snapshot = fields.Selection(
        [("unknown", "Sin determinar"), ("passed", "Aprobado"), ("failed", "Fallido")],
        default="unknown",
        required=True,
    )


class NewAcceptanceResultService(models.AbstractModel):
    """Append a single source result atomically with its native confirmation."""

    _inherit = "mc.rov.new.acceptance"

    def _capture_native_result(self, attempt, revision, reason=None):
        # A single atomic evidence assembly keeps the captured inputs visible together.
        # pylint: disable=too-many-locals
        revision.ensure_one()
        attempt.ensure_one()
        # Callers hold manufacturing/serial/revision locks before inspecting history.
        if attempt.state != "pending":
            return
        phase = "performance" if revision.id == attempt.rnd_id.id else "field"
        if revision.id not in (attempt.rnd_id.id, attempt.trn_id.id):
            raise UserError(_("La prueba no pertenece al intento formal."))
        snapshot = copy.deepcopy(attempt.requirements_snapshot)
        results = snapshot.setdefault("results", {})
        if phase in results:
            return
        configuration = snapshot["configuration"]
        digest = hashlib.sha256(
            json.dumps(configuration, sort_keys=True, ensure_ascii=False).encode()
        ).hexdigest()
        if digest != attempt.configuration_digest:
            raise UserError(_("El alcance histórico no supera su verificación de integridad."))
        revision._validate_captured_acceptance_scope(configuration[phase])
        if not reason and revision.estado != "confirmado":
            raise UserError(_("Confirme la prueba mediante su acción nativa."))
        evidence = revision._acceptance_evidence()
        evidence["product_id"] = attempt.episode_id.product_id.id
        now = fields.Datetime.now()
        verdict = "rechazado" if reason else revision.resultado
        correction = revision.mc_correction_required or "unknown"
        retest = revision.mc_retest_required or "unknown"
        if snapshot.get("automatic"):
            default_flag = "yes" if verdict == "rechazado" else "no"
            correction = default_flag if correction == "unknown" else correction
            retest = default_flag if retest == "unknown" else retest
        results[phase] = {
            "revision_id": revision.id,
            "actor_id": self.env.uid,
            "captured_at": fields.Datetime.to_string(now),
            "verdict": verdict,
            "correction": correction,
            "retest": retest,
            "reason": reason or None,
            "evidence": evidence,
        }
        failed = any(
            row["verdict"] == "rechazado" or row["correction"] == "yes" or row["retest"] == "yes"
            for row in results.values()
        )
        passed = set(results) == {"performance", "field"} and all(
            row["verdict"] in ("aprobado", "aprobado_con_observaciones")
            for row in results.values()
        )
        values = {"requirements_snapshot": snapshot}
        if failed or passed:
            known_pass = passed and all(
                row["correction"] == row["retest"] == "no" for row in results.values()
            )
            values.update(
                state="failed" if failed else "confirmed",
                closed_at=now,
                finished_by_id=self.env.uid,
                first_pass_snapshot="failed" if failed else "passed" if known_pass else "unknown",
            )
        attempt.with_context(**{_CAPTURE_KEY: _CAPTURE}).write(values)


class NewAcceptanceResultRevision(models.Model):
    """Native source actions control results; generic writes cannot impersonate confirmation."""

    _inherit = "mc.rov.revision"

    def _new_result_access(self, attempts):
        if self.env.user.share or self.env.user._is_public():
            raise AccessError(_("La aceptación requiere una cuenta interna."))
        self.check_access("read")
        self.check_access("write")
        for episode in attempts.episode_id:
            for record in (episode.production_id, episode.lot_id, episode.product_id):
                self.env[record._name].browse(record.ids).check_access("read")
            if episode.company_id.id not in self.env.companies.ids:
                raise AccessError(_("La unidad no pertenece a una empresa activa autorizada."))

    def _automatic_acceptance_production(self):
        """Solo enlaza la fabricación acreditada de la serie, nunca una coincidencia por modelo."""
        self.ensure_one()
        events = (
            self.env["mc.rov.production.event"]
            .sudo()
            .search(
                [
                    ("kind", "=", "manufactured"),
                    ("lot_id", "=", self.lot_id.id),
                    ("company_id", "in", self.env.companies.ids),
                ],
                limit=2,
            )
        )
        production = events.production_id.with_env(self.env)
        return production if len(production) == 1 and production.has_access("write") else False

    def _start_eligible_joint_acceptance(self, attempts):
        service = self.env["mc.rov.new.acceptance"]
        followed_ids = set(attempts.rnd_id.ids + attempts.trn_id.ids)
        for revision in self:
            if (
                revision.id in followed_ids
                or revision.estado != "borrador"
                or revision.repair_id
                or not revision.lot_id
                or revision.tipo not in ("rendimiento", "terreno")
            ):
                continue
            if revision.documento_emitido:
                continue
            production = revision._automatic_acceptance_production()
            if not production:
                continue
            protocols = service._unused_draft_protocols(revision.lot_id)
            if revision not in protocols:
                continue
            rnd = protocols.filtered(lambda row: row.tipo == "rendimiento")
            trn = protocols.filtered(lambda row: row.tipo == "terreno")
            if not rnd or not trn:
                continue
            if len(rnd) > 1 or len(trn) > 1:
                if len(self) != 1:
                    raise UserError(_("Elija las pruebas de la serie antes de confirmar el lote."))
                action = production.action_open_new_acceptance()
                action["context"].update(
                    default_lot_id=revision.lot_id.id,
                    default_rnd_id=rnd.id if len(rnd) == 1 else False,
                    default_trn_id=trn.id if len(trn) == 1 else False,
                )
                return action
            service._start_automatic_attempt(production, revision.lot_id, rnd, trn)
            followed_ids.update((rnd.id, trn.id))
        return False

    def action_confirmar(self):
        # El intento y su evidencia deben quedar en la misma transacción que la revisión.
        with self.env.cr.savepoint():
            action = self._start_eligible_joint_acceptance(self._read_new_acceptance_attempts())
            if action:
                return action
            attempts = self._new_acceptance_followed()
            if attempts:
                self._new_result_access(attempts)
            service = self.env["mc.rov.new.acceptance"]
            incomplete_failures = self.browse()
            for revision in self:
                pending = attempts.filtered(
                    lambda row, source=revision: row.state == "pending"
                    and source.id in (row.rnd_id.id, row.trn_id.id)
                )
                if (
                    pending
                    and revision._has_observed_acceptance_failure()
                    and revision._faltantes_para_confirmar(revision)
                ):
                    service._capture_native_result(
                        pending, revision, _("Fallo observado durante la prueba.")
                    )
                    incomplete_failures |= revision
                elif (
                    attempts.filtered(
                        lambda row, source=revision: row.state == "failed"
                        and source.id in (row.rnd_id.id, row.trn_id.id)
                    )
                    and revision._has_observed_acceptance_failure()
                    and revision._faltantes_para_confirmar(revision)
                ):
                    incomplete_failures |= revision
            trusted = (self - incomplete_failures).with_context(**{_NATIVE_KEY: _NATIVE})
            result = super(NewAcceptanceResultRevision, trusted).action_confirmar()
            for revision in self - incomplete_failures:
                for attempt in attempts.filtered(
                    lambda row, source=revision: source.id in (row.rnd_id.id, row.trn_id.id)
                ):
                    service._capture_native_result(attempt, revision)
            return result

    def action_abort_new_acceptance(self, reason):
        """Record an evidenced failed presentation without confirming an incomplete test."""
        self.ensure_one()
        with self.env.cr.savepoint():
            attempts = self._new_acceptance_followed()
            self._new_result_access(attempts)
            pending = attempts.filtered(lambda row: row.state == "pending")
            if len(pending) != 1 or not isinstance(reason, str) or not reason.strip():
                raise UserError(_("Se requiere un intento pendiente y un motivo de fallo real."))
            phase = "performance" if self.id == pending.rnd_id.id else "field"
            if phase in pending.requirements_snapshot.get("results", {}):
                raise UserError(_("La prueba ya tiene su resultado formal registrado."))
            if not self._has_observed_acceptance_failure():
                raise UserError(_("Se requiere evidencia de fallo real para interrumpir."))
            self.env["mc.rov.new.acceptance"]._capture_native_result(pending, self, reason.strip())
        return True

    def write(self, values):
        if "estado" in values:
            attempts = self._new_acceptance_followed()
            for revision in self:
                for attempt in attempts.filtered(
                    lambda row, source=revision: row.state == "pending"
                    and source.id in (row.rnd_id.id, row.trn_id.id)
                ):
                    phase = "performance" if revision.id == attempt.rnd_id.id else "field"
                    captured = phase in attempt.requirements_snapshot.get("results", {})
                    if (
                        values["estado"] == "confirmado"
                        and self.env.context.get(_NATIVE_KEY) is not _NATIVE
                    ):
                        raise UserError(
                            _("Confirme la prueba mediante su acción nativa validada.")
                        )
                    if captured and values["estado"] != "confirmado":
                        raise UserError(
                            _(
                                "La otra prueba sigue pendiente; el resultado capturado se conserva."
                            )
                        )
        return super().write(values)
