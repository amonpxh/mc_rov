"""Documento de aceptación de un equipo nuevo, respaldado por pruebas independientes."""

import base64
from functools import lru_cache
from pathlib import Path
from textwrap import wrap

from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError, ValidationError


_EMISSION_KEY = "mc_fen_emission_capability"
_EMISSION_CAPABILITY = object()


def fen_pending_tests(rnd, trn):
    """Indica el siguiente paso para cada prueba de la selección actual."""
    messages = []
    for revision, label in ((rnd, _("Rendimiento")), (trn, _("Terreno"))):
        if not revision:
            messages.append(_("Seleccione la prueba de %(test)s.", test=label))
        elif not revision.has_access("read"):
            messages.append(_("Solicite acceso a la prueba de %(test)s.", test=label))
        elif revision.estado != "confirmado":
            messages.append(_("Abra y confirme la prueba de %(test)s.", test=label))
        elif revision.resultado not in ("aprobado", "aprobado_con_observaciones"):
            messages.append(_("Seleccione una prueba de %(test)s aprobada.", test=label))
    return messages


@lru_cache(maxsize=1)
def _logo_blanco_fen_uri():
    """Usa el recorte de la maqueta sin cambiar la marca de la ficha reparada."""
    path = Path(__file__).parent.parent / "static" / "src" / "img" / "logo_mc_blanco_fen.png"
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


# Solo orden de presentación. Las secciones y sus chequeos siguen viniendo del catálogo.
FEN_ORDEN_SECCIONES = (
    "energia",
    "presion",
    "leak",
    "video",
    "comunicacion",
    "navegacion",
    "accesorios",
    "luces",
)


class McRovFichaEquipoNuevo(models.Model):
    """Ancla el equipo y las dos pruebas elegidas a un PDF inmutable al emitirlo.

    Los valores técnicos no se duplican en columnas: las revisiones conservan su propio
    historial y el PDF guardado congela exactamente lo entregado al cliente.
    """

    _name = "mc.rov.ficha.equipo.nuevo"
    _description = "Ficha de equipo nuevo"
    _order = "fecha_emision desc, id desc"

    name = fields.Char(string="Ficha", required=True, readonly=True, copy=False, default="/")
    lot_id = fields.Many2one(
        "stock.lot", string="Número de serie", required=True, index=True, ondelete="restrict"
    )
    rnd_id = fields.Many2one(
        "mc.rov.revision", string="Prueba de rendimiento", ondelete="restrict"
    )
    trn_id = fields.Many2one("mc.rov.revision", string="Prueba en terreno", ondelete="restrict")
    mc_fen_test_notice = fields.Char(compute="_compute_mc_fen_test_notice")
    fecha_emision = fields.Date(
        string="Fecha de emisión", required=True, default=fields.Date.context_today
    )
    responsable_id = fields.Many2one("hr.employee", string="Responsable", ondelete="restrict")
    cliente_nombre = fields.Char(string="Cliente", readonly=True, copy=False)
    observacion = fields.Text(string="Observaciones y aceptación")
    estado = fields.Selection(
        [("borrador", "Borrador"), ("emitida", "Emitida")],
        string="Estado",
        required=True,
        default="borrador",
        copy=False,
    )
    pdf_attachment_id = fields.Many2one(
        "ir.attachment", string="PDF emitido", readonly=True, copy=False, ondelete="restrict"
    )

    @api.model_create_multi
    def create(self, vals_list):
        """Numera cada emisión independientemente de RND y TRN."""
        defaults = self.default_get(["estado", "pdf_attachment_id"])
        for vals in vals_list:
            if vals.get("estado", defaults.get("estado", "borrador")) != "borrador" or vals.get(
                "pdf_attachment_id", defaults.get("pdf_attachment_id")
            ):
                raise AccessError(_("La ficha debe crearse como borrador, sin PDF emitido."))
            if vals.get("name", "/") == "/":
                vals["name"] = self.env["ir.sequence"].next_by_code("mc.rov.ficha.equipo.nuevo")
            if not vals.get("cliente_nombre") and vals.get("lot_id"):
                lot = self.env["stock.lot"].browse(vals["lot_id"])
                vals["cliente_nombre"] = lot.mc_propietario_id.display_name or ""
        return super().create(vals_list)

    @api.depends("rnd_id.estado", "rnd_id.resultado", "trn_id.estado", "trn_id.resultado")
    @api.depends_context("uid", "company")
    def _compute_mc_fen_test_notice(self):
        for fen in self:
            fen.mc_fen_test_notice = " ".join(fen._fen_pending_tests())

    def _fen_pending_tests(self):
        self.ensure_one()
        return fen_pending_tests(self.rnd_id, self.trn_id)

    @api.constrains("lot_id", "rnd_id", "trn_id")
    def _check_pruebas_del_equipo(self):
        """Una revisión de otro equipo o de una reparación no respalda esta ficha."""
        for ficha in self:
            for revision, tipo in ((ficha.rnd_id, "rendimiento"), (ficha.trn_id, "terreno")):
                if revision and (
                    revision.tipo != tipo or revision.lot_id != ficha.lot_id or revision.repair_id
                ):
                    raise ValidationError(
                        "Seleccione pruebas de rendimiento y terreno de este equipo, "
                        "sin orden de reparación."
                    )

    def write(self, vals):
        """La copia emitida no cambia si después se editan el lote o las pruebas."""
        if {"estado", "pdf_attachment_id"}.intersection(vals) and (
            self.env.context.get(_EMISSION_KEY) is not _EMISSION_CAPABILITY
        ):
            raise AccessError(_("Use la acción de emisión para guardar el PDF y el estado."))
        protegidos = {
            "lot_id",
            "rnd_id",
            "trn_id",
            "fecha_emision",
            "responsable_id",
            "cliente_nombre",
            "observacion",
            "estado",
        }
        if protegidos.intersection(vals) and any(f.estado == "emitida" for f in self):
            raise UserError("La ficha emitida no se puede modificar; prepare una ficha nueva.")
        return super().write(vals)

    def _accion_abrir_registro(self, campo=None):
        """Consulta la ficha o su referencia persistida sin elegir otra evidencia."""
        self.ensure_one()
        self.check_access("read")
        registro = self[campo] if campo else self
        if not registro:
            return False
        registro.check_access("read")
        return {
            "type": "ir.actions.act_window",
            "name": registro.display_name,
            "res_model": registro._name,
            "res_id": registro.id,
            "view_mode": "form",
            "target": "current",
        }

    def action_abrir(self):
        """Retoma esta ficha desde el equipo sin preparar una emisión nueva."""
        return self._accion_abrir_registro()

    def action_abrir_equipo(self):
        """Vuelve a la unidad a la que pertenece el documento."""
        return self._accion_abrir_registro("lot_id")

    def action_abrir_rendimiento(self):
        """Abre exclusivamente la RND elegida para esta ficha."""
        return self._accion_abrir_registro("rnd_id")

    def action_abrir_terreno(self):
        """Abre exclusivamente la TRN elegida para esta ficha."""
        return self._accion_abrir_registro("trn_id")

    def _ficha_logo_blanco_uri(self):
        """Inserta el logo en el PDF sin depender del servidor HTTP."""
        return _logo_blanco_fen_uri()

    @api.model
    def _ficha_decimal(self, valor, decimales=1):
        """Presenta magnitudes reales con el separador decimal de la ficha."""
        return f"{valor or 0:.{decimales}f}".replace(".", ",")

    @api.model
    def _ficha_etiqueta(self, registro, campo):
        """Toma el rótulo de una Selection del modelo en lugar de repetirlo en QWeb."""
        if not registro:
            return "Pendiente"
        valor = registro[campo]
        seleccion = registro._fields[campo].selection
        return dict(seleccion).get(valor, "Pendiente") if valor else "Pendiente"

    @api.model
    def _ficha_estado_css(self, revision):
        return {
            "aprobado": "ok",
            "aprobado_con_observaciones": "warning",
            "rechazado": "fail",
        }.get(revision.resultado, "pending")

    def _ficha_grupos_chequeos(self, revision):
        """Agrupa las líneas efectivas; el catálogo decide nombres y cantidades."""
        etiquetas = dict(self.env["mc.rov.chequeo"]._fields["seccion"].selection)
        por_seccion = {}
        for linea in revision.chequeo_ids:
            por_seccion.setdefault(linea.seccion, []).append(linea)
        orden = list(FEN_ORDEN_SECCIONES) + sorted(set(por_seccion) - set(FEN_ORDEN_SECCIONES))
        grupos = []
        for seccion in orden:
            lineas = por_seccion.get(seccion, [])
            if not lineas:
                continue
            estados = [linea.resultado for linea in lineas]
            if "no_ok" in estados:
                estilo = "fail"
            elif not all(estados):
                estilo = "pending"
            elif all(estado == "no_lo_tiene" for estado in estados):
                estilo = "na"
            else:
                estilo = "ok"
            grupos.append(
                {
                    "nombre": etiquetas.get(seccion, seccion).removeprefix("Prueba de "),
                    "conformes": estados.count("ok"),
                    "total": len(lineas),
                    "estilo": estilo,
                    "lineas": [
                        {
                            "nombre": linea.chequeo_id.nombre_ficha or linea.chequeo_id.name,
                            "estado": linea.resultado or "pendiente",
                        }
                        for linea in lineas
                    ],
                }
            )
        return grupos

    def _ficha_pares_chequeos(self, revision):
        """Empareja los grupos para el layout de dos columnas sin alterar su orden."""
        return self._ficha_emparejar_grupos(self._ficha_grupos_chequeos(revision))

    @api.model
    def _ficha_emparejar_grupos(self, grupos):
        """Conserva un último grupo sin pareja para que también se pueda imprimir."""
        return [
            (grupos[indice], grupos[indice + 1] if indice + 1 < len(grupos) else False)
            for indice in range(0, len(grupos), 2)
        ]

    def _ficha_modo_chequeos(self):
        """Reserva el detalle completo para nombres que caben en la ficha Letter.

        Cada chip tiene unos 30 caracteres útiles por línea. En contenido extenso,
        la ficha conserva los conteos y las excepciones; el detalle íntegro sigue
        disponible en las revisiones RND/TRN de Odoo.
        """
        self.ensure_one()
        max_lineas = 0
        for revision in (self.rnd_id, self.trn_id):
            if not revision:
                continue
            lineas = sum(
                max(1, len(wrap(linea["nombre"], width=30, break_on_hyphens=False)))
                for grupo in self._ficha_grupos_chequeos(revision)
                for linea in grupo["lineas"]
            )
            max_lineas = max(max_lineas, lineas)
        if max_lineas > 32:
            return "summary"
        if max_lineas > 24:
            return "compact"
        return "normal"

    def _check_fen_supervisor(self):
        if self.env.user.share or not self.env.user.has_group("mrp.group_mrp_manager"):
            raise AccessError(_("La emisión requiere un Supervisor de Fabricación."))
        self.check_access("write")
        self.lot_id.check_access("read")
        if self.lot_id.company_id and self.lot_id.company_id not in self.env.companies:
            raise AccessError(_("La serie no pertenece a una empresa autorizada."))

    def action_emitir(self):
        """Guarda el PDF final; ninguna revisión posterior modifica el documento entregado."""
        self.ensure_one()
        if self.estado != "borrador":
            raise UserError("Esta ficha ya fue emitida.")
        pending = self._fen_pending_tests()
        if pending:
            raise UserError("\n".join(pending))
        emission = self.with_context(**{_EMISSION_KEY: _EMISSION_CAPABILITY})
        emission.write({"estado": "emitida"})
        contenido, _report_type = self.env["ir.actions.report"]._render_qweb_pdf(
            "mc_rov.action_report_ficha_equipo_nuevo", self.ids
        )
        if not contenido:
            raise UserError(_("No se pudo generar el PDF de la ficha."))
        nombre = f"Ficha Equipo Nuevo - {self.name.replace('/', '-')}.pdf"
        adjunto = self.env["ir.attachment"].search(
            [("res_model", "=", self._name), ("res_id", "=", self.id), ("name", "=", nombre)],
            limit=1,
        )
        if not adjunto:
            adjunto = self.env["ir.attachment"].create(
                {
                    "name": nombre,
                    "type": "binary",
                    "raw": contenido,
                    "mimetype": "application/pdf",
                    "res_model": self._name,
                    "res_id": self.id,
                }
            )
        emission.pdf_attachment_id = adjunto
        return self.action_descargar()

    def action_descargar(self):
        """La versión emitida sale siempre del binario congelado."""
        self.ensure_one()
        if self.pdf_attachment_id:
            return {
                "type": "ir.actions.act_url",
                "url": f"/web/content/{self.pdf_attachment_id.id}?download=true",
                "target": "self",
            }
        return self.env.ref("mc_rov.action_report_ficha_equipo_nuevo").report_action(self)
