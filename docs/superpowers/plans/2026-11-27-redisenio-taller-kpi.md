# Rediseño del recorrido de Taller y Supervisor

> Usar TDD para cambios de comportamiento y verificar el candidato completo en una base aislada antes del ensayo humano.

**Objetivo.** Registrar cada hecho desde el trabajo que lo origina y reducir las decisiones duplicadas en las órdenes.

**Arquitectura.** Reutilizar Reparación, Fabricación, Inventario, Ventas y las revisiones técnicas. Conservar la evidencia histórica y los permisos de origen. Odoo 19 Enterprise y PostgreSQL.

**Alcance.** Decisiones vigentes en [pendientes](../../pendientes.md). Conservar Severidad. Mantener el PR #133 en borrador. Sin integración ni despliegue.

## Implementación y contratos

- [ ] **Q1.** Aplicar la confirmación de la revisión a la aceptación formal. Verificar primer fallo, nuevo intento, consulta sin iniciar, y par de rendimiento/terreno único o ambiguo.
- [ ] **F5.** Integrar la liberación con la emisión de ficha. Verificar función por rol, serie, pruebas vigentes e integridad del PDF. Conservar fichas emitidas y su historial.
- [ ] **Q2.** Registrar en una acción de Taller la relación y el motivo en la visita nueva. Verificar series, permisos de las dos visitas y conservación de dictámenes previos.
- [ ] **F2 y HH.** Reutilizar el tiempo nativo por operario en Fabricación. Registrar tramos por técnico y línea en Reparación y calcular sus HH en el campo existente. Mostrar estado y tiempo. Vincular con una detención solo si el bloqueo afecta al trabajo. Conservar original, cambios y autor. Probar solapes, correcciones y bloqueo de cierre hasta aprobar el ajuste.
- [ ] **F3/F4.** Una fecha visible en su documento de origen y un motivo al reprogramar una promesa firme. Medir disponibilidad con el cierre técnico y conservar el conteo de F4. Verificar cobertura sin fecha y que un retiro posterior no cambie el resultado.
- [ ] **Custodia F6.** Abrir las transferencias originales en diálogo. Validar una vez, corregir la fecha efectiva solo cuando difiera y pedir vínculo cuando no sea inequívoco. Verificar los movimientos nativos de Fabricación antes de duplicar entradas o avisos.
- [ ] **Q4.** Mantener Hallazgos y Confirmar; conservar Severidad. Pedir motivo al corregir evidencia ya confirmada.
- [ ] **Ensayo conjunto.** Pasar pruebas unitarias, nativas, de concurrencia y navegador en una copia aislada con datos ficticios. Ejecutar con Taller y Supervisor una visita normal, una corrección de horas, un retorno, una aceptación de equipo nuevo y un retiro tardío. Registrar bloqueos y resultados con la versión exacta.
