"""Fichas acordadas: una definición pendiente nunca representa un cero medido."""

INITIAL_FAMILIES = (
    (
        "F1",
        "Cartera y antigüedad",
        "partial",
        "Órdenes ROV actuales",
        "Separar cierre técnico, salida física y cortes históricos.",
    ),
    (
        "F2",
        "Detenciones y causas",
        "partial",
        "Intervalos confirmados",
        "Solo intervalos confirmados. La cartera detenida corresponde al momento de consulta.",
    ),
    (
        "F3",
        "Compromisos al cliente",
        "partial",
        "Visitas y ventas con promesa formalizada",
        "Cierre técnico para reparaciones y salida acreditada para equipos vendidos.",
    ),
    (
        "F4",
        "Reparaciones terminadas",
        "partial",
        "Visitas y series distintas",
        "Primer cierre nativo acreditado; registros previos sin captura se muestran en cobertura.",
    ),
    (
        "F5",
        "Unidades por hito",
        "partial",
        "Unidades ROV fabricadas",
        "Hitos serializados y saldos acreditados; no se reconstruye historia antigua sin evidencia.",
    ),
    (
        "F6",
        "Plazo de reparación",
        "partial",
        "Visitas con límites conocidos",
        "Llegada y salida acreditadas; diagnóstico, autorización y tramos internos pendientes.",
    ),
    (
        "Q1",
        "Primera aceptación",
        "available",
        "Selección actual autorizada",
        "Reparaciones y equipos nuevos separados; pendientes y sin evidencia visibles.",
    ),
    (
        "Q2",
        "Retornos relacionados",
        "partial",
        "Retornos observados en el taller",
        "Vínculo con la visita anterior y motivo registrado; tasa pendiente de seguimiento acreditado.",
    ),
    (
        "Q3",
        "Ajustes de horas",
        "partial",
        "Tramos de Reparación con ajuste aprobado",
        "Duración vigente y cantidad de tramos aprobados por Supervisor.",
    ),
    (
        "Q4",
        "Hallazgos y Pareto",
        "partial",
        "Observaciones, visitas o series",
        "Observaciones selladas y detección explícita; no equivalen a incidentes únicos.",
    ),
    (
        "A1",
        "Cumplimiento de proveedores",
        "source_pending",
        "Líneas de compra y recepción",
        "Comprobar compromiso original, parciales y recepción completa.",
    ),
)

# Definiciones de las fichas aprobadas; describir una fórmula no implica haberla medido.
DEFINITIONS = {
    "F1": {
        "decision": "Priorizar la carga pendiente y distinguir cierre técnico de salida del taller.",
        "source": "Estados autorizados de Reparación y Fabricación; eventos históricos por verificar.",
        "population": (
            "Órdenes ROV accesibles al corte. Cartera técnica y cartera hasta salida física "
            "separadas."
        ),
        "formula": (
            "Saldo inicial + entradas + reaperturas − salidas − cancelaciones/ajustes = saldo "
            "final. Hoy solo se muestra cartera administrativa actual."
        ),
    },
    "F2": {
        "decision": "Identificar qué impide avanzar y quién debe destrabarlo.",
        "source": (
            "Intervalos confirmados con inicio, fin, causa y responsable; disponibilidad nativa "
            "como señal."
        ),
        "population": (
            "Órdenes abiertas elegibles e intervalos de detención real; una falta sin detención no"
            " entra."
        ),
        "formula": (
            "Detenidas confirmadas / abiertas elegibles. Tiempo detenido = unión de intervalos "
            "hasta fin o corte. Los tiempos por causa pueden no ser aditivos."
        ),
    },
    "F3": {
        "decision": "Identificar compromisos en riesgo y comprobar el cumplimiento de la promesa.",
        "source": (
            "Promesa original y cambios acordados en Odoo. Primer cierre técnico acreditado "
            "para reparaciones y salida acreditada para equipos vendidos."
        ),
        "population": (
            "Visitas y líneas de venta con promesa formalizada. Una reparación sin fecha "
            "prometida queda fuera del indicador."
        ),
        "formula": (
            "Vista vencimientos: completos a tiempo / elegibles que vencían, incluidas abiertas "
            "vencidas. Vista completados: a tiempo / elegibles completados. No sustituir la "
            "promesa original por la última fecha."
        ),
    },
    "F4": {
        "decision": "Medir volumen terminado y mezcla de intervenciones sin duplicar visitas.",
        "source": (
            "Orden, serie y primer evento de cierre técnico validado; reaperturas y recierres "
            "conservados."
        ),
        "population": (
            "Visitas ROV con primer cierre válido en el período; series distintas se cuentan "
            "aparte."
        ),
        "formula": (
            "Una terminación única por visita y su primer cierre válido. Reabrir/recerrar no crea "
            "otra visita. Salidas al cliente y recierres son otras medidas."
        ),
    },
    "F5": {
        "decision": "Distinguir lo fabricado, aceptado, liberado y salido al cliente.",
        "source": (
            "Salida fabricada, cantidades/series y parciales; aceptación sellada, liberación "
            "respaldada y transferencia."
        ),
        "population": (
            "Episodios y series de producto final ROV. Componentes y subproductos "
            "fuera del volumen de unidades finales."
        ),
        "formula": (
            "Una unidad por episodio/serie en cada hito válido. Divisiones de MO no duplican "
            "unidades. Los saldos entre hitos requieren estados y reversos al corte."
        ),
    },
    "F6": {
        "decision": "Comprometer plazos realistas y localizar demoras del recorrido.",
        "source": (
            "Recepción física, diagnóstico, autorización, cierre y salida respaldados; HH como "
            "medida separada."
        ),
        "population": (
            "Visitas salidas al cliente en el período con ambos límites conocidos; incompletas "
            "visibles en cobertura."
        ),
        "formula": (
            "Tiempo = salida registrada − recepción física. Mediana, distribución y P80 cuando la "
            "base permita interpretarlo. No restar espera ni ocultar visitas largas."
        ),
    },
    "Q1": {
        "decision": "Evaluar la calidad de la primera presentación formal y la necesidad de repetir trabajo.",
        "source": (
            "Primer intento sellado de aceptación final; en equipo nuevo, rendimiento y terreno "
            "conjuntos."
        ),
        "population": (
            "Selección actual completa y autorizada; visitas de reparación y unidades nuevas "
            "realmente fabricadas separadas. No es cohorte mensual."
        ),
        "formula": (
            "Aprobados al primer intento / evaluados con veredicto. Pendientes y desconocidos "
            "fuera del denominador. cobertura = evaluados / población consultada. Un fallo inicial"
            " no desaparece con una aprobación posterior."
        ),
    },
    "Q2": {
        "decision": "Detectar retornos técnicamente relacionados con la reparación previa.",
        "source": "Vínculo entre las dos visitas de la serie y motivo registrado por Taller.",
        "population": (
            "Retornos vinculados a su reparación anterior. Los casos dentro y fuera de "
            "180 días se muestran por separado."
        ),
        "formula": (
            "Se cuentan las reparaciones originales con al menos un retorno relacionado "
            "dentro de 180 días. La tasa requiere seguimiento acreditado de la cohorte."
        ),
    },
    "Q3": {
        "decision": "Consultar cuánto tiempo quedó aprobado al corregir el registro de horas.",
        "source": "Tramos corregidos o agregados por Taller y aprobados por Supervisor.",
        "population": "Reparaciones con primer cierre técnico acreditado en el período.",
        "formula": (
            "Suma de la duración vigente y cantidad de tramos con ajuste aprobado. Si se "
            "aprueba otro ajuste para el mismo tramo, se cuenta el último."
        ),
    },
    "Q4": {
        "decision": "Priorizar hallazgos, componentes y causas que requieren acción.",
        "source": (
            "Observaciones estructuradas, revisión y categoría; incidente único requiere identidad"
            " validada."
        ),
        "population": (
            "Observaciones, visitas afectadas o series afectadas, según la unidad elegida. "
            "Condición recibida, proceso y retorno separados."
        ),
        "formula": (
            "Frecuencia por unidad explícita y porcentaje acumulado del Pareto. No mezclar "
            "observación con incidente único ni calcular horas/costo sin atribución fiable."
        ),
    },
    "A1": {
        "decision": "Elegir proveedores y anticipar riesgo o demora de abastecimiento.",
        "source": (
            "Compra y recepción nativas; compromiso original por línea y recepción completa por "
            "comprobar."
        ),
        "population": (
            "Líneas elegibles cuyo compromiso original vencía en el período, incluidas pendientes;"
            " componentes críticos separados."
        ),
        "formula": (
            "Líneas recibidas completas a tiempo / líneas elegibles que vencían. Plazo de "
            "recepción completa como otra medida; parciales no completan la línea y la "
            "reprogramación no sustituye la promesa original."
        ),
    },
}
