"""Evidencia de la llegada física de la unidad de una visita de reparación."""

# pylint: disable=unknown-option-value
from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError


_ARRIVAL_CAPTURE = object()


class RepairArrival(models.Model):
    """Sella la llegada y la fecha nativa que respaldó el registro."""

    _name = "mc.rov.repair.arrival"
    _description = "Recepción acreditada de una visita ROV"
    _check_company_auto = True

    repair_id = fields.Many2one(
        "repair.order", required=True, ondelete="restrict", check_company=True
    )
    picking_id = fields.Many2one(
        "stock.picking", required=True, ondelete="restrict", check_company=True
    )
    lot_id = fields.Many2one("stock.lot", required=True, ondelete="restrict", check_company=True)
    company_id = fields.Many2one("res.company", required=True, ondelete="restrict")
    actor_id = fields.Many2one("res.users", required=True, ondelete="restrict")
    arrived_at = fields.Datetime(required=True, string="Llegada efectiva")
    validated_at = fields.Datetime(required=True, string="Validación de Inventario")
    reason = fields.Text(string="Motivo de validación posterior")
    correction_ids = fields.One2many("mc.rov.repair.arrival.correction", "arrival_id")
    _one_visit = models.Constraint(
        "UNIQUE (repair_id)", "La visita ya tiene una llegada acreditada."
    )
    _one_transfer = models.Constraint(
        "UNIQUE (picking_id, lot_id)", "La recepción de esta serie ya acredita otra visita."
    )
    _valid_chronology = models.Constraint(
        "CHECK (arrived_at <= validated_at)", "La llegada no puede ser posterior a la validación."
    )

    @api.model_create_multi
    def create(self, vals_list):
        if not self.env.su or self.env.context.get("_mc_arrival_capture") is not _ARRIVAL_CAPTURE:
            raise AccessError(_("Registre la recepción desde la visita de reparación."))
        return super().create(vals_list)

    def write(self, vals):
        # pylint: disable=method-required-super
        raise AccessError(_("La llegada acreditada conserva su evidencia original."))

    @api.ondelete(at_uninstall=False)
    def _unlink_except_uninstall(self):
        raise AccessError(_("La llegada acreditada no se elimina."))

    def _effective_arrival(self):
        self.ensure_one()
        latest = self.correction_ids.sorted("id")[-1:]
        return latest.arrived_at if latest else self.arrived_at

    def _arrival_version(self):
        """Identifica la constancia y la última enmienda que vio el operador."""
        self.ensure_one()
        latest = self.correction_ids.sorted("id")[-1:]
        return f"{self.id}:{latest.id or 0}"


class RepairArrivalCorrection(models.Model):
    """Enmienda la hora física sin modificar la recepción ni la constancia original."""

    _name = "mc.rov.repair.arrival.correction"
    _description = "Corrección de fecha de llegada"
    _order = "id desc"

    arrival_id = fields.Many2one(
        "mc.rov.repair.arrival", required=True, ondelete="restrict", index=True
    )
    arrived_at = fields.Datetime(required=True)
    actor_id = fields.Many2one("res.users", required=True, ondelete="restrict")
    reason = fields.Text(required=True)


class RepairOrderArrival(models.Model):
    """Abre la captura de la llegada desde la visita con acceso a Inventario."""

    _inherit = "repair.order"

    mc_arrived_at = fields.Datetime(compute="_compute_mc_arrival", string="Llegada acreditada")
    mc_arrival_validated_at = fields.Datetime(
        compute="_compute_mc_arrival", string="Validación de la recepción"
    )
    mc_arrival_recorded = fields.Boolean(compute="_compute_mc_arrival")
    mc_receipt_needed_to_start = fields.Boolean(compute="_compute_mc_receipt_needed_to_start")
    mc_custody_linked_outgoing_id = fields.Many2one(
        "stock.picking",
        string="Transferencia de retiro",
        copy=False,
        check_company=True,
    )
    mc_custody_receipt_id = fields.Many2one(
        "stock.picking", compute="_compute_mc_custody_transfers", string="Recepción de Inventario"
    )
    mc_custody_outgoing_id = fields.Many2one(
        "stock.picking", compute="_compute_mc_custody_transfers", string="Salida de Inventario"
    )

    @api.depends("picking_id", "mc_custody_linked_outgoing_id", "company_id", "lot_id")
    @api.depends_context("uid", "company")
    def _compute_mc_custody_transfers(self):
        self.mc_custody_receipt_id = False
        self.mc_custody_outgoing_id = False
        if not self.env.user.has_group("stock.group_stock_user"):
            return
        visits = self.filtered(lambda visit: isinstance(visit.id, int) and visit.lot_id.es_un_rov)
        if not visits:
            return
        companies = self.env.companies.ids
        arrivals = (
            self.env["mc.rov.repair.arrival"]
            .sudo()
            .search([("repair_id", "in", visits.ids), ("company_id", "in", companies)])
        )
        by_visit = {entry.repair_id.id: entry for entry in arrivals}
        departures = self.env["mc.rov.repair.lead.time.kpi"]._departure_events(
            companies, visits.ids
        )
        for visit in visits:
            arrival = by_visit.get(visit.id)
            receipt = (
                arrival.picking_id.with_env(self.env)
                if arrival and arrival.lot_id.id == visit.lot_id.id
                else visit.picking_id
            )
            if receipt and receipt.has_access("read") and receipt.company_id == visit.company_id:
                visit.mc_custody_receipt_id = receipt
            outgoing = departures.get(visit.id, [])
            if len(outgoing) == 1:
                visit.mc_custody_outgoing_id = outgoing[0].picking_id.with_env(self.env)
            elif not outgoing and visit.mc_custody_linked_outgoing_id.has_access("read"):
                visit.mc_custody_outgoing_id = visit.mc_custody_linked_outgoing_id

    @api.constrains("mc_custody_linked_outgoing_id", "partner_id", "lot_id", "company_id")
    def _check_mc_custody_outgoing(self):
        for visit in self.filtered("mc_custody_linked_outgoing_id"):
            picking = visit.mc_custody_linked_outgoing_id
            picking.check_access("read")
            lines = picking.move_line_ids
            lines.check_access("read")
            if (
                picking.company_id != visit.company_id
                or picking.picking_type_code != "outgoing"
                or not visit.partner_id
                or picking.partner_id.commercial_partner_id
                != visit.partner_id.commercial_partner_id
                or not visit.lot_id
            ):
                raise UserError(_("Elija la salida de la misma serie y cliente de la reparación."))
            if visit.lot_id not in lines.lot_id:
                raise UserError(_("Elija la salida de la misma serie y cliente de la reparación."))

    def write(self, values):
        if "mc_custody_linked_outgoing_id" in values:
            if not self.env.user.has_group("stock.group_stock_user"):
                raise AccessError(_("Se requiere acceso a Inventario para vincular el retiro."))
            for visit in self:
                if (
                    visit.mc_custody_linked_outgoing_id.state == "done"
                    and visit.mc_custody_linked_outgoing_id.id
                    != values["mc_custody_linked_outgoing_id"]
                ):
                    raise UserError(_("Corrija la constancia desde la transferencia ya validada."))
        result = super().write(values)
        if values.get("mc_custody_linked_outgoing_id"):
            self.mc_custody_linked_outgoing_id._capture_native_custody_dispatch()
        return result

    def _open_mc_custody_transfer(self, picking):
        self.ensure_one()
        self.check_access("read")
        if not picking:
            raise UserError(_("No hay una transferencia vinculada y accesible para esta visita."))
        picking.check_access("read")
        return {
            "type": "ir.actions.act_window",
            "name": picking.display_name,
            "res_model": "stock.picking",
            "res_id": picking.id,
            "views": [(self.env.ref("stock.view_picking_form").id, "form")],
            "target": "new",
        }

    def action_mc_open_custody_receipt(self):
        self.ensure_one()
        self.check_access("read")
        return self._open_mc_custody_transfer(self.mc_custody_receipt_id)

    def action_mc_open_custody_outgoing(self):
        self.ensure_one()
        self.check_access("read")
        return self._open_mc_custody_transfer(self.mc_custody_outgoing_id)

    @api.depends(
        "lot_id.es_un_rov",
        "mc_propietario_lot_id.commercial_partner_id",
        "company_id.partner_id.commercial_partner_id",
        "mc_arrived_at",
    )
    @api.depends_context("uid", "company")
    def _compute_mc_receipt_needed_to_start(self):
        for visit in self:
            owner = visit.mc_propietario_lot_id.commercial_partner_id
            visit.mc_receipt_needed_to_start = bool(
                visit.lot_id.es_un_rov
                and owner
                and owner != visit.company_id.partner_id.commercial_partner_id
                and not visit.mc_arrived_at
            )

    def action_repair_start(self):
        pending = self.filtered("mc_receipt_needed_to_start")
        if pending:
            if len(pending) == 1 and pending.mc_custody_receipt_id:
                raise UserError(
                    _(
                        "Antes de iniciar la reparación, pulse «Abrir recepción» "
                        "y valide la recepción de esta serie."
                    )
                )
            raise UserError(
                _(
                    "Antes de iniciar la reparación, pida a Inventario que vincule "
                    "y valide la recepción de la serie."
                )
            )
        return super().action_repair_start()

    @api.depends("company_id", "lot_id", "picking_id.state", "picking_id.date_done")
    @api.depends_context("uid", "company")
    def _compute_mc_arrival(self):
        # Mostrar los sellos solo con acceso efectivo a la visita y a Inventario.
        arrivals = (
            self.env["mc.rov.repair.arrival"]
            .sudo()
            .search([("repair_id", "in", self.ids), ("company_id", "in", self.env.companies.ids)])
        )
        by_visit = {entry.repair_id.id: entry for entry in arrivals}
        for visit in self:
            entry = by_visit.get(visit.id)
            visible = (
                entry
                and visit.has_access("read")
                and visit.lot_id.has_access("read")
                and entry.lot_id.id == visit.lot_id.id
                and entry.picking_id.with_env(self.env).has_access("read")
            )
            native_date = (
                visit.env["mc.rov.repair.arrival.wizard"]._native_arrival_date(visit)
                if not entry and isinstance(visit.id, int) and visit.has_access("read")
                else False
            )
            visit.mc_arrived_at = entry._effective_arrival() if visible else native_date
            visit.mc_arrival_validated_at = entry.validated_at if visible else native_date
            visit.mc_arrival_recorded = bool(visible)

    def action_mc_record_arrival(self):
        self.ensure_one()
        self.check_access("write")
        self.check_access("read")
        if self.company_id not in self.env.companies or not self.env.user.has_group(
            "stock.group_stock_user"
        ):
            raise AccessError(_("Se requiere acceso a la reparación y a Inventario."))
        defaults = {"default_repair_id": self.id}
        if self.mc_custody_receipt_id:
            defaults["default_picking_id"] = self.mc_custody_receipt_id.id
        if self.mc_arrival_recorded:
            entry = (
                self.env["mc.rov.repair.arrival"]
                .sudo()
                .search(
                    [("repair_id", "=", self.id), ("company_id", "=", self.company_id.id)], limit=1
                )
            )
            defaults.update(
                default_delayed=True,
                default_arrived_at=self.mc_arrived_at,
                default_arrival_version=entry._arrival_version(),
            )
        return {
            "type": "ir.actions.act_window",
            "name": _("Acreditar llegada al taller"),
            "res_model": "mc.rov.repair.arrival.wizard",
            "views": [(self.env.ref("mc_rov.view_repair_arrival_wizard").id, "form")],
            "target": "new",
            "context": defaults,
        }
