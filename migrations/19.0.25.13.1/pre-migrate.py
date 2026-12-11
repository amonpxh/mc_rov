"""Retira botones de Q2 cuyos métodos ya no existen al validar las vistas."""

import json

from lxml import etree


OBSOLETE_ACTIONS = (
    ("view_repair_order_return", "repair.order", "action_mc_decide_return"),
    ("view_production_unit_release", "mrp.production", "action_open_unit_release"),
)


def migrate(cr, version):
    """Limpia las referencias antes de cargar las nuevas vistas del módulo."""
    if not version:
        return

    for xml_name, model, action in OBSOLETE_ACTIONS:
        cr.execute(
            """
            SELECT view.id, view.arch_db
              FROM ir_ui_view AS view
              JOIN ir_model_data AS data ON data.res_id = view.id
             WHERE data.module = 'mc_rov' AND data.name = %s
               AND data.model = 'ir.ui.view' AND view.model = %s
            """,
            (xml_name, model),
        )
        row = cr.fetchone()
        if not row:
            continue

        view_id, architectures = row
        updated = {}
        for lang, architecture in (architectures or {}).items():
            root = etree.fromstring(architecture.encode("utf-8"))
            buttons = root.xpath(".//button[@type='object' and @name=$action]", action=action)
            for button in buttons:
                button.getparent().remove(button)
            if buttons:
                updated[lang] = etree.tostring(root, encoding="unicode")
        if updated:
            cr.execute(
                "UPDATE ir_ui_view SET arch_db = arch_db || %s::jsonb WHERE id = %s",
                (json.dumps(updated), view_id),
            )
