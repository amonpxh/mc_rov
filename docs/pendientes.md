## Seguimiento del PR #133 — detenciones, producción semanal y F6

- Reparación y Fabricación tienen «Detener por bloqueo» y «Reanudar trabajo»
  en la cabecera. La pestaña Detenciones conserva el historial. En Reparación,
  si el operador tiene un cronómetro activo en esa orden, el bloqueo se vincula
  al trabajo y lo pausa. Una pausa habitual sigue sin generar un bloqueo.
- Producción muestra reparaciones terminadas y unidades fabricadas por semana
  de Santiago. Reutiliza los filtros y los hechos acreditados de las tarjetas.
- F6 conserva en el formulario la versión de la constancia al abrirlo.
  Una segunda confirmación con fecha distinta exige reabrir para corregir.
  Los reintentos con el mismo dato siguen siendo idempotentes.
- Se publicó `1e78e5e` en el #133 en borrador. Lint, Gitleaks, título y
  versionado pasaron. La simulación JS del componente falló al importar
  `deserializeDate` en Selección de pruebas. Ese paso impidió ejecutar la
  carrera F6 y el navegador en la base efímera. El contrato de fechas del
  simulador se corrigió localmente y las 236 pruebas puras pasaron.
  Se publicó `5456c7c` en el #133 en borrador. Selección de pruebas, lint,
  Gitleaks, título y versionado pasaron. En el primer intento del CI
  `48345903027` pasaron los 76 controles focalizados de Odoo y las cuatro
  carreras F6 con dos conexiones. El artefacto confirma una confirmación y un
  rechazo en el conflicto de fechas, con una sola llegada acreditada. El
  navegador quedó pendiente por un HTTP 500 de Ubuntu al descargar la
  dependencia de audio de Chrome. El segundo intento del mismo commit falló
  en la misma descarga y la consulta directa del 10 de diciembre devolvió
  HTTP 500. La corrección local fija la versión `1.2.11-1ubuntu0.6` del
  archivo oficial. El descargador real verificó la huella y rechazó una
  incorrecta. El archivo de seguridad de Ubuntu devolvió la misma huella.
  En el ensayo aislado de `614fd5c` pasaron las tres descargas, 76 casos
  focalizados, cuatro carreras F6 con dos conexiones y tres recorridos F6
  de navegador. El navegador avanzó hasta la comprobación de fecha de F3.
  Se corrigió localmente el ensayo para enfocar el control nativo antes de
  comprobar su campo editable. El verificador también usa los recorridos
  vigentes de F3, Q2 y Q3. El ensayo aislado de `454c123` aprobó cinco
  casos de navegador operativo, siete del tablero y 122 HOOT. Pasaron
  cuatro carreras F6 con dos conexiones. La regresión integral ejecutó
  1.742 casos con cinco fallos y seis errores. Los casos afectados son
  aceptación de equipo nuevo, fichas, Centro de trabajo y entrada nativa.
  La base temporal se eliminó. El diagnóstico encontró fixtures del flujo
  anterior. Las pruebas locales preparan historial previo a la acreditación
  de fabricación, emiten fichas por su acción real y confirman la advertencia
  nativa de stock antes de probar el bloqueo de recepción. Queda ejecutar
  los 11 casos y la regresión nativa. El #133 sigue
  en borrador con `5456c7c`, sin publicar el candidato, integrar ni desplegar.

## Cierre del ensayo y candidato del PR #133 — 2026-12-09

Los tres avisos se aprobaron en QA 8075. También quedan acreditados el cierre
sin promesa con PDF, el retiro posterior sin alterar F3, el ajuste de 1 h 15 min,
los retornos vinculados, el Pareto, la emisión y liberación, el plazo de
reparación y el inicio de fabricación con recepción parcial sin Compras.
Los dos controles focalizados de navegador del reloj y de Ajustes de horas
pasaron el 3 de diciembre.

Con el túnel recuperado, la visita WH/RO/00006 mostró Motor «Sin iniciar»,
00:00:00 en los tres contadores y 0,00 HH en Trabajos realizados. El estado
«Sin iniciar» se deriva de la ausencia de tramos y ajustes guardados en la
línea. La consulta de solo lectura confirmó cero tramos y cero ajustes.
El log HTTP retenido abarca desde la creación hasta el cierre del
3 de diciembre. Registra una apertura directa de esa orden y ninguna
solicitud identificable de inicio, pausa o término del cronómetro en ese
intervalo. No permite determinar qué ocurrió en el navegador.

En WH/RO/00008, Taller abrió «Detener por bloqueo» desde la tarjeta final,
registró Repuestos/materiales y asignó el responsable ficticio. Los tres
contadores se mantuvieron en 00:01:02 durante los 44 s de bloqueo. Al
seleccionar la detención y confirmar «Registrar reanudación», el reloj volvió
a avanzar. Quedó pausado en 00:01:07. El historial muestra «Trabajo
reanudado», responsable y las dos explicaciones. El diálogo pidió elegir
manualmente la única detención activa. El cambio local preselecciona una
única opción después de aplicar el filtro de orden, trabajo y actor. Con
varias opciones conserva la elección manual. El contraste local reprodujo
el campo vacío anterior y verificó ambos casos con el cambio. El lote
`resume-single/run.ps1` actualizó solo la presentación de detenciones en
QA 8075 y verificó HTTP 200. En el navegador integrado, Taller abrió
«Reanudar trabajo» y el diálogo ya tenía «Repuestos/materiales» seleccionada.
Confirmó sin tocar el selector, verificó «Trabajo reanudado» en el historial
y dejó el reloj pausado. La selección con varias opciones se comprobó
localmente.

«Cobertura y definiciones» queda alineada localmente con F3, Q2 y Q3. Pasaron
los dos controles focalizados del catálogo. En QA 8075 todavía se sirvieron
las fichas anteriores antes del cambio. El paquete
`coverage-definitions/run.ps1` actualizó solo el catálogo en QA 8075
con HTTP 200 y PID de STAGING intacto. Verificado en el navegador integrado:
F3 usa el cierre técnico en Reparación y la salida acreditada en Ventas,
solo con promesa; Q2 usa el vínculo y motivo registrado por Taller y deja la
tasa pendiente de seguimiento acreditado; Q3 suma la duración vigente y
cuenta los tramos aprobados por Supervisor.

El candidato `162943c` quedó en `codex/q3-redisenio-final` sobre `237aaa2`
y se publicó con autorización en el PR #133, que sigue en borrador.
Pasaron sintaxis de los Python, XML y JS modificados, estructura
del CSV de accesos, referencias del manifiesto y `git diff --check`.
Se corrigieron hallazgos de formato y lint del candidato con cambios que
conservan las reglas ensayadas. Pasaron las 30 pruebas focalizadas de cálculo
de Compromisos tras ese ajuste.
Se mantiene la versión del manifiesto hasta preparar la entrega. Para este
commit pasaron Lint, título, Gitleaks, versionado y selección de pruebas
con los casos puros. Odoo en base efímera falló en la carrera F6
`timing_conflict` y el control agregado falló por la misma causa.
Los 76 casos focalizados de Odoo terminaron sin fallos ni errores antes
de las carreras. En el conflicto, las dos confirmaciones concurrentes
se guardaron. El asistente permite convertir una segunda confirmación
con motivo en corrección, aunque se hubiese abierto antes de existir
la primera constancia. El contrato espera una confirmación y un rechazo.
Queda distinguir la confirmación inicial de una corrección explícita.
El resultado se registró localmente. Conservar respaldo e historial al
cerrar QA.

## Avisos de cierre y emisión — 2026-12-07

«Finalizar reparación» y el aviso «Antes de cerrar» comparten los pendientes
de HH. Identifican el trabajo con un cronómetro activo o un ajuste que debe
aprobar Supervisor. Se usan el cronómetro de la orden y «Revisar ajuste de
HH» en Cierre. FEN y su asistente nombran la prueba de Rendimiento o Terreno
que falta seleccionar, confirmar o aprobar. Se conservan el selector y los
accesos a las revisiones existentes. Validación local aprobada. El paquete
QA `close-release-safeguards/run.ps1` verifica recepción, cierre y emisión
con las cuentas de Taller y Supervisor. El intento del 7 de diciembre autenticó
por SSH y salió con código 3 antes de crear el respaldo o instalar los avisos.
El diagnóstico confirmó el vencimiento de las 72 horas en PostgreSQL, Odoo y
el proxy de QA. Coincide el registro de propiedad de la copia. El modo
`run.ps1 -ResumeExpiredQA` comprueba las unidades originales y reutiliza la
misma base y el filestore. El segundo intento recuperó QA con HTTP 200 y
conservó el PID de STAGING. El ensayo asumía que la orden ya estaba confirmada
antes de recibir la serie, pero la validación nativa puede devolver el aviso
de stock en ese estado. El paquete restauró los archivos al fallar. Se
corrigió el orden del ensayo para comprobar inicio bloqueado en borrador,
validar la recepción y confirmar e iniciar con las acciones nativas.
El lote corregido pasó recepción, cierre con cronómetro activo o ajuste
pendiente, y emisión con Terreno pendiente. En el navegador integrado,
Taller vio el aviso de WH/RO/00008 encima de las pestañas, abrió
WH/IN/00007 y pulsó «Validar». El aviso desapareció, quedó la llegada
acreditada y se pudo iniciar la reparación. Con el cronómetro de Motor
activo, «Finalizar reparación» mostró el motivo y mantuvo la orden en curso.
El cronómetro se dejó pausado. FEN/00002 mostró «Seleccione la prueba de
Terreno» junto a los selectores existentes. El bloqueo de emisión como
Supervisor y el de ajuste pendiente se verificaron en el lote remoto.
#133 en borrador, sin publicar.

## Pasada corta de Taller y revisión de indicadores — 2026-12-03

El aviso de recepción comparte la regla que bloquea el inicio de una reparación
externa sin llegada acreditada. En una orden nueva o confirmada muestra el
paso pendiente encima de las pestañas. Si hay una recepción accesible, lleva a
«Abrir recepción». La vista muestra el mismo acceso en el apartado habitual
cuando corresponde. Con la validación acreditada desaparece el aviso.
Validación local de sintaxis y transporte aprobada. El paquete
`receipt-safeguard/run.ps1` prueba el bloqueo y el inicio bajo el rol Taller
en QA 8075. Pendiente recibo y comprobación visual.

Se actualizaron las dos pruebas locales para comprobar la tarjeta del
cronómetro en cabecera y el total aprobado de la pestaña «Ajustes de horas».
Pasaron sintaxis y comprobación de diferencias. El paquete focalizado
`.tmp/redisenio-cronometro-cabecera/pasada-taller/run.ps1` deja una sola visita
ficticia nueva sin promesa en QA 8075 y ejecuta el HOOT de esa pestaña y el
HttpCase del cronómetro en otra base privada. La visita quedó Nueva como
WH/RO/00006, con recepción WH/IN/00005 y sin promesa, verificado en el navegador.
El primer lote se detuvo por una huella incorrecta de la descarga de audio.
Se recuperó el paquete exacto desde Launchpad con la misma SHA-256 y se
reutilizó la base. El HttpCase del cronómetro pasó. El HOOT mostró el total
y el tramo correctos, pero falló al comparar saltos de línea. Se ajustó la
aserción para exigir el mismo texto con espacios o saltos de línea. El paquete
`pasada-taller/hoot-only.ps1` repitió solo ese HOOT y pasó. Recibos
`pasada-taller/recuperacion-20261203-122225.txt` y
`pasada-taller/hoot-20261203-122654.txt`. No se repitió el HttpCase aprobado
ni se ejecutó la regresión integral. La base privada quedó detenida.

Tarjeta para Taller: «Llegó el ROV QA-TALLER-SIN-PROMESA. Recíbelo en el
taller, registra el tiempo del trabajo de motor y deja el equipo listo.
El cliente no acordó una fecha y pasará a retirarlo después». Empezar en
Centro de trabajo. Observar si la persona encuentra la visita, recepción,
cronómetro y cierre. Anotar si necesitó ayuda y en qué paso. Un solo tramo
cronometrado basta para el recorrido normal. El ajuste aprobado y el retiro
se verifican con los casos ya guardados.

Primera observación de Taller: encontró WH/RO/00006 desde Centro de trabajo,
pero al llegar a la orden Nueva no supo por dónde empezar. Necesitó la
indicación de abrir la recepción y validarla. Después validó el ingreso,
inició la reparación, encontró el cronómetro y registró el tiempo de Motor.
El bloqueo observado fue identificar el primer paso de recepción. En la
comprobación posterior, la orden estaba En reparación y sin promesa. La
tarjeta de Motor mostró «Sin iniciar» y 00:00:00 pese al tiempo que Taller
reportó haber registrado. Queda confirmar si se guardó un tramo y observar
cómo completa el cierre sin fecha prometida.

Al pulsar «Finalizar reparación», Taller llegó a REV/00007. En el navegador
se verificó que es la comprobación final en borrador de WH/RO/00006 y de
la serie del ensayo. La orden avanzó a esa comprobación sin exigir una
promesa. Taller volvió a la orden y completó el cierre. En QA 8075 se
confirmó «Reparado», fecha prometida vacía, REV/00007 Aprobado y Confirmado,
ficha final PDF adjunta y retiro sin acreditar. La fila del Motor sigue en
«Sin iniciar» y 0,00 HH. El cierre sin promesa queda verificado y el registro
de horas de esta visita sigue sin acreditarse.

Paulo aprobó el patrón de REV/00007 para requisitos obligatorios: al intentar
avanzar con la acción habitual, Odoo conserva el estado, enumera lo que falta
y permite volver al punto donde se resuelve. Aplicar ese criterio a la
recepción antes de iniciar una reparación y a los demás bloqueos acordados,
reutilizando los controles existentes. Una fecha prometida vacía sigue siendo
válida. La falta de HH observada se investiga por separado del cierre.

Prioridad de uso: cartera y órdenes detenidas para decidir qué atender;
HH por tarea para el trabajo registrado; reparaciones terminadas y unidades
por hito para producción; primera aceptación y Pareto para calidad. Los
días entre llegada y retiro miden permanencia en taller. Separar en la
interpretación la espera del cliente de las HH. Compromisos solo con promesa.
Ajustes de horas es control de excepciones. Retornos es seguimiento de casos
relacionados; la tasa requiere 180 días de seguimiento acreditado. Compras y
cumplimiento de proveedores pueden esperar. Cobertura y definiciones aún
describe F3 como salida, Q2 como dictamen y Q3 como retrabajo clasificado;
esos textos requieren alineación con el rediseño. Sin publicar cambios.

## Qué falta para cerrar el ensayo y el PR #133 — 2026-12-03

GitHub muestra el PR abierto y en borrador, sin conflictos, con CI verde
para `237aaa2` sobre `5781709`. El rediseño probado en QA 8075 sigue local.
El CI del PR no cubre esa copia ni sus actualizaciones incrementales.

1. Alinear la prueba HOOT del tablero con «Ajustes de horas» y la prueba
   del cronómetro con los controles actuales de la tarjeta. Ambas conservan
   referencias a la interfaz anterior. Ejecutar primero las pruebas focalizadas.
2. Completar una pasada corta de Taller desde Centro de trabajo en QA 8075.
   Usar una visita ficticia habitual sin promesa. Observar si encuentra la
   recepción, el trabajo activo y «Finalizar reparación» sin ayuda. Si hay
   que comprobar una detención, hacerlo durante esa misma tarea con la
   tarjeta final. El comportamiento de pausa y reanudación ya se probó en
   8074. Para Supervisor basta verificar que encuentra la ficha emitida y
   el resultado del ajuste en los casos ya guardados.
3. Identificar el candidato completo con un commit, revisar el diff y
   actualizar el PR borrador cuando se autorice publicar. Esperar el CI del
   commit nuevo con el perfil de pruebas que seleccione el proyecto. Cerrar
   la copia QA después de registrar la aceptación, con respaldo e historial.

Ya hay evidencia de recepción, cierre técnico con PDF y retiro separados;
ajuste de 100 a 75 min con bloqueo y aprobación; Pareto; retorno relacionado;
rendimiento, terreno y liberación con ficha; inicio de fabricación tras
recepción parcial sin Compras; y Compromisos y Plazo de reparación. No
rehacer esos recorridos completos. El dictamen de retrabajo del ensayo
anterior y el 40 % ya no son criterios del rediseño. Compromisos sigue
opcional. La integración de detenciones con el cronómetro por operario de
Fabricación no se acreditó en este ensayo; el flujo probado de Fabricación
usa los controles nativos para iniciar la orden.

## Ajustes de HH y ensayo de fechas — 2026-12-02

La pestaña del tablero pasa a llamarse «Ajustes de horas». Presenta la
duración total de los tramos con ajuste aprobado y su cantidad. El filtro
sigue usando el primer cierre técnico. Compromisos sigue siendo opcional
si se promete una fecha. Se aplicaron los dos archivos en QA 8075 con
recibo `approved-hours/update-card-20261203-112507.txt`. El túnel devolvió
HTTP 200 y ambos archivos servidos coincidieron por SHA-256. La captura de
Paulo confirmó que «Ajustes de horas» muestra solo el total de 1 h 15 min
y 1 tramo con ajuste aprobado. Tras reiniciar Windows, con Codex
26.1123.13983.0 y el túnel de QA 8075 reconectado, se verificó directamente
en el navegador integrado que la pestaña muestra solo esos dos valores.
La consulta SSH de solo lectura del 3 de diciembre confirmó que el servidor
vio la IP pública medida. En la ventana consultada registró un fallo de
autenticación y dos accesos aceptados desde esa IP, sin bloqueos ni
desbloqueos en los registros consultados. Quedó sin determinar la causa del
corte ni si hubo otra IP antes de esa ventana.

Corrección local de Retrabajo. Una aprobación de HH alimenta la tarjeta
«Ajustes de HH aprobados» con la duración vigente de cada tramo. Una línea
con ajuste aprobado y sin dictamen de retrabajo deja de aparecer como
pendiente de clasificación. Los dictámenes históricos conservan sus métricas.
Pasaron seis pruebas unitarias de Retrabajo y tramos, y el análisis de
sintaxis Python, JavaScript y XML. El paquete local
`.tmp/redisenio-cronometro-cabecera/kpi-ensayo/run.ps1` verifica las huellas
de cuatro archivos. La ejecución en QA 8075 dejó el recibo
`.tmp/redisenio-cronometro-cabecera/kpi-ensayo/update-card-20261202-133807.txt`
con las tres verificaciones aprobadas y el PID de staging intacto.

El tablero mostró 1 h 15 min y 1 tramo con ajuste aprobado. WH/RO/00003
quedó lista el 2 de diciembre para una promesa del 4. Su fila «Reparación
lista, A tiempo» conservó la hora de cierre después de validar el retiro
WH/OUT/00002. Con la llegada efectiva del 30 de noviembre acreditada en
WH/IN/00002, Plazo de reparación mostró 2 días calendario y cobertura de
1 de 2 salidas. La otra salida sigue sin llegada acreditada. Se comprobó
en el navegador de QA 8075 que el texto de Compromisos distingue el cierre
técnico de reparaciones de la salida acreditada de equipos vendidos. La
fila WH/RO/00003 sigue mostrando «Reparación lista» y «A tiempo». Recibo
`.tmp/redisenio-cronometro-cabecera/commitment-copy/update-card-20261202-134701.txt`.
PR #133 en borrador.

## Verificación del tablero del ensayo — 2026-12-02

En QA 8075, con Taller y «Todas las revisiones», Producción mostró 2
reparaciones terminadas y 1 unidad fabricada, aceptada y liberada, en taller
y sin salida al cliente. WH/MO/00002 quedó en progreso y no sumó una unidad.
Con «Última vigente» esos hitos quedaron fuera porque los datos ficticios
no tenían revisión de diseño acreditada. Calidad mostró 1/1 equipos nuevos
aprobados al primer intento y 0/0 reparaciones evaluables. Retornos mostró
1 vínculo relacionado dentro de 180 días, sin tasa por ahora.

Se confirmó el diagnóstico ficticio REV/00004 de WH/RO/00003 con tres
observaciones de Motor. El Pareto mostró Ruido anormal 2 (66,7 %) y Corrosión
1 (33,3 %), con 100 % acumulado. Por visitas y categoría se vio 50 % para
cada una. «Ver revisiones de origen» devolvió REV/00004 únicamente. Las
tres observaciones sin diseño acreditado son visibles con «Todas».

El tablero leyó 1,25 HH de WH/RO/00005, pero la pestaña Retrabajo todavía
las etiquetó como pendientes de clasificación con la lógica anterior.
Queda alinear esa vista con el ajuste de HH aprobado. En Compromisos no
hubo casos evaluables sin promesas formalizadas en las órdenes de esta
copia. En Plazo de reparación hubo una salida acreditada sin llegada
acreditada para la misma visita, así que no se obtuvo una duración.
Estas dos métricas quedan pendientes de un caso positivo en QA 8075.
El ensayo no integró el PR #133 ni hizo un despliegue.

## Ensayo conjunto del rediseño v4 — 2026-11-27

Candidato de 95 pruebas nativas aprobadas. Preparador local validado en
`.tmp/redisenio-v4-ensayo/prepare.ps1`, con el mismo archivo v4, base nueva,
túnel local 8072 y datos ficticios para custodia, horas y detenciones, retorno,
aceptación, ficha, hallazgos y recepción parcial sin Compras. Se verificó que
el PR #133 está abierto y en borrador en `237aaa2`. Los cambios del rediseño
siguen locales. El primer arranque se detuvo antes de crear la base porque
el puerto remoto 8072 estaba ocupado. Se conservó el recibo. El preparador
actual selecciona un puerto interno libre y conecta al túnel local 8072
mediante un socket privado del intento. El segundo arranque creó la base
`mc_rov_redesign_human_810b6549c7494b9bae582648603eb23f` con el v4 exacto,
comprobó los permisos de las cuentas ficticias, devolvió HTTP 200 y verificó
el PID de STAGING. Recibo `.tmp/redisenio-v4-ensayo/prepare-20261127-161116-810b6549.txt`.
Taller inició sesión por `localhost:8072`. En el navegador se comprobó la
orden WH/RO/00003 en estado Nuevo y el acceso «Abrir recepción» en la
pestaña Recepción. La transferencia asociada es WH/IN/00002. La captura de
Taller confirma la llegada acreditada en la orden y la validación de la
recepción con la misma fecha y hora, 27 de noviembre a las 16:36. El paso
de recepción queda aprobado. La segunda captura muestra que QA v4 Taller
pasó de Confirmado a En reparación a las 16:37.

El 30 de noviembre el puerto local 8072 dejó de responder. Se preparó
`.tmp/redisenio-v4-ensayo/reconnect.ps1` para reconectar con SSH al socket
privado del mismo intento. El usuario reconectó y recibió HTTP 200. En el
navegador, Codex probó «Finalizar reparación» en WH/RO/00003 usando la
sesión ficticia de Taller. Odoo exigió confirmar la comprobación final
aprobada y la orden siguió En reparación. Bloqueo comprobado. Sigue el
recorrido de Taller con REV/00004, en borrador, desde Revisiones.

Paulo aprobó quitar la selección manual de Finalidad. En el candidato local,
el ingreso crea un diagnóstico y el botón nativo «Finalizar reparación»
abre la comprobación final si falta o está pendiente. El cierre acreditado
usa la comprobación vigente aprobada. Un fallo conserva su historial y el
siguiente intento se abre en un borrador nuevo. Sigue vigente el alcance
del cierre acreditado para reparaciones de ROV con promesa o recepción.
Pasaron 233 pruebas unitarias, Black y la comprobación XML. El paquete
`.tmp/redisenio-cierre-nativo/run.ps1` ejecutó 44 de 44 casos nativos, con
cero fallos y errores, en una base nueva aislada. Recibo
`.tmp/redisenio-cierre-nativo/resultado-b3f59462b6084369b81e63b5c9a34938.txt`.
Candidato SHA-256 `c096fdbca4002ac713b46e884d51a2f790442bc00503242437343dfc605c7059`.
El preparador del nuevo ensayo exige ese recibo y usa el túnel local 8073.
La copia v4 queda como evidencia del recorrido anterior con Finalidad manual.

El 30 de noviembre quedó disponible la copia con cierre nativo. El recibo
`.tmp/redisenio-cierre-nativo/prepare-20261130-104642-bf484f20.txt` confirma
la huella aprobada, los permisos, HTTP 200 y el PID de STAGING. El usuario
inició sesión como `mcqa.cierre.taller` y Codex ejecutó el recorrido con
datos ficticios en el navegador. Validó la recepción WH/IN/00002 y abrió
REV/00005 pulsando «Finalizar reparación» en WH/RO/00003. Odoo mostró
«Comprobación final de reparación» y asignó el motivo de reensayo sin
presentar Finalidad. La revisión quedó Confirmada y Aprobada. Al pulsar
de nuevo «Finalizar reparación», la orden pasó a Reparado y quedó adjunta
la ficha final PDF de 130 KB. El ensayo del cierre con permisos de Taller
quedó verificado. El retiro físico es un paso separado de este ensayo.
El PR #133 sigue abierto y en borrador en `237aaa2`; sin cambios remotos.

Antes de probar el retiro, el tablero de Compromisos mostró WH/RO/00003
«Reparación lista» a las 10:58:20 del 30 de noviembre, con promesa original
del 3 de diciembre y resultado «A tiempo», 1 de 1 (100 %). En Inventario se
preparó WH/OUT/00002 con origen WH/RO/00003. El selector de Reparación no
ofreció la transferencia porque Inventario había reservado otra serie del
mismo producto. En la copia se corrigió la reserva a ROV-V4-RECEPCION. Desde
Recepción se vinculó la transferencia, se abrió con «Abrir salida» y se validó.
WH/OUT/00002 quedó Realizado. Después, Compromisos siguió mostrando la hora
de cierre 10:58:20, «Reparación lista» y F3 1 de 1 a tiempo (100 %).

En WH/RO/00004, Taller tiene «Mi cronómetro» en Trabajos realizados, por
tarea. Codex verificó inicio, pausa, reanudación y término en el navegador.
El contador se movió y el total de HH quedó guardado. Se observó una
diferencia al terminar: 00:00:57 en curso frente a 00:00:36 terminado.
La consulta de solo lectura confirmó dos tramos guardados de 33 y 20 s,
con una pausa de 8 s excluida, 53 s efectivos y ningún ajuste. El total decimal
guardado, 0,01 HH, equivale a 36 s cuando la vista lo convierte en cronómetro.
En marcha la vista parte de ese acumulado redondeado y suma el tramo activo
según la hora del navegador. Se reprodujo localmente el salto 57→36 con el
candidato anterior. La corrección local calcula los cronómetros con los segundos
efectivos de servidor. La cabecera de Reparación muestra la tarea, su duración,
el tiempo del técnico y el total cronometrado de la orden. Allí quedaron los
controles de inicio, pausa, término y detención. Las HH decimales se conservan
en su columna para el uso habitual.
La prueba local confirma 53 s en curso y 53 s al terminar con los mismos
tramos, incluida la exclusión de los 8 s de pausa. Pasaron las 234 pruebas
unitarias y la comparación local de los valores de la cabecera y del listado.
El 1 de diciembre, Taller verificó en la copia aislada del puerto 8074
que tarea, tiempo personal y total mostraban 00:00:53. Al confirmar
«Detener por bloqueo» por repuestos/materiales, los tres quedaron en 00:01:25.
El historial registró 22 s de detención con causa, responsable y explicación.
Al reanudar, los contadores siguieron desde el tiempo acumulado, excluyeron
la detención y coincidieron en 00:01:33 al terminar el tramo. La pestaña
Detenciones también ofrece «Reanudar» mientras existe un bloqueo.
Para mejorar la visibilidad, la nueva vista local coloca el cronómetro a
la derecha de la referencia de la orden, antes de los datos del cliente.
Si el formulario se estrecha, el recuadro baja debajo de la referencia.
«Mi tiempo» tiene el mayor tamaño y el estado aparece junto al título.
La vista y la plantilla XML se validaron localmente y pasaron las 234
pruebas unitarias. El candidato aislado del puerto 8075 respondió HTTP 200
y confirmó 53 s en curso y al terminar para los tres contadores. Queda
comprobar la disposición en el navegador antes del ensayo de ajuste de
HH con Supervisor. PR #133 en borrador.

El usuario aprobó la posición del cronómetro en QA. El refinamiento local
le da borde completo y sombra suave, muestra «Motor / Reparación» y
aclara el estado como «Mi trabajo terminado». El estado se refiere al
último tramo del técnico en esa tarea. Queda ver este refinamiento en QA.
Dos intentos de actualización cerraron SSH sin emitir recibo del comando.
QA 8075 siguió respondiendo HTTP 200 por el túnel anterior. El instalador
local guarda ahora el diagnóstico de SSH y deja una marca al abrir la
sesión remota para distinguir dónde se interrumpe la ejecución.
El siguiente intento autenticó e inició el comando, pero falló antes de
reemplazar archivos. La carga Base64 conservaba retornos de carro de Windows.
El preparador normaliza los saltos a LF y verifica en Bash la decodificación
y las huellas de los tres archivos antes de repetir en QA.
El siguiente intento aplicó los tres archivos y comprobó HTTP 200. Un retorno
de carro añadido al final del script por PowerShell causó salida 127 y activó
la restauración del código anterior. El preparador codifica ahora el script
completo y comprueba que Bash recibe exactamente su SHA-256 aun con CRLF al
final de la transmisión. El siguiente intento terminó con
`QA_CARD_UPDATED=True`, HTTP 200 y el PID de STAGING intacto. En la orden
WH/RO/00004 del puerto 8075 se verificó en el navegador la tarjeta a la derecha,
«Motor / Reparación», «Mi trabajo terminado» y 00:00:53 en los tres contadores.
Para comparar estilos se conservaron la posición y el contenido. La variante
destacada está preparada localmente con un fondo más visible, mayor énfasis en
«Mi tiempo», acción principal arriba a la derecha y estado abajo. La alternativa
integrada en Odoo usa el mismo orden visual con separadores discretos.
El usuario eligió la tarjeta destacada. La versión local centra el botón
principal con el título, añade iconos a las acciones y muestra un selector
«Cambiar trabajo» cuando hay varias tareas y el técnico tiene el cronómetro
detenido. Queda comprobar el refinamiento en QA.
El selector se consolidó en una sola acción secundaria. «Agregar trabajo»
abre la pestaña Trabajos realizados cuando la orden está en curso y aún no
tiene tareas. Con una o más, «Cambiar trabajo» permite elegir una existente
o abrir la pestaña para agregar otra. La prueba local confirmó que elegir
solo cambia la selección y que el trabajo en curso conserva el foco. El
paquete de los tres recursos pasó la verificación de transporte y de
huellas. En QA 8075, con Taller en WH/RO/00004, el menú mostró la única
tarea existente y «Agregar trabajo», que abrió Trabajos realizados.
Se agregó la línea ficticia «Umbilical / Reparación» y se eligió desde el
menú. Quedó «Sin iniciar», con 00:00:00 en tarea y tiempo personal y
00:00:53 de total de la orden. El botón directo para una orden sin tareas
se verificó localmente y usa el mismo enlace a la pestaña.
El refinamiento local siguiente conserva la tarjeta destacada. En escritorio
alinea cronómetro y gestión de trabajo en la misma columna derecha, con igual
ancho y altura, e iconos después del texto. En un recuadro estrecho los dos
botones bajan juntos. El fondo toma los colores del tema de Odoo.
QA 8075 recibió el ajuste y en escritorio se vieron los botones apilados,
del mismo tamaño, con el icono del cronómetro a la derecha. A 390 px la
primera versión conservó la columna y el menú no mostró su indicador.
La corrección local añade una flecha explícita y una regla móvil de 575 px.
Tras aplicar esa corrección, se midieron ambos botones en QA 8075:
152,36 × 32,60 px en escritorio, con Play y flecha a la derecha. A 390 px
ambos mantuvieron el tamaño, pero el CSS servido por Odoo omitió la
declaración abreviada del grid móvil. Se preparó una corrección de la
hoja de estilos con propiedades separadas. En QA 8075 a 390 px los botones
quedaron en una fila y midieron 150,8 px de ancho cada uno. «Continuar
trabajo» saltó a dos líneas y produjo alturas distintas (53,6 y 32,6 px).
El último ajuste local estira ambos controles a la altura de la fila y
reduce el relleno horizontal en móvil. Verificado en WH/RO/00004 de QA 8075:
a 390 px ambos miden 150,80 × 32,60 px y comparten fila, con Play y flecha
visibles a la derecha. En escritorio siguen apilados a la derecha y ambos
miden 152,36 × 32,60 px. Se restauró el ancho normal del navegador. Sigue
el ensayo de ajuste de HH con Supervisor.

En el ensayo de WH/RO/00005, Taller vio 01:40:00 en los tres contadores.
«Corregir HH» abrió el asistente, pero «Tramo» mostró «Sin resultados».
La selección depende de `default_line_id`, que el cliente Odoo excluye
al cargar los metadatos de la vista. El mecanismo debe cargar los tramos
desde el registro del asistente. No se envió una solicitud ni se verificaron
el bloqueo de Finalizar reparación o la aprobación de Supervisor.
El ajuste local cambia el selector para leer las opciones del registro del
asistente y volver a validar la opción elegida al enviar o aprobar. La
prueba local de interfaz y la verificación de huellas pasaron. Se preparó
un paquete para los tres archivos y la vista del asistente, con prueba de
WH/RO/00005 bajo los permisos de Taller y Supervisor. En QA 8075, el
ensayo del servidor confirmó que Taller solicitó el cambio de 100 a 75
minutos, que Finalizar reparación se bloqueó durante la revisión y que
Supervisor aprobó el ajuste dejando intacto el tramo original. La orden
siguió En reparación. En el navegador, Taller vio 01:15:00 en los tres
contadores y pudo elegir el tramo original en Corregir HH.
El 2 de diciembre, Taller vio 01:15:00 e intentó Finalizar reparación.
El navegador perdió la conexión y el puerto local 8075 dejó de responder.
Tras reconectar la misma copia, Taller verificó que seguía En reparación
y volvió a pulsar Finalizar reparación. WH/RO/00005 quedó Reparado y, tras
recargar, conservó 01:15:00 en tiempo personal, tiempo de tarea y total.

En el ensayo Q2 en QA 8075, Taller relacionó WH/RO/00002 con WH/RO/00001
desde Recepción. Tras recargar, se verificaron el enlace a la orden anterior
y el motivo ficticio «Prueba QA Q2: reapareció la falla del motor atendida
en la reparación anterior.».

En WH/MO/00001 de QA 8075, Taller confirmó rendimiento RND/00001 y terreno
TRN/00001 para ROV-V4-FICHA. El ensayo con ambos roles comprobó que
Taller no puede emitir y que Supervisor emite FEN/00001, guarda el PDF
y registra la liberación sin salida de inventario. Se comprobó en el
navegador la ficha Emitida y sus enlaces a la serie y a ambas pruebas.

En QA 8075, Taller validó 1 de los 2 sellos de WH/IN/00003 desde
Inventario con la referencia de solicitud externa. Odoo dejó la recepción
Realizada y creó WH/IN/00004 para el saldo. En WH/MO/00002 el único sello
requerido quedó Disponible. Taller eligió Más → Iniciar y, tras recargar,
la fabricación quedó En progreso. El ensayo usó Inventario y Fabricación.

## Q3 actualizado con main y CI aislado aprobado — 2026-11-24

El [PR #133](https://github.com/amonpxh/mc_rov/pull/133) se actualizó a
`237aaa2` sobre main `5781709` y conserva su estado de borrador.
El [CI](https://github.com/amonpxh/mc_rov/actions/runs/45463535846)
aprobó 1.732 casos nativos, 122 HOOT y las tres carreras de Q3.
Se comprobó que se creó y retiró la misma base temporal. El resultado
anterior de aceptación con Taller se conserva. Sigue Supervisor.
Sin integración ni despliegue.

El 26 de noviembre se restableció el túnel de la copia aislada y se comprobó
HTTP 200 en el acceso de Odoo. Quedan pendientes el dictamen de Supervisor
para ROV-Q3-01 y la comprobación de 2 de 5 HH (40 %) en el tablero.
La captura del ensayo muestra WH/RO/00001 «En reparación», con ambas líneas
«Sin clasificar». El estado observado difiere del reportado por Taller. Antes
de continuar con Supervisor, verificar la serie y la copia del ensayo y localizar
la propuesta guardada. La captura también levantó una revisión de los controles
de Reparación, en particular la duplicidad visual de compromisos y el uso de
«Fecha de entrega real» como fecha de cierre cuando el campo está vacío.

Propuesta de rediseño para revisar antes de retomar el ensayo: reutilizar los
cierres nativos de Reparación y Fabricación para F4/F5; guiar aceptación y
liberación por unidad; agrupar llegada y retorno en Recepción; presentar una
sola sección de promesa y medir cuándo queda listo, separado de la salida;
mostrar tipo de trabajo y HH juntos en Cierre. Mostrar acciones por rol y
etapa y distinguir requisitos, excepciones e información. Paulo confirmó que
«Finalizar reparación» debe acreditar «Listo para entregar», con pruebas y
documentación completas, y alimentar F3 y F4. Pendiente precisar los documentos
exigibles en cada tipo de visita antes de aplicar el bloqueo de cierre.

Primer ajuste local del rediseño: llegada y retorno se consultan y registran en
Recepción. Cierre muestra HH de solo lectura y «Tipo de trabajo» en la línea.
Ventas y Reparación abren compromisos desde una sola entrada con la acción
de registro dentro del historial para el rol autorizado. Falta validar en Odoo.
Diseño F5 acordado: Taller prepara el borrador y registra las pruebas.
Supervisor usa una sola acción, «Emitir ficha y liberar», en lugar del paso
separado de liberación. Odoo comprueba las pruebas vigentes y los requisitos de
entrega aplicables antes de emitir el PDF y registrar la liberación. El diseño
no requiere casillas de liberación. Se retiró el prototipo local de casilla en
Calidad. La unión de emisión y liberación está pendiente de implementación.
Diseño Q1 acordado: reutilizar
«Confirmar» para registrar el resultado y automatizar el historial de intentos.
Retirar los botones independientes de inicio y fallo y las casillas de corrección
y reensayo. Reutilizar los selectores de Rendimiento y Terreno bajo «Elegir
pruebas» solo si hay varios borradores elegibles. Pendiente de implementación.
Para entradas y salidas se acordó reutilizar las fechas de validación de
Inventario cuando coincidan con el movimiento físico. Corregir con motivo si
difieren y pedir vínculo solo cuando falte identificar el movimiento. Para
solo diagnóstico se propone reutilizar resultado, hallazgos y observaciones
de la revisión confirmada, sin campos obligatorios de conclusión y recomendación.

Auditoría de controles KPI en el candidato `237aaa2`: 32 botones de acción y
seis apariciones de casillas en formularios operativos, más nueve botones de
salida de diálogos y los controles de consulta del tablero. Prioridades:
automatizar Q1 y las fechas de movimientos vinculados; consolidar compromisos,
confirmaciones de diálogos y eventos contextuales; conservar los dictámenes
humanos de Calidad y Supervisor. La auditoría no cambió los flujos.

F2: el cronómetro nativo de Fabricación opera por orden de trabajo y operario.
Reparación estándar cambia de estado y las HH actuales son manuales por línea.
Propuesta: reutilizar un registro de tiempo por técnico y trabajo, integrando
«Detener por bloqueo» con F2 en la misma acción. Las pausas normales solo
afectan al tiempo trabajado. Queda verificar si Partes de horas está instalado
y puede alimentar las líneas existentes sin duplicar el registro.

Diseño de HH acordado: mostrar siempre el trabajo activo, su estado y el tiempo
transcurrido, con un control visible de Comenzar/Pausar/Reanudar y la opción de
terminar. Distinguir mi tiempo acumulado en la tarea del total de HH de la orden.
Al cambiar de trabajo con un cronómetro activo, mostrar qué trabajo sigue
corriendo y permitir pausarlo desde el aviso. Cada tramo tiene un solo valor
efectivo. Si se corrige, conservar el valor original, autor, fecha y motivo. Si
faltó cronometrar, permitir un tramo manual sin superposición para ese técnico.
Pendiente de implementación y ensayo con Taller.

Diseño F3 acordado: el cliente retira el equipo. Comparar la promesa de
disponibilidad con el cierre técnico y usar Inventario para el retiro. Usar
el campo nativo de Ventas cuando hay pedido vinculado, o una fecha en Reparación
cuando no lo hay. Si la promesa firme cambia, pedir el motivo al guardar y
conservar el historial; dejar vacía la fecha si no se acordó y mostrar esos casos
aparte del porcentaje. Mostrar avisos de vencimiento para compromisos abiertos.
Sin botones ni casillas nuevos en la orden. Pendiente de implementación.

Custodia F6: validar la recepción de un ROV externo antes de iniciar la
intervención y validar la salida cuando el cliente lo retira. En Reparación,
mostrar los estados pendientes y abrir las transferencias nativas en un
diálogo con su botón «Validar» y los permisos de Inventario. El
cierre técnico puede preceder al retiro. En Fabricación, revisar primero los
accesos y dependencias de la ruta nativa antes de agregar un aviso o enlace.

Diseño Q2 acordado: una sola acción de Taller, «Relacionar con reparación
anterior», en la visita nueva. Taller elige la reparación de la misma serie y
registra el fundamento. Preservar el enlace a ambas visitas y el autor. Sin
confirmación de Supervisor ni casillas. Una visita sin evidencia de relación
sigue el flujo normal. Pendiente de implementación.

Revisión de Q3 del 27 de noviembre: sacar del recorrido inicial la clasificación
de HH por Previsto, Adicional o Retrabajo. Priorizar las HH por tarea del
cronómetro. Si Taller corrige un tramo o carga uno omitido, conservar la
evidencia y mostrar a Supervisor la diferencia y el motivo. Supervisor puede
aprobar el ajuste o corregirlo dejando constancia. Un ajuste pendiente bloquea
«Finalizar reparación» e indica la tarea afectada. Sustituir el ensayo anterior
del porcentaje de retrabajo por el recorrido de ajuste y aprobación de HH.
Diseño pendiente de implementación. El PR #133 sigue en borrador.

Q4 revisado: reutilizar Hallazgos y Confirmar. Severidad es un dato anterior
a los KPI, con «Requiere atención» por defecto. No añadir botones ni casillas.
Pedir motivo solo al corregir o retirar evidencia confirmada. F4 conserva la
captura automática del primer cierre con «Finalizar reparación».


# Estado vigente del proyecto

## Candidato local del rediseño — 27 de noviembre de 2026

Cambios locales sobre `237aaa2`: aceptación desde la revisión y selección
contextual de pruebas, emisión y liberación de equipo nuevo en una acción,
relación Q2 por Taller, cronómetro de Reparación con ajuste y aprobación de HH,
pausa por bloqueo F2, acceso en diálogo a transferencias de custodia y F3 desde
el cierre acreditado. No se cambió Severidad. El motivo de reprogramación está
en un campo que aparece al editar una promesa firme. Falta comprobar su
comportamiento en el cliente de Odoo y revisar si conviene usar un diálogo.

El cierre con pruebas y ficha se aplica a reparaciones ROV con promesa o
recepción acreditada. Las visitas de solo diagnóstico con recepción acreditada
requieren confirmar su revisión. Las visitas históricas quedan con su
evidencia original. Queda validar ese alcance con ambos roles. Fabricación
conserva su cronómetro nativo. Falta verificar la vinculación de las pausas F2
con el operario activo de Puesto de trabajo y los accesos según la ruta.

El [guion del ensayo](runbooks/aceptacion-operativa-rov.md) reemplaza en el nuevo
candidato el caso de 40 % por ajuste y aprobación de HH. El entorno local no
tiene Odoo 19 Enterprise. Las pruebas nativas, navegador, concurrencia y ensayo
humano requieren una base aislada con el candidato completo. #133 permanece en
borrador en GitHub. Cambios sin publicar, integrar ni desplegar.

Primera validación aislada: el paquete original falló al instalar la vista de
Ventas porque el formulario nativo del servidor no tiene el contenedor
`commitment_date_div`. Se corrigió la herencia para usar el campo nativo
`commitment_date`. Los 95 casos del lote aún no se han ejecutado. Se conserva el
recibo original y el segundo intento usa un paquete separado.
El segundo intento cargó el módulo completo. El proceso de pruebas se detuvo
porque el puerto 8071 estaba ocupado. El tercer lanzador conserva el mismo
paquete, aísla la red del proceso de pruebas y pide un puerto libre al sistema.
El tercer intento ejecutó los 95 casos: 93 pasaron y dos terminaron con error.
En emisión, el tipo de informe ocultaba el traductor al tratar un PDF vacío.
En custodia, el caso cerraba la orden en la misma escritura que fijaba el tipo
de intervención, antes de que el validador pudiera leerlo. Se corrigieron los
dos puntos.

El cuarto intento ejecutó los 95 casos por nombre, con cero fallos y cero
errores. Recibo `.tmp/redisenio-native-v4/resultado.txt`, candidato SHA-256
`1ec3458bf6f3d1960e516d41ed0f3a0647c014ec5584fcbc5ab252dd0a01d717`,
base aislada `/var/tmp/mc-rov-redesign-uat-PlWgIH`. El marcador de éxito se
emitió después de detener el PostgreSQL privado y verificar el PID de STAGING.
El transporte terminó después con código 127. Se comprobó localmente que
PowerShell 5.1 agrega CRLF al final del texto enviado y se agregó una salida
explícita a Bash antes de ese final. Se conserva el recibo original. El
siguiente paso es preparar la base operativa del mismo candidato para el
ensayo conjunto de Taller y Supervisor.

Actualizado el 24 de noviembre de 2026. Las entradas bajo «Historial» conservan el contexto de entregas anteriores.

| Alcance | Estado comprobado |
| --- | --- |
| Main y producción acreditada | `main` en `b2ec5ac`. Versión `19.0.25.12.0` instalada desde `1a7e4e7` el 20 de noviembre. Instalación verificada con servicio activo, HTTP 200, versión de BD y recibo de integridad. La instalación no activó automatismos reales. |
| Candidato para el ensayo conjunto | `fd7379f` del [PR #133](https://github.com/amonpxh/mc_rov/pull/133), que sigue en borrador. Incluye Reparación, Fabricación, Calidad, Inventario, Gestión y Q3 de Reparación. Está preparado en copia aislada. [CI del candidato](https://github.com/amonpxh/mc_rov/actions/runs/45398433999). |
| Aceptación de Q3 | Taller reportó que terminó ROV-Q3-01 sin ayuda. La orden quedó Hecha con el dictamen pendiente. Siguen Supervisor y Gestión. Q3 tiene QA técnico aprobado y aceptación operativa pendiente. |
| Reparación y Fabricación | Casos ficticios preparados. Pendientes los recorridos completos y el traspaso de una recepción parcial a Fabricación. [Guía y registro](runbooks/aceptacion-operativa-rov.md). |
| CI selectivo | [PR #135](https://github.com/amonpxh/mc_rov/pull/135) integrado con squash en `b2ec5ac`. Pasaron 1.729 casos nativos en una base nueva que se retiró al terminar. [CI de main](https://github.com/amonpxh/mc_rov/actions/runs/45445580449). |
| Incorporación del equipo | [PR #134](https://github.com/amonpxh/mc_rov/pull/134) en borrador y actualizado para usar el perfil documental. El [fallo anterior](https://github.com/amonpxh/mc_rov/actions/runs/45422079584) se produjo al cargar una vista residual de Q3 en la base compartida. |

Paulo confirmó a `@amonpxh` como responsable principal para CODEOWNERS.
Queda pendiente el usuario de la nueva persona. El archivo de propietarios
del repositorio aún no refleja la confirmación.

## Pendientes antes del arranque

- Completar la aceptación con el equipo, registrar bloqueos y repetir los recorridos afectados por correcciones.
- Probar el traspaso desde el canal actual de Compras. Inventario debe conservar la referencia externa, una unidad recibida y otra pendiente. Fabricación debe poder reservar y usar lo recibido. Designar a quien registrará y conciliará el saldo. Si el canal actual no sostiene ese traspaso, incorporar Compras básica antes de arrancar.
- Validar productos, componentes, series, listas de materiales, ubicaciones y existencias iniciales. Cerrar permisos, responsables, reemplazos, calendarios, procedimientos y capacitación.
- Verificar recuperación desde respaldo, alertas y monitoreo. Definir una carga inicial conciliada, alcance y seguimiento del piloto. Revisar y autorizar integración, instalación y activación en sus pasos respectivos.

## Incrementos posteriores

- Compras y abastecimiento, tablero A1 de proveedores y reposición automática. Si una compra debe entrar en A1 desde el primer día, conservar su compromiso original por línea desde entonces.
- Chatbot de IA en Odoo y Telegram con vinculación de identidades, permisos y aceptación propios.
- Completar tramos internos F6 y ampliar F1/F4/F5/Q4 según el catálogo. Q3 de Fabricación queda para otro incremento. Iniciar la captura de retornos con el uso real y calcular la tasa Q2 cuando haya cobertura acreditada de 180 días.

## Historial de trabajo y entrega


## Primer incremento de F6 implementado localmente — 2026-11-19

El catálogo inicial deja pendientes F6, Q2, Q3 y A1 y conserva F1, F4,
F5 y Q4 con alcance parcial. F6 sigue a F3 porque puede reutilizar el
cierre técnico acreditado de F4 y la constancia de salida por visita de
F3. La duración física exige una recepción acreditada. Contrastar el
vínculo de la transferencia entrante, la serie y el momento en que se
registra la recepción. Diagnóstico y autorización requieren identificar
sus eventos operativos antes de medir esos tramos.

La rama `feature/kpi-repair-lead-time` parte de `6fb8ed0`. Desde la visita
se acredita una recepción validada del mismo cliente, empresa y serie.
La validación hecha al llegar aporta su sello nativo. Si fue posterior,
se registra fecha y hora efectiva anterior con motivo. Se exige escritura
nativa en ambos documentos. El historial conserva ambos sellos.

El primer incremento mide visitas con ambos extremos
acreditados y muestra cobertura incompleta por separado. Conserva días
transcurridos y HH como métricas distintas, respeta la precisión de las
fechas y excluye de la métrica física las fechas administrativas sin
evidencia. Pasaron 225 pruebas puras, incluidas cuatro nuevas. Quedan por
ejecutar cuatro casos Odoo y uno HOOT específicos. Pendientes los eventos
de diagnóstico, autorización y tramos internos. Cambios locales.

## F3 19.0.25.10.0 instalado en producción — 2026-11-19

Se instaló el commit `6fb8ed07ef1d31d72f394fdebb115c58dde63383`
con el paquete autorizado `32167af4`. Odoo reinició a las 20:52:46 UTC
con PID 3093038. La comprobación posterior confirmó servicio activo,
HTTP 200 en el formulario local y versión instalada `19.0.25.10.0`.
Respaldo nuevo verificado en `/var/backups/mc-rov-prod-f3-QuLjRe`.

El recibo `db0816cf19a742b49e96232643e7445a-verification.json`
en `.tmp/prod-f3` confirmó 372 tablas protegidas, ocho adjuntos
verificados, diez tablas nuevas, tres ACL de asistentes y el grupo
Supervisor sin asignaciones. Sin nuevas cuentas, historial retroactivo
ni activación de automatismos. Solo cambiaron las fechas de auditoría
permitidas, incluidas las de las series 3 y 5. SHA-256 del recibo
`87396f4b69033065e399239e4b469253b44965fcb536faa74a62d55cc402c3bb`.

El primer PowerShell se detuvo antes de SSH porque no encontró
`Get-FileHash`. La instalación aprobada corrió con PowerShell 7 y la
misma huella del paquete. Publicación de la release y activación real
pendientes.

## Preparación del paquete F3 19.0.25.10.0 — 2026-11-19

Preparado localmente en `.tmp/prod-f3` para `6fb8ed0` sobre producción
F2 `5b24746`. Huella SHA-256 del paquete
`32167af489adad65537e4801d7a40b92c6adfc986384cf1150d47a6025cb0534`.
El archivo fuente coincide con todos los blobs de Git. Pasaron 25 pruebas
locales de guardas, recibo HTTP y recuperación. La revisión independiente
confirmó la corrección de la comprobación de Git y el destino HTTP del
formulario de producción. Los controles de Odoo en CI siguen aprobados.

La consulta de solo lectura confirmó F2 `5b24746` / `19.0.25.9.0`,
las huellas del respaldo anterior, espacio suficiente y ausencia de esquema
F3. Huella SHA-256 del recibo
`62d931fdb411f4c707f9633b87a7a9e73f5fd9df0893ab46703388c64d0e3711`.
El respaldo nuevo se hará dentro de la ventana autorizada. La restauración
SQL de F3 se comprobó mediante pruebas locales del flujo. Paulo autorizó
el paquete `32167af4` para instalar `6fb8ed0`. La autorización quedó
vinculada al paquete y al recibo.

## F3 19.0.25.10.0 en main con CI aprobado — 2026-11-19

El [PR #123](https://github.com/amonpxh/mc_rov/pull/123) se integró con
squash autorizado en `6fb8ed0`, con el árbol del HEAD revisado `6aee6bd`.
La entrega cambia manifiesto, changelog y registro de versionado. Su base
de producto es `5d3d169`. Los cinco controles del PR quedaron aprobados
después de autorizar sus ejecuciones de Actions.

[CI de main](https://github.com/amonpxh/mc_rov/actions/runs/44603829132)
confirmó 1.722 casos nativos con cero fallos ni errores, siete casos de
navegador, 119 HOOT, tres recorridos operativos de F3 y seis carreras F3.
También pasaron formato, Gitleaks y versionado. El bot preparó
`v19.0.25.10.0` como release borrador apuntando a `6fb8ed0`. Publicación,
despliegue y activación real pendientes.

## F3 integrado en main con CI aprobado — 2026-11-19

Paulo aprobó F3 y eligió Supervisor con escritura en Inventario para
acreditar despacho o retiro. La rama `feature/kpi-customer-commitments`
parte del main `c8a86b4`. El diseño y el plan documentan el alcance.

La rama captura promesas y cambios desde Venta o Reparación y constancias
desde transferencias validadas. En una salida conjunta pueden vincularse
varias visitas con series distintas. El cálculo conserva la fecha original,
concilia parciales, identifica evidencia indeterminada y presenta dos
poblaciones en el tablero. Revisados permisos y protección del historial.
Las modificaciones de adjuntos binarios se detectan con su checksum
nativo. En enlaces se conserva la huella de la URL registrada.

El [PR #128](https://github.com/amonpxh/mc_rov/pull/128) se integró por
squash autorizado en `5d3d169`. El árbol coincide con el HEAD aprobado
`dd32304`. [CI de Odoo en main](https://github.com/amonpxh/mc_rov/actions/runs/44592980349)
confirmó por artefacto 1.722 casos nativos sin fallos ni errores, incluidos
los 25 de F3 por nombre, siete casos de navegador y 119 HOOT, incluidos
los dos nuevos. Pasaron 221 pruebas unitarias puras, formato, título,
Gitleaks y versionado.

En una copia aislada de la BD y filestore de CI pasaron seis carreras con dos
conexiones, desde promesas simultáneas hasta corrección frente a invalidación
y rollback de constancia. El historial y los autores se comprobaron desde una
tercera conexión. El QA automatizado validó tres recorridos, historial como
Taller, constancia como Supervisor y tablero F3 en móvil. Las operaciones
se registraron mediante los asistentes nativos en servidor. El artefacto
final confirma que las tablas protegidas del origen de CI quedaron intactas.

En los intentos previos se corrigieron los assets ausentes en la copia y la
sincronización del ensayo de rollback. Sus copias de CI quedaron bloqueadas.
El grupo de Supervisor F3 se define sin miembros. El bot aprobó 38 pruebas
de versionado y actualizó el [PR #123](https://github.com/amonpxh/mc_rov/pull/123)
con la propuesta `19.0.25.10.0`.

## F2: bot de entregas alineado en main — 2026-11-19

El PR #127 se integró por squash en `c8a86b4`. El árbol integrado coincide
con el HEAD aprobado `c0cab49`. El manifiesto, el registro del bot y el
changelog coinciden en 19.0.25.9.0. La base de cálculo de la entrega sigue
siendo `5b24746`, el commit de producto instalado en producción.

CI de main aprobado. Odoo (44530303016) confirmó por artefacto 1697
contratos nativos con cero fallos y errores, siete casos de navegador y
117 HOOT. Formato (44530303106) y Gitleaks (44530302900) también pasaron.
El workflow de versionado (44533088265) aprobó 38 casos y su paso
«Proponer entrega autorizable» confirmó «Sin cambios de producto
pendientes de entrega». Se conservó la huella del paquete de audio al
cambiar la descarga de CI al archivo histórico de Ubuntu.

El merge fue de metadatos y CI. La instalación de F2 del 19 de noviembre
permanece en `5b24746`.

## F2: regresión integral y revisión visual aprobadas — 2026-11-18

La recuperación del lote ZzUxBd confirmó 1697/1697 contratos nativos con
cero fallos y errores, siete casos de navegador y 117 pruebas HOOT. Se
verificaron las 1697 identidades por clase y método, sin omisiones ni
duplicados, y las huellas del paquete y la evidencia recuperada. La prueba
anterior de interfaz y captura acreditó también diez carreras de concurrencia.

STAGING conservó archivos y PID. La copia quedó bloqueada, su PostgreSQL
detenido y la clave F2 revocada. La recuperación obtuvo el resultado existente
sin repetir el lote. Recibo en
Code/.tmp/kpi-detentions-browser/verified-result.json.

Se revisaron las capturas de Detenciones en escritorio y móvil con empresa
ficticia. La revisión cubrió el estado sin registros y el ajuste al ancho. HOOT
cubrió también datos de ejemplo, el filtro de proceso y el estado sin permiso.
El candidato queda validado en la rama. Publicación, integración e instalación
son pasos posteriores con alcance propio.

## F2: navegador aprobado y regresión pendiente de recuperar — 2026-11-18

El lote de navegador arrancó una vez. Confirmó siete casos de Chrome y 117
HOOT. La última consulta válida confirmó que comenzó la regresión integral.
La siguiente consulta se bloqueó por falta de créditos de revisión automática.
Tras recuperarse la revisión, el acceso ya había caducado (16:49:11 UTC) y
SSH rechazó la clave. El resultado integral, el cierre del clúster y la retirada
de la entrada caducada quedan sin confirmar.

Recuperador local validado con CheckOnly y sintaxis Python:
Code/.tmp/staging-detentions-browser-recover.ps1. Usa una autenticación inicial
del usuario, obtiene solo el resultado del mismo lote y retira su entrada exacta
de authorized_keys. Conserva respuesta y log locales en temporary-access.
No relanza pruebas ni reabre la copia. Al recuperar la evidencia, verificar la
regresión por descubrimiento y resultado, conservación de STAGING y cierre.

## F2: GREEN nativo y concurrencia aprobados — 2026-11-18

El paquete de interfaz ejecutó 69 contratos con cero fallos y diez carreras
aprobadas. La copia wDAJVq quedó bloqueada y su PostgreSQL detenido. STAGING
conservó archivos y PID. Clave revocada. Evidencia verificada y sellada en
Code/.tmp/kpi-detentions-interface-green/verified-result.json.

Se preparó un solo lote siguiente, Code/.tmp/kpi-detentions-browser, para
siete HttpCase, 117 HOOT y regresión integral de 1697 contratos nativos
descubiertos por clase y método. El archivo de producto conserva todos los
bytes aprobados. Solo se añadieron dos casos al archivo de pruebas de navegador,
para escritorio y móvil. Herramientas recuperadas con las huellas fijadas
en CI. Odoo y Chrome se ejecutarán dentro de una red privada con loopback.
La suite integral usa la misma copia aislada sin HTTP. CheckOnly, linter,
sintaxis del runner, inventario estático de casos y 194 pruebas puras aprobados.

Activador Code/.tmp/staging-detentions-browser-access.ps1 y cliente
staging-detentions-browser-access-run.ps1. Pendiente activación del lote,
ejecución de navegador, HOOT, regresión integral y revisión visual. Mantener
separados los alcances posteriores de publicación e instalación.

## F2: RED 69 confirmado e interfaz implementada localmente — 2026-11-18

El RED nativo ejecutó 69 casos exactos: 24 ausencias esperadas de interfaz y
consulta, 45 controles verdes y cero errores. La copia I63KP8 quedó bloqueada,
su PostgreSQL se detuvo y STAGING conservó archivos y PID. Acceso revocado.
El preparador GREEN verificó el mismo log y registró su huella.

Candidato local con pestaña Detenciones en Reparación y Fabricación, asistentes
de inicio y reanudación, historial escapado y consulta agregada para el tablero.
El tablero aplica el permiso de equipo, las reglas de origen y empresa, el corte
actual para la cartera y fechas civiles de Santiago para la duración. Los
intervalos simultáneos se deduplican en el total por orden. Las ACL nuevas se
limitan a dos modelos transitorios. Los 69 contratos se registraron en la suite
nativa de la rama y se añadieron dos casos HOOT de tablero.

194 pruebas puras aprobadas. Linter, sintaxis JS/XML/Bash, huellas del paquete,
check local del activador y preservación de los contratos exactos verificados.
Paquete GREEN en Code/.tmp/kpi-detentions-interface-green. Para validar en otra
copia privada requiere el activador staging-detentions-interface-green-access.ps1
y luego el cliente staging-detentions-interface-green-access-run.ps1. Este lote
exige los mismos 69 contratos y diez carreras. Activación, GREEN nativo, HOOT,
regresión integral y QA visual pendientes. Sin instalación operativa.

## F2: captura GREEN 45+10 verificada; RED de interfaz/KPI preparado — 2026-11-18

Lote events-green ejecutado autónomamente: mismos45contratos, cero fallos/errores,
y diez carreras exactas aprobados. Incluye primer inicio frente a cierre/cancelación
directos por stock con instantáneas inicialmente vacías; no quedan intervalos
abiertos sobre órdenes cerradas en esos escenarios. Los dos RED de movimientos
anteriores ahora pasan sin cambiar aserciones. STAGING conservó archivos/PID.
Copia mc_rov_detention_races_4c7uIO bloqueada, PostgreSQL privado detenido, en
/var/tmp/mc-rov-detention-races-4c7uIO. Acceso revocado; no reabrir ni repetir.
Recibo Code/.tmp/kpi-detentions-events-green/verified-result.json vincula respuesta,
log, archivo fuente y revocación por SHA. No se instaló producto en entornos operativos.

Se continuó con el siguiente incremento autorizado: tests/test_detention_presentation.py
(doce contratos de asistentes, origen/empresa, historia, contexto y HTML) y
 tests/test_detention_kpi_service.py (doce de permisos, tiempos, solapes, cobertura,
filtros y entrega al tablero). Todavía NO hay implementación de esos componentes.
Los 24 tests comprueban primero el componente ausente con motivo específico;
después ejercitarán cada contrato real. Nombres fijados: mc.rov.detention.wizard,
mc.rov.detention.kpi y parámetro opcional detention_filters del tablero.

Nuevo paquete Code/.tmp/kpi-detentions-interface-red conserva byte a byte la fuente
y los45casos GREEN, agrega24 y no repite carreras con producto idéntico. Exige69
casos exactos:24aserciones de componentes ausentes,45controles verdes,0errores.
Verificador comprueba identidad/motivo por componente y rechaza otros errores.
194pruebaspuras, Black/pylint, revisión focalizada, SHA/LF/Base64/AST/Bash,
PowerShell y CheckOnly aprobados. No acredita RED nativo todavía.

Activador .tmp/staging-detentions-interface-red-access.ps1 y cliente
.tmp/staging-detentions-interface-red-access-run.ps1; acceso aún no activado, sin
clave generada ni SSH de este paquete. Precisa activación inicial; luego ejecución,
validación y revocación autónomas. No reutiliza claves revocadas ni copias cerradas.
Después del RED: implementar asistentes/historia/consulta F2, sección visual del
tablero, controles de navegador, regresión integral y QA visual. Sin publicar,
integrar, instalar operativamente o activar políticas reales. F2 no entregado aún.

## F2: dos fallos de movimientos reproducidos; GREEN 45+10 preparado — 2026-11-18

Sondeo ejecutado autónomamente: 45 casos exactos, 43 verdes, dos fallos de cierre
concretos y cero errores. Fallaron únicamente test_direct_finished_move_cancellation_
closes_detention y test_direct_stock_completion_closes_detention por ended_at
pendiente. Botón normal, taller, parcial, asistente pendiente, listo para cerrar,
rollback y los 35 controles anteriores aprobaron. El sondeo confirmado NO es un
GREEN del producto. Recibo Code/.tmp/kpi-detentions-events-probe/
verified-characterization.json vincula log/respuesta y revocación por SHA.

STAGING conservó huellas y PID; copia mc_rov_detention_races_voeiqi bloqueada y
PostgreSQL privado detenido, en /var/tmp/mc-rov-detention-races-voeiqi. No reabrir.
Acceso del sondeo revocado. No se reutiliza la clave consumida.

Corrección local observando stock.move._action_done/_action_cancel: conserva
acciones/retornos nativos; bloquea las producciones seguidas y reconcilia únicamente
estados done/cancel. Los movimientos intermedios conservan intervalos abiertos.
No consulta permisos MRP por movimientos sin historial F2. Se mantienen identidad,
actor, empresa, fechas originales y controles de acceso existentes. Los dos RED
nativos son evidencia previa de la corrección; no se cambiaron sus aserciones.

GREEN preparado en Code/.tmp/kpi-detentions-events-green. Los mismos 45 contratos
ahora deben pasar sin fallos; ocho carreras previas se repiten por cambio de producto
y se agregan dos MRP: primer inicio frente a cierre directo de stock y primer inicio
frente a cancelación directa, ambos sin historial al arrancar. Las conexiones con
instantáneas inicialmente vacías y sus reintentos deben demostrar la serialización;
todavía no está acreditada para esos dos escenarios nuevos.

190 pruebas puras, linter/formato y revisión focalizada aprobados. Verificados
hashes/LF/Base64/AST/Bash, PowerShell y CheckOnly. El archivo de producto cambiado
es únicamente models/detention_capture.py; tests del sondeo se conservan byte a byte.
Activador .tmp/staging-detentions-events-green-access.ps1 y cliente
.tmp/staging-detentions-events-green-access-run.ps1. No hay clave generada ni SSH
GREEN todavía. Precisa activación inicial; luego ejecución/verificación/revocación
autónomas en nueva copia. Sin instalación/reinicio operativo, publicación o merge.
Interfaz, agregado F2, regresión integral y QA visual siguen pendientes después de
este GREEN. No declarar entregado el F2 completo.

## F2: sondeo de finalización MRP preparado — 2026-11-18

Paulo autorizó continuar finalización normal/movimientos, después interfaz y tablero.
Producto v3 no modificado: source.tar idéntico al lote 35+8 aprobado. Nuevo sondeo
Code/.tmp/kpi-detentions-events-probe conserva 35 casos y agrega diez contratos:
fixtures nativas de finalización/aviso de restante, botón, taller, asistente pendiente,
listo para cerrar, parcial, cancelación por movimiento, cierre directo de stock y
rollback. Fixtures contrastadas con pruebas nativas existentes de Fabricación.

Caracterización exacta de 45, no un RED con cantidad de fallos inventada. Solo cinco
identidades de cierre pueden fallar y únicamente por ended_at ausente con mensaje
específico. Otros casos, errores o regresiones invalidan el sondeo. Cero fallos
nuevos también es válido. El resumen nativo ERROR odoo.tests.result solo se admite
si coincide con población45, fallos identificados y cero errores; cualquier otro
ERROR/CRITICAL se rechaza. Este detalle fue hallazgo de revisión, reproducido y
corregido con prueba local RED→GREEN. No se declara producto GREEN por normalizar
un resultado de caracterización. Las ocho carreras aprobadas se conservan por su
recibo y fuente, no se repiten mientras no cambie el producto.

188 pruebas puras, Black/pylint, integridad SHA/LF/Base64/AST/Bash, PowerShell y
CheckOnly aprobados. Revisión focalizada sin otros hallazgos materiales. No se
escribieron todavía nuevas guardas de producto ni interfaz antes de este sondeo.
Activador nuevo .tmp/staging-detentions-events-access.ps1 y cliente
.tmp/staging-detentions-events-access-run.ps1. Dos horas, un intento, comandos
forzados y hashes; no amplía ni reutiliza las claves v3 revocadas. No hay clave
nueva generada ni SSH de este sondeo aún. Solo nueva copia/PG privado, nunca
instalación o reinicio de STAGING/producción ni reapertura de copias cerradas.

Siguiente: activación del usuario, ejecución/recogida autónoma y revocación; según
resultado corregir cierres conservando los mismos contratos. Después asistentes
nativos en órdenes, historial autorizado y consulta/agregado F2 en tablero, con
pruebas de permisos, regresión y QA visual. Sin publicación, merge ni despliegue.

## F2: v3 nativo y ocho carreras aprobados; acceso revocado — 2026-11-18

Lote v3 ejecutado autónomamente con la activación del usuario, sin otra contraseña.
Verificación offline del mismo intento: 35 casos exactos, cero fallos/errores y
sin ERROR/CRITICAL; ocho carreras exactas con conexiones iniciales independientes.
Reparación y Fabricación: inicio duplicado, fin duplicado, inicio/cancelación y
rollback/inicio. Ambos rollback acreditan espera real con pg_blocking_pids antes
de liberar la transacción. La corrección de cancelación MRP pasó la misma aserción
que fallaba en v2; no se relajaron controles.

STAGING conservó huellas de archivos y PID. Copia mc_rov_detention_races_h9Vvqt
bloqueada y PostgreSQL propio detenido, conservados en
/var/tmp/mc-rov-detention-races-h9Vvqt. No reabrir ni repetir por rutina.
Recibo local Code/.tmp/kpi-detentions-races-v3/verified-result.json vincula respuesta,
log, paquete congelado y revocación por SHA. F2_ACCESS_REVOKED=True confirmado;
la clave v3 ya no concede acceso. Las copias fallidas anteriores siguen cerradas.

Producto candidato 19.0.25.9.0 solo probado en copias privadas, sin instalar ni
reiniciar STAGING/producción, publicar, integrar o activar políticas/cuentas reales.
La captura focalizada y estas ocho carreras están verificadas; F2 completo todavía
no está entregado. Siguiente: cubrir finalización normal MRP y cierres directos por
movimientos; luego asistentes/vistas y agregado del tablero, permisos/regresión
integral y QA visual conforme al alcance. No ampliar la credencial ya revocada.

## F2: carrera MRP reprodujo fallo real; corrección v3 preparada — 2026-11-18

V2 ejecutado autónomamente. Los 35 controles nativos y seis carreras aprobaron:
las cuatro de Reparación y los duplicados de inicio/fin de Fabricación. La carrera
MRP inicio/cancelación falló en inspect: orden cancelada con intervalo sin cierre
(ended_at/end_kind). No afirmar ocho carreras aprobadas. Root cause contrastada:
Odoo calcula state desde movimientos y _action_cancel no garantiza write(state).
El historial F2 solo observaba ese write y omitía el evento nativo real.

Copia mc_rov_detention_races_GPyAYx bloqueada y PostgreSQL privado detenido,
conservada en /var/tmp/mc-rov-detention-races-GPyAYx. Evidencia local vinculada por
SHA en Code/.tmp/kpi-detentions-races-v2/failed-attempt-receipt.json. Acceso v2
revocado con F2_ACCESS_REVOKED=True. No reabrir/repetir. La comparación final de
fuentes no se alcanzó; no atribuirle esa garantía al intento fallido.

Corrección mínima local: ManufacturingDetentionCapture._action_cancel bloquea
antes del evento nativo, conserva su retorno y reconcilia solo estado final done/
cancel. Mismo actor y transacción; sin stock artificial, permisos, commits ni
cierre manual. Prueba local RED→GREEN y 182 pruebas puras aprobadas; linter y
revisión focalizada sin hallazgos materiales. No acredita aún GREEN nativo ni
otros caminos de finalización MRP por movimientos: siguen pendientes antes de
entregar F2 completo.

V3 separado: Code/.tmp/kpi-detentions-races-v3, activador
.tmp/staging-detentions-access-v3.ps1 y cliente
.tmp/staging-detentions-access-run-v3.ps1. Cambia exactamente un archivo de producto
respecto a GREEN24: models/detention_capture.py. Conserva los mismos 35 contratos,
ocho escenarios y todas sus aserciones. Archivo fuente congelado, hashes, LF,
Base64/AST/Bash y CheckOnly aprobados; sin claves generadas o SSH v3 aún.
Siguiente: nueva activación del usuario, run-f2/status-f2 autónomos, verificar y
revocar. No reutilizar claves consumidas ni ampliar acceso a otro paquete.
Sin publicación, merge, instalación operativa o activación real del F2.

## F2: lote autónomo detenido por auxiliar; v2 preparado — 2026-11-18

La activación y ejecución autónoma funcionaron sin nueva contraseña. El lote nativo
pasó 35 casos exactos; dos carreras de Reparación aprobaron (inicio duplicado y fin
duplicado). La tercera falló por AttributeError: el auxiliar llamó action_cancel en
repair.order. Los contratos nativos existentes confirman action_repair_cancel;
no es evidencia de un fallo del producto F2. No afirmar ocho carreras aprobadas.

Copia mc_rov_detention_races_g5bpmn bloqueada, PostgreSQL privado detenido y evidencia
conservada en /var/tmp/mc-rov-detention-races-g5bpmn. La comparación final de fuentes
no se alcanzó: no atribuirle esa garantía a este intento. El acceso fue revocado
con F2_ACCESS_REVOKED=True. No repetirlo ni reabrir esta copia. Recibo local
Code/.tmp/kpi-detentions-races/failed-attempt-receipt.json vincula el log por SHA.

Corrección SOLO del auxiliar: cancel_source delega Reparación a action_repair_cancel
y Fabricación a action_cancel. Prueba de regresión local RED observado y GREEN;
181 pruebas puras, linter y revisión focalizada aprobados. No cambió producto,
source.tar, los 35 contratos ni la población de ocho carreras.

Paquete separado Code/.tmp/kpi-detentions-races-v2; activador
.tmp/staging-detentions-access-v2.ps1 y cliente
.tmp/staging-detentions-access-run-v2.ps1. CheckOnly y Bash aprobados. Todavía no
generó claves ni conectó por SSH. Precisa una nueva activación del usuario porque
la clave anterior estaba consumida, ligada a las huellas anteriores y ya revocada.
Después run-f2/status-f2 autónomos, validar 35+8, conservar evidencia y revocar.
No publicar, integrar, instalar operativamente ni activar políticas F2.

## F2: lote autónomo iniciado — 2026-11-18

Usuario activó acceso temporal, caducidad 2026-11-18 14:10:35 UTC. status-f2
confirmó intento no consumido y run-f2 inició una única ejecución. No se solicitó
contraseña adicional. Primera consulta: preflight y baseline aprobados; creando/
restaurando copia privada. No afirmar resultados de pruebas todavía.

La evidencia se recoge mediante .tmp/staging-detentions-access-run.ps1 status-f2.
Después de terminar: verificar log exacto35, ocho carreras y marcadores de
conservación/cierre; guardar resultado y revocar con revoke-f2. Ante fallo no
repetir run-f2 ni ampliar acceso. No hubo instalación o reinicio operativo.

## F2: concurrencia y acceso temporal preparados — 2026-11-17

Usuario autorizó expresamente preparar el lote y acceso para ejecución autónoma.
Paquete local Code/.tmp/kpi-detentions-races, activador
.tmp/staging-detentions-access.ps1 y cliente .tmp/staging-detentions-access-run.ps1.
Conserva source.tar idéntico al GREEN24 y la matriz nativa de 35 casos. Nueva copia
STAGING2.0→candidato9.0 en PostgreSQL privado; ocho carreras en Reparación y
Fabricación: inicio duplicado, fin duplicado, inicio/cancelación nativa y rollback/
inicio. Dos conexiones iniciales distintas, reintentos completos acotados y espera
real acreditada por pg_blocking_pids antes del rollback. Log de Odoo propio; nunca
hereda el logfile operativo. Conflictos SQL tipados del worker se conservan como
WARNING con SQLSTATE; cualquier otro error sigue invalidando el lote.

Acceso preparado, NO ACTIVADO: clave nueva creada solo desde el terminal del
usuario, carpeta con ACL privada; comando forzado admite exclusivamente run-f2,
status-f2 y revoke-f2. Un intento, hashes de cada archivo congelado, sin consola,
túneles o subida libre. Caduca a las dos horas según reloj remoto. Supervisor
independiente conserva evidencia y cleanup si se desconecta SSH; revocación retira
solo la línea exacta de esta clave. El activador no ejecuta las pruebas.

180 pruebas puras, linter/formato, SHA/LF/Base64/AST/Bash, sintaxis PowerShell y
CheckOnly aprobados. Revisión focalizada sin bloqueos después de corregir logfile
y prueba de espera del rollback. No hay claves generadas ni SSH de este lote aún.
Siguiente: usuario ejecuta una vez el activador; después el agente usa el cliente
con BatchMode/IdentitiesOnly para run-f2 y status-f2, verifica 35+8 y conservación/
bloqueo/parada; recoge evidencia y revoca. Si falla, no repetir: el intento queda
consumido y se diagnostica. No ampliar este acceso a otros paquetes o entornos.
Sin publicación, merge, instalación operativa ni activación real del F2.

## F2: matriz nativa de 35 casos aprobada; acceso autónomo pendiente — 2026-11-17

Intento 8dd1535164994b7498b8718d5fbe627b: 35 casos exactos, cero fallos y errores,
sin ERROR/CRITICAL, verificados contra expected.json y log del mismo intento.
Incluye captura24, control RPC y diez fronteras de acceso/empresa/identidad.
STAGING conserva archivos y PID; copia mc_rov_detention_boundaries_8wQKcL
bloqueada y PostgreSQL privado detenido. Conservada en
/var/tmp/mc-rov-detention-boundaries-8wQKcL; no reabrir ni repetir por rutina.

El usuario reiteró que quiere ejecución autónoma sin introducir SSH para cada
prueba. El acceso temporal de producción fue revocado y estaba vinculado a su
paquete: no se reutiliza ni amplía. Faltó preparar el equivalente para F2.
Antes de pedir otra ejecución manual, preparar un lote concreto de siguientes
pruebas y acceso temporal restringido a sus paquetes revisados, con caducidad,
consulta de estado y revocación. La activación autenticada inicial corresponde
al terminal del usuario; no hay acceso F2 autónomo habilitado todavía.

Siguiente trabajo técnico: concurrencia sobre candidato congelado, después
presentación y tablero F2, regresión integral y QA visual. Los 35 casos no
acreditan el F2 completo. Sin publicación, merge, instalación operativa ni
activación real de esta función.

## F2: sondeo RPC positivo; matriz de 35 casos preparada — 2026-11-17

El intento c9c776a9b3334e70a1da9edce373665a ejecutó exactamente los 25 casos:
24 contratos anteriores y el caso de defaults RPC, todos verdes, cero errores
ni ERROR/CRITICAL. La sospecha de cierre falso NO se reprodujo. El ejecutor RED
original no quedó confirmado porque exigía un fallo; no se cambia su resultado
ni el producto para forzarlo. Se conserva como control positivo adicional.
Copia mc_rov_detention_rpc_red_WI6T33 bloqueada y PostgreSQL privado detenido,
en /var/tmp/mc-rov-detention-rpc-red-WI6T33. No reabrir. La comparación final de
huellas de STAGING no se alcanzó porque el verificador anterior abortó antes;
no atribuirle esa garantía a este intento.

Preparado .tmp/staging-detentions-boundaries.ps1 y paquete nuevo
.tmp/kpi-detentions-boundaries: exige 35 casos verdes (24 originales, RPC y diez
fronteras nuevas de acceso efectivo, empresa e identidad), sin errores. Conserva
source.tar idéntico al GREEN24 y carga solo pruebas nuevas en otra copia privada.
STAGING sigue siendo fuente de datos 19.0.25.2.0; actualiza solo esa copia al
candidato 19.0.25.9.0. No modifica ni reinicia STAGING o producción, no reabre QA.

170 pruebas puras aprobadas, incluida ampliación explícita del verificador a 35;
el CLI GREEN24 conserva su población fija. Black y pylint-odoo aprobados;
huellas, LF, transporte Base64, AST y CheckOnly sin SSH aprobados. Revisión
independiente focalizada sin hallazgos materiales; no acredita ejecución Odoo.
Matriz nativa de 35 pendiente. Después: concurrencia, presentación/tablero F2,
regresión integral y QA visual. Sin publicación, integración ni despliegue F2.

## F2: captura24GREEN confirmada; sondeo RPC25 preparado — 2026-11-17

GREEN real verificado contra response78e4f2c135be4af187ff0211c7b6efd4 y su log:
24casos ejecutados,0fallos,0errores,sinERROR/CRITICAL. Archivos yPID de STAGING
sin cambios; copia mc_rov_detention_green_jQxV13 bloqueada y PostgreSQL propio
detenido, preservados en /var/tmp/mc-rov-detention-green-jQxV13. No reabrir.
Esto acredita el incremento focalizado de captura; no la matriz completa ni UI.

Siguiente sondeo preparado .tmp/kpi-detentions-rpc-red y
.tmp/staging-detentions-rpc-red.ps1. Usa source.tar IDÉNTICO al GREEN24, sin
cambiar producto; conserva24contratos originales y agrega1caso adversarial.
TestDetentionRPCDefaults reutiliza5helpers, NO hereda ni duplica los24métodos.
Tags detention_capture,detention_rpc_defaults; descubrimiento exacto25. Exige
un único fallo con motivo «El contexto del cliente no puede cerrar un inicio F2»
y24controles anteriores verdes,0errores. Si no se reproduce, no forzar el fallo:
leer ese intento y revisar comportamiento nativo antes de decidir corrección.

Riesgo sigue inferido, no confirmado todavía: _ledger hereda contexto y ORM puede
aplicar default_ended_at/closed_by/end_kind. NO hay saneamiento implementado aún.
Producto real no tiene F2 instalado ni UI/publicación. No afirmar seguridad
integral ni pasar a entrega antes de probar y resolver esta frontera.

166pruebas puras aprobadas; verificadorRPC5casos después de RED observado.
Formato/linter y hashes/LF/Base64/AST/Bash/CheckOnly aprobados. Revisión focalizada
sin bloqueos para sondeo, no acredita reproducción. Usuario recibió comando;
ejecución RPC nativa pendiente. Infraestructura privada conserva y detiene copia
nueva, sin actualizaciones/reinicios de STAGING,producción oQAprevias.

## F2: RED nativo confirmado; captura GREEN preparada — 2026-11-17

RED real confirmado24/24:20ausencias esperadas y4controles nativos verdes,
cero errores. Verificado contra log/expected.json del intento
25e4c2ef77054d798af450400ad1e7e5. STAGING archivos yPID sin cambios; copia
mc_rov_detention_red_eFHXHu bloqueada y PostgreSQL propio detenido, conservada
en /var/tmp/mc-rov-detention-red-eFHXHu. No reabrirla ni reutilizarla.

Candidato local19.0.25.9.0: historial privado mc.rov.detention.interval sinACL
general, capacidad Python de identidad no falsificable por contexto RPC,
mc.rov.detention.service con autorización nativa del origen yempresa activa.
Inicio: causa/empleado/actor/fecha; fin idempotente conserva inicio yautor.
Cancelación/cierre real finaliza intervalos como source_closed, no reanudación.
Protege empresa de origen con evidencia y detecta incoherencia al leer/cerrar.
Responsable usa identidad pública de empleado; no se confunde con usuarioactor.
Sin nuevos roles, cuentas, datos históricos, actividades ni cambios de stock.
La captura, interfaz y tablero NO están instalados ni publicados. Guardas de
empresa y carreras ampliadas todavía deben verificarse nativamente.

161pruebas puras locales, Black24.10/pylint-odoo9.0.5 aprobados. Revisión
independiente del backend y paquete sin bloqueos materiales. Paquete GREEN
Code/.tmp/kpi-detentions-green, wrapper .tmp/staging-detentions-green.ps1.
Basearchivof67/8.0 con exactamente5overlays:3modelos nuevos,2imports enmodelsinit
ymanifest8->9.0, ningún otro campo del manifiesto. SHA de5archivos y8payloads
verificados, LF/Base64/AST/Bash/CheckOnly aprobados. El recibo lee las huellas
del archivo congelado, no vuelve a leer el checkout para describir el paquete.

Misma infraestructura de copia privada probada enRED; datosSTAGING2.0 y candidato9
solo en copia nueva. Usuario recibió comandoGREEN; ejecución nativa pendiente.
Exige24casos0fallos0errores y logsinERROR/CRITICAL. Ante fallo, preservar y
diagnosticar. Después ampliar matriz de permisos/empresa yconcurrencia; luego
asistentes/vistas/tablero. Nada de merge, despliegue oactivación real todavía.

Frontera nueva preparada para la matriz posterior (no incluida en el paquete
GREEN24 congelado): tests/test_detention_rpc_defaults.py hereda24casos y agrega
default_ended_at/default_closed_by_id/default_end_kind al contexto de start.
Riesgo inferido por lectura: _ledger conserva contexto del cliente y create no
provee explícitamente campos de cierre; default_get podría dar por cerrado un
inicio. No se ha validado el caso nativo ni corregido aún. Antes de declarar
captura segura/completa, reproducir y sanear contexto/campos de cierre, conservando
los controles existentes. El test nuevo aún no se registra en tests/__init__.py.
No usar GREEN24 como aprobación de esta frontera ni cambiar sus artefactos mientras
el usuario ejecuta el paquete ya revisado.

## F2: segundo intento ejecutado; auxiliar nativo corregido — 2026-11-17

Intento ec1ef26c14c54dc3b163a87182909a65 alcanzó 24 casos en copia privada:
20fallos esperados por captura ausente,3controles verdes y1error del auxiliar.
test_native_control_repair_confirmation llamaba action_repair_confirm, inexistente
en el runtime19. El error AttributeError sugirió _action_repair_confirm privado;
fuente oficial Odoo19 confirma action_validate como ruta pública de confirmación.
Corregido solo _order() del auxiliar para usar action_validate. Mismos24casos y
mismas aserciones; no bajar controles ni modificar producto para obtener RED.

Se verificaron en ese intento initdb/pg_ctl,restore,upgrade aislado f67/8.0 y
ejecución Odoo sobre socket privado. La copia mc_rov_detention_red_ggcXCN quedó
bloqueada y su PostgreSQL parado. No se reabre ni reutiliza. Datos/evidencia en
/var/tmp/mc-rov-detention-red-ggcXCN; evidencia local conservada en
Code/.tmp/kpi-detentions-red-failed-ec1ef26. No se actualizó ni reinició STAGING.
La comprobación SHA final del origen no se alcanzó porque el verificador rechazó
el error nativo; no afirmar RED confirmado ni comparación final completa.

Nuevo paquete .tmp/kpi-detentions-red y .tmp/staging-detentions-red.ps1, únicos
bytes de payload cambiados: test_detention_capture.py; expected.json conserva
las24identidades.148pruebas puras aprobadas y CheckOnly sinSSH. Siguiente:
otro intento sobre copia NUEVA para exigir20ausencias+4controles y0errores.
Captura real F2/ORM/UI aún no implementada, ni publicada ni instalada.

## F2: motor probado y RED nativo preparado — 2026-11-17

Paulo acordó Taller/Supervisor registran inicio/fin según acceso a orden. Rama
feature/kpi-detentions en worktree nativo kpi-detentions/kpi-dashboard desde f67f997.
Motor puro43casos, verificador8 y guarda3; con94previos suman148/148 pruebas puras.
Black24.10.0/pylint-odoo9.0.5 aprobados y revisión independiente sin pendientes.
Captura ORM, interfaz y tablero F2 todavía NO implementados.24contratos nativos
(20ausencias+4controles) se cargan solo en la copia de pruebas; no están registrados
en tests/__init__.py aún. Las ausencias no acreditan permisos ni captura correctos.

Primerintento5eeb11d95be24be1a6ccbee6ffca8a2f abortó antes de crear la copia.
DiagnósticoREADONLYa11f171b1dea48dbae8ad553063dd104: STAGINGactivoPID2552544,
BD/manifest19.0.25.2.0,PostgreSQL160015,168archivos y28diferencias respecto f67.
No actualizar STAGING por rutina; no está alineado con producción. Evidencia
preservada en Code/.tmp/kpi-detentions-red-failed-5eeb11.

Paqueteactual Code/.tmp/kpi-detentions-red y .tmp/staging-detentions-red.ps1:
datosSTAGING2.0 y código fijof67/8.0. Actualiza solo copia en PostgreSQL privado
del mismo major, socketpropio, sinred/TCP/HTTP/cron. Conserva respaldo y copia,
bloquea conexiones y detiene el PG privado; no reinicia servicios operativos.
SellaSHAreales antes/después incluidos28paths diagnosticados. No hay SHA del
diagnóstico previo para esos28: acredita conservación desde inicio del intento.
CheckOnly/Bash/AST/Base64/LF/hashes aprobados; local-review.json fija paquete.
Usuario recibió comandoactualizado; RED real pendiente. Ante fallo diagnosticar.
Siguiente tras RED: captura autorizada, matriz de permisos, vistas/tablero y
concurrencia/regresión/QA. Sin publicar, integrar ni instalar F2 todavía.

Último despliegue de producción verificado17nov:19.0.25.8.0/f67f997,PID2887244,
362tablas/8adjuntos conservados, servicioactivo y sondaHTTP aprobada. Respaldo
/var/backups/mc-rov-prod-kpi-dashboard-yeEeBG. Accesotemporalrevocado; no activación
de políticas ni cuentas reales. Recibo: Code/.tmp/prod-kpi-dashboard/production-result.json.

## F4/F5/Q4: entrega en PR124, sin integrar ni desplegar — 2026-11-13

Rama feature/kpi-volume-pareto, checkout kpi-dashboard. Producto preparado como
19.0.25.8.0. Base integral aprobada b64cbb2; HEAD actual y controles en PR https://github.com/amonpxh/mc_rov/pull/124.
Usuario autorizó implementación y publicación del borrador, no merge ni instalación.

Implementados primer cierre técnico por visita, unidades/hitos serializados,
diseño sellado y parciales, liberación explícita Supervisor/FEN, salida/devolución/
desmontaje, observaciones y enmiendas auditadas, Pareto, filtros y navegación.
Secciones Producción/Hallazgos con cobertura explícita y saldos al corte.
Cliente histórico de fabricación define cohorte de saldos; se reproduce íntegra
su historia, incluso invalidaciones o reversos sin cliente propio. No backfill.

Revisión independiente completa detectó cuatro fronteras: autorización de cada
fuente, saldos por cliente, fabricación sin captura/serie y hallazgos sin diseño.
Contratos publicados5ed86b7 reprodujeron siete fallos y un fixture incompleto.
8208805 pasó67/68; quedó RED real de cobertura de observaciones sin diseño.
b64cbb2 lo corrige; segunda lectura independiente confirma los cuatro resueltos.
División batch conserva originales por ID; hijos ambiguos permanecen desconocidos.

Evidencia b64cbb2/43425274405:1626 nativos exactos,68 focalizados,
115HOOT,5HttpCase y siete carreras independientes aprobados; origen intacto.
Capturas pobladas1440x1000 y390x844 revisadas sin desbordes. Local:94 pruebas
puras y pre-commit completo aprobados.

Revisión puntual adicional detectó reutilización de FEN tras reabrir/reconfirmar
el mismo protocolo.0e78078/43427345235 reprodujo1fallo/69;2794ecf lo bloquea.
Contrato adicional de intento histórico reprodujo1fallo/70 en43427709481:
el adaptador recapturaba un intento ya confirmado por el servicio nativo.
Corrección: captura KPI solo en transición pending→confirmed, conservando el
intento/PDF previos; para liberar tras reapertura exige otro intento formal.
Producto final exige1628 métodos nativos por nombre,70 focalizados,115HOOT,
5HttpCase y siete carreras. Resultado volátil del HEAD final: consultar checks
y recibo de CI en el PR; no extrapolar el GREEN de b64cbb2 al guard posterior.

Runbook: docs/runbooks/kpi-production-findings.md. CatálogoF4/F5/Q4 figura parcial
por cobertura prospectiva, sin prometer medición completa del pasado. Quedan las
otras familias acordadas (detenciones, promesas, plazos, retornos, retrabajo y compras).

SIGUIENTE: recoger CI final y capturas, resolver cualquier regresión real, actualizar
el PR con evidencia del HEAD. Solo después solicitar integración concreta autorizada.
Conservar producción y QA cerradas; no activar cuentas, políticas ni automatismos.

## F4/F5/Q4: auditoría de fuentes y revisiones de diseño — 2026-11-12

Auditoría recogida: CI43233553711 sobre9d207a3 terminó aprobado. Recibo READ ONLY
y rollback de11modelos; sin registros individuales ni acciones de negocio. Conserva
1558Odoo,3HttpCase y105HOOT en verde;71pruebas puras locales. Los otros controles
del PR124 también aprobaron. El hook de exportación de fuentes se retira tras recoger
el artefacto; no publicar código Enterprise extraído en el repositorio.
Usuario confirmó que no fabrica prototipos: no crear finalidad por MO ni catálogo.
Diseño propuesto en specs/2026-11-12-kpi-volumen-pareto-design.md; revisión de builder
solo pidió concretar documentos/validador para liberación. Usuario respondió:
solo Ficha de Equipo Nuevo; valida Supervisor. Se mantienen rendimiento/terreno
aprobados y ninguna NC bloqueante pendiente. El diseño incorpora validación
explícita con evidencia y distingue liberación de salida física; no concede roles.
No interpretar esta auditoría como nuevos KPI implementados.

Nueva rama feature/kpi-volume-pareto desde main9116221. Reutiliza el worktree
kpi-dashboard del mismo agente, conservando sus notas; no modifica los otros
checkouts. La creación de worktree nativa no respondió y no registró otro checkout.
Baseline: 67 pruebas puras aprobadas; CI main9116221 aprobó1558+3HttpCase/105HOOT.

Usuario pidió continuar reparaciones terminadas, unidades fabricadas y Pareto.
Aclaró «revisión» como diseño/configuración del modelo; quiere ver todas, una
concreta y por defecto la última. Propuesta técnica a comprobar: última vigente
por modelo/configuración, conservar identidad de cada evento y desconocidos.
No confundirlo con revisiones/ensayos de equipos ni asignar versión actual al pasado.
Los metadatos guardados ya confirman product.template.version, mrp.bom.version y
previous_bom_id. Falta comprobar sus métodos PLM y enlace a fabricación/serie.

Se prepara auditoría READ ONLY en odoo_test a través de CI: solo campos técnicos
y cadenas de métodos de reparación, stock, fabricación, revisión y PLM; no lee
registros de negocio ni ejecuta sus acciones. Rollback obligatorio, fuentes propias
deben proceder del checkout aislado y se exigen implementaciones nativas base.
No cambia producto ni cuenta/captura todavía. El hook es temporal para esta fase.
Cuatro controles locales validan base permitida, READ ONLY, rollback y recibo.

SIGUIENTE: recoger fuentes reales, concretar el diseño F4/F5/Q4 conforme al catálogo
y al filtro por revisiones, después RED/GREEN focalizado. Mantener pruebas por CI;
merge/despliegue/activación tienen alcances separados. No reabrir QA cerrada.

## Tablero KPI: primer incremento integrado en main — 2026-11-12

PR #122 integrado con squash autorizado: https://github.com/amonpxh/mc_rov/pull/122.
Commit main: 911622112b13b83b90f1513d4aa4a83e4bff1984. Su árbol coincide con
el HEAD probado. CI de main 43225080789 aprobó 1.558 Odoo, tres HttpCase y 105
HOOT; los demás checks también pasaron. Rama remota eliminada automáticamente;
worktree local conservado por estas notas de continuidad.
HEAD publicado y validado: 7e5c31cb592d93e59733586779df9740bf51d483.
Base main: 97c934823f680da77be6f4d88bcca592a27b3061. Sin conflictos.

CI 43222166583 aprobó 1.558 casos Odoo con descubrimiento exacto, tres HttpCase
(escritorio, móvil y puente HOOT) y 105 casos HOOT distintos. El recibo local
validated-increment-receipt.json contrasta nombres, resultados y SHA. También
pasan las 67 pruebas puras y los controles de formato, secretos, título y versión.
Las capturas reales del resumen y seguimiento se inspeccionaron en 1440x1000 y
390x844: legibles, sin desborde de página. Son cuentas/empresa ficticias, con
población vacía; los casos poblados, fallo inicial y baja cobertura se verifican
por contratos nativos y HOOT. No representan cifras de producción.

Implementado: entrada Indicadores, cartera administrativa actual, Q1 separado de
reparación/equipo nuevo, seguimiento de seis procesos y las once definiciones.
Q1 conserva órdenes cerradas/archivadas y muestra aprobación y cobertura n/N.
Las demás fichas mantienen sus estados de fuente/captura pendiente: no se declaran
calculadas todas las familias. Sin tablas, ACL nuevas ni activación real.

Pruebas autónomas por CI, sin SSH del asistente ni contraseñas por intento.
Chrome 157.0.8103.78, libasound2t64 1.2.11-1ubuntu0.3 y websocket-client 1.9.0
se cargan en RUNNER_TEMP con SHA-256 fijos; se extraen/leen sin instalar paquetes
del host. LD_LIBRARY_PATH solo para Chrome, PYTHONPATH solo para Odoo de pruebas.
HTTP solo en loopback 8199, base odoo_test, sin cron. Temporales se limpian al salir.

Revisión independiente del producto: corregidas dos observaciones (definiciones
y cobertura explícita). Revisión focalizada del ejecutor y biblioteca temporal:
sin P1/P2. Fallos de preparación diagnosticados y corregidos sin rebajar aserciones:
empresa/ubicaciones nativas, identidad HOOT ficticia, categoría ROV transaccional,
espera de render y firma nativa del selector. Los skips no cuentan como GREEN.

El RED inicial de STAGING fue parcial: 18 ausencias observadas y un error de
fixture. No afirmar RED completo limpio. Se documentó el avance local contra los
18 fallos observados y se comprobaron todos los controles posteriormente en CI.

Límite conocido del entorno de pruebas: la base odoo_test arrastra un bundle de
Worker cuyo archivo no existe; genera avisos/500 de bus en los recorridos. No se
ocultaron ni se tocaron adjuntos de negocio para resolverlos. No impidió el tablero
ni los contratos aprobados; no demuestra un problema equivalente en producción.

SIGUIENTE: continuar F4/F5/Q4 según catálogo: primer cierre por visita, unidades por hito y
observaciones/Pareto, verificando fechas e identidad antes de sumar eventos.
Producción no fue modificada en este incremento; última entrega registrada:
19.0.25.7.0 / 36e0f37. No reabrir copias QA cerradas por rutina.

La integración fue autorizada; no hubo autorización ni ejecución de despliegue.
Esta actualización de continuidad se conserva localmente y no recrea la rama
remota eliminada. El recibo de merge y el PR recogen la evidencia final.

## Tablero KPI: continuación autónoma por CI autorizada — 2026-11-11

Usuario autorizó publicar feature/kpi-dashboard y crear PR borrador para seguir
pruebas automáticamente sin SSH/contraseña por intento. CI existente usa checkout
aislado y odoo_test; runner online y libre al consultar. No autoriza merge ni
despliegue/activación. No configurar claves SSH ni ampliar credenciales por rutina.

Publicar primer commit de contrato/diseño con22casos nuevos: CI integral esperado
1550casos,18fallos MissingKPIDashboard y1532controles verdes,0errores. Se verificará
el log y los nombres exactos; CI rojo intencional no permite integrar. Tras RED
válido, implementar puente y UI, actualizar el mismo PR y seguir sus controles.
Pre-commit local de cinco archivos pasó. Anotar aquí PR/HEAD al publicarse.

## Tablero KPI: diagnóstico del primer RED y fixture corregido — 2026-11-11

Intento4c17b4ded6564427beaf9ba57d5adf90:126casos descubiertos,18fallos esperados por
MissingKPIDashboard y1error nativo en test_native_failure_is_preserved;107controles
pasaron. La prueba quiso interrumpir aceptación sin evidencia real, rechazada
correctamente por UserError. No es falloSSH ni producto. Fuentes/configuración
intactas, pruebas restauradas y STAGING activo; respaldo ...red-VYqo1R.

Corregido solo fixture: chequeo no_ok antes de action_abort_final_acceptance.
Igual preparación corregida en el contrato de fallo inicial/luego aprobado,
restaurando respuestas ok antes del segundo intento. Mismos22nuevos,104previos,
126total y18ausencias esperadas; ninguna aserción retirada o relajada.

Paquete original conservado bajo `.tmp/kpi-dashboard/attempt-4c17...` y diagnóstico
JSON junto al log decodificado. Transporte regenerado v2, ocho pruebas locales del
verificador y sintaxisBash aprobados. No implementación de producto todavía.
SIGUIENTE: usuario repite `.tmp/staging-kpi-dashboard-service-red.ps1`; exigir RED
exacto18fallos/108verdes/0errores antes de construir puente/OWL.

## Tablero KPI: diseño aprobado y RED preparado — 2026-11-11

Usuario aprobó diseño con «ok go». Rama local feature/kpi-dashboard desde
origin/main97c9348, worktree `.tmp/worktrees/kpi-dashboard`. Se preservaron todos
los checkouts anteriores. Producción25.7.0/36e0f37 ya está instalada y activa;
recibo `.tmp/prod-acceptance-kpi/deployment-receipt.json` documenta359tablas/8adjuntos
sin cambios de negocio. No reinstalar ni inferir activación real de políticas.

Diseño aprobado: docs/superpowers/specs/2026-11-11-tablero-kpi-design.md.
Plan: docs/superpowers/plans/2026-11-11-kpi-dashboard.md; ledger local .superpowers/sdd.
Primer incremento: entrada Indicadores, cartera actual/Q1/seguimiento/cobertura.
Resto de once fichas conserva su recorrido; no presentar contadores de etapas
como fabricación/reparaciones ni ausencia de evidencia como cero.

Task1:22 contratos nuevos en tests/test_kpi_dashboard.py (18ausencias concretas y
4controles nativos). Se preservan104contratos work_kpi/repair_first_pass/new_first_pass:
126exactos,108deben pasar y18fallar solo por MissingKPIDashboard. No existe aún el
modelo mc.rov.kpi.dashboard ni interfaz nueva; no adelantar GREEN sin observar RED.

Paquete externo `.tmp/kpi-dashboard`, wrapper `.tmp/staging-kpi-dashboard-service-red.ps1`.
BaselineSTAGING149fuentes de última regresión1528 con hash de vista actualizado por
las dos etiquetas verificadas. STAGING conserva versión nominal25.2, distinta de
la producción25.7; no intercambiar hashes con checkoutmain reformateado.
Solo pruebas temporales; BDrespaldada, fuentes/configuración/stock/historial/PDFs
comparados, pruebas restauradas y reinicio soloSTAGING. QA cerrada/producción intactas.

Ocho pruebas locales del verificador y sintaxis Bash/PowerShell/Python aprobadas;
integridad del paquete comprobada. Esto NO es resultado nativo. SIGUIENTE: usuario
ejecuta wrapper en su terminal (SSH solo allí), revisar evidencia de ese intento.
Tras RED válido, implementar puente autorizado y luego vista OWL según plan.

### Actualización de integración y consolidación — 2026-11-10

La entrega36e0f37 pasó CI y el bot creó automáticamente release borrador19.0.25.7.0
apuntando al SHA exacto, sin publicar tag ni desplegar. Main avanzó después con116
(0279750, setup-python7.1.0) y118(514abc5, upload-artifact7.0.2), ambos CI aprobado.

117 fue rebasado por Dependabot a38143f0 al cambiar main. Su actualización checkout7.0.1
se conserva mediante cherry-pick en121, sincronizado con main514abc5. El CLI rechazó
una composición de workflows sin scope workflow; se usa el flujo Git ya autorizado
para probar y publicar contenidos finales completos, sin leer ni ampliar tokens.
Solo121 queda como propuesta consolidada de checkout, cola y callbacks.117 se cerrará
como sustituido después de preservar esta rama remota. Su test repetido no sustituye
al CI completo del nuevo HEAD consolidado. No se cambia producto ni producción.

## Estado vigente — entrega y corrección de cola/callbacks (2026-11-10)

PR120 integrado con autorización del usuario: main36e0f3784ff6e11438cfd567db6393250c833e80,
parent93c80d0, versión19.0.25.7.0. Los tres archivos de entrega y todos los controles
fueron aprobados antes del merge. Espera su CI de main para release borrador automático.
No se desplegó: producción sigue40ce2fe/19.0.25.6.0, cuyo tag/release histórico ya está
publicado y verificado. Mantener esa separación.

Dependabot116/118 verdes,117 terminando reintento Odoo. Integrar solo después de
cerrar CI y preparar primero la release de36e0f37 para conservar su SHA exacto.
Detectado fallo de callback42832103314: workflow_run de rama anterior al motor
hacía checkout histórico y unittest devolvía5 por cero pruebas. También se comprobó
que la cola por defecto canceló pending116/117 aunque cancel-in-progress=false.

En fix/ci-queue-and-release-guards se preparan únicamente guards de callbacks,
verify sobre motor vigente y queue:max en Tests/versionado. Sin producto, permisos
nuevos ni infraestructura de servidor. Hooks/YAML aprobados;38 contratos existentes
verdes. Ver docs/agents/ci-queue-and-callbacks.md y evidencia de logs. Se publicará
PR revisable para validar la configuración real antes de integrarla.

---

## Estado vigente — GitHub gratuito y versionado (2026-11-10)

Usuario autorizó integrar PR115, automatizar versiones y revisar las cuatro ramas
conservadas. PR115 integrado con squash en 7045020ca46ed60092986b2241b79176b5e1cc4a;
CI posterior de main aprobado: Tests42819988216, Lint42819988265 y Secretos42819988513.
Decisión explícita: mantener GitHub gratuito y privado, sin protección de pago ni
previews de componentes 3D. El cumplimiento del merge depende del acuerdo del equipo.

Completada limpieza remota: 49 ramas iniciales más cuatro revisadas, 53 antiguas en
total. Bundles Git y parches de tres worktrees guardados en .tmp/github-governance-audit;
SHA, status y diffs locales verificados intactos. PR81 cerrado tenía su cambio ya
presente en la vista y CHANGELOG de main. No se borraron carpetas ni ramas locales.
Dependabot abrió PR116/117/118; sus ramas son trabajo nuevo, no pendientes de limpieza.
No integrar esas actualizaciones mayores sin revisar compatibilidad del runner y CI.

En ci/odoo-release-automation se prepara motor Python y bot para PR de versión Odoo,
CHANGELOG y release borrador; base 40ce2fe/19.0.25.6.0, excepción feat de PR114 por SHA.
Primera simulación sin escribir producto propone 19.0.25.7.0 y un commit de producto.
El bot exige CI de main aprobado y no integra, publica tags ni despliega. Ver plan
2026-11-10-odoo-release-automation y docs/agents/releases.md. Validación local cerrada: 38 pruebas, hooks y revisión independiente aprobados.
Se corrigieron dos hallazgos con regresiones: entrega válida después de avanzar main
y tags existentes que apuntan a otro código (incluidos anotados). Listo para PR
borrador propio; CI e integración de este incremento aún deben verificarse. Producción sigue en
40ce2fe/19.0.25.6.0; esta infraestructura no cambia módulo ni activa destinatarios.

---

## Estado vigente — instrucciones y flujo Git (2026-11-10)

PR #114 integrado en main dea4efb; CI posterior al merge comprobado: Tests
42682762063 y Lint 42682761910 success. Producción continúa sin este incremento;
el último despliegue documentado es 40ce2fe / 19.0.25.6.0. QA de equipo nuevo cerrada,
con respaldo e historial conservados. El estado vigente prevalece sobre las entradas
históricas inferiores que todavía describen integración o QA pendientes.

Preparada localmente la rama docs/agent-instructions-git-flow desde main actual:
AGENTS como fuente única, CLAUDE importador, reglas técnicas preservadas en docs/agents,
flujo Git y auditoría remota, plantilla de PR, Dependabot de Actions y lint sin develop.
Preparados también control de título, escaneo Gitleaks y acciones fijadas a SHA.
Escaneo local completo: 338 commits, cero hallazgos. Squash exclusivo y borrado
automático comprobados activos. Limpieza autorizada: 49 ramas remotas borradas con
backup Git y push atómico protegido por SHA; quedan main, tres ramas con worktree
y la del PR81 cerrado sin integrar. Protección de main bloqueada por el plan (403).
Archivos de gobernanza preparados para PR separado; pendientes de integración,
sin despliegue de producto. Release retrospectiva v19.0.25.6.0 preparada como
borrador contra 40ce2fe, sin publicar tag ni ejecutar instalación.
Ver docs/agents/github-audit-2026-11-10.md para propuestas y SHA observados.

Siguiente paso de gobernanza: validar CI del PR y revisar su integración; resolver
el plan compatible antes de exigir protección de main. Publicar la release solo
tras revisar el borrador retrospectivo. La entrega de producto y el tablero KPI siguen como trabajo aparte.

---

## Programa de preparación del uso real autorizado — 2026-11-03

### Estado actual — aceptación de equipos nuevos (2026-11-09)

Cierre de QA confirmado y recibo revalidado: CLOSED=True, CONNECTIONS_BLOCKED=True,
HISTORY_PRESERVED=True; STAGING activo. Misma base ssRigi conservada con dump final,
sin borrar ni reabrir. Incremento validado: full1528 y9 carreras finales, revisión
independiente con hallazgos corregidos, cuatro recorridos visuales con cuentas
operativas y etiquetas españolas en modo normal. Auditoría local previa a commit
confirmó que todas las fuentes coinciden con full1528 excepto los dos atributos
string explícitos de la vista, cubiertos por get_view/ambos idiomas/ambas cuentas
y verificación web. No se repite suite integral para ese ajuste solo de textos.
Integración todavía pendiente: preparar commit revisable en
feature/preparacion-uso-real; sin publicación, merge o despliegue de este incremento.
No tablero de11 KPI terminado, compras/IA implementadas ni activación real.
Al preparar commit, el hook detectó dos directivas de lint incompatibles entre
catálogos de pylint-odoo. Se alinearon con el patrón ya usado: únicamente comentario
unknown-option-value en events/presentation, sin cambiar AST ni comportamiento.
La suite nativa no se repite por estos comentarios; se vuelven a pasar todos los hooks.

QA visual APROBADA, incluida corrección de etiquetas en modo normal. Diagnóstico
READ ONLY20261109-154721-501 confirmó get_view correcto para ambos usuarios con
es_CL y arch_db correcto en ambos idiomas; idioma descartado. Causa localizada
en caché persistente del navegador de get_views (web/static/src/views/view_service.js
usa orm.cache(type=disk)). Contraste UI con debug=1 solicitó variante nueva y
mostró etiquetas españolas; salida mediante menú nativo «Salir del modo de
depuración» dejó URL ?debug= y ambas etiquetas correctas en modo normal, sin
modificar fuentes/datos ni reiniciar. Estado confirmado e historial presentes.
Comprobado en navegador integrado de Codex, nunca Edge personal. Evidencia local
new-acceptance-qa-verification.json actualizada. Copia ssRigi todavía ACTIVA:
próximo staging-new-acceptance-qa-close.ps1 para dump final y bloqueo conservando
historial; después preparar commit/integración. Producción sigue intacta y no
se entrega todavía tablero KPI completo ni políticas reales activadas.

Refresco nativo ejecutado: ambos SIGNAL=PASSED, archivo/PIDs/vistas/datos
intactos, work /var/tmp/mc-rov-new-labels-refresh-2OyyRC. La comprobación web en
pestaña nueva15 sigue mostrando las etiquetas técnicas inglesas; hipótesis de
solo invalidación entre procesos NO suficiente. No declarar QA visual cerrada.
Preparado staging-new-acceptance-labels-diagnose.ps1: solo READ ONLY/rollback,
compara claves de traducción arch_db, etiquetas por idioma y get_view con idioma
real de cada cuenta (la comprobación anterior con with_user heredaba contexto
del shell). Sin modificación, reinicios ni señalización. AST/Bash/PS aprobados;
esperar evidencia del diagnóstico antes de otro ajuste. Misma copia ssRigi activa.

Etiquetas instaladas en ambas BD20261109-151958-395, backup
/var/tmp/mc-rov-new-acceptance-labels-4BA8Xa; native get_view y18 tablas intactas.
QA web tras reload todavía muestra textos ingleses: NO declarar cierre visual.
Diagnóstico: aplicación por shell confirmó arch_db pero omitió publicar
invalidaciones entre procesos (registry.signal_changes); shell nuevo ve etiquetas
españolas y proceso HTTP conserva vista anterior. API oficial19 revisada en
https://github.com/odoo/odoo/blob/19.0/odoo/orm/registry.py (clear_cache,
signal_changes, check_signaling). Preparado NO ejecutado
staging-new-acceptance-labels-refresh.ps1: valida fuente ya instalada, dos backups
previos, fuente de métodos nativos/registro listo; clear_cache(default,templates)
y signal_changes, comprueba secuencias técnicas y18 tablas/vista/archivo/PIDs
intactos. Sin producto, reinicios ni reconstrucción de QA. AST/Bash/PS y alcance
local verificados. Después reload visual y cierre de la misma copia.

QA funcional visual comprobada en la misma copia ssRigi con Taller y Supervisor:
diálogo propone serie real, selecciona RND/TRN y abre borrador; una fase aprobada
mantiene conjunto pendiente y ambas lo confirman. Fallo nativo en RND/07544 deja
conjunto fallido; nuevo intento RND/07545+TRN/04749 confirma y Supervisor ve filas
1 Fallido/Rechazado/Sin resultado/Fallido y2 Confirmado/Aprobado/Aprobado/Aprobado,
con autor Taller y fechas. Caso NORMAL tiene una sola fila aprobada. Caso HISTORIAL
conserva las dos filas creadas; selector de MO9020 ofrece RND/07548 y excluye
RND/07549 histórica reabierta. Pestaña final y privacidad Taller/Supervisor comprobadas.
Hallazgo visual menor: dos campos muestran nombres técnicos en inglés. Corrección
LOCAL solo2 atributos string en la página new_acceptance, con las mismas etiquetas
españolas ya usadas en reparación. Paquete staging-new-acceptance-labels.ps1
preparado NO ejecutado: backup de ambas bases/vista, native get_view de ambas
cuentas, snapshots de18 tablas y protección del resto de fuentes; sin módulo,
reinicio, esquema, ACL ni lógica nuevos. AST/XML/Bash/PS/hashes y diff exacto contra
vista del full1528 aprobados. Tras instalar: reabrir vista, verificar etiquetas y
cerrar copia con staging-new-acceptance-qa-close.ps1; después integración pendiente.

QA creada y recibo revalidado20261109-145122-219: empresa1808, base
mc_rov_new_acceptance_qa_ssRigi y work
/var/tmp/mc-rov-new-acceptance-operational-qa-ssRigi. Cuatro fabricaciones
9017/9018/9019/9020 y escenarios nativos creados; servidor QA listo, fuentes
intactas y STAGING activo. Comprobación visual todavía pendiente: el navegador
integrado muestra desconectado y no hay escucha local8071. Se pidió abrir túnel
SSH8071; después iniciar sesión Taller exclusivamente en la página integrada,
sin contraseña en chat. No repetir creación ni modificar la copia existente.

QA visual preparada y NO ejecutada: staging-new-acceptance-qa-users.ps1,
ligada a full1528 y concurrencia final9. Copia nueva mc_rov_new_acceptance_qa_*,
empresa propia y cuentas mcqa.new.final.taller/supervisor (MRP/stock, supervisor
con consulta de equipo/coordinación; sin administración). Cuatro unidades
fabricadas nativamente: NORMAL, FALLO con protocolos frescos para reintento,
HISTORIAL con primer fallo y segundo aprobado, PROTOCOLO_HISTORICO con prueba
confirmada/reabierta que el selector debe excluir. Políticas de la empresa QA
apagadas; no crea actividades ni emite FEN. Baseline149 exacto, cron/correo y
cuentas copiadas desactivados, servidor temporal127.0.0.1:8071 sin Internet,
backup/filestore propios y cierre preparado staging-new-acceptance-qa-close.ps1.
Paquete local validado: recibos previos, AST, transporte UTF-8/base64, hashes,
aislamiento, sintaxis Bash/PowerShell. Creación nativa y comprobación visual
pendientes. SSH y clave temporal únicamente en terminal del usuario; navegador
integrado de Codex para QA, sin usar el navegador personal ni cambiar producción.

Full1528 nativo aprobado y recibo revalidado20261109-142110-230; backup
/var/tmp/mc-rov-new-acceptance-review-regression-73GVSm.1528 nombres exactos,
149 fuentes y datos/config/ACL/historial/PDFs intactos, pruebas restauradas y
STAGING activo. Hallazgos independientes corregidos y regresión integral verde.
Concurrencia FINAL aprobada y recibo revalidado20261109-144257-686:9 carreras
ligadas a este full1528, sin intentos huérfanos y con autores reales verificados.
Base conservada mc_rov_new_acceptance_final_ci_QrGY9Q, conexiones bloqueadas;
evidencia en /var/tmp/mc-rov-new-acceptance-final-race-QrGY9Q. Producto intacto
y STAGING activo. Se conservan el
script staging-new-acceptance-final-concurrency.ps1 y probador separado
scripts/qa/new_acceptance_final_concurrency.py (conserva probador/evidencia previos8).
Ocho recorridos previos más flag_clear_vs_confirm: dos conexiones leen emisión
False; una confirma nativamente y hace commit; la otra intenta borrar desde
snapshot previo y debe reintentar/bloquearse, conservando flagTrue/estado confirmado/
autor real, sin crear intento formal retrospectivo. Copia aislada propia
mc_rov_new_acceptance_final_ci_*, sin cron/correo/HTTP, respaldo y conexiones bloqueadas
al terminar; sin instalar/reiniciar STAGING ni tocar producción/QA cerrada.
Black99/pylint10, hashes/AST/Bash/PS y parser2válidos/30rechazos locales aprobados.
Próximo QA visual aislado con cuentas operativas y cierre de
revisión/integración. Ninguna contraseña del chat se usa ni se guarda en artefactos.

GREEN282 revisión nativo aprobado y recibo revalidado20261109-141315-986; backup
/var/tmp/mc-rov-new-acceptance-review-green-SzoVAD.149 fuentes exactas, dominios de
pruebas nuevas y marca monotónica verificados; datos/config/ACL/historial/PDFs
intactos, pruebas restauradas y STAGING activo. Hallazgos independientes corregidos
y cubiertos por controles nativos (reapertura, copia y falsy RPC incluidos).
Regresión completa1528 preparada y NO ejecutada:1487 anteriores más41 de KPI y
revisión (34+7), todos por nombre. Script
staging-new-acceptance-review-regression.ps1; solo pruebas temporales con backup/
restauración y reinicio STAGING, sin producto ni ACL nueva. Snapshot estricto,
baseline149 del GREEN282, preparador exacto local, parser2válidos/19rechazos,
hashes/AST/Bash/PS aprobados. Full1521 preparado previo ya superado, no ejecutar.
Después full1528: comprobar concurrencia del producto final y QA visual aislado,
documentar cierre y revisar integración; producción sigue sin cambios.

RED282 revisión nativo confirmado y recibo revalidado20261109-105614-948:
4 fallos concretos/278 controles verdes/0 errores; backup
/var/tmp/mc-rov-new-acceptance-review-red-j8gbFN. Producto/config intactos, pruebas
restauradas y STAGING activo. Corrección LOCAL en3 archivos existentes: start
rechaza documento_emitido aunque esté borrador; ambos dominios del diálogo exigen
no emitido; mc_rov_revision.write impide borrar marca verdadera con valores falsy
tras check_access(write), locks ordenados de filas e invalidación/lectura fresca.
Reabrir conserva marca y copiar crea registro nuevo no emitido; sin clases/ACL/
columnas nuevas. Revisor independiente revisó snippets finales y confirmó que
ambos hallazgos quedan cubiertos localmente, sin regresión concreta identificada;
no sustituye evidencia nativa. GREEN282 preparado y NO ejecutado:
staging-new-acceptance-review-green.ps1, marcador
reviewed-prospective-history-monotonic-flag282-v1.149 fuentes, backup/recovery en
base nueva, snapshots estrictos, postcheck de dominios y privacidad. Preparador
exacto/parser2válidos16rechazos/tags/XML/hashes/AST/Bash/PS aprobados. Black99 y
pylint10 para new_acceptance_start; modelo base conserva exactamente9 diagnósticos
de lint preexistentes (comparación contra HEAD verificada, cero nuevos); no se
alteró código ajeno para silenciarlos. Después GREEN, full1528 y QA visual aislado.

GREEN275 KPI nativo aprobado y recibo revalidado20261109-103838-598; backup
/var/tmp/mc-rov-new-first-pass-kpi-green-DkhduJ.149 fuentes, datos/config/ACL intactos,
sin historia retrospectiva, pruebas restauradas y STAGING activo. Adaptador instalado.
Full1521 preparado pero NO ejecutado; quedó pendiente de corregir hallazgo material
de revisión independiente /root/new_acceptance_final_review (READ ONLY, sin tests
nativos por el revisor). Hallazgo P1 confirmado estáticamente: una prueba histórica
confirmada/rechazada puede reabrirse y usarse como primer intento nuevo porque start
solo verifica estado borrador y no documento_emitido. Además readonly del indicador
es solo de UI: RPC puede borrarlo, por lo que requerirá guard monotónico de modelo
con lectura fresca bajo lock. Ningún otro hallazgo material de alta confianza.
Informe guardado .tmp/preparacion-uso-real-pilot/new-acceptance-independent-review.json.
RED282 de revisión preparado y NO ejecutado:4 fallos concretos (RND histórica,
TRN histórica, borrado del flag por RPC, dominio del diálogo) más3 controles nativos
(flag persiste al reabrir, copia nueva no emitida, inicio con borradores nuevos),
conserva275 anteriores. Exige4 fallos/278 verdes/0 errores; total declarado1528.
Script staging-new-acceptance-review-red.ps1; solo pruebas temporales, backup/
restauración y reinicio STAGING. Baseline149 del GREEN275, parser2válidos/16rechazos,
preparador exacto, hashes/AST/Bash/PS y Black99/pylint10 aprobados. Producto sin
corrección todavía, primero reproducción nativa. Full1521 previo no ejecutar:
después de corregir deberá incluir estos7 casos. QA visual/revisión final pendientes.

RED275 KPI nativo confirmado y recibo revalidado20261109-101440-885:30 ausencias/
245 controles verdes/0 errores; backup /var/tmp/mc-rov-new-first-pass-kpi-red-XpuuZU.
Producto/config intactos, pruebas restauradas y STAGING activo. Adaptador LOCAL
models/new_first_pass_kpi.py + import: get_summary(production_ids), selección
explícita actual autorizada; categorías ROV configuradas y salidas positivas nativas
por serie, deduplicación empresa/serie/grupo, lectura autorizada de MO original y
ambas revisiones históricas. Primer estado sellado normalizado a first_pass_status,
fallo inicial conservado, pendientes/desconocidos separados, valor/cobertura None
sin denominador, episodios mínimos sin snapshots. Sin escritura ni permisos nuevos.
GREEN275 preparado y NO ejecutado, dos archivos de producto,149 fuentes esperadas.
Wrapper staging-new-first-pass-kpi-green.ps1; backup/freshDB recovery, snapshots
estrictos sin excepción de datos/ACL, postcheck abstracto/privado/sin captura antigua.
Black99/pylint10, hashes/AST/Bash/PS, parser2válidos/16rechazos, preparador exacto y
tags aprobados. Después GREEN nativo, regresión completa1521, QA visual y revisión
independiente del incremento completo. No declarar tablero ni producción listos.

Regresión integral1487 nativa aprobada y recibo revalidado20261109-095631-144;
backup /var/tmp/mc-rov-new-acceptance-wizard-regression-vnrMdC.1487 nombres exactos,
cero fallos/errores,148 fuentes y datos/config/ACL/historial/PDFs intactos, pruebas
restauradas y STAGING activo. Base final de captura/presentación/diálogo validada.
Adaptador KPI iniciado según plan2026-11-09-new-first-pass-kpi.md: selección explícita
actual de fabricaciones, unidades ROV realmente producidas, primer intento sellado
y denominador/cobertura separados de pendientes/desconocidos. No agrega indicador
nuevo, metas ni tablero; implementa el primer pase conjunto ya acordado.
RED275 preparado y NO ejecutado:30 ausencias del adaptador y4 controles nativos,
conserva241 anteriores, exige30 fallos concretos/245 verdes/0 errores. Test nuevo
test_new_first_pass_kpi.py, total declarado1521. Wrapper
staging-new-first-pass-kpi-red.ps1; solo pruebas temporales, backup/restauración y
reinicio STAGING. Baseline148 del full1487 exacto. Black99/pylint10, parser2válidos/
16rechazos, preparador exacto, hashes/AST/Bash/PS aprobados. Ningún adaptador nuevo
de producto implementado antes del RED. Después GREEN, suite integral, QA visual
aislado y revisión independiente final. Producción/QA cerrada sin cambios.

GREEN241 diálogo v3 nativo aprobado y recibo revalidado20261109-091549-069;
backup /var/tmp/mc-rov-new-acceptance-wizard-green-PnVGHf.148 fuentes exactas, ACL
única prevista validada por XML ID/modelo/grupo, todo permiso/membresía/dato previo
intacto. Esquema/vista verificados, sin historia retrospectiva ni QA persistente;
pruebas restauradas y STAGING activo. Diálogo de fabricación instalado.
Regresión integral1487 preparada y NO ejecutada:1441 anteriores más46 de fronteras,
presentación y diálogo (16+12+18), cada caso por nombre. Script
staging-new-acceptance-wizard-regression.ps1; solo pruebas temporales, backup,
restauración y reinicio STAGING, producto final148 intacto y snapshot estricto sin
excepciones de ACL/esquema (ya forman parte del baseline instalado). Preparador
exacto ejecutado localmente, parser2válidos/19rechazos, hashes/AST/Bash/PS aprobados.
Próximo ejecutar1487; después adaptador KPI, QA visual aislado con cuentas operativas
y revisión independiente final. Producción sigue sin cambios en este programa.

Diagnóstico wizard revalidado20261109-090820-955:única diferencia es una ACL añadida
en access_rights (id1293/model1122/group37, flags activos de lectura/escritura/
creación/borrado). Ningún permiso existente, membresía o dato cambió. STAGING activo.
GREEN241 v3 preparado y NO ejecutado: verified-exact-transient-acl241-v3, mismo
staging-new-acceptance-wizard-green.ps1. Producto/tests/full148 hashes idénticos
a v2; paquete anterior conservado. El postcheck nativo READ ONLY se ejecuta antes
de comparar y resuelve mc_rov.access_new_acceptance_wizard_mrp, exige modelo
mc.rov.new.acceptance.wizard y grupo mrp.group_mrp_user, registra IDs/flags de esa
ACL desde ORM. Comparador nuevo permite exclusivamente la fila adicional exacta
resuelta (no IDs hardcodeados del intento anterior); JSON canónico estricto mantiene
todo permiso previo, membresías, orden/tipos y datos/historial restantes idénticos.
Recibo exige ALLOWED_ACL_ONLY y metadatos del postcheck. Comparador pinneado en
hashes/ejecutado como heredoc real en preflight. Pruebas locales2válidos/21rechazos
del comparador y2válidos/17rechazos del recibo, preparador exacto, tags y hashes/
AST/Bash/PS aprobados. Repetir GREEN ya diagnosticado; conservar backup/freshDB
recovery. No declarar diálogo instalado hasta recibo completo nuevo. Después KPI,
suite integral, QA aislado y revisión independiente del flujo completo.

GREEN241 v2 intento20261106-172330-039 NO confirmado:241/241 pasan, pero cmp
before.sha256/after.sha256 falla antes de CONFIGURATIONS_UNCHANGED y del postcheck.
Recuperación RC0 verificada; base fallida odoo_staging_failed_new_wiz_ObHXfY y backup
/var/tmp/mc-rov-new-acceptance-wizard-green-ObHXfY conservados, pruebas restauradas y
STAGING activo. Snapshot contiene access_rights completo, por lo que añadir la ACL
transitoria prevista necesariamente cambia su contenido. Falta comprobar que ese
sea el único delta: diagnóstico SOLO LECTURA preparado, mismo par de snapshots
guardados, sin abrir BD ni mostrar datos de negocio. Script
staging-new-acceptance-wizard-diagnose.ps1; reporta sección/campo/tipo/conteo y
metadatos de ACL añadida (IDs/flags), no valores de negocio. Pruebas locales positiva/
negativa y parserPS aprobados. No repetir GREEN ni relajar comparación de permisos
existentes hasta evidencia. No hay cambio de producto posterior al GREEN241 v2.

GREEN241 intento20261106-170443-909 NO confirmado:0fallos/1error/241, único error
en test_submit_rejects_other_produced_serial antes de invocar producto. Auxiliar
Odoo assertRaises usa issubclass(exception,AccessError) y rechaza tupla
(UserError,ValidationError) con TypeError.240 controles restantes verdes. Recuperación
RC0 verificada; base fallida odoo_staging_failed_new_wiz_wIP4dM y backup
/var/tmp/mc-rov-new-acceptance-wizard-green-wIP4dM conservados, pruebas restauradas,
STAGING activo. Corregida SOLO una línea QA a assertRaises(UserError), excepción
nativa exacta de serie ajena a MO terminada; mantiene241 nombres/aserciones y
código de producto idéntico (cuatro archivos/full148 hashes). Original v1 archivado.
Builder v2 permite exclusivamente ese reemplazo contra payload/hash del RED;
cualquier otro cambio QA se rechaza. GREEN241 v2 preparado y NO ejecutado:
native-usererror-serial-fixture241-v2, mismo staging-new-acceptance-wizard-green.ps1.
Fallo Python reproducido localmente, Black99/pylint10, hashes/AST/Bash/PS,
parser2válidos/16rechazos y preparador exacto aprobados. Repetir GREEN ya diagnosticado;
no dar diálogo por instalado hasta recibo nativo completo.

RED241 nativo confirmado y recibo revalidado20261106-163611-338:16 ausencias/
225 verdes/0 errores; backup /var/tmp/mc-rov-new-acceptance-wizard-red-g044nD.
Producto/config intactos, pruebas restauradas y STAGING activo. Implementación
LOCAL del diálogo en wizards/mc_rov_new_acceptance_wizard.py, import de wizards,
vista MRP existente y una ACL transitoria exclusiva mrp.group_mrp_user; sin ACL
de episodios/intentos ni permisos nuevos a cuentas concretas. Fabricación terminada
con acceso read/write y empresa activa, serie única prellenada/múltiples explícitas,
dominios de RND/TRN en borrador y submit al servicio existente sin sudo. Iniciar abre
RND sin confirmar; descartar no inicia ni retira seguimiento. GREEN241 preparado
y NO ejecutado, cuatro archivos de producto,148 fuentes esperadas. Wrapper
staging-new-acceptance-wizard-green.ps1, backup/freshDB recovery, snapshot estricto
sin excepción de esquema, postcheck de wizard/ACL/vista y ausencia de historia QA.
Black99/pylint10, XML/CSV/hashes/AST/Bash/PS, parser2válidos/16rechazos, preparador
exacto y tags aprobados. Después KPI, regresión integral, QA visual y revisión final.

Intento RED24120261106-161402-880 no ejecutó comando remoto:respuesta local0 bytes,
log SSH termina en Next authentication method: password / Connection closed by
64.176.17.240 port22, sin Authenticated/Entering session/Sending command. Registro
local leído y comprobado; conexión cerrada antes de autenticar. Ninguna evidencia
de instalación o prueba iniciada. Repetir mismo staging-new-acceptance-wizard-red.ps1
e introducir SSH en la terminal; paquete241 sin cambios. No diagnosticar como fallo
de producto ni usar recibo vacío como RED. Sin cambios en STAGING/QA/producción.

GREEN223 presentación v2 nativo aprobado y recibo revalidado20261106-160633-948;
backup /var/tmp/mc-rov-new-acceptance-presentation-green-SWST2l. Esquema nuevo NULL
en31 revisiones verificado explícitamente, todo dato previo intacto.147 fuentes,
vista última, ACL privada, ausencia de historia retrospectiva, pruebas restauradas
y STAGING activo. Presentación instalada; falta QA visual del recorrido completo.
Próximo incremento de apertura nativa desde Fabricación: pruebas RED241 preparadas
y NO ejecutadas (16 ausencias/225 verdes/0 errores),223 anteriores más18 nuevos.
Test_new_acceptance_wizard.py: diálogo transitorio, MO terminada autorizada,
serie única prellenada/múltiples explícitas, dos pruebas en borrador, submit al
servicio existente, idempotencia, rechazo de selección/contexto/acceso indebidos y
descarte sin captura. Devuelve RND para continuar, sin confirmar ni emitir FEN.
Wrapper staging-new-acceptance-wizard-red.ps1; solo pruebas temporales con backup/
restauración y reinicio STAGING. Baseline147 del GREEN223, total declarado1487.
Black99/pylint10, parser2válidos/16rechazos, preparador exacto, hashes/AST/Bash/PS
aprobados. Ningún wizard ni cambio de producto nuevo implementado antes de RED.
Después GREEN del diálogo, KPI, regresión completa, QA aislado y revisión final.

Diagnóstico solo lectura revalidado20261106-155709-579:única diferencia de snapshots
es repair_revisions.mc_new_failure_reason añadida NULL en31 filas; ningún otro
campo/valor/sección cambió. STAGING activo. Fallo del comparador del instalador,
no de las223 pruebas. Paquete v1/prepared conservados. GREEN223 v2 preparado y
NO ejecutado: verified-empty-column-snapshot223-v2, mismo wrapper
staging-new-acceptance-presentation-green.ps1. Producto/tests/full147 hashes
idénticos al intento v1. Comparador conserva snapshots originales y permite solo
esa columna nueva NULL; exige mismas identidades/orden/filas y JSON canónico
estricto para todo lo demás (incluidos tipos booleanos/números, stock e historial).
Postcheck/recibo exige SCHEMA_EXTENSION_ONLY y conteo de revisiones; comparador
incluido en hashes del paquete y ejecutado localmente como heredoc real.
Pruebas locales:comparador2válidos/16rechazos; recibo2válidos/18rechazos; preparador
exacto, tags, hashes/AST/Bash/PS aprobados. Autorizado reintento ya diagnosticado;
no declarar instalado hasta nuevo recibo completo. Conserva backup/recovery freshDB.

Intento GREEN223 presentación20261106-145831-499 NO confirmado:223/223 pasan,
pero cmp before.sha256/after.sha256 falla antes de CONFIGURATIONS_UNCHANGED y antes
del postcheck de vista. RC recuperación0; base fallida
odoo_staging_failed_new_ui_XF8i59 conservada, fuentes/pruebas restauradas y STAGING
activo. Backup /var/tmp/mc-rov-new-acceptance-presentation-green-XF8i59.
No repetir instalador todavía. Diagnóstico preparado de SOLO LECTURA de snapshots
guardados (sin abrir BD): staging-new-acceptance-presentation-diagnose.ps1.
Reporta sección/campo/tipo de cambio/conteo, sin valores. Hipótesis aún no confirmada:
to_jsonb de toda mc_rov_revision cambia al añadir columna almacenada
mc_new_failure_reason incluso nula. Diagnóstico distinguirá esa ampliación de esquema
de una modificación real de datos; no flexibilizar comparador antes de evidencia.
Pruebas locales positiva/negativa y parser PowerShell del diagnóstico aprobadas.

RED223 presentación confirmado y recibo revalidado20261106-135939-518:10 ausencias,
213 controles verdes y0 errores; backup /var/tmp/mc-rov-new-acceptance-presentation-red-9fC6UW.
Producto/config/historial intactos, pruebas restauradas y STAGING activo.
Presentación LOCAL implementada: models/new_acceptance_presentation.py, import y
vista nativa existente. Pestaña new_acceptance última y visible para rendimiento/
terreno sin reparación; estado de participación, fase capturada, flags de corrección/
reensayo, registro de fallo real con motivo y tabla de todos los intentos de la unidad.
Historia HTML readonly/team, texto escapado y acceso a ambas fuentes/MO/serie/producto
revalidado antes de lectura sudo privada. Indicadores sin locks de escritura;
invalidación de ambas fuentes tras inicio/confirmación/fallo para evitar estado viejo.
GREEN223 preparado y NO ejecutado, tres archivos de producto,147 fuentes esperadas.
Script staging-new-acceptance-presentation-green.ps1. Backup/recovery freshDB,
postcheck de vista/esquema/ACL sin historia retrospectiva. Black99/pylint10, XML/
hashes/AST/Bash/PS, preparador exacto y parser2válidos/16rechazos aprobados; tags
nativos exactos comprobados. Falta GREEN nativo. Después apertura desde fabricación,
KPI, regresión integral, QA visual y revisión independiente. Sin producción/QA real.

Fronteras211 nativas aprobadas y recibo revalidado20261106-135049-882; backup
/var/tmp/mc-rov-new-acceptance-boundaries-lEHpW7.195 previos y16 adicionales verdes,
producto/config/historial intactos, pruebas restauradas y STAGING activo.
Presentación conjunta iniciada según plan2026-11-06-new-acceptance-presentation.md:
pestaña al final, indicadores de ambas fases, historial privado del episodio y
fallo real con motivo; después apertura desde fabricación y KPI en incrementos
separados. No agrega retirada ni cierre genérico de actividades. RED223 preparado
y NO ejecutado:10 ausencias de presentación y2 controles nativos más211 anteriores,
exige10 fallos concretos/213 verdes/0 errores.146 fuentes instaladas pinneadas al
full1441; total declarado1469. Wrapper staging-new-acceptance-presentation-red.ps1,
solo pruebas temporales con respaldo/restauración y reinicio STAGING. Black99/
pylint10, hashes/AST/Bash/PS, parser2válidos/16rechazos y preparador exacto locales
aprobados. Ningún producto/UI nuevo implementado antes de RED; producción/QA intactos.

Concurrencia conjunta8 nativa aprobada y recibo revalidado20261106-134453-340:
dos conexiones/actores, inicio único, resultados simultáneos, duplicados, fallo,
interrupción, reinicio y rollback coherentes; cero huérfanos y primer fallo intacto.
Copia mc_rov_new_acceptance_ci_IYMsNF bloqueada y conservada, work
/var/tmp/mc-rov-new-acceptance-race-IYMsNF. Producto intacto y STAGING activo.
Controles adicionales de fronteras preparados y NO ejecutados:16 nuevos más195
anteriores =211 exactos. Test nuevo test_new_acceptance_boundaries.py, sin producto
nuevo: denegación de MO/serie/producto tanto al confirmar como interrumpir,
historia privada, contexto falsificado, clasificación capturada, rollback de
interrupción, fallo original frente a aprobación posterior y evidencia bloqueante/
continuo. Wrapper staging-new-acceptance-boundaries.ps1, exige211 verdes/0 errores.
Solo pruebas temporales y reinicio STAGING con backup/restauración;146 fuentes
pinneadas a full1441. Black99/pylint10, hashes/AST/Bash/PS, parser2válidos/15rechazos
y ejecución local del preparador/checker exactos aprobados. Total declarado1457.
Sigue pendiente ejecutar211 y después presentación/KPI/revisión final del flujo.

Regresión1441 nativa aprobada y recibo revalidado20261106-130447-818:1441 nombres
exactos, cero fallos/errores,146 fuentes y datos/config/historial/PDFs intactos;
backup /var/tmp/mc-rov-new-acceptance-events-regression-urIbsp. Pruebas restauradas
y STAGING activo. Concurrencia preparada y NO ejecutada, script
staging-new-acceptance-concurrency.ps1 y probador scripts/qa/new_acceptance_concurrency.py:
ocho carreras con dos conexiones/actores, inicio repetido y competidor, confirmación
RND/TRN simultánea, fase repetida, fallo y aborto real frente a aprobación, reinicio
con dos fuentes nuevas y primer fallo intacto, rollback frente a confirmación.
Copia propia mc_rov_new_acceptance_ci_*, cron/correo neutralizados y conexiones
bloqueadas al finalizar; sin instalar/reiniciar STAGING ni producción o abrir QA.
Preparación ligada a full1441 exacto. Black99/pylint10, hashes/AST/Bash/PS y parser
2válidos/26rechazos locales aprobados; todavía ninguna carrera nativa de este
incremento ejecutada. Después siguen fronteras ampliadas, UI/KPI y revisión final.

GREEN195 nativo aprobado y recibo revalidado20261106-125752-253; backup
/var/tmp/mc-rov-new-acceptance-events-green-DfEfLu.146 fuentes exactas y esquema
privado verificados, sin historia retrospectiva ni ACL nueva. Datos/config/stock/
PDFs conservados; pruebas restauradas y STAGING activo. Resultados conjuntos
instalados; la función completa sigue pendiente de interfaz, KPI y validación final.
Regresión integral1441 preparada y NO ejecutada:1373 casos previos más68 de
apertura/resultados conjuntos, todos por nombre. Wrapper
staging-new-acceptance-events-regression.ps1. Solo pruebas temporales, respaldo y
reinicio STAGING; incluye snapshots del historial de reparación y de equipo nuevo.
Preparador exacto ejecutado localmente, hashes146/AST/Bash/PS y parser2válidos/
19rechazos aprobados. Próximo paso ejecutar esta suite; después concurrencia,
permisos ampliados, interfaz/KPI y revisión independiente del flujo completo.

RED195 nativo confirmado y recibo revalidado20261106-124959-830:30 ausencias,
165 controles verdes y0 errores; backup /var/tmp/mc-rov-new-acceptance-events-red-6uEtEq.
Producto/config/historial intactos, pruebas restauradas y STAGING activo.
Implementación LOCAL de eventos: models/new_acceptance_events.py y guard del
attempt en new_acceptance_start.py más import. Confirmación nativa y captura en
savepoint único; resultados por fase, fallo real interrumpido con motivo/evidencia,
resultado conjunto inmutable, actor/plazos originales y flags desconocidos sin
inventar primera aprobación. Raw estado/contexto RPC no sustituye acción nativa;
reapertura de fase capturada pendiente bloqueada; correcciones posteriores al cierre
no reescriben el intento. GREEN195 preparado y NO ejecutado, tres archivos de
producto y146 fuentes esperadas. Wrapper staging-new-acceptance-events-green.ps1;
respaldo/freshDB recovery, esquema sin ACL/historia retrospectiva y las mismas195
pruebas. Black99/pylint10, hashes/AST/Bash/PS, parser2válidos/16rechazos y preparador
exacto locales aprobados. Falta GREEN nativo; no entregar como terminado.
Luego permisos ampliados/concurrencia/regresión/UI/KPI y revisión independiente.

Siguiente etapa preparada2026-11-06: eventos de aceptación conjunta de ROV nuevo.
Plan2026-11-06-new-acceptance-events.md y34 pruebas locales nuevas:30 contratos
de resultados y4 controles nativos, más161 anteriores =195 focalizados;
total declarado1441. RED195 preparado, todavía NO ejecutado: exige30 ausencias
concretas y165 controles verdes, sin errores. Solo pruebas temporales, respaldo,
restauración y reinicio STAGING; incluye comparación de episodios/intentos nuevos
ya instalados. Wrapper staging-new-acceptance-events-red.ps1. Parser2válidos/
16rechazos, preparador real, hashes, AST/Bash/PowerShell y Black99/pylint10 locales
aprobados. No hay implementación de eventos nueva ni cambios QA/producción.
Apertura anterior guardada en commit9acd1c5; resultados, UI/KPI, concurrencia,
regresión integral y revisión independiente del flujo completo siguen pendientes.

Nuevo incremento iniciado2026-11-06: aceptación al primer intento de ROV nuevo.
GREEN161 aprobado y recibo revalidado20261106-123243-038, backup
/var/tmp/mc-rov-new-acceptance-start-green-ZHubzw.145 fuentes exactas, esquema privado
sin ACL pública ni historia retrospectiva; datos/config/stock/PDFs intactos, pruebas
restauradas y STAGING activo. Solo apertura y protecciones instaladas, sin UI ni
captura de resultados todavía. Próximo incremento: eventos nativos de rendimiento/
terreno y fallo interrumpido con evidencia, conservando el primer intento conjunto.

RED161 nativo confirmado y recibo revalidado20261106-121251-779:30 ausencias/131
controles verdes/0 errores; backup /var/tmp/mc-rov-new-acceptance-start-red-P2mSxJ.
Producto/config intactos, pruebas restauradas y STAGING activo. Implementación
local models/new_acceptance_start.py más import: episodio/attempt privados sin ACL,
apertura conjunta por MO/serie/RND/TRN autorizados, snapshot de ambos alcances,
idempotencia, capacidad interna y bloqueos de identidad/alcance. No resultados ni
UI todavía. GREEN161 preparado y NO ejecutado, dos archivos de producto,145 fuentes
esperadas. Script staging-new-acceptance-start-green.ps1; backup/freshDB recovery,
misma suite exacta. Black99/pylint10, AST/Bash/PS, parser2válidos/16rechazos y ejecución
local del preparador exacto aprobados. No entregar como flujo completo: eventos,
KPI/UI, concurrencia, regresión/revisión final siguen pendientes.
Intento GREEN20261106-122723-614 aprobó161/161 y verificación nativa de esquema/
historial, pero el grep del instalador buscaba MENU_AND_NO_CONFIG en vez del mensaje
SCHEMA_AND_NO_HISTORY emitido. Se recuperó correctamente, base fallida jZ0VNp
conservada y STAGING activo; no declarar instalación. Error de empaquetado reproducido
localmente mediante comprobación de igualdad entre marcador producido/requerido;
generador corregido, sin cambios al producto ni tests. Versión
consistent-schema-postcheck161-v2 preparada; repetir mismo script GREEN.

Auditoría nativa revalidada20261106-120322-119:7 modelos,144 fuentes y PID intactos,
rollback confirmado, work /var/tmp/mc-rov-new-acceptance-source-mkyHbR. Código MRP
instalado confirma que backorders conservan production_group_id y distribuyen
movimientos/series. Plan2026-11-06-new-acceptance-start.md: episodio explícito de
unidad nueva por empresa/serie con MO/grupo original, sin depender de recordatorios.
Primero apertura conjunta y protección; resultados/UI/KPI después. Tests nuevos:
30 contratos ausentes y4 controles nativos, más127 anteriores =161 focalizados;
total declarado1407. Script staging-new-acceptance-start-red.ps1 preparado, aún NO
ejecutado. Ningún modelo de producto nuevo implementado antes de RED. Black99/
pylint10, parser2válidos/16rechazos, preparador real/AST/Bash/PS locales aprobados.
Ejecutar RED161; exige solo30 ausencias y131 verdes,0 errores, pruebas restauradas.

Usuario confirmó que el intento formal incluye rendimiento y terreno y basta un
fallo real en cualquiera para adjudicar fallo. Lectura local muestra que el ciclo
de aceptación depende de política/control activos; el historial existente registra
selección de RND/TRN, no un veredicto formal congelado. No usarlo como sustituto del
primer intento ni exigir activar recordatorios para medir calidad. Falta identidad
estable de unidad fabricada frente a MO/backorders antes de definir nueva captura.
Consulta nativa READ ONLY preparada: staging-new-acceptance-kpi-source.ps1, baseline
144 del full1373; solo campos/relaciones y código de métodos de división/backorders
y emisión FEN. Sin registros individuales, permisos nuevos ni acciones de negocio.
Parser2válidos/14rechazos, AST/Bash/PS y guardas de solo lectura locales aprobados.
Auditoría aún NO ejecutada; producción/copia QA cerrada intactas. No se implementó
captura nueva ni se inventaron umbrales/protocolos por modelo.

Siguiente incremento en curso: adaptador Q1 de primera aceptación de reparación.
Regresión integral1373/1373 nativa aprobada y recibo revalidado20261106-113317-034,
backup /var/tmp/mc-rov-repair-first-pass-kpi-regression-smA0SI.1339 anteriores y34
nuevos descubiertos una vez por nombre,0 fallos/errores;144 fuentes y datos/config/
stock/historial/PDFs intactos, pruebas restauradas y STAGING activo. Servicio guardado
en commitc8116d8; revisión independiente sin hallazgos. Q1 de reparación validado
en STAGING para selección actual explícita, con cobertura; no tablero ni período/
elegibilidad empresarial completa. No desplegado en producción ni políticas reales
activadas. Siguiente: continuar las fuentes/capturas del catálogo empresarial;
primera aceptación de fabricación requiere su perfil/evidencia propios, no reutilizar
revisiones de diagnóstico ni contar este adaptador como todo Q1 entregado.

GREEN127 nativo aprobado y recibo revalidado20261106-112304-186, backup
/var/tmp/mc-rov-repair-first-pass-kpi-green-QeveTB.144 fuentes exactas instaladas,
sin retrospectivos ni cambios a configuración/stock/historial/PDFs; tests restaurados,
STAGING activo. Revisión independiente final del adaptador sin hallazgos accionables:
permisos, empresas, fuentes históricas, ordinales, flags sellados y cobertura cumplen
el plan. Regresión integral1373 preparada y aún NO ejecutada:1339 anteriores+34 nuevos,
comparación exacta por nombre sin sustituciones. Script
staging-repair-first-pass-kpi-regression.ps1; solo pruebas temporales, producto intacto.
Preparador exacto probado localmente, parser2válidos/19rechazos, AST/Bash/PS aprobados.
Pendientes: regresión nativa e integración/entrega; sin tablero nuevo ni despliegue real.

RED127 nativo confirmado y recibo revalidado20261106-104314-691:30 fallos de
adaptador ausente y97 controles verdes,0 errores; backup
/var/tmp/mc-rov-repair-first-pass-kpi-red-7zIpGz. Configuraciones/producto intactos,
tests temporales restaurados y STAGING activo. Servicio abstracto implementado
localmente en models/repair_first_pass_kpi.py, importa núcleo puro existente.
Sin ACL, interfaz ni esquema persistente nuevo. Identidades fuente y empresas se
autorizan antes de leer intentos privados; revisiones históricas restringidas
rechazan el episodio entero. Solo snapshots de veredicto/flags y ordinal histórico,
sin respuestas vivas para inferir aprobación ni datos privados en la salida.
Unitarias50/50, Black99/pylint10 aprobados. GREEN127 preparado y NO instalado:
staging-repair-first-pass-kpi-green.ps1, tres archivos de producto (import, cálculo
puro y adaptador),144 fuentes esperadas. Respaldo/recuperación freshDB, sin tocar QA
cerrada ni producción. Preparador real ejecutado localmente, validadores2válidos/
16rechazos y AST/Bash/PS aprobados. Falta GREEN nativo, revisión final y regresión.
Primer GREEN20261106-111443-049:126 verdes,0 fallos,1 error antes de consultar KPI;
la prueba readonly hacía revision.read() sin filtrar y computaba HTML privado sin
rol del equipo. Recuperación verificada y base fallida KyTIrT preservada, STAGING
activo. Se corrige solo esa comparación: snapshot SQL de columnas almacenadas
revisión/intento/orden, antes/después de la consulta, con flush/precommit previo.
No concede roles ni cambia producto; mismos127 contratos. Paquete GREEN actualizado
stored-evidence-readonly-fixture127-v2: transformación de un solo test fijada por
AST/hashes, recibo fallido/recovery comprobados. Repetir mismo script GREEN.

Contrato docs/superpowers/plans/2026-11-05-repair-first-pass-kpi.md. Nuevo test nativo
test_repair_first_pass_kpi.py:30 contratos del servicio ausente y4 controles nativos,
sumados a93 anteriores =127 focalizados. RED aún NO ejecutado; ningún adaptador nuevo
ni import de producto implementado. Script staging-repair-first-pass-kpi-red.ps1
preparado: transporte solo tests, baseline142 con vista ya reordenada, snapshot y
restauración de pruebas. Black99/pylint10, sintaxis AST/Bash/PS y validadores2válidos/
16rechazos aprobados. No confundir estas verificaciones locales con RED nativo.
Población explícita de órdenes seleccionadas; estados passed/failed/pending/unknown,
cobertura y tasa con denominador evaluable; sin período inferido ni tablero todavía.
Intento20261106-103333-602 conectó por SSH pero abortó antes de pruebas: preparador
remoto conservaba constante93 en vez de127. Producto/configuraciones intactos, tests
restaurados y STAGING activo; backupwXB77l. Error reproducido localmente ejecutando
el bloque real del preparador; generador corregido, misma suite/casos/aserciones.
Paquete ahora exact-server-preparer127-red-v2; comprobación del preparador completo,
validadores2válidos/16rechazos y sintaxis aprobadas. RED nativo aún pendiente; repetir
el mismo staging-repair-first-pass-kpi-red.ps1 actualizado.

Captura explícita e historial privado instalados solo en STAGING; producción40ce2fe
no cambia ni se activan cuentas/políticas reales. Rama feature/preparacion-uso-real.
Hitos locales:11f8dd6 captura;9ff4118 controles;cc8022e interfaz nativa.

- GREEN52 captura:20261104-165400-603, backup
  /var/tmp/mc-rov-repair-acceptance-green-HSL19z.
- GREEN72 permisos/origen/empresas/identidad/rollback:20261104-171248-523,
  backup /var/tmp/mc-rov-repair-acceptance-boundaries-DdstEn.
- RED82 interfaz:8 ausentes/74 controles; backupNwBEZ9. GREEN82/82 instalado y
  revalidado20261104-173022-174, backup
  /var/tmp/mc-rov-repair-acceptance-presentation-green-VrwEcR.142 fuentes exactas.
- Regresión completa1328/1328 verificada20261104-173604-112, backup
  /var/tmp/mc-rov-repair-acceptance-regression-F7Y66w.1282 anteriores+46 nuevos,
  sin sustituciones; cada caso por nombre,0 errores. Producto, datos, stock,
  permisos, historial y PDFs intactos; pruebas temporales restauradas y STAGING activo.

Interfaz: finalidad explícita, inicio de intento, fallo real con motivo e historial
HTML de solo lectura autorizado; sin ACL nueva ni acceso técnico a Ventana de acción.
Fixture UI asigna consulta del equipo solo a la cuenta transaccional, sin permisos
reales nuevos. No clasifica ni captura revisiones antiguas retrospectivamente.

Concurrencia7/7 nativa aprobada y recibo revalidado20261105-090113-594;
copia /var/tmp/mc-rov-repair-acceptance-race-yz8uRM y BD
mc_rov_repair_acceptance_ci_yz8uRM conservadas y bloqueadas. Producto intacto y STAGING
activo. Se comprobaron7 carreras con dos cuentas y conexiones independientes: inicio repetido, revisiones
competidoras, confirmación repetida, fallo repetido, reinicio y posterior aprobación,
rollback frente a confirmación, cambio de finalidad frente a inicio. Solo copia aislada
sin cron/correo, conserva y bloquea la copia al terminar; no instala ni reinicia STAGING.
Probador scripts/qa/repair_acceptance_concurrency.py, Black99/pylint10; parser2válidos/
26rechazos, AST/Bash/PS/hashgate locales. Preflight2026-11-05 corrigió solo el hash
del verificador para comparar bytes CRLF reales; regresión local añadida y aprobada.
Concurrencia nativa verificada7/7; sin cambios de producto desde full1328.

Revisión independiente solo lectura completada: tres defectos por corregir antes de
entregar. P1: cambios de nombre/secuencia o actualización del checklist bloquean cierre
normal y por fallo de un pendiente. P2: digest/snapshot no fijan el componente de chequeos
e inspecciones. P2: defaults de contexto eluden guard de creación final ya confirmada.
Informe local repair-acceptance-independent-review.json; los9 disparadores se
confirmaron en RED93/84controles, intento20261105-092032-493, backupWERXY1.
Correcciones instaladas en STAGING tras GREENfull1339/1339 revalidado
20261105-094259-101, backup /var/tmp/mc-rov-repair-acceptance-review-green-Zbbonp;
142 fuentes, datos/config/PDFs intactos, sin retrospectivos y pruebas restauradas.
Configuraciónschema2
con componentes congelados, guard de filas con locks reparación→revisión antes de
consultar finalidad, digest inicial reutilizado y validación de defaults efectivos.
Mismo revisor releyó el fix y su carrera adicional clasificación/inicio frente a edición
de inspección; resuelto por inspección, pendiente evidencia nativa ampliada.

GREENfull1339 conserva1328previos+11nuevos sin sustituir casos. Corrige solo captura
y vista; sin ACL ni esquema nuevo ni activación real. Relectura estática del mismo
revisor aprobada; octava carrera nativa aprobada; QA visual aprobada el 2026-11-05.

Concurrencia ampliada8/8 nativa revalidada20261105-100833-976. Copia
/var/tmp/mc-rov-repair-acceptance-race-UaTSL5 y BDmc_rov_repair_acceptance_ci_UaTSL5
preservadas y bloqueadas. Case8: ambosleenunset/sinrepair, clasificación+inicio confirman
primero; cambio tardío de componente se reintenta y rechaza,scope_verifiedTrue.
Cero intentos huérfanos/duplicados, primerrechazo y actor real conservados. FuenteQA
coincide con recibo; no cambio de producto desdeGREEN1339.

QA visual creada con staging-repair-acceptance-qa-users.ps1. Copia nueva y aislada en
8071; empresa/calendario nativos, usuariosmcqa.repair.final.taller/supervisor, empleados,
producto serial, cuatro series/órdenes/revisiones (DIAGNOSTICO/NORMAL/FALLO/HISTORIAL).
HISTORIAL usa acciones nativas de Taller y contiene rechazo→aprobación preservados.
Control automático propio apagado; sin políticas reales ni cambios enSTAGING/producción.
Cuentas copiadas inhabilitadas, técnico restaurado con credenciales aleatorias no
publicadas, QA sin System; cuentaSupervisor consulta equipo, Taller no recibe ese rol.
Warehouse/repair_type propios por fábrica nativa y ubicación válida explícita al crear
órdenes; no genera movimientos ni valida reparaciones. Password≥12 privado solo terminal.

Servidor temporal127.0.0.1:8071 con red limitada a localhost,cron/correo apagados,
filestorecopia, source142 hashes deGREEN1339 yrace8vinculados. Respalda/preserva copia;
fallo detiene y bloquea solo esaQA. Scriptcierre staging-repair-acceptance-qa-close.ps1
ya preparado. AST/Bash/PS/hashpreflight y checks estáticos de aislamiento/roles/4recorridos
aprobados; seed nativo y revisión visual ejecutados. Copia
mc_rov_repair_acceptance_qa_tnuRgD, work
/var/tmp/mc-rov-repair-acceptance-operational-qa-tnuRgD, empresa1503.
En el navegador integrado de Codex, Taller confirmó diagnóstico20527 y aceptación
normal20528; en esta última Confirmar aparece tras iniciar el intento, con identidad
bloqueada. Registró fallo con motivo en20529: queda borrador y permite nuevo intento.
Taller no ve la pestaña privada. Supervisor verificó el autor Taller y los resultados
de20528/20529; en20530 permanecen rechazo y aprobación posterior, sin borrar el primero.
Historial legible en claro/oscuro a1440x1000 y390x844; en móvil el contenedor desplaza
la tabla horizontalmente y la página conserva390px de ancho. Tema Sistema y viewport
original restaurados. Evidencia local repair-acceptance-visual-taller.json y cuatro
capturas repair-acceptance-history-{dark,light}-{desktop,mobile}.png.
Pendiente ejecutar staging-repair-acceptance-qa-close.ps1 para respaldar historial,
detener servidor y bloquear conexiones a esta copia, conservándola. No repetir seed.
Después conectar esta evidencia al cálculo KPI; tablero y preparación integral pendientes.

Corrección solicitada tras QA: historial «Aceptación final» al final del notebook,
después de Hallazgos. Movimiento local exclusivo de la página XML; permisos/campos
idénticos. Paquete staging-repair-acceptance-tab-order.ps1 preparado, aún NO ejecutado:
respalda BD/vista, verifica fuente anterior exacta, escribe solo la arquitectura de
la vista, conserva hashes de los demás archivos y datos de stock/reparación/intentos.
Actualiza la misma QA solo si su servicio sigue activo; no reabre una copia cerrada.
Validación local XML de equivalencia salvo orden y sintaxis Python/Bash/PS aprobadas.
Falta instalación nativa y revisión visual del nuevo orden; capturas anteriores
documentan la versión previa con historial primero. No repetir full1339 por este
ajuste exclusivamente visual salvo fallo o nueva evidencia.

Orden instalado y validado en ambas BD, intento20261105-110302-226, backup
/var/tmp/mc-rov-repair-tab-order-c4kTMU; STAGING activo, datos comparados intactos.
Visual IAB: recargar la revisión ya abierta conservó temporalmente el orden previo;
abrir directamente otra revisión20530 cargó Sellos/Mediciones/Chequeos/Hallazgos/
Aceptación final. Captura repair-acceptance-tab-order-verified.png confirma orden y
ambos intentos históricos intactos. No se repitió instalador ni se cambió producto
para resolver la vista abierta.

Copia QA cerrada y recibo local operational-qa-close-response.txt verificado el
2026-11-05: servidor detenido, conexiones bloqueadas e historial respaldado y
conservado; STAGING activo. No se borró la copia ni se tocó producción. Este incremento
de captura de aceptación final queda validado en STAGING; pendiente integración y
entrega, junto con el cálculo KPI que consumirá sus intentos. Siguiente trabajo:
conectar primer intento formal al indicador, excluyendo diagnósticos y preservando
el primer fallo aunque después haya aprobación. El tablero KPI aún no está entregado.

Usuario autorizó KPI, Compras/abastecimiento, agente IA Odoo/Telegram, datos maestros,
roles/permisos, procedimientos/capacitación, operación técnica, ensayo general y arranque.
Diseño: `docs/superpowers/specs/2026-11-03-preparacion-uso-real-design.md`.
Plan por proyectos: `docs/superpowers/plans/2026-11-03-preparacion-uso-real.md`.
Rama local `feature/preparacion-uso-real`, en el checkout ya aislado; baseline40ce2fe
y notas de cierre5ad4a9a conservadas. Producción no cambia.

Auditoría ejecutada y verificada: `installed-20261103-162622-901.json`,33 modelos,
READ ONLY/rollback,137 fuentes y PID intactos. Compras/purchase_stock instalados;
agentes IA ausentes entre los modelos registrados. Suplemento20261103-165902-021:
`ai` y `ai_app` disponibles pero sin instalar, manifiestos OEEL-1, ningún secreto leído.

Primer incremento KPI: núcleo puro local con16 pruebas GREEN tras RED14 fallos/2 controles,
sin consultas BD desde el núcleo. Plazo original/vigente separados y cobertura explícita;
Reparación no conserva plazo final histórico y no se reconstruye desde chatter.
Diseño: `docs/superpowers/specs/2026-11-03-work-kpi-design.md`.
RED36 confirmado, intento20261103-165902-021:30 fallos esperados y seis controles
nativos verdes, cero errores. STAGING activo; fuentes, datos y pruebas conservados.
Servicio KPI instalado en STAGING, sin nuevas ACL; filtra empresa/documento antes
de consultar historial privado, conserva fuentes archivadas autorizadas y cobertura.
GREEN36/36 verificado20261103-173705-971, cero fallos/errores; respaldo
`/var/tmp/mc-rov-kpi-service-green-QC9PNr`.139 fuentes exactas tras instalación;
pruebas temporales restauradas, datos/configuraciones/stock/historial/PDFs intactos.
La preparación corrigió UTF-8 del manifiesto y auxiliares QA (entorno, ValidationError,
dominio nativo id=0); conservó casos, aserciones y producto. Intentos fallidos y sus
recuperaciones se conservan en `.tmp/preparacion-uso-real-pilot`.

Regresión completa1282/1282 verificada20261104-091932-672,1246 anteriores más36 KPI,
cero fallos/errores y descubrimiento exacto por nombre. Respaldo
`/var/tmp/mc-rov-kpi-regression-gPJAxl`, producto/datos intactos, pruebas restauradas,
STAGING activo. El tablero visual, revisión final e integración siguen pendientes.
Producción6.0 intacta; no activar responsables reales ni reabrir la copia QA cerrada.

**Revisión de alcance2026-11-04:** el usuario señaló que no se había acordado el
catálogo de KPI empresarial y pidió investigar Odoo, métricas típicas y giro ROV antes
de continuar. Investigación terminada y añadida a
`docs/superpowers/specs/2026-11-03-work-kpi-design.md`, sección Revisión del catálogo.
Odoo19 sí trae análisis de reparaciones; necesita fecha/población correcta para
terminadas por período. Reutilizar producción, compras, inventario y PLM donde sirvan;
adaptar cliente/series/hallazgos y capturar primer veredicto/bloqueos para tasas históricas.
MTBF de Mantenimiento Odoo no equivale a fiabilidad de la flota ROV por horas de uso.
Prioridades/fórmulas/metas finales siguen como propuesta, no aprobación del usuario.
No continuar implementación de la interfaz como si ese catálogo ya estuviera acordado.
Propuesta externa recibida y contrastada:23 candidatos,11 iniciales y panel de
cobertura; no se suman a la lista anterior. Revisión guardada al final del diseño.
Conservar cohortes maduras, compromiso original y cobertura; precisar primer intento
por episodio, deduplicación de incidentes, poblaciones de cobertura, bloqueos efectivos
y significado de fechas reales. Auditar datos ya existentes antes de crear13 capturas.
La clasificación/prioridades/fórmulas corregidas siguen pendientes de acuerdo; sin
cambios de producto ni despliegue por la recepción de la propuesta externa.

Consolidación autorizada2026-11-04: catálogo único en
`docs/superpowers/specs/2026-11-04-kpi-catalogo-consolidado.md`,22 familias,
11 fichas iniciales (F1–F6/Q1–Q4/A1), D1 y paneles P-NC/P-PRE/P-ET aparte.
Revisión independiente de conteos, fórmulas y casos aplicada: compromisos únicos,
reapertura/recierre, intentos inválidos, cohortes con dictamen pendiente y reversos.
Definiciones de negocio siguen propuestas; sin metas ni ventanas adoptadas.
F3 acordado2026-11-04: promesa original en Odoo al aceptar el cliente trabajo y
fecha; cambios con motivo/autor y comparación con salida validada del taller.
Sin fecha acordada, sin compromiso definido. Salida registrada no equivale a
recepción en destino, cierre técnico o FEN. Documento/vínculo y roles pendientes.

Auditoría complementaria **ejecutada y revalidada**, intento20261104-115911-124:
34 modelos, READ ONLY/rollback,139 fuentes y PID intactos, STAGING activo;
sin instalar/reiniciar ni tocar copia QA o producción. Recibo coincide exactamente
con JSON guardado. Evidencia workspaceCode `.tmp/preparacion-uso-real-pilot/`
`catalog-source-installed-20261104-115911-124.json`; trabajo remoto
`/var/tmp/mc-rov-kpi-catalog-source-fkOLHT`. Mapa y brechas añadidos al catálogo.
Reutilizar órdenes/series/movimientos, HH/empleado/causas, revisiones/chequeos y
catálogos; no duplicar su captura. Quedan historia de promesa original/primer
veredicto, bloqueos efectivos y relaciones de retorno/retrabajo por especificar.
En esta copia no hay salida interna→cliente done ni compras; conteos incluyen QA
y productos no ROV, sin rendimiento real ni inferencia sobre producción. Campos
editables y métodos delegados no prueban historia inmutable ni cadena nativa completa.
Revisión independiente Q1–Q4 confirma brechas y reutilización; sin cambios de producto.
El usuario aceptó el circuito propuesto de promesa original/cambios/salida; hoy no
se formaliza así. Reutilizar commitment_date donde corresponda, sin crear ventas
ficticias para medir reparación ni equiparar fecha interna a compromiso. Acuerdo
de negocio documentado; circuito aún no implementado. Q2 acordado2026-11-04:
180 días de observación desde salida del taller, independiente de garantía comercial;
interpretación de especificación: días corridos, sin equipararlos a seis meses.
Tasa solo con cohortes que completan180 días y cobertura efectiva; visitas recientes
en seguimiento y retornos conocidos visibles aparte, sin contarlos como cero fallas.
Caso de control:10 visitas maduras/2 afectadas/3 retornos más4 recientes =2/10.
Q1 acordado: cuenta primer pase aprobado con observaciones solo informativas si
cumple todas las pruebas obligatorias y no requiere corrección/reensayo.
Liberación acordada: pruebas obligatorias aprobadas, documentación requerida
completa y ninguna NC bloqueante pendiente; separada de salida física registrada.
F2 acordado: detención real, no solo alerta material; causas repuestos/materiales,
cliente (autorización/información), ingeniería, documentación, personal/equipo de
prueba, servicio externo y Otro con explicación. Unión de intervalos para tiempo
total; propuesta de diseño conserva duración por causa no aditiva, sin reparto
arbitrario de solapes. Calendario del tablero acordado: Santiago, lunes–domingo y
meses/años calendario; plazos laborales mantienen calendario operativo.
No repetir auditoría ni suite1282 sin cambio relevante; sus pruebas no aprueban
automáticamente las once definiciones empresariales ni un tablero nuevo.

Primer incremento empresarial local, aún sin instalar: plan
`docs/superpowers/plans/2026-11-04-business-kpi-quality-foundation.md`, nuevo núcleo
puro `models/business_kpi_metrics.py`, sin import Odoo/__init__, ACL ni vistas.
Reglas de retornos180, primer pase y liberación implementadas;50/50 unitarias
(34 nuevas/16 anteriores), Black99 y pylint10. Revisión independiente corrigió tres
P2 con RED34/9 fallos/0 errores antes de GREEN: fallo real no se vuelve desconocido
por invalidación, retornos sin fecha conservan relación/existencia y cualquier
retorno se cuenta aparte del relacionado. Flags mal tipados rechazados.
Faltan captura durable, adaptadores autorizados, cálculos de flujo/proveedores,
tablero y QA instalado; la suite nativa1282 no se declara reejecutada por este paso.
Configuración técnica STAGING consultada y revalidada20261104-145645-429:25 chequeos
activos,18 rendimiento/24 reparación/18 terreno (con solapes);1 punto quality.point
inactivo y9 tipos quality.point.test_type. quality.test_type no registrado; cinco
modelos presentes. No hay campos de versión/obligatoriedad/producto en mc.rov.chequeo;
no concluir que chequeos activos sean perfiles aprobados por modelo. Semillas no
son perfiles vigentes. Divergencia continuo/terreno local por verificar antes de
usar el confirmador como protocolo KPI; no corregida ni tratada como norma nueva.
Recibo profiles-source revalidado contra139 hashes e idéntico al JSON guardado.
READ ONLY/rollback y PID conservados, STAGING activo; sin instalar/reiniciar ni tocar
QA/producción. Evidencia workspaceCode `.tmp/preparacion-uso-real-pilot/`
`profiles-source-installed-20261104-145645-429.json`; trabajo remoto
`/var/tmp/mc-rov-kpi-profiles-source-sHqsH1`. No reactivar punto inactivo ni copiar
semillas sobre configuración existente. Siguiente incremento: captura durable de
configuración/veredicto del intento formal, con reapertura conservando original;
observaciones informativas frente a correcciones requieren clasificación explícita.
Usuario propone revisión final de reparación; se recomienda usarla como comprobación
formal del trabajo terminado, diferenciada explícitamente del diagnóstico y pruebas
durante intervención. Rendimiento/terreno solo cuando requisitos aplicables lo exijan;
no convertir esa condición en exigencia nueva para todas las reparaciones.
No contar primer diagnóstico/retest/comparación de cable como presentación formal
solo por confirmar una revisión; motivo actual no identifica aceptación final.
Vínculo al episodio final pendiente de implementación. Casos futuros del adaptador:
diagnóstico fallido fuera del primer pase; primer final fallido seguido de aprobado
conserva primer pase fallido. No se han cambiado pruebas ni workflow instalado.
Siguiente plan preparado: `docs/superpowers/plans/2026-11-04-repair-acceptance-history.md`.
Captura final explícita, snapshots inmutables por orden/serie y protección de lectura
por origen; confirmaciones repetidas no duplican, reapertura no borra primer intento.
Primer paso pendiente: fixtures/RED nativo test-only; no hay producto de captura escrito
ni instalado y no se ha declarado una nueva suite nativa aprobada.
RED inicial de captura preparado: `tests/test_repair_acceptance_history.py`,16
casos (13 contratos ausentes y3 controles nativos), más36 KPI anteriores =52.
Fixtures reutilizan RevisionCommon y action_confirmar real; sin _emitir ni estados
forzados para simular captura. Cubre diagnóstico/final, identidad, inicio repetido,
snapshot/actor, confirmación repetida, reapertura, catálogo, interrupción incompleta,
forja de estado e historial sellado. Casos adicionales de empresas/origen y rollback
siguen pendientes antes del GREEN integral; este primer lote no los sustituye.
Paquete workspaceCode `.tmp/staging-repair-acceptance-history-red.ps1`, marcador
final-repair-native-history52-v1, baseline instalado139. Respaldo/restauración de
pruebas y reinicio solo STAGING; protege snapshot negocio/stock/historial/PDF.
Black99/pylint10, AST1298 declarados/52 focalizados, Bash, PowerShell/preflight real
y lector2válidos/16rechazos aprobados. RED nativo NO ejecutado; no hay código de
captura implementado. Esperado13FAIL/39PASS/0ERROR; no aceptar fallos de fixture.

RED52 confirmado y revalidado20261104-154312-684:13 fallos esperados/39 controles
verdes/0 errores, nombres exactos. Respaldo `/var/tmp/mc-rov-repair-acceptance-red-w3s4FT`;
139 fuentes y datos/configuraciones conservados, pruebas restauradas y STAGING activo.
Se conserva ese recibo y sus logs; el estado preparado anterior queda superado.

Implementación LOCAL sin instalar ni commitear producto hasta GREEN nativo:
models/repair_acceptance_history.py y repair_acceptance_capture.py, más models/__init__.
Modelo privado sin ACL pública ni nueva regla, siguiendo historiales existentes;
capacidad interna no serializable para crear/sellar, lectura autorizada por origen
y empresa antes de sudo. Bloqueo ordenado del padre y ordinal único; inicio repetido
no duplica, reapertura conserva intento cerrado, interrupción requiere fallo real.
Identidad protegida tanto en revisión como en orden; diagnóstico queda por vía nativa.
Instantánea conserva configuración, resultados,51 campos escalares propios candidatos
(solo almacenados/sin grupo; excluye correo heredado), cliente/producto de la visita,
autor de cuenta y empleado informado. No deriva personas desde cuenta compartida.
Black99/pylint10 y AST aprobados; todavía SIN prueba runtime de estos dos modelos.

GREEN52 preparado: workspaceCode `.tmp/staging-repair-acceptance-history-green.ps1`,
marcador final-repair-immutable-history52-v1. Revalida RED y mismos tests sin relajar
aserciones; parchea3 fuentes, producto instalado139→141. El núcleo empresarial puro
e1fa472 sigue local y no se incluye innecesariamente en este parche de captura.
Respalda BD/fuentes y recupera en base nueva si falla, conserva la fallida, restaura
tests y reinicia STAGING. Protege stock/configuración/historial/PDF y exige0 intentos
reales/retrospectivos y0 revisiones antiguas clasificadas final al verificar.
Paquete y recuperación: Bash/AST/PS, preflight de hashes y parser2válidos/16rechazos
aprobados. NO ejecutado remotamente. Matriz ampliada de permisos/rollback, concurrencia,
interfaz, suite integral y revisión independiente final siguen pendientes.

Propuesta inicial de KPI: pendientes/vencidos, cumplimiento de plazos, tiempos de
resolución y rechazos/reaperturas. Núcleo y servicio tienen fórmulas especificadas;
rechazos y reaperturas se definirán por flujo en otro incremento, sin contarlos por run;
no inferir personas desde cuentas compartidas ni medir QA como rendimiento real.
Compras/IA requieren planes específicos según las funciones instaladas. Credenciales,
responsables, umbrales y activaciones reales siguen sin fijarse; no suponerlos.
Defontana/SII permanece fuera de este programa.

## Producción instalada: Inventario y cierre real de actividades — 2026-11-03

**19.0.25.6.0 instalada y verificada**, commit `40ce2fe`, [PR #113](https://github.com/amonpxh/mc_rov/pull/113).
CI del PR y de main: 1246 casos exactos, cero fallos y errores; formato aprobado.
STAGING: 94 pruebas de navegador, carreras aisladas 6+4, QA Taller/Supervisor y
calendario en ambos temas y cambios de ancho aprobados. Revisión independiente aprobada.
Copia `mc_rov_inventory_qa_wamR0o` cerrada, con historial conservado y conexiones bloqueadas.

Recibo productivo `INVENTORY_PRODUCTION_DEPLOY=PASSED`; Odoo activo desde
2026-11-03 19:03:58 UTC. Respaldo: `/var/backups/mc-rov-prod-inventory-activities-yu8541`.
Verificados esquema, permisos, protección de cierre manual en los seis flujos y vistas
nativas. Existencias, operaciones, políticas, calendarios, historial y PDFs emitidos
conservados; cero cuentas, actividades, políticas e historial de Inventario nuevos.
Solo se renovó `write_date` de las series 3 y 5, diferencia previamente diagnosticada.
Evidencia local del paquete: `.tmp/prod-inventory-activities` en el workspace Code.

Queda preparar el uso real: definir responsables, calendarios y tipos de operación,
acordar los KPI mínimos y activar las políticas elegidas. La instalación no activó
automatismos reales ni reconstruyó pendientes antiguos. No repetir el instalador.

## Inventario: Task3 guardada; RED315 del filtro en Trabajo asignado preparado — 2026-10-30

Protecciones296nativas guardadas`b76b10a`, hooks aprobados y task-done3 revalidado8b6..b76. Task4BASEb76/brief leído; solo pruebas nuevas en test_work_assignment_process.py:11contratos de opciónInventario/stockacceso/solo picking/títuloindependiente/ninguno/empleado/mío-equipo/empresa/origenrestringido/dominiodinámico/sinProyectos/tiposmanualesypropios, más2controlesnativos. Seis casos anteriores de procesos idénticos porAST.296anteriores+6procesos+2controles+11nuevos=**315total**.

`.tmp/staging-inventory-activity-process-red.ps1`, marcador `picking-process-scope-and-capabilities-red-v1`:solo pruebas temporales/respaldo/restaura/reiniciaSTAGING y protege133fuentes/snapshotcompleto stock/permisos/calendarios/Ingeniería/PDFs. Exige11fallos nuevos concretos (10MissingInventoryProcess y uno exclusión de Sin proceso vinculado),304verdes y0errores/descubrimiento315exacto. Black99/pylint10/hooks/AST/PS/Bash/hashgate real/replaypayload/lector7casos aprobados. **RED315 aún NO ejecutado; mc_rov_work_assignment.py NO modificado**. Antes de productoTask4 faltaRED. Interfazactual carga opciones dinámicamente;63HOOTlocales existentes y3controles nuevos de selección/retorno/sinacceso pendientes de preparar/ejecutar, sin forzar fallos donde UI ya soporte opciones genéricas. Luego Task5suiteintegrada/concurrencia/QA/retiro/revisiónindependientefinal/entrega; producción5.0 y destinatarios reales intactos.

## Inventario: protecciones y auditoría instaladas en STAGING296/296 — 2026-10-30

GREEN intento `20261030-153503-969`:296/296exactos,0fallos/errores;19controles nuevos y253previos incluidos40regresionesIngeniería verdes. Postchecks APIprivada/menú/ACL/no configreal/historialreal/hash133 y snapshotstock/permisos/calendarios/Ingeniería/PDF intactos; pruebasrestauradas/STAGING activo. Respaldo `/var/tmp/mc-rov-inventory-boundaries-green-j4OVOZ`. Recibo/log/nombres/todos hashesProducto+pruebas revalidados con verify-task3-receipt.py. Datosproductivos/activaciónreal sin cambios, producciónIngeniería19.0.25.5.0 main6b.

Task3 completa: guardar y seguir Task4 filtroInventario enTrabajoasignado, manteniendo alcance/empresa/empleado/permisos y sin agregar vínculo aProyecto. Luego Task5 concurrenciaaislada/suitecompleta/QAmanual/retirada/revisiónindependientefinal/PR/CI/entregaautorizada. Todavía no activar destinatariosreales ni scheduler/Compras.

## Inventario: RED296 confirmado; protecciones y auditoría GREEN preparados — 2026-10-30

REDv2 intento `20261030-151650-738`:24fallos nuevos concretos/272verdes/0errores/296exactos;253anteriores y19controles nuevos pasan, incluido cambioempresa ya protegido. Respaldo `/var/tmp/mc-rov-inventory-boundaries-red-BQhUos`, pruebasrestauradas,132fuentes/config/stock/PDFs intactos y STAGING activo. Lectorexacto revalidado contra log deesteintento.

Task3 **local, aún sin instalar**: nuevo inventory_activity_source.py, ampliaciónLifecycle y unimport (3archivos). APIprivada _runs exige lectura/permiso solicitado/empresa delactor antes deconsultahistorialsudo. Picking protegido enempresa/tipo/src/dst conpendiente, cantidades/componentes/reservaspermitidos. Borradosdocumento/ciclo/run explicanhistorial. Mailcallbacks limitados atipospropios y vinculación real, temporalesignorados; hecho/cancelación/archivo/unlink guardanactor/fecha/motivo sin validar stock. Repartovalida destinatarioactivo/interno/empresa/derechos sobre documento en su propio contexto, sinexpandirempresas. Fecha soloasistente con coordinación/motivo/capacidadenmemoria; lógica deautorización ASTidéntica aIngeniería revisada. Conservaplazoactual/original y captura fechafinal aunque mismo writearchive; pausa noimpideauditardecisiones. Actividadesnativas/homónimas quedanindependientes.

`.tmp/staging-inventory-activity-boundaries-green.ps1`, marcador `source-privacy-and-manual-history-green-v1`, **296mismoscasos**: respaldoBD/fuentes y recuperaciónenbasenueva si falla, preservando política y eventosTask2/bloqueandofallida. Postchecks fuentes133/APIprivada/ACL/tipos/0configreal/0historialreal y snapshotcompletoStock/Ingeniería/PDF; restaura pruebas y reiniciaSTAGING. No cambiaACL/vistas/calendarios/recipientes reales ni producción. Black99/pylint10/AST/PS/Bash/hashgate real/replaypayload/lector6casos aprobados. GREEN nativo NO ejecutado, Task3abierta y producto sincommit; después seguirTrabajoasignado/regresiónintegrada/concurrencia/revisiónindependientefinal/QA/entrega.

## Inventario: RED296 v1 diagnosticado; fixture y clasificación corregidos en v2 — 2026-10-30

Intento `20261030-125437-927`:296exactos,24fallosnuevos/1error/271verdes;253anteriores pasan. Errorúnico: al agregar componente, producto copiado llega sinproduct_id al movimiento. Fixture ahora crea otro product.product almacenable con campos nativos explícitos y exige variante persistente; conserva las tres aserciones de negocio (2componentes/mismorun/pendiente) y todos296nombres. Cambioempresa ya estaba protegido en Task2 y pasó; pasa a controlverde obligatorio. Reasignación sin acceso sí falló; pasa a fallo requerido. Puerta sigue24fallos concretos y ahora19controles nuevos verdes, sinerrores/regresiones. Producto132hashes y snapshot idénticos; ningún callback/SourceTask3 implementado. Respaldo `/var/tmp/mc-rov-inventory-boundaries-red-3qRcYS`, pruebas restauradas/STAGING activo, producción intacta.

Paquetes/logs v1 archivados y diagnóstico guardado. ASTsolo1métodofixturemodificado, asercionesfinalesintactas. Verificacioneslocales inicialmente bloqueadas por falta de créditos de revisión automática; reanudadas y aprobadas después del go: Black99/pylint10, AST/PS/Bash/hashgate/replay/lector9casos. **REDv2 nativo pendiente**. Ejecutar `.tmp/staging-inventory-activity-boundaries-red.ps1`, marcador `explicit-component-and-existing-company-control-red-v2`, exigir24FAIL/272PASS/0ERROR/296exactos. No escribir productoTask3 hasta confirmación.

## Inventario: Task2 guardada; RED296 de fronteras preparado — 2026-10-30

Eventos/partiales213nativos guardados en`8b6a282`, hooks aprobados; task-done2 revalida recibo actual y BASEb8..8b6, Task3 iniciada BASE8b6 y brief cotejado con plan. Pruebas nuevas guardadas`4f0bf06`:43fronteras de decisionesmanuales/identidad/privacidad. Incluye hecho/cancelación/archivo/unlink con actor/motivo sin validar stock, captura e herencia de plazo reprogramado, autorización no falsificable con motivo/coordinación, reparto/empleado, protección empresa/tipo/ubicaciones/origenactividad, historialprivado, contextoempresa/restricciones/portal, pausas y temporales. Se permite cantidades/componentes/reservas. Caso combinado reprogramar+archivar usa asistente real y delegado write completo, misma regresión anteriormente encontrada en Ingeniería.

Retiene213casos anteriores+40regresiones de fronteras/revisión final Ingeniería: **296total**. `.tmp/staging-inventory-activity-boundaries-red.ps1`, marcador `source-privacy-and-manual-decisions-red-v1`; solo pruebas temporales/respaldoBD/restauración/reinicioSTAGING. Exige24fallos nuevos concretos y18controlesnuevos verdes,253anteriores todosverdes,0errores y descubrimientoexacto296. El caso restante de asignación a cuenta sin acceso puede revelar una protección nativa ya existente.132fuentes/snapshotcompleto ACL/reglas/stock/calendarios/Ingeniería/PDF intactos. Black99/pylint10/hooks/AST/PS/Bash/hashgate real/replaypayload/lector9casos aprobados. **RED296 nativo NO ejecutado, productoTask3 NO implementado**: inventory_activity_source.py ausente y callbacksInventorymanuales pendientes. No tocar producción/realactivation; una revisión independiente final al terminarTask4/QA.

## Inventario: eventos y parciales instalados en STAGING213/213 — 2026-10-30

GREENv2 intento `20261030-123343-996`:213/213 exactos,0fallos/errores; snapshotcompleto de permisos/stock/config/Ingeniería/PDF intacto, menú/servicios/0configreal/0historialreal/hash132 aprobados, pruebasrestauradas/STAGINGactivo. Respaldo `/var/tmp/mc-rov-inventory-events-green-KKR4p1`. Recibo actual/log/nombres/hasheslocales revalidados. Generación por confirmación nativa, cierre real, reservas sin cierre, parcialesanidados con compromiso heredado y devoluciones en ciclo nuevo aprobados; realactivationoff/noProdchange. Task2 completa; guardar y seguir Task3pruebas de decisionesmanuales/identidad/privacidad con213anteriores, sin implementarantesRED. ProducciónIngeniería19.0.25.5.0 intacta, una revisiónindependientefinal al cerrarInventario.

## Inventario: GREEN213v1 recuperado; firma nativa y prefijos QA corregidos en v2 — 2026-10-30

Intento `20261030-122129-653`:213casos exactos,196verdes/0fallos/17errores.16errores tienen la misma causa: StockMove._action_confirm exige create_proc, usado por _create_backorder, y el observador nuevo lo omitía; el17 es fixture con prefijoQAII compartido por incoming/internal, descubierto al hacer flush nativo. Recuperación comprobada, respaldo `/var/tmp/mc-rov-inventory-events-green-taDOHH`, fallida `odoo_staging_failed_inv_evt_taDOHH` conservada bloqueada, pruebas restauradas/STAGING activo. Producción intacta.

Corrección mínima: solo firma/passthrough InventoryMoveEvents._action_confirm(merge=True,merge_into=False,create_proc=True), reenviando create_proc literal a super; único método de producto cambiado (AST). Fixture solo cambia sequence_code de QAI+primera letra a QAI+code completo para distinguir3tipos, sin tocar aserciones/nombres213. Todos los demás hashes de producto/pruebas iguales av1. Fuente nativa auditada de5overrides coincide exactamente; reproducción localv1 TypeError y regresiónv2 con create_proc=False/True pasa, prefijos únicos3 comprobados. Paquetev1 archivado, builder exige únicamente esa sustitución de fixture respectoREDoriginal. Black99/pylint10/AST/PS/Bash/hashgate/replay/checker6aprobados. **GREEN nativo sigue pendiente**: repetir `.tmp/staging-inventory-activity-events-green.ps1`, marcador `native-confirmation-signature-unique-qa-sequences-green-v2`, mismos213casos. No commitear producto/avanzarTask3 antes deGREEN.

## Inventario: RED213 nativo confirmado; generación/cierre GREEN preparados — 2026-10-30

RED de eventos intento `20261030-115455-377`:32fallos nuevosMissingEvent y181verdes/0errores/213exactos; controles nativos6 y175anteriores pasan. Respaldo `/var/tmp/mc-rov-inventory-events-red-kuOqr7`, pruebas restauradas,130fuentes/stock/config/PDF intactos y STAGING activo. Pruebas guardadas`d861e79`, Task1guardada`b8deb0d`.

Implementación **local, todavía sin instalar** de Task2:2servicios y modelos/__init__ (3archivos), sin cambios a política/calendario/ACL/vistas ni otras fuentes. Hooks de picking create/write/confirm/assign/done/cancel/backorder y move create/write/confirm/assign/done/cancel conservan resultados nativos, capturan estados calculados y documentos resultantes tras merges; consolidan eventos anidados con identidad no falsificable por RPC. Cicloúnico/runúnico, bloqueoSQL ordenado/noop para retries REPEATABLE READ, solo después de derechos sobre picking. Restantes heredan límiteoriginal/vigente del padre desde su backorder_id nativo aunque el enlace de movimientos llegue antes de retornar _create_backorder; devoluciones generan ciclo nuevo. Solo propiasactividades cierran, reserva no valida/cierra; pausa permitecierres. Configincompleta se explica sininventarDev.

`.tmp/staging-inventory-activity-events-green.ps1`, marcador `native-stock-events-partials-green-v1`:213casos mismosnombres/aserciones/payloadtests, respaldoBD/fuentes, recuperación en base nueva preservando política instalada y bloqueando fallida, testsrestore/reinicio. Snapshot completo incluye todasACL/reglas/4tablasInventario, serviciosdeclarados y políticaoff/0historial/cuentas reales;132fuentesesperadas. Black99/pylint10/AST/PS/Bash/hashgate real/replaypayload/lector6casos aprobados. **GREEN213 nativo NO ejecutado**, Task2abierta, no commitear producto hasta resultado. ProducciónIngeniería5.0 y activaciónreal intactas; siguen después fronteras/decisiones/Trabajoasignado/concurrencia/revisiónindependientefinal/QA/entrega.

## Inventario: Task1 guardada; RED213 de eventos preparado — 2026-10-30

Task1 configuración instalada/175nativos aprobados y guardada commit`b8deb0d`, hooks aprobados; ledger task-done1 registra6b..b8, Task2brief extraído BASEb8. Nuevas pruebas de Task2:32contratos de creación/confirmación/reserva/cierre/cancelación/parciales/devoluciones/plazos heredados/pausas/tipos elegidos y6controles de stock nativo. Conserva175anteriores, **213total**. Helpers ejercen quantity/picked nativos, asistentes stock.backorder.confirmation/process y stock.return.picking/action_create_returns, sin estados forzados ni mocks de stock; solo reloj de confirmación fijado y cantidadesQA transaccionales. Fuentes del inventario instalado y APIs oficialesOdoo19 consultadas; controles nativos deben confirmar compatibilidad de la instancia.

`.tmp/staging-inventory-activity-events-red.ps1`, marcador `native-stock-events-and-partial-wizards-red-v1`: solo pruebas temporales, respaldoBD, restaura pruebas/reinicia STAGING, verifica130fuentes/snapshot completo incl4modelosInventario y todosACL/reglas/stock/calendarios/Ingeniería/PDFs. Espera32fallos nuevosMissingEvent/181verdes/0errores/213exactos; no acepta regresiones previas ni errores de fixtures. Formato99/pylint10/hooks/PS/Bash/AST/hashgate real/replaypayload/lector7casos aprobados. **RED213 nativo aún NO ejecutado; generación/cierre NO implementados**. Producción5.0 y destinatarios reales intactos. Siguienteacción ejecutar wrapper en terminalusuario, antes de escribir productoTask2.

## Inventario: configuración instalada en STAGING175/175; siguen eventos nativos — 2026-10-30

GREENv3 intento `20261030-114547-015`:175/175 exactos,0fallos/errores; configuración/stock/PDF/Ingeniería anteriores intactos, menú/ACL/reglas/defaults/historialvacío/hash130 aprobados, tests restaurados y STAGING activo. Respaldo `/var/tmp/mc-rov-inventory-policy-green-VjJKV9`. Recibo revalidado con log actual y hashes locales. Política desactivada/default3laborables y selección explícita por tipo instaladas; ningún destinatario/regla real o pendiente generado. Producción continúa Ingeniería19.0.25.5.0 main6b. Task1completa, sigueTask2 RED de confirmación/cierre/parciales nativos con los175casos previos; todavía no implementar generación antes del RED. Una revisión independiente final al terminar Inventario.

## Inventario:175/175 verdes; verificador de rol corregido, instalación aún recuperada — 2026-10-30

Intento `20261030-113527-741`:175/175 exactos,0fallos/0errores y snapshot de configuraciones intacto. Falló solo postcheck del instalador: seleccionaba primerusuario interno como coordinador y get_view denegó su acceso correctamente. Se corrigió únicamente selector del verificador a miembros reales de Coordinar asignaciones; si no existen, se informa explícitamente, sin conceder grupos ni inventar cuentas. Producto9archivos y todos los módulos de175pruebas conservan hashes de v2. Reproducción local del selector con primerusuario no autorizado/segundo autorizado y ninguno autorizado pasa; paquete/AST/PS/Bash/hashgate/replay/checker pasan. Recuperación nativa comprobada: fallida `odoo_staging_failed_inv_HuBzqT` conservada bloqueada, backup `/var/tmp/mc-rov-inventory-policy-green-HuBzqT`, pruebas restauradas/STAGING activo. **Instalación GREEN completa todavía pendiente**, Task1 abierto. Repetir mismo wrapper con marcador `verified-coordinator-view-postcheck-green-v3`. Producción intacta.

## Inventario: GREEN v1 recuperado; tres expectativas nativas corregidas en v2 — 2026-10-30

Intento `20261030-112942-838`:175 casos exactos,172verdes/0fallos/3errores. Las tres protecciones entre empresas sí rechazaron calendario/empleado/tipo extranjeros mediante `odoo.exceptions.UserError` de `_check_company`; las pruebas esperaban la subclase `ValidationError`. Misma convención nativa ya usada en Aceptación/Calidad. Solo se cambió esa expectativa en tres casos y se añadió import UserError; nombres175 y demás aserciones intactos. Producto9archivos/hashset130 exactamente igual a v1. Recuperación comprobada en log, base fallida `odoo_staging_failed_inv_e2Oywl` conservada bloqueada, respaldo `/var/tmp/mc-rov-inventory-policy-green-e2Oywl`, pruebas restauradas y STAGING activo. Producción intacta. Paquetev1 archivado; builder exige diff textual exacto autorizado para las3pruebas y conserva REDv2original. Black99/pylint10/PS/Bash/AST/hashgate/replay/lector6casos aprobados. Repetir mismo `.tmp/staging-inventory-activity-policy-green.ps1`, marcador `native-company-exception-contracts-green-v2`. **GREEN todavía pendiente**; no avanzar Task2 hasta175/175 y verificaciones nativas.

## Inventario: RED175 confirmado; configuración GREEN preparada — 2026-10-30

- RED nativo v2 intento `20261030-111305-206`: exactamente43 fallos nuevos esperados,132casos verdes y0errores; nombres/multiplicidad validados. Respaldo `/var/tmp/mc-rov-inventory-policy-red-M7Fctt`; pruebas restauradas, fuentes/configuraciones/stock intactos y STAGING activo.
- Rama `feature/inventory-activities`, base main6b08308. Implementación **local, todavía sin instalar**: política por empresa desactivada/default3díaslaborables, reglas por tipo incoming/outgoing/internal explícito, destinatario en contexto propio, calendario compartido existente y límite nativo anterior; historial privado sin ACL pública. Solo configuración/esquema/tipos/vista, sin generación ni cierres todavía. Ingeniería producción5.0 entregada sigue intacta.
- GREEN175 preparado: `.tmp/staging-inventory-activity-policy-green.ps1`. Respalda BD/fuentes, recuperación en base nueva si falla, restaura pruebas/reinicia STAGING. Protege124fuentes previas salvo3integraciones y añade6archivos; valida2ACL/2reglas nuevas exactas, historial/configuración nuevos vacíos, stock/calendarios/Ingeniería/PDFs previos intactos. Conserva versión nominal STAGING2.0, local5.0; no crea cuentas/políticas reales ni toca producción.
- Formato99/pylint10, XML/AST/PS/Bash, hashgate real PowerShell, replay de payload y6casos positivos/negativos del lector exacto aprobados. **GREEN nativo no ejecutado**. Task1 queda abierto hasta175/175 y verificación nativa; no solicitar nuevo go ni revisión parcial. Luego eventos/generación/cierre y revisión independiente final de Inventario.

## Ingeniería: validación cerrada; entrega19.0.25.5.0 preparada en rama — 2026-10-29

- Implementación y tres hallazgos de revisión corregidos (commit `67622aa`): **979/979** nativos, seis carreras simultáneas y QA práctico de Supervisor/Taller aprobados. Evidencia en [validación de Ingeniería](qa/2026-10-29-engineering-activities.md); logs completos en `.tmp/engineering-activity-pilot/`.
- Copia QA1PdSGX cerrada: servidor detenido, historial respaldado y conexiones bloqueadas. STAGING activo; producción sigue **19.0.25.4.1**, sin Ingeniería ni activación de cuentas reales.
- Versión local **19.0.25.5.0**. `origin/main` consultado, permanece en `d6f5efe`; el cambio de versión es solo metadato. Rama `feature/design-inventory-activities`, entrega funcional solo Ingeniería. Automatismos de Inventario siguen en plan separado.
- Pendientes: decisión de integración, publicación/PR/CI, merge autorizado y despliegue con respaldo. Cuentas, roles y zona horaria reales se configuran después. Plan Task4 permanece abierto hasta cerrar las puertas de entrega.

## Ingeniería: suite974 y seis carreras nativas aprobadas, 2026-10-29

- Evidencia automatizada actual revalidada: **974/974 exactos**, cero fallos/errores; seis carreras de concurrencia completas con dos PIDs por caso, cero huérfanas incluidas actividades inactivas, aniversario conservado y actividades nativas de aprobación intactas. Prueba de permiso nativo sin/con escritura de producto aprobada dentro de la copia.
- Concurrencia v3 intento20261029-103154-118: copia `mc_rov_engineering_ci_On5wwK` y respaldo `/var/tmp/mc-rov-engineering-concurrency-On5wwK` conservados; conexiones bloqueadas, fuentesSTAGING intactas y servicio activo. El enlace histórico corregido está validado por974 y por la carrera que encontró el defecto.
- Cierre de implementación automatizada: guardar corrección, dos regresiones y probador; revisión independiente del conjunto antes de QA operativa. Todavía faltan escenario manual/retirada y entrega PR/CI/release con autorizaciones correspondientes. No activar automatismos ni cuentas reales; producción19.0.25.4.1 intacta.

## Ingeniería: aprobaciones concurrentes verdes; fixture de aplicación corregido en v3, 2026-10-29

- Intento nativo v2 `20261029-100621-756`: creación, entrega repetida y **aprobaciones concurrentes pasan**, con un pendiente de aplicación, dos actividades enlazadas, cero huérfanas (incluidas inactivas), aniversario y actividades nativas preservados. El defecto del enlace quedó cubierto en la carrera que lo encontró. No se completaron las seis carreras: aplicación se detuvo por AccessError nativo al escribir product.template.version.
- Diagnóstico: las dos cuentas QA de la copia tenían PLM pero no `product.group_product_manager` (Productos/Crear), permiso exigido por action_apply nativo. ACL/XMLID confirmados contra auditoría instalada; no corresponde elevar permisos desde la automatización. Copia `mc_rov_engineering_ci_0vvDqx` conservada y bloqueada; STAGING activo y fuentes intactas. v2wire/prepared/log/diagnóstico preservados.
- Preparado `.tmp/staging-engineering-activity-concurrency.ps1`, marcador **isolated-six-native-events-native-product-rights-v3**. Único ajuste del probador: antes de aplicar y solo en la copia, cada actor debe tener acceso a ECO pero carecer de escritura de producto; exige AccessError nativo y que ECO/versión/historial no cambien. Después habilita el grupo nativo a esas dos cuentas ficticias, comprueba escritura y ejecuta la misma carrera con ambos actores, sin sudo en los eventos.
- Comparación AST prueba que carreras y aserciones originales permanecen iguales al retirar ese helper/import/llamada. El lector también conserva sus comprobaciones previas y añade el marcador obligatorio de permisos verificados. Black99/pylint10/PS/Bash/Python embebido/pins y lector de9casos sintéticos aprobados. **v3 nativo NO ejecutado**.
- Repetir solo concurrencia v3; no hace falta repetir974 porque producto y suite no han cambiado. Los permisos de STAGING y producción no se modifican; el ajuste está limitado a las cuentas de la copia neutralizada.
- Preparación real pendiente: quien aplique ECO de producto necesitará el permiso nativo Productos/Crear además de PLM; decidir esa cuenta/rol en la preparación operativa, no concedido ahora. Task4 sigue en curso, sin release; tras seis carreras verdes quedan revisión independiente y QA operativa.

## Ingeniería: corrección validada con974; concurrencia v2 preparada, 2026-10-29

- Recibo nativo del intento `20261029-095319-181` revalidado por cada nombre: **974/974 exactos**, cero fallos/errores. Incluye los972anteriores y las dos regresiones de enlaces archivados. Fuente instalada de lifecycle coincide con el archivo local corregido. Configuraciones/stock/calendarios/aprobaciones/PDF intactos, cero política/historial real nuevo, pruebas restauradas y STAGING activo. Respaldo `/var/tmp/mc-rov-engineering-history-fix-green-06SLOh`.
- Preparado de nuevo `.tmp/staging-engineering-activity-concurrency.ps1`, marcador **isolated-six-native-events-after-history-fix-v2**. Ahora exige el recibo974 de la corrección y los124hashes instalados actualizados; solo cambia el hash de lifecycle respecto de v1.
- Comparación literal de los paquetes v1/v2 tras extraer el mapa de hashes: todo el probador, sus seis carreras y aserciones son exactamente iguales. El hash del probador también coincide. No se relajó la comprobación de cero huérfanas ni se excluyeron actividades inactivas. Copia anterior pDJ91Z permanece bloqueada y conservada; v2 creará otra copia neutralizada.
- PS/Bash/Python embebido/pins y fuenteprobadoridéntica verificados localmente. **Concurrencia v2 NO ejecutada**. Repetir el comando de concurrencia y revisar el log nuevo, sin usar v1 como resultado. No repetir974sinotroscambios.
- La corrección funcional está validada en STAGING pero aún sin commit separado, a la espera de confirmar la carrera que encontró el defecto. Task4 sigue incompleto: concurrencia, revisión independiente y QA operativa/retirada del escenario antes de release. Producción19.0.25.4.1 y automatismos reales intactos.

## Ingeniería: defecto de historial detectado en concurrencia; corrección y GREEN974 listos, 2026-10-29

- Concurrencia del intento20261029-094046-795: creación y entrega repetida pasan; se detiene tras aprobaciones en `AssertionError: Orphan engineering activity: approvals`. No se completaron las seis carreras. Copia `mc_rov_engineering_ci_pDJ91Z` bloqueada y conservada, trabajo `/var/tmp/mc-rov-engineering-concurrency-pDJ91Z`; fuentesSTAGING intactas y servicio activo. No es un fallo de fixture ni un duplicado aceptado.
- Causa real: `_finish` completaba la actividad nativamente y después vaciaba `run.activity_id`. Odoo conserva esa actividad archivada; quedaba sin enlace a su historial. Corrección LOCAL mínima: retirar solo esa limpieza explícita. Se conserva el vínculo cuando se archiva; si Odoo borra de verdad, el campo ya tiene `ondelete=set null`. Comparación AST contra el payload instalado prueba que el único cambio ejecutable es retirar esa llamada.
- Añadidas dos regresiones nativas de enlace en cierre de preparación y aplicación; la comprobación de cero huérfanas incluye actividades inactivas. El probador de seis carreras y sus aserciones permanecen iguales. RED observado es el fallo nativo de concurrencia, no se afirma que las dos unitarias nuevas hayan sido ejecutadas en RED.
- Preparado `.tmp/staging-engineering-activity-history-fix.ps1`, marcador **preserve-archived-links-full974-v1**. Instala **un archivo de producto** y ejecuta toda la suite **974** (972 anteriores más dos regresiones). Respalda BD/archivos, restaura pruebas; si falla recupera BD en base nueva y conserva la fallida bloqueada. No activa destinatarios, no crea QA persistente y no toca producción.
- Black99/pylint10/ASTdiff/PS/Bash/Python embebido, instalación del payload en carpeta temporal con comparación byte por byte y lector de5casos sintéticos aprobados localmente. **GREEN974 NO ejecutado**. Ejecutar el nuevo comando antes de repetir concurrencia; no reusar su paquete anterior con fuente972 tras instalar la corrección.
- Suite972 fue verde antes de este cambio y sigue como evidencia histórica. Ahora falta validar974 y reconstruir paquete de concurrencia con su nuevo recibo/hash. Task4 sigue incompleto; sin commit de corrección ni release. Producción19.0.25.4.1, cuentas y automatismos reales intactos.

## Ingeniería: suite972 aprobada; concurrencia aislada preparada, 2026-10-29

- Suite nativa completa del intento `20261029-091946-975` releída y revalidada por Counter: **972/972 exactos**, cero fallos/errores. Conserva 870 casos anteriores y 102 nuevos de Ingeniería. Producto124archivos y configuraciones/stock/calendarios/aprobaciones/PDF intactos, pruebas restauradas y STAGING activo. Respaldo `/var/tmp/mc-rov-engineering-regression-2x4P0M`.
- Preparado `.tmp/staging-engineering-activity-concurrency.ps1`, marcador **isolated-six-native-events-strict-v1**, y probador local `scripts/qa/engineering_activity_concurrency.py`. Seis carreras: creación nativa de dos ECO, entrega inicial repetida sobre el mismo ECO, dos aprobadores distintos sobre dos plantillas obligatorias distintas, aplicación simultánea, archivo y desarchivo simultáneos. Usuarios PLM reales solo en la copia, empresas acotadas y distintas zonas de usuario; valida aniversario de política Santiago y bisiesto.
- La copia se crea CONNECTION LIMIT0, se restauran datos y se neutralizan cron/correo/baseURL antes de habilitar conexiones al probador; se bloquea y desconecta al terminar. No instala/reinicia ni crea QA en STAGING o producción. Conserva dump y copia. Verifica los124hashes antes/después contra el recibo972; exige servicioSTAGINGactivo y bloqueo final de copia confirmado.
- Cada carrera exige dos PIDs distintos, reintento completo solo en SerializationFailure/DeadlockDetected, identidad única, cantidades exactas, plazos preservados y cero actividades propias huérfanas, incluyendo inactivas. Compara IDs/usuarios/vencimientos/active de las actividades nativas de aprobación antes/después de aprobar/aplicar; no las cierra nuestro servicio. Falla en cualquier excepción o fase faltante.
- Black99/pylint10/AST/PS/Bash/Python embebido/hashes y lector de8casos sintéticos aprobados localmente. **Concurrencia nativa NO ejecutada**. Ejecutar nuevo comando y revisar log actual. No repetir la suite972 sin cambios funcionales nuevos o un fallo que lo justifique.
- Task4 sigue en curso: concurrencia, revisión independiente y QA operativa/retirada de escenario antes de preparar PR/release. No cambiar versión ni activar cuentas reales todavía. Producción19.0.25.4.1 intacta; Inventario sigue luego según el plan.

## Ingeniería: Task3 cerrado; suite integrada972 preparada, 2026-10-29

- GREEN198 nativo confirmado y releído: **198/198 exactos**, cero fallos/errores, fuentes locales coinciden con instaladas. Configuraciones/stock/calendarios/aprobaciones/PDF intactos, sin configuración o historial real nuevo, pruebas restauradas y STAGING activo. Respaldo `/var/tmp/mc-rov-engineering-boundaries-green-Bx1vk2`.
- Commit `be19075` guarda identidad/historial y decisiones manuales; hooks del repositorio aprobados. Task3 completado con task-done revalidando recibo nativo y hashes actuales. Task4 en curso, BASEbe19075721ab84ca5ea807abfcfbbe387d6c8edb.
- Preparado `.tmp/staging-engineering-activity-regression.ps1`, marcador **full972-exact-installed-product-v1**. Descubrimiento local: **972 casos únicos**, mantiene cada uno de los 870 anteriores y añade 102 de Ingeniería (32 política/nativos,35 eventos/nativos,35 fronteras). Sin casos heredados omitidos o duplicados.
- Paquete fija 124 archivos instalados mediante base completa auditada de Inventario, auditoría de Ingeniería y recibos GREEN sucesivos. Verifica los 49 aliases de formato aún necesarios contra evidencia con hash, sin admitir cambios semánticos. Conserva versión nominal STAGING19.0.25.2.0; versión local4.1 no implica despliegue nuevo.
- Solo instala temporalmente toda la suite de pruebas, respalda BD, exige nombres/resultados exactos y restaura todos sus archivos; verifica producto y snapshot completos, reinicia solo STAGING. No instala lógica nueva, no configura destinatarios reales, no toca producción. PS/Bash/Python embebido, hashes/payload/inventario de restauración y lector con 5 casos sintéticos aprobados localmente.
- **Suite972 nativa NO ejecutada**. Ejecutar nuevo comando por SSH manual y revisar su salida/log actuales. Después siguen concurrencia aislada, revisión independiente y QA con escenario temporal antes de PR/release. No repetir GREEN198 ya cerrado. Ingeniería todavía no está lista para producción; Inventario sigue en el plan posterior.

## Ingeniería: protecciones GREEN198 confirmado, 2026-10-29

- Recibo nativo del intento20261029-091003-629 verificado: **198/198 nombres exactos, cero fallos y errores**, código instalado idéntico a los tres archivos locales preparados. Configuraciones/stock/calendarios/aprobaciones/PDF intactos, cero configuración/historial real creado, pruebas restauradas y STAGING activo.
- Respaldo `/var/tmp/mc-rov-engineering-boundaries-green-Bx1vk2`. Task3 funcional validado; decisiones manuales conservan resultado/autor/plazo sin aprobar ECO; referencias e historial privados protegidos. Falta validación integrada, concurrencia, revisión independiente y QA; no declarar Ingeniería lista para producción todavía.
- Task4 comienza con suite completa exacta y carreras aisladas. Sin cambios productivos ni destinatarios/calendarios/cron reales.

## Ingeniería: RED198 confirmado; protecciones GREEN198 preparadas, 2026-10-29

- Recibo RED v2 del intento `20261028-131846-337` releído: **19 fallos nuevos esperados, 179 pasan, 198 nombres exactos y cero errores**. Pruebas restauradas, producto/configuración intactos, STAGING activo. Respaldo `/var/tmp/mc-rov-engineering-boundaries-red-b52Xgm`. El error de exportación del v1 quedó resuelto sin cambiar producto ni debilitar contratos.
- Implementación LOCAL de Task3: servicio privado `_runs` exige acceso al ECO antes de leer historial; protege empresa/producto/BoM/tipo; permite editar la revisión nueva. Historial de ciclo/run no se borra por ORM y el borrado del ECO explica cómo conservarlo. Decisiones de actividad hechas/canceladas/archivadas registran actor, fecha, motivo y plazo sin aprobar/aplicar ECO. Reprogramación mantiene fecha original y conserva la actual para la siguiente etapa aunque la actividad se retire. Protege origen/tipo de actividad; ignora NewId sin tocar el origen persistente.
- Preparado `.tmp/staging-engineering-activity-boundaries-green.ps1`, marcador **source-privacy-manual-history-green-v1**. Instala tres archivos: models init, lifecycle y source; **mismos 198 contratos del RED**. Exige base/políticas/historial reales sin cambios; conserva aprobaciones nativas, stock/calendarios/PDF y permisos. No configura cuentas ni activa automatismos reales, no toca producción.
- Recuperación si falla: archivos originales y BD restaurada en base nueva, comparación exacta del snapshot y failedDB bloqueada conservada. Verifica volver a los servicios de eventos de Task2 sin el servicio source de Task3. En éxito restaura solo pruebas y conserva producto.
- Black99/pylint10/diffcheck, PS/Bash/Python embebido, hashes/payload/198 nombres y lector de resultados (5 casos sintéticos) aprobados localmente. **GREEN198 nativo NO ejecutado**; Task3 no está completo ni se ha hecho commit funcional. Ejecutar el nuevo comando por SSH manual y revisar su log actual antes de avanzar a integración/concurrencia/revisión/QA.
- Producción19.0.25.4.1 y destinatarios reales intactos. Ingeniería sigue antes de Inventario según planes aprobados.

## Ingeniería: RED198 detenido por fixture de exportación; v2 listo, 2026-10-28

- Intento nativo `20261028-131156-618`: **19 fallos nuevos esperados y 1 error de prueba entre 198 casos exactos**. Los 163 contratos anteriores pasan y no hay casos omitidos/duplicados. RED no confirmado; no implementar Task3 aún.
- Error único: la prueba de exportación esperaba AccessError del modelo privado, pero la cuenta QA no tenía `base.group_allow_export`; Odoo lanzó UserError antes de llegar a esa ACL. Corregida la preparación de esa cuenta solo dentro de su prueba transaccional. Se conservan las dos comprobaciones de AccessError, sin abrir permisos reales ni tocar producto.
- Fuentes/configuración/stock/PDF intactos, pruebas restauradas, STAGING activo. Respaldo `/var/tmp/mc-rov-engineering-boundaries-red-yciika`. Evidencia y paquete v1 conservados en `.tmp/engineering-activity-pilot/`; diagnóstico actual en `boundaries-red-v1-diagnose.json`.
- Repreparado `.tmp/staging-engineering-activity-boundaries-red.ps1`, marcador **export-enabled-account-red-v2**. Mismos 35 nuevos + 163 previos = 198. Diferencia de payload comprobada: solo dos líneas en la prueba de exportación; baseline de producto y todas las demás pruebas iguales. Lint10/Black99/PS/Bash/Python embebido y hashes aprobados.
- Pendiente repetir ese RED y revisar el log del nuevo intento. V2 no ejecutado. Task2 sigue cerrado en bc45036/GREEN163; Task3 no tiene implementación funcional nueva. Producción y automatismos reales intactos.

## Ingeniería: eventos GREEN163 cerrado; fronteras RED198 preparado, 2026-10-28

- GREEN nativo de generación/cierre/reapertura confirmado y releído: **163/163 exactos**, cero fallos/errores. Configuraciones/stock/calendarios/aprobaciones/PDF intactos, menú y fuentes verificadas, cero políticas/historiales reales nuevos, pruebas restauradas y STAGING activo. Respaldo `/var/tmp/mc-rov-engineering-events-green-b1A6oV`.
- Task2 guardado en `bc45036` y marcado completo con recibo nativo. Única diferencia local respecto del archivo instalado: pragma de lint compatible con entornos sin plugin; AST idéntico comprobado contra payload original con hash verificado. Sin cambios funcionales después del GREEN.
- Task3: 35 pruebas nuevas de decisiones manuales, reprogramación/reparto, protección de producto/BoM/tipo/empresa, historial privado, destinatarios y registros temporales. Conserva los 163 anteriores: **198 total**. No se ha implementado source ni callbacks manuales de Ingeniería todavía.
- Preparado `.tmp/staging-engineering-activity-boundaries-red.ps1`: solo pruebas temporales, respaldo de BD, producto y snapshot exactos, restauración de pruebas y reinicio STAGING. Deben fallar al menos 12 contratos nuevos concretos; nueve controles nuevos y todos los anteriores deben pasar. Cero errores y ningún caso omitido o duplicado. Se informa cada fallo real nuevo; otros contratos pueden estar cubiertos ya por controles compartidos.
- Black99/pylint10/PS/Bash/Python embebido y lector con 5 casos sintéticos comprobados localmente. **RED198 NO ejecutado todavía**; esperar la salida y su log actuales antes de implementar Task3. No repetir events-green ni policy-green.
- Ingeniería todavía no está lista para producción: faltan Task3, regresión/concurrencia/revisión independiente y QA. Producción19.0.25.4.1, cuentas/calendarios/destinatarios/cron reales intactos. Inventario sigue después según el plan aprobado.

## Ingeniería: eventos RED confirmado; GREEN163 preparado, 2026-10-28

- RED nativo de eventos confirmado: 32 fallos esperados por automatización ausente, 3 controles nativos y 128 contratos anteriores pasan; 163 nombres exactos y cero errores. Respaldo `/var/tmp/mc-rov-engineering-events-red-SSZeR0`; pruebas restauradas, producto/configuración intactos, STAGING activo.
- Implementación LOCAL de generación, cierre y reapertura de ECO: un aniversario desde su creación, preparación/aplicación por estados y aprobaciones reales, archivo/retroceso con identidad conservada. Solo cierra actividades propias; aprobaciones nativas intactas. Hooks anidados y feedback se consolidan como un evento.
- Preparado `.tmp/staging-engineering-activity-events-green.ps1`: 163 contratos, 3 archivos de producto, mismos tests del RED, hashes exactos antes/después y snapshot con ACL completas, stock/calendarios/aprobadores/PDF protegidos. Exige cero políticas/historiales reales antes de instalar. Si falla, restaura código y BD en base nueva y conserva la fallida bloqueada; vuelve a la política ya validada de Task1.
- Black99/pylint10/diffcheck, sintaxis PS/Bash/Python embebido, hashes/payload y lector de resultados (5 casos sintéticos) aprobados. Esto NO confirma GREEN nativo. Pendiente ejecutar el nuevo comando en terminal y leer su salida/log actuales; no repetir RED ni policy-green.
- Task2 sigue en curso, sin commit funcional ni publicación/despliegue. Task1 está completo en 1d82538. Task3 (decisiones manuales y fronteras), revisión integral, concurrencia y QA siguen después. Inventario va en el plan posterior. Producción19.0.25.4.1 y destinatarios reales sin cambios.

## Centro de trabajo: icono Diseño/BoM diferenciado, 2026-10-27

- Corrección visual 19.0.25.4.1: Diseño/BoM usa `fa-sitemap`; Inventario conserva `fa-cubes`. Solo cambia el icono, sin tocar permisos, navegación ni datos.
- STAGING instalado con comprobación del único literal y hashes antes/después, respaldo `/var/tmp/mc-rov-center-design-icon-qhaVk2`, servicio activo y hash JS productivo intacto. Usuario confirmó visualmente «todo ok».
- Producción 19.0.25.4.0/main3588 está instalada y verificada; el icono nuevo todavía no está publicado ni desplegado. Preparar PR y CI de esta corrección antes de integrarla.

## Inventario: STAGING837 y navegador39 aprobados; entrega local19.0.25.3.0, 2026-10-27

- Cierre nativo completado: pruebas HOOT temporales restauradas; suite backend **837/837 exactos**, cero fallos/errores. Auditoría independiente de nombres del log contra payload837 aprobada. Los mensajes SQL duplicate-key pertenecen a seis pruebas negativas de unicidad; no son fallos de suite. Producto/configuraciones/stock y snapshot intactos, pruebas Python restauradas, STAGING activo. Respaldo `/var/tmp/mc-rov-center-inventory-regression-t9UBvQ`.
- Navegador39/39, permisos backend30/30, apertura/retorno nativos, menú claro/oscuro y panelestrecho verificados. Tema claro original restituido. Revisión independiente sin bloqueantes; geometría2/4/8 comprobada en HOOT. Mejora visual de contraste seleccionado en oscuro es preexistente y no bloquea este cambio; comprobación amplia/foco manual opcional no se afirma como realizada.
- Release LOCAL preparada **19.0.25.3.0**. STAGING probado permanece19.0.25.2.0 con implementación instalada. Tras837 solo se subió versión del manifiesto y aplicó Black99 al backend; AST idéntico al código probado, verificación explícita guardada en `release-validation.json`. Black99/pylint10/diffcheck aprobados. CI del commit final todavía pendiente.
- Rama `feature/work-center-inventory`, base `f5fd59f`, PR aún no publicado. Preparar commit local y descripción revisable; publicación de esta rama necesita autorización específica. No asumir autorización anterior de PR108 ni del issue QA rechazado. Merge/producción requieren decisión posterior. No repetir los instaladores ya completados.

## Inventario: navegador39 aprobado; cierre y regresión837 preparados, 2026-10-27

- Instalación de interfaz confirmada, respaldo `/var/tmp/mc-rov-center-inventory-ui-60KSmV`, snapshot y resto del producto intactos, STAGING activo. Log bundle39 leído. Navegador real suite @mc_rov: **39/39 aprobados**; geometría320/480/1000/1600 y panelestrecho incluida. `browser-green-result.json` y recibo `ui-install.json` actualizados solo tras observar el resultado.
- QA real: desde Trabajo asignado se abrió Inventario → Ubicaciones, con filtro nativo Ubicaciones Internas, columnas stock/ubicación/serie; regreso por breadcrumb conserva el Centro. Capturas inspeccionadas en claro4columnas y claro/oscuro2columnas. Tema claro original restaurado y confirmado visualmente. No se editaron existencias ni actividades. El API de viewport perdió las pestañas; se recuperó abriendo pestaña nueva, sin afirmar comprobación visual amplia que no se realizó.
- Revisión independiente de código terminada: cero hallazgos bloqueantes; permisos/empresas, estado y grid correctos. Nota no bloqueante preexistente: texto de botón seleccionado usa color de marca con contraste débil en oscuro. Pendiente opcional comprobación visual8columnas/foco; geometry8 ya pasó HOOT.
- Siguiente `.tmp/staging-center-inventory-final-check.ps1`: retira dos archivos HOOT temporales aprobados y ejecuta toda la suite **837** (828base+9Inventario), exacta por nombres. SSH en cada paso. Fuente instalada se exige idéntica al backend/UI validados; 53 aliases de formato heredados se verifican contra evidencia previa, cuatro archivos nuevos usan recibos exactos. Snapshot ampliado incluye quants/calendarios/políticas/PDFs; respaldo y restauración de pruebas. PS/Bash expandido, Python embebido, payload/restoreinventory y837nombres comprobados localmente. **NO ejecutado todavía**.
- No repetir instaladores antiguos ni GREEN actuales. Versión STAGING continúa19.0.25.2.0; nueva release/CI/PR/merge/despliegue pendientes. Producción sin cambios.

## Inventario: RED navegador confirmado; interfaz GREEN preparada, 2026-10-27

- Túnel recuperado. Navegador IAB con suite @mc_rov seleccionada explícitamente: **32 pasan / 7 fallan**, total39. Se expandieron los siete fallos: etiquetas/entrada ausentes y seis «Falta el botón Inventario autorizado». Ningún fallo previo. Evidencia `.tmp/work-center-inventory-pilot/browser-red-result.json`; URL real `http://localhost:8070/web/tests?id=f92f0bf0`. No usar parámetro filter como prueba de selección: al principio ejecutó suite global y se detuvo; ese resultado se excluye.
- Implementación LOCAL de tres archivos de interfaz: Inventario con capacidad explícita, acción nativa conservando filtros/área, guard de edición y doble apertura, aviso de fallo visible también desde Trabajo asignado; etiquetas cortas y grid por contenedor2/4/8. Títulos de área conservados, sin ACL nuevas ni producto en producción.
- Preparado `.tmp/staging-center-inventory-ui-green.ps1`: exige hashes previos de los tres archivos + backend GREEN y pruebas temporales conocidas, respalda BD/código, instala solo JS/XML/SCSS, verifica bundle39 y snapshot de datos, restaura archivos si falla y reinicia STAGING. PS/Bash expandido/JS/XML/Python/payloads/diffcheck aprobados. **NO ejecutado**: falta SSH del usuario; luego recargar navegador y exigir39/39 + temas/responsive/retorno real.
- Conservar pruebas temporales hasta comprobar GREEN; restaurador `.tmp/staging-center-inventory-browser-restore.ps1`. No repetir RED/backendGREEN ya completados. PR/merge/producción pendientes posteriores.

## Inventario: GREEN de acceso aprobado; RED de navegador preparado, 2026-10-27

- Evidencia nativa revisada: 30/30, cero fallos/errores, sin ERROR/CRITICAL. Permisos de Inventario, llamada sin acceso técnico de Administrador y empresas autorizadas validados. Respaldo `/var/tmp/mc-rov-center-inventory-green-nVkZo8`; pruebas restauradas, resto del producto/datos intactos, STAGING activo.
- Backend instalado en STAGING; interfaz todavía sin modificar. Rama `feature/work-center-inventory`, base main `f5fd59f`, producción sin cambios. No repetir instaladores antiguos de aceptación ni el GREEN ya aplicado.
- Ocho pruebas HOOT nuevas preparadas: orden/etiquetas, ocultación sin permiso, acción nativa/filtros, protección de edición, errores RPC y carga de vista, doble apertura y distribución real 2/4/8 por ancho de contenedor. Base 31 + nuevas 8 = 39. RED esperado: siete nuevas fallan, una nueva y 31 anteriores pasan. **Todavía no ejecutadas**.
- Siguiente comando `.tmp/staging-center-inventory-browser-red.ps1`: solo carga pruebas temporales, respalda BD/archivos y verifica bundle/producto/datos. Después ejecutar filtro mc_rov en navegador y revisar fallos exactos antes de implementar interfaz. Restaurador preparado `.tmp/staging-center-inventory-browser-restore.ps1`, con guard de archivos QA conocidos y del producto vigente. PS/Bash expandido, Python embebido, JS y payloads39 validados localmente.
- Incidencia QA del instalador antiguo sigue en borrador: publicación rechazada por revisión automática, sin autorización posterior. No reintentar ni crear issue sin ella.

## Fabricación automática — QA manual verificada, 2026-10-16

- Usuario confirma generación, reparto solo de empleado y cierre de la normal WH/MO/00779. En la parcial WH/MO/00780, la parte001 quedó hecha y solo002 conserva el pendiente y el vencimiento reprogramado (2026-10-17). Cancelar00781 retiró su pendiente.
- Pausa general verificada: confirmar00782 con control apagado no generó actividad;00780-002 siguió pendiente. Reactivar y editar00782 tampoco creó actividad retroactiva.
- Escenario STAGING registrado: cuentas2081/2082, empleados1212/1213, producto2498, series13244..13247, órdenes854..857 y parcial derivada, política554, calendarioQA2255, control171. Creación respaldada en `/var/tmp/mc-rov-manufacturing-operational-qa-b31ACW`.
- **Retiro QA confirmado:** `.tmp/staging-manufacturing-activity-qa-close.ps1`. Respalda BD y valida propiedad; cancela solo órdenesQA pendientes y archiva cuentas/empleados/producto. Conserva órdenes, series dadas de baja, calendario e historial; deja política sin destinatario y control en su conducta previa conservando auditoría.
- Validación automática previa:594/594 y concurrencia aislada aprobadas; no hay cambios de producto posteriores. RetiroQA respaldado en `/var/tmp/mc-rov-manufacturing-qa-close-p2hK8Y`: cuentas/empleados/producto archivados, cuatro series dadas de baja, cinco órdenes conservadas (dos hechas y tres canceladas), cuatro seguimientos sin pendientes; STAGING activo. Pendiente cierre documental y PR/CI. Sin merge/despliegue de fabricación autorizado; producción conserva reparación19.0.25.0.0 sin destinatario operativo real.

## Fabricación automática — validación automática completa, 2026-10-16

- Implementación de fabricación y control general en `feature/manufacturing-activities`, producto hasta `c972adc`, versión19.0.25.1.0. Revisión independiente: único hallazgo importante corregido por RED/GREEN; sin otros críticos/importantes.
- **STAGING:594/594**, cero fallos/errores, nombres exactos sin omisiones/duplicados y16 archivos instalados coincidentes con el candidato. Configuraciones y PDFs intactos, pruebas temporales retiradas y servicio activo. Respaldo `/var/tmp/mc-rov-manufacturing-regression-nFRdU2`.
- **Concurrencia real aprobada desde Taller:** dos conexiones por confirmación/cierre, reintento completo por serialización; un seguimiento, una actividad pendiente al confirmar y cero pendientes al terminar; cero huérfanos. El segundo cierre recibió la validación nativa de serie ya fabricada. Copia `mc_rov_manufacturing_ci_t0JTV0` conservada con conexiones bloqueadas; respaldo `/var/tmp/mc-rov-manufacturing-concurrency-t0JTV0`.
- **Pendiente QA manual:** creador preparado `.tmp/staging-manufacturing-activity-qa-users.ps1`, todavía no ejecutado. Dos cuentas nuevas `mcqa.manufacturing.taller`/`mcqa.manufacturing.supervisor`, dos empleados, producto/series ficticios y cuatro órdenes borrador (normal/parcial/cancelación/pausa). Política28corridos desactivada; calendarioQA Santiago propio. Control general nuevo solo si ausente, activado como su conducta previa y registrado para retirarlo. No sustituye políticas ajenas ni cambia cuentas/calendarios existentes; contraseña solo en terminal.
- Después: prueba operativa guiada, archivo de datos QA conservando órdenes/historial, cierre documental y PR/CI. No merge/despliegue de fabricación autorizado todavía. Producción sigue con reparación19.0.25.0.0; cuenta real de Taller y calendario operativo siguen pendientes para activar automatismos reales.

# Trabajo pendiente

## Piloto de actividades automáticas — 2026-10-15

- **STAGING validado:** 66 contratos focalizados y suite completa **489/489**, cero fallos/errores y descubrimiento de todos los casos. Concurrencia real: dos conexiones por etapa, reintento de serialización, una actividad por etapa y cero huérfanas.
- **QA manual aprobada:** generación por etapa, reparto solo de empleado, confirmación de REV cierra diagnóstico, terminar orden cierra reparación, cancelar retira pendientes y reabrir genera un nuevo ciclo sin duplicados. Dos hallazgos de revisión independiente corregidos tras RED/GREEN (multiempresa y registros temporales).
- **Escenario QA retirado:** usuarios635/636 y empleados1068/1069 archivados; producto2273 archivado y series11315/11316 dadas de baja como ficticias. Orden4348 terminada y4349 cancelada; REV10324/10325 e historial conservados. Seis seguimientos: dos terminados por negocio, cuatro cancelados. Política529 sin destinatario QA; no hay cuenta operativa elegida automáticamente.
- Evidencia local en `.tmp/repair-activity-pilot/`: regression-tests.log, concurrency-probe.log y qa-closed.json. Respaldos finales `/var/tmp/mc-rov-repair-regression-zPWHT6`, `/var/tmp/mc-rov-repair-concurrency-EyIE0z` y limpieza `/var/tmp/mc-rov-repair-qa-close-zr9BsS`. Copias aisladas conservadas con conexiones bloqueadas; PDFs intactos, servicio activo.
- Rama `feature/repair-activities`, base b9bbd63, implementación hasta ab43229. Runbook: [Actividades automáticas](runbooks/repair-activity-pilot.md). Cierre documental y PR/CI pendientes; producción continúa con la versión anterior. Falta elegir destinatario/calendario de producción y autorizar despliegue antes de activar trabajo real.
- CI heredado modificaba el checkout de producción. Se prepara aislamiento en el workspace del runner antes de abrir el PR: solo BD odoo_test, comprobación de ruta y todos los casos descubiertos. Revisión/CI de ese ajuste pendientes; no tocar ni cambiar ramas del checkout operativo.

## Entrega Trabajo asignado — estado de cierre

- Usuario autoriza revisión, merge de PR #102, despliegue y retirada del QA temporal.
- STAGING: 42 contratos de asignación, privacidad, procesos y onchange aprobados; QA manual Supervisor/Taller aprobado (reparto, empleado, fecha con motivo y auditoría, permisos).
- Interfaz aprobada: vistas nativas integradas, una zona de contenido, botones iguales de ancho y altura ocupando la fila; temas claro/oscuro y PNG transparente verificados.
- Revisión final: corregida la lista de IDs congelada en la acción de actividades. Regresión RED en CI: único fallo de 423 pruebas; la consulta conserva filtros dinámicos y ACL del origen por ORM. Pendiente GREEN completo.
- Pendiente CI del paquete completo final, merge/deploy y archivo del escenario mcqa.taller/mcqa.supervisor en STAGING. No se agregan actividades automáticas ni permisos reales de producción.
- PR: https://github.com/amonpxh/mc_rov/pull/102. Evidencia y respaldos detallados en `.tmp/work-assignment-source/progress.md`.

### Integración de Trabajo asignado — 2026-10-13

- **QA manual bloquea cierre:** Supervisor 194 ve actividades QA, pero al abrir Repartir devuelve AccessError read mail.activity 311. No ampliar permisos ni usar sudo para ocultarlo. Primera sonda ejecutada: origen, búsqueda/read de actividades, accesos write, servicio, acción nativa y default_get pasan. Segunda sonda reprodujo exactamente el AccessError en activity_origin_copy y wizard_onchange; etiquetas/formulario guardado sí pasan. Causa: diferencia entre NewId(origin=311) y IDs persistidos al trasladar el permiso SQL. Corrección local preparada: comprobar origen persistido y volver a asociar el resultado a su copia; validar también cualquier referencia temporal modificada. Cuatro regresiones añadidas (copia legítima/onchange y dos denegaciones de origen). Black y pylint 10/10. Script `staging-work-assignment-onchange-green.ps1` listo para instalar solo backend y ejecutar 42 contratos; pendiente GREEN, sin cambios de permisos.
- **Tema oscuro pendiente corregir:** screenshot muestra marco claro y textos oscuros sobre vistas nativas oscuras. CSS actual fija blancos/grises y color raíz. Tokens instalados confirmados; CSS cambiado localmente a variables Odoo (fondos/texto/bordes/selección), todavía no instalado ni validado en ambos temas. Preflight SCSS del script deberá usar contexto de variables nativas antes de la siguiente instalación. Icono ya es PNG, pero SVG/PNG tienen fondo blanco incorporado; preparar variante de mismo dibujo con fondo exterior transparente y comprobar ambos temas. No cerrado ni listo para producción.

- QA manual con perfiles: usuario autorizó preparar creación de cuentas temporales STAGING. Creación **ejecutada y confirmada en STAGING**: mcqa.taller ID 193, mcqa.supervisor ID 194, empleados 896/897, reparación WH/RO/03451 ID 3460 y actividades 311/312. Evidencia `qa-users-created.json`. Prueba manual del usuario pendiente; archivado todavía no ejecutado. Scripts `staging-work-assignment-qa-users.ps1` y `staging-work-assignment-qa-users-cleanup.ps1` preparados. Crean mcqa.taller/mcqa.supervisor, dos empleados ficticios, una reparación y dos actividades; solo Supervisor recibe consulta/reparto, sin RRHH privado. Clave QA la introduce el usuario, no queda en archivos de evidencia. Creación transaccional y reutilización sin resetear claves; archivado posterior limitado a IDs registrados. Sin cuentas/datos de producción ni cambios a usuarios existentes.

- Último ajuste visual **instalado y verificado en STAGING**, respaldo `/var/tmp/mc-rov-work-embedded-frontend-green-SbtfEd`: cabecera duplicada y explicación permanente retiradas; ayuda contextual en filtros, Actualizar dentro del contenido activo, sin máximo de 1280 px. A 1280 px los siete accesos ocupan la fila (último borde a 3 px del borde del panel); a 432 px permanecen en una fila desplazable y el último acceso es alcanzable. Una sola acción Actualizar en ambos contextos. XML/libsass OK, sin repetición de suites lógicas por cambio de layout. Evidencia `integrated-layout-final.jpg`.

- Corrección visual **instalada y comprobada en STAGING**, respaldo `/var/tmp/mc-rov-work-embedded-frontend-green-oD2mfK`: ROV/título/descripcion restaurados; título 20 px y Actualizar agrupado en su misma fila, a 12 px del título. Siete accesos caben a 1280 px (1209 px de navegación, sin overflow). XML/libsass OK; sin cambios de lógica ni nueva repetición de suites.

- Ajuste visual **instalado y comprobado en STAGING**, respaldo `/var/tmp/mc-rov-work-embedded-frontend-green-Ct75aL`: cabecera compacta sin ROV/frase introductoria. A 1280 px los siete accesos caben en una sola fila (1209 px disponibles, sin desbordamiento); a 432 px siguen en una fila y el desplazamiento permite alcanzar el séptimo. Nombres conservados. XML/libsass OK; no se repitieron suites de lógica por este cambio de estilo. Evidencia `compact-center-desktop.jpg` y `compact-navigation-qa.json`.

- Backend del filtro cruzado instalado en STAGING: **38/38 contratos GREEN**, respaldo `/var/tmp/mc-rov-work-process-green-HGmpAR`.
- Frontend RED confirmado en navegador: **6/6 fallos esperados**, todos por ausencia de la integración, sin errores inesperados.
- Primera implementación instalada en STAGING el 2026-10-09 (respaldo `/var/tmp/mc-rov-work-embedded-frontend-green-m10cTs`); HOOT focalizado: **4/6 pasaron**, 2 fallaron por conversión `Number()` dentro de la plantilla. También se detectó fallo de SCSS por `min(680px, 70vh)`.
- Correcciones del selector/SCSS **reinstaladas en STAGING**, respaldo `/var/tmp/mc-rov-work-embedded-frontend-green-2EywQ3`. **27/27 HOOT aprobadas** (13 Centro, 5 asignación, 6 integración, 3 puente); no errores de estilos. Lista/Kanban/calendario nativos, tareas/proyectos, búsqueda NAS, apertura del origen y retorno conservando filtro/lista comprobados sin editar registros. Evidencia `.tmp/work-assignment-source/embedded-browser-qa.json` y `embedded-native-qa.jpg`.
- Actualizar habilitado y **6/6 contratos revalidados** en STAGING, respaldo `/var/tmp/mc-rov-work-embedded-frontend-green-GAZvQu`. Comprobación real detectó que borraba la búsqueda nativa (NAS: 2 → 5 registros).
- Corrección **instalada y validada en STAGING**, respaldo `/var/tmp/mc-rov-work-embedded-frontend-green-6HIUmF`: Actualizar conserva globalState (búsqueda/agrupación) y descarta únicamente los datos cacheados. **7/7 contratos de integración GREEN**; búsqueda real NAS conserva faceta y 2 registros tras Actualizar, sin errores de consola. Total frontend: 28 casos (21 previamente aprobados + 7 revalidados). Evidencia `embedded-refresh-final.json` / `embedded-refresh-final.jpg`.
- Pendiente cerrar revisión del diff y checks de rama/PR, validación final de empaquetado y QA del usuario con permisos reales de consulta/reparto. PR #102 continúa draft; no se autorizó producción para esta entrega.
- Correcciones anteriores verificadas: conversión del empleado en método JS; `height` + `max-height`, equivalentes y compatibles con libsass. SCSS reproducido RED y compilación local GREEN con libsass 0.23.0; evidencia `.tmp/work-assignment-source/embedded-style-check.json`.
- Implementación: una zona de contenido, navegación compacta, actividades/tareas/proyectos con `View` nativa, filtros independientes de las listas operativas, estado de búsqueda y protección de cambios sin guardar mediante callbacks separados.
- Preparado `C:/Users/MC/Desktop/Trabajo/Proyectos/Code/.tmp/staging-work-assignment-embedded-frontend-green.ps1`: instala solo manifest/assets y pruebas; conserva respaldos y restaura si falla la actualización. **27 pruebas HOOT** por ejecutar (18 anteriores adaptadas, 6 de integración del contenedor y 3 del puente).
- Validación local: sintaxis JS/PowerShell/Bash, XML y manifest correctos. Esto **no confirma GREEN**: falta HOOT y comprobar búsqueda/menú Repartir/retorno/scroll en vistas nativas reales.
- Aceptación no ofrece actividades específicas de REV/FEN; Tareas/Proyectos no infieren procesos por título. No se añadieron automatismos, permisos reales, registros ni cambios PDF.
- PR #102 sigue draft; sin merge ni despliegue de esta entrega a producción.


> Fuente de continuidad. Actualizar al cerrar cada sesión y distinguir código local,
> pruebas, merge y despliegue. Las propuestas no aprobadas no son tareas de implementación.

## Estado vigente — 2026-10-13
- **Integración visual de Trabajo asignado aprobada:** una sola zona alterna tablero
  y listas del proceso. Maqueta `http://localhost:8081/` aprobada; nombre confirmado.
  Filtro por origen inmediato implementado localmente; RED 5/5 confirmado.
  GREEN de 38 contratos aprobado; respaldo `/var/tmp/mc-rov-work-process-green-HGmpAR`.
  Composición de vistas nativas implementada e instalada; seis pruebas RED confirmadas. Primera pasada 4/6; selector/SCSS corregidos y 27 HOOT GREEN; falta ajuste local de Actualizar. Fuentes instaladas verificadas.
  PR #102 mantiene la primera entrega como borrador, CI aprobado; no hacer merge/deploy
  antes de completar esta integración y QA. Producción sigue en 19.0.24.4.0.

- **Trabajo asignado manual en STAGING 19.0.24.5.0:** suite completa **415/415**
  aprobada, HOOT **18/18** aprobado; QWeb conservados y servicio activo.
  Respaldo final `/var/tmp/mc-rov-work-assignment-privacy-green-PA4bdI`.
  Consulta personal/equipo, empleado, reparto y vistas nativas implementados.
  Revisión independiente sin hallazgos importantes pendientes. Exportación con
  nombre restringido y permiso del origen verificada: prueba focalizada 1/1
  aprobada el 2026-10-09 19:10 UTC; pruebas temporales restauradas.
  PR borrador [#102](https://github.com/amonpxh/mc_rov/pull/102) abierto; hooks aprobados.
  Faltan CI, QA visual del usuario con roles reales y aprobación para producción.
  No hay automatizaciones ni asignación de empleado en tareas de Proyecto.

- Ajuste aprobado e integrado en `main` mediante `439d013`
  ([PR #101](https://github.com/amonpxh/mc_rov/pull/101)): icono ampliado
  y brazos más anchos instalados en STAGING y producción; render a escala de referencia verificado
  en 126 × 126 px, sin desplazamiento ni rotación. Seis contratos nuevos de responsables
  escritos antes del cambio de backend. Auditoría y RED verificados en STAGING:
  16 contratos anteriores pasan; cinco pruebas nuevas producen ocho aserciones
  fallidas esperadas (subcasos REV/RND/TRN/FEN), sin errores. Backend e icono instalados
  en STAGING 19.0.24.4.0: suite 383/383 aprobada, servicio activo y hashes QWeb
  conservados. RED frontend observado: 10 pruebas anteriores pasan y 3 nuevas fallan por
  columnas ausentes. Columnas instaladas en STAGING y HOOT GREEN 13/13 comprobado en navegador.
  QA visual: REV, órdenes, fabricación y alertas muestran sus responsables;
  Equipos no muestra columna. Black/pylint y hooks aprobados. CI del PR 380/380
  y lint aprobados. Merge y CI de main aprobados: 380/380, lint verde. Producción 19.0.24.4.0
  instalada y verificada el 2026-10-09: nombres/etiquetas y referencias comprobados,
  conteos sin cambios y sonda revertida. Icono instalado coincide con el PNG aprobado.
  Evidencia: `../.tmp/prod-center-responsibles/verification.json` y `deployment.txt`.
  Comprobación visual de icono y responsables en producción aprobada por el usuario.
  No repetir el deploy; entrega cerrada.
  Evidencia: `../.tmp/center-work-qa/responsibles-green-tests.log`.

- **Centro de trabajo desplegado en producción.** STAGING 19.0.24.3.0
  pasó la suite final 378/378; servicio activo. Nombre e icono morado verificados
  en el lanzador de Odoo, sin logo MC dentro de la pantalla. Black y pylint-odoo
  pasan; PDFs conservados. [PR #100](https://github.com/amonpxh/mc_rov/pull/100)
  integrado en `main` mediante `b9410ba`, con checks del PR y del merge aprobados
  (CI del merge: 375 pruebas). Instalación de producción verificada con lectura y rollback.
- Producción: `mc_rov 19.0.24.4.0`, código funcional `439d013` (PR #101).
  Upgrade y reinicio completos verificados; servicio activo desde
  2026-10-09 12:48:36 UTC, PID 1073901. Menú, acción e icono verificados;
  conteos y referencias de las áreas comprobados sin crear datos.
  Ambos reportes QWeb conservan sus hashes. Comprobación visual en producción aprobada.
- Navegación FEN terminada y aprobada manualmente: historial en **Fichas**, sin título
  interior adicional. **Pruebas** conserva revisiones y creación RND/TRN.
  **Imprimir ficha** aparece en cabecera y Fichas, no en Pruebas; ambos accesos
  abren el mismo asistente. Fichas y sus accesos se ocultan para no-ROV.
- **Retomar / Abrir** abre la FEN elegida, sin crear otra. Sus botones inteligentes
  **Equipo / Rendimiento / Terreno** abren las referencias guardadas, cuando existen;
  no sustituyen la evidencia por pruebas posteriores. Emisión y PDFs sin cambios.
- Verificación: STAGING pasó la suite completa de **359 pruebas, cero fallos/errores**;
  después de retirar el botón de Pruebas pasó el contrato del formulario (1/1).
  CI del PR y del merge funcional: **356 pruebas, cero fallos/errores**, lint aprobado.
  QA manual: FEN/00878 â†’ TRN/00003 y equipo 26-02; retorno por breadcrumb comprobado.
  Emitidas, varias fichas, referencias antiguas y permisos cubiertos por pruebas
  transaccionales; no confundirlas con muestras reales emitidas.
- Producción confirmó pestaña Fichas y ubicación final de Imprimir ficha mediante
  vista instalada. Contiene **cero FEN**: no se certificó apertura de una FEN real
  allí. La sonda se revirtió, sin emitir documentos ni consumir correlativos.
  Ambos reportes QWeb conservaron sus hashes antes/después del despliegue.
- Respaldo de producción:
  `/var/backups/mc-rov-prod-center-responsibles-0dLZNQ/odoo_prod.dump`.
  Evidencia del último despliegue: `../.tmp/prod-center-responsibles`; evidencia FEN
  anterior: `../.tmp/prod-fen-navigation` y `../.tmp/fen-navigation-qa`.
  No publicar archivos `.tmp`. No queda despliegue pendiente para esta entrega.
- Mapa de relaciones aprobado: recorridos abiertos y ramas por escenario, no una
  secuencia obligatoria. Auditoría y límites en diseño § 12–13. Equipo → Trazabilidad
  → fabricación de origen funciona; alerta → reparación abre la orden exacta.
  Reparaciones/alertas del equipo son botones inteligentes nativos, no pestañas.
  Calidad → fabricación: corte directo confirmado en la vista instalada; la alerta
  guardaba la MO sin ofrecer acceso a ella. Botón Fabricación implementado e
  instalado en STAGING `19.0.24.2.0`, tres contratos y suite 362/362 aprobados.
  Desplegado en producción; tests y lint del PR y del merge aprobados. Las tres
  alertas reales no tienen MO: caso positivo cubierto por pruebas transaccionales.

## Próximos pasos acordados, en orden

### Ajustes posteriores al despliegue del Centro

- Icono aprobado por el usuario: sin desplazamiento ni rotación, brazos más anchos
  (32 → 40), círculo blanco limpio; rectángulo cromático recalculado a 126 × 126 px
  en la maqueta, igual que Contactos/Ventas. Maqueta:
  `../.tmp/center-work-qa/icon-measured/wide-comparison.png`. PNG/SVG actualizados
  localmente y render del PNG comprobado a 126 × 126 px; instalado en STAGING y producción.
- Responsables en el Centro: propuesta y nombres de columnas aprobados por el usuario;
  backend aprobado en STAGING (383/383), interfaz instalada y HOOT 13/13 aprobado; desplegado en producción. REV/RND/TRN: «Técnico responsable», con ayuda
  «Persona registrada como responsable de realizar la prueba». Evitar «Realizado por»
  en borradores, porque aún podrían no haberse ejecutado. Órdenes: «Responsable».
  Reutilizar responsables existentes; separar responsable del registro de asignado
  de una actividad nativa. REV/RND/TRN y FEN usan empleados; las órdenes nativas
  usan usuarios. No inferir asignación desde autor, propietario o último editor.
  Campos de Fabricación/Calidad/ECO auditados: usuario nativo responsable.
  Empleados se consultan mediante `hr.employee.public`, respetando permisos.
  Sin persona registrada: «Sin responsable»; nombre restringido: «Sin acceso al nombre».
  Modelos/BoM/equipos sin columna; responsable logístico de producto excluido. No crear obligaciones
  ni asignar automáticamente tareas a partir de los conteos del Centro.
- Actividades programadas: fuera del alcance actual. El usuario quiere conversar
  su incorporación después; no implementar ahora. Si se incorporan, distinguir
  «Asignado a» del responsable del registro o del técnico de una revisión.

### Entrega del Centro de trabajo

Piloto aprobado por el usuario. Nombre «Centro de trabajo», icono morado de
conexiones y sin logo MC dentro de la pantalla. Bordes y scroll corregidos.
Suite final del árbol actual: **378/378**, cero fallos/errores, servicio STAGING
activo. Nombre/icono instalados y verificados en el lanzador nativo. Contratos
backend y HOOT (16 y 10) aprobados; preservación de filtros y referencias comprobada.
Los reportes FEN/REV conservan sus hashes y las sondas se revirtieron.

Evidencia: `../.tmp/center-work-qa/final-release-tests.log`,
`final-release-response.txt` y `final-icon-installed.png`.
Respaldo: `/var/tmp/mc-rov-center-work-final-release-Ic3VQH`.
Black y pylint-odoo locales aprobados. PR #100 integrado (`b9410ba`), checks del PR
y del merge aprobados. Producción 19.0.24.3.0 instalada y reiniciada; sonda de lectura
aprobada, sin cambios de conteos y con rollback. Menú/acción 1018 e icono verificados.
Evidencia: `../.tmp/prod-center-work/verification.json` y `deployment.txt`.
Falta comprobación visual en producción; no repetir despliegue para hacerla.

El runner PowerShell tenía un prefijo BOM convertido en texto; produjo un error
en la primera línea pero continuó y completó el despliegue. Generador y script
corregidos; primera línea y sintaxis comprobadas localmente sin ejecutar SSH.
Los avisos de deprecación de `odoo.osv` y del compute de ficha técnica no bloquearon
el upgrade. Su limpieza técnica queda para una pasada separada, sin alterar esta entrega.

El runner final excedía el límite Linux por variable de entorno; ahora transporta
el paquete mediante archivo temporal. Reejecución verificada. Issue QA preparado
localmente; publicación GitHub pendiente de autorización explícita tras rechazo
por revisión automática. No bloquea la entrega funcional.

Diseño vigente: [Centro de trabajo](designs/centro-trabajo-rov.md).
Plan: [Implementación](superpowers/plans/2026-10-08-centro-trabajo-rov.md).
[Historial de ensayos](pendientes-centro-historial-2026-10-08.md): no tratar los
pendientes intermedios de ese archivo como estado actual.

### 1. Muestras adicionales de FEN cuando existan

La implementación y el despliegue de navegación están cerrados. La ruta actual es
**Equipo â†’ Fichas â†’ Retomar / Abrir**, con acceso a la evidencia exacta seleccionada.
La muestra manual de STAGING contiene una FEN en borrador; producción aún no tiene FEN.

Cuando existan documentos reales emitidos o varias fichas de una unidad, completar
la comprobación manual de esos escenarios. Ya tienen cobertura automatizada; no
bloquean esta entrega. No emitir fichas de clientes ni consumir correlativos solo
para probar navegación. No existe un menú general de FEN en las vistas actuales.

### 2. Completar la auditoría de fabricación

La MO WH/MO/00010 → botón nativo Números de serie → equipo 0000008 ya fue comprobada.
WH/MO/00011 no tiene serie: el botón se oculta y aparece el campo de asignación.
El inventario de 11 MO no contiene varias series ni controles de calidad asociados.
Contrastar los casos restantes con Odoo y taller:

- Fabricación con cero, una o varias series; dónde se asignan y cómo se elige la unidad.
- Diseño/BoM vigente frente a cambio de diseño: actualizar BoM o usar PLM es condicional,
  no un paso obligatorio para cada fabricación.
- Controles de calidad según producto y operación configurados; no añadir una batería universal.
- Configuración técnica incompleta, pruebas repetidas/rechazadas y aceptación todavía incompleta.
- Equipo → RND/TRN → FEN: conservar revisiones independientes y selección explícita de evidencia.
- Confirmar qué corresponde a fabricación, aceptación y entrega comercial; no trasladar
  requisitos de emisión FEN al cierre de MO o a la entrega sin una decisión de negocio.

Entregable: matriz de conexiones existentes, cortes demostrados y aplicabilidad de
cada paso. Proponer cambios solo donde haya una dificultad real, antes de implementarlos.

Sonda focalizada completada con rollback sobre `19.0.24.1.0`; matriz en diseño § 14.
Confirmado: la alerta guarda `production_id`, pero no ofrece acceso directo a MO;
existe ruta indirecta por control cuando está vinculado y visible. Fabricación ya
ofrece conexiones nativas a alertas e ingeniería. Muestra: 11 MO, una BoM, tres
alertas; cero puntos/controles/ECO y ninguna MO con varias series. Lectura heredada
completada: Reparación → fabricaciones consulta `reference_ids.production_ids`, no
la serie; BoM se propone por compatibilidad y prioridad, no por fecha más reciente.
Botón **Fabricación** aprobado e implementado en `feature/quality-production-navigation`,
versión `19.0.24.2.0`. RED observado: tres fallos esperados. GREEN instalado en
STAGING: tres contratos y suite completa **362 pruebas, cero fallos/errores**.
Sonda de la vista instalada aprobada, rollback confirmado y Odoo activo. Reportes
QWeb FEN/REV con hashes conservados. Hooks locales aprobados.

La muestra real sigue siendo QA00002/3/4 sin `production_id`; el caso con MO se
verificó con pruebas transaccionales, no mediante un clic sobre una alerta real.
Se mantiene pendiente la comprobación de pantalla con una muestra vinculada cuando
exista. No se crearon alertas de QA persistentes ni se tocaron controles o PDFs.
Respaldo STAGING: `/var/tmp/mc-rov-quality-navigation-z394km`.
Evidencia: `../.tmp/quality-navigation-qa` (GREEN y vista instalada) y
`../.tmp/process-navigation-audit/manufacturing.json` (auditoría).
PR #98 integrado en main (`54c177d`), con tests y lint aprobados en PR y merge.
Producción desplegada en `19.0.24.2.0`: upgrade/reinicio completos, servicio activo,
vista instalada y acciones de tres alertas reales comprobadas con rollback, hashes
QWeb FEN/REV conservados. La base contiene tres alertas y ninguna tiene MO vinculada;
no se certificó un clic sobre un caso positivo real ni se crearon alertas persistentes
para probar. Respaldo `/var/backups/mc-rov-prod-quality-navigation-KvN70P/odoo_prod.dump`.
Evidencia `../.tmp/prod-quality-navigation`. No queda merge ni despliegue pendiente
para este acceso. La primera sonda GREEN falló por conversión ASCII de la tilde en
Windows PowerShell; corregida con escape Unicode, sin cambiar el botón.

### 3. Coordinación de tareas: propuesta para evaluar

El Centro de trabajo ya está desplegado en producción 19.0.24.4.0; no queda
pendiente construirlo. Reúne accesos y registros operativos, no una lista personal
de tareas asignadas. Los responsables mostrados reutilizan datos del registro.

El usuario plantea evaluar Kanban para actividades/tareas, con preocupación por
su conexión con reparación, fabricación y diseño. Acuerdo posterior: Usuario asignado
es la cuenta (Taller/Dev/Supervisor), Empleado asignado es la persona ejecutora.
Diseño base y respaldo de fechas aprobados; plan de primera entrega manual pendiente
de revisión antes de implementación.
Distinguir seguimiento nativo de un registro de una
tarea de Proyecto con vida propia. Evaluar vínculos explícitos al origen y destino,
asignación real, criterios de terminación y pasos condicionales. No duplicar estados
operativos, generar todos los pasos para todos los casos ni equiparar tarea realizada
con orden cerrada, revisión aprobada o FEN emitida. Mi trabajo identifica la cuenta
conectada; un filtro por empleado no identifica quién usa una cuenta compartida.

Diseño para revisión:
[Trabajo asignado](superpowers/specs/2026-10-09-trabajo-asignado-design.md).
Propone actividades nativas con empleado opcional, permisos separados para consultar
equipo y coordinar, y acceso desde el Centro. Primer piloto: Completar revisión técnica
de la primera REV creada al entrar la orden ROV al taller, no «Diagnóstico» porque
ese hito no tiene estado propio. Tareas/Proyectos mediante accesos nativos; integración
por empleado de tareas y automatizaciones de fabricación quedan para siguientes fases.
Política de fecha aprobada: plazo por actividad, luego fecha prevista de la orden,
y plazo general configurable como respaldo; sin autoalargar. Reprogramación explícita
con motivo. Cantidades concretas se definen al configurar; ninguna regla habilitada.
Ejemplos aportados son contexto, no instrucciones de crear datos: avances parciales,
reingresos, componentes/cables, entregas inciertas, compras, coordinación y desarrollo.
Trabajo asignado no arrastra filtros ROV de las seis áreas; completar actividad no
entrega, recibe, reserva material, firma ni confirma un registro operativo.
Plan preparado: [Primera entrega manual](superpowers/plans/2026-10-09-trabajo-asignado-manual.md).
Plan aprobado para ejecución directa. Tarea 1 terminada: fuentes instaladas
recuperadas (14 archivos), con rollback. Compras, transferencias, Ventas y Documentos
admiten actividades; CRM no instalado. Sin usuarios activos no HR/no administrador;
ese caso se verifica con fixtures transaccionales, no cuentas reales.
Checkout aislado: `../.tmp/worktrees/trabajo-asignado`, rama
`feature/trabajo-asignado-manual`. RED observado el 2026-10-09: seis fallos esperados
por ausencia de `mc_employee_id`, cero errores. El runner lo clasificó incorrectamente
al buscar una frase con tilde transmitida por PowerShell; corregido a seis aserciones
ASCII exactas más el resumen de Odoo. No hace falta repetir ese RED.
Campo y validaciones implementados localmente: empleado opcional, selección pública,
empresa del origen, rechazo de nueva asignación a archivados y conservación posterior.
Relación privada con FK nativa; token interno de HR de Odoo 19 limitado a la escritura
de relación tras validar el directorio público, sin ampliar ACL ni devolver ese contexto.
Black y pylint locales aprobados. GREEN focalizado preparado en
`../.tmp/staging-work-assignment-green.ps1`. Primer intento: cinco casos pasan;
el de otra empresa falla al preparar su fixture porque Partes de horas crea un
proyecto interno y la BD de STAGING exige `project_project.billing_type`. La validación
de empleado no llegó a ejecutarse en ese caso. Código restaurado, servicio activo.
Fixture corregida para aislar únicamente `_create_internal_project_task`; empresa y
empleado siguen siendo reales y transaccionales. Segundo GREEN verificado: 6/6,
cero fallos/errores; campo instalado en STAGING y servicio activo. Respaldo:
`/var/tmp/mc-rov-work-assignment-green-pOHgBe`. Hashes de ambos reportes conservados.
No hay cambio de pantalla. Ocho contratos nuevos de consulta y seguridad: RED
confirmado en STAGING, 8 fallos esperados y cero errores; pruebas restauradas.
Servicio y dos permisos independientes implementados localmente; consulta personal
incluye futuras y no ROV, filtra empleado/empresa y usa acciones nativas. Proyectos
personales son los que contienen tareas asignadas a la cuenta, no los creados por ella.
Lectura directa de actividades comprueba origen y empresa; las referencias se
inspeccionan internamente sin nombres ni elevación y el documento usa permisos ORM.
Black/pylint y parsers aprobados. GREEN de 14 contratos (6 + 8) en
`../.tmp/staging-work-assignment-query-green.ps1`; verificación vigente: 14/14 pasan.
Consulta y protección instaladas en STAGING, no hay pantalla nueva. Wizard y Centro
pendientes; automatización y ampliación de tareas de Proyecto en planes posteriores.
Primer GREEN de consulta: 12/14 pasan; fixture multiempresa hereda ubicaciones de
inventario de empresa original y lectura directa restringida no bloquea. Código y
grupos nuevos restaurados, servicio activo. Correcciones locales: fixture usa
`with_company(company)` y `read` comprueba explícitamente acceso, incluso con datos
prefetched; la prueba verifica además `has_access('read') == False`. Segundo GREEN
aprobado: 14/14, cero fallos/errores. Servicio activo, hashes QWeb conservados.
Respaldo: `/var/tmp/mc-rov-work-assignment-query-green-DBiEgD`.
Ocho contratos de wizard escritos antes del producto: permisos independientes,
selección prohibida, cambios explícitos, quitar empleado, reprogramar con motivo,
autoría de cuenta, atomicidad y orden/repuestos intactos. RED preparado en
`../.tmp/staging-work-assignment-wizard-red.ps1`: RED confirmado, 8 fallos esperados,
cero errores; pruebas restauradas y STAGING activo. Asistente, ACL y acción nativa
implementados localmente. Cambios explícitos por campo, validación completa al
guardar, savepoint para evitar cambios parciales, motivo de reprogramación y nota
en origen con autoría de la cuenta; sin modificar cierre, entrega ni repuestos.
Para actividades libres, conserva la auditoría en su nota. Black/pylint y parsers
aprobados. Primer GREEN: 17 contratos pasan y 5 producen errores de acceso a
`ir.model` durante la validación de empresa. Código y metadatos restaurados;
STAGING activo. Corregido localmente: usar la referencia de origen de la actividad
y resolver referencias técnicas explícitas sin conceder acceso al catálogo de
administración; el documento mantiene sus controles ORM. La prueba verifica que
Taller no recibe permisos de lectura de `ir.model`. Segundo GREEN aprobado en STAGING: **22/22 contratos, cero fallos/errores**;
asistente y accion nativa instalados, servicio activo y hashes QWeb conservados.
Respaldo: `/var/tmp/mc-rov-work-assignment-wizard-green-z0kJp1`.
HOOT RED observado: 13 pruebas previas pasan y las cinco nuevas fallan solo
por la entrada Trabajo asignado ausente. Accesos instalados en STAGING
(respaldo `ikjeoA`). HOOT GREEN confirmado: **18/18** (13 existentes y 5 nuevas).
Las correcciones del helper de seleccion y espera de render solo afectaron pruebas.
Abrir actividades llega a la lista nativa con Kanban/calendario, sin filtros Hoy/Vencidas
heredados. Tres contratos de vistas nativas escritos: lista/formulario/calendario,
Kanban con estado vacio y busqueda/agrupacion por empleado. RED confirmado en STAGING: tres fallos esperados, cero errores, pruebas restauradas
y servicio activo. Vistas nativas implementadas localmente. Etiqueta de empleado
calculada sin sudo desde el directorio publico: sin asignacion y nombre restringido
se distinguen. Tres contratos cubren esas vistas y lectura sin RRHH privado.
GREEN confirmado en STAGING: **25/25 contratos, cero fallos/errores**;
respaldo `/var/tmp/mc-rov-work-assignment-activity-views-green-3qDpIy`,
servicio activo y QWeb conservados. QA visual: Kanban nativo conserva usuario,
fecha y acciones, y muestra «Sin empleado asignado». En lista se detectó una
columna técnica duplicada: corregida localmente con `column_invisible` y
comprobación de regresión instalada y verificada. Entrega local versionada
`19.0.24.5.0`. Runner de suite completa preparado:
`../.tmp/staging-work-assignment-final-qa.ps1`.
Suite completa aprobada: **408/408**, cero fallos/errores; respaldo
`/var/tmp/mc-rov-work-assignment-final-qa-hmIU67`, STAGING activo y QWeb conservados.
Columna duplicada corregida y verificada en navegador tras recargar.
Revisión independiente encontró dos fronteras pendientes: consultas nativas
(search/count/group) de actividades con origen prohibido y serialización/auditoría
de un empleado cuyo nombre público queda restringido. Seis contratos nuevos
preparados en `../.tmp/staging-work-assignment-privacy-red.ps1`; RED confirmado por log: **6 fallos esperados, cero errores**; el runner
marcó inesperado por contar una frase parcial, no por otro fallo del producto.
Corregido localmente: búsquedas antes de paginar y etiquetas públicas en read,
web_read, agrupaciones, exportación y auditoría. Séptimo contrato añade paginación; GREEN
aprobado en STAGING: **415/415**, cero fallos/errores; respaldo
`/var/tmp/mc-rov-work-assignment-privacy-green-PA4bdI`. La prueba añadida de exportación
queda para ejecución focalizada en `../.tmp/staging-work-assignment-export-check.ps1`;
no repite la suite ni modifica producto.
QA de roles y cierre de PR pendientes.
Automatizaciones fuera de esta entrega.
Producción continúa sin cambios y no se crearon los ejemplos del usuario.

Diseño y auditoría: [Recorridos guiados](designs/flujo-guiado.md).
Auditoría inicial de funciones existentes (2026-10-09): «Actividades pendientes»
en STAGING ya ofrece Kanban, personas asignadas, fecha límite y «Convertir a tarea».
Su ayuda nativa explica la conexión con Proyecto → Mis tareas. No confundir esa
aplicación con las actividades del reloj/chatter. El código local de mc_rov no
declara integración con project.task/mail.activity; REV hereda mail.thread sin
mail.activity.mixin. Auditoría de módulos instalados completada con rollback:
`../.tmp/task-activity-audit/installed.json`. Actividades pendientes usa project.task
sin proyecto; Proyecto → Mis tareas reúne tareas asignadas con y sin proyecto.
«Mis actividades» es otra acción nativa (124), con lista/Kanban/calendario y vínculo
al documento mediante res_model/res_id; lista y tarjetas verificadas en navegador.
Su filtro inicial muestra actividades propias vencidas o de hoy, no todas las futuras.
Reparación, fabricación, equipo, BoM, ECO, alerta y control de calidad admiten
actividades nativas. REV/RND/TRN y FEN no las admiten actualmente; tampoco mrp.workorder.
project_mrp está instalado: fabricación y BoM tienen project_id, y la fabricación
ofrece action_open_project. Es vínculo al proyecto, no a una tarea concreta.
No se encontraron relaciones directas entre project.task y los registros operativos
auditados. No inferir tareas automáticas ni sincronización de estados de esos vínculos.
Las actividades y tareas se asignan a res.users; técnico empleado sin login sigue
siendo un caso distinto. En la muestra hay cinco actividades sobre tareas y ninguna
sobre los otros modelos operativos que admiten actividades.
Sugerencia aún sin aprobación de implementación: probar primero seguimiento nativo
ligado al registro; reservar Proyecto para trabajos que requieran etapas/subtareas,
y diseñar vínculos explícitos si se necesita una tarea para una orden/REV/FEN/ECO.
No se crearon tareas ni se convirtió ningún registro durante la inspección.
Guía de procesos: [Flujo de trabajo](flujo-de-trabajo.md).
Los apartados del diseño sobre Guía + chatter son antecedentes descartados.

## Cerrado: no volver a implementar

| Trabajo | Estado confirmado |
| --- | --- |
| PDF de equipo reparado (REV) y ficha consolidada de equipo nuevo (FEN) | Aprobados y desplegados; no quedan ajustes visuales abiertos. RND/TRN son evidencia de FEN, no revisiones de reparación. |
| Borradores FEN para vista previa | Desplegado en `19.0.23.7.0`; emisión final conserva requisitos de aprobación. |
| Selección de RND/TRN y botón Imprimir ficha | Corregidos y desplegados. No sugerir REV de reparación como evidencia FEN. |
| Separar Electrónica / Software | Desplegado en `19.0.23.7.0`; componentes Electrónica y Software / Configuración para Hallazgos y Trabajos. |
| Aviso compacto de cierre de reparación | Desplegado en `19.0.23.8.0`; carencias comprobables, sin enlaces ni requisitos nuevos. |
| Equipo / Orden de reparación desde revisiones | Desplegado en `19.0.24.0.0`; destinos exactos, sin sudo ni cambios de datos; orden oculta sin vínculo. |
| STAGING y pruebas de despliegue | Operativos; no es una tarea pendiente montar STAGING. |

Conservar composición de ambos PDFs, lógica adaptativa de Hallazgos, firmas y footer.
La temperatura continúa interna. Los últimos cambios de navegación no modificaron
los hashes QWeb PDF. No repetir suites o despliegues sin cambios relevantes.

## Para la preparación final del sistema

Pospuestos por el usuario hasta completar el sistema:

- Carga/revisión de productos y equipos: categorías ROV, propietario, puesta en
  servicio y faltantes técnicos. No asumir que producción sigue vacía por una nota antigua.
- Permisos por perfiles y validación con usuarios reales. Respetar mientras tanto
  los permisos actuales; navegación no implica autorización adicional.
- Reorganización administrativa, traspaso a la empresa e infraestructura del pipeline.
  El roadmap anterior es referencia, no un plan de ejecución vigente.
- Revisión del workspace de CI separado de los addons de producción: el runbook
  todavía documenta el directorio compartido; comprobar el entorno antes de cambiarlo.
- Comprobar si se resolvió la rotación de `admin_passwd` anotada en agosto. Su estado
  actual no fue verificado; no copiar contraseñas a documentación o logs.

Después de comenzar el uso real: medir llenado de `hallazgo_origen_id` y utilidad de
`analisis_causa`, definir indicadores de desempeño con datos representativos.
No hay un calendario de seis meses ni una automatización activa para esas evaluaciones.

## Revisión técnica separada y propuestas sin aprobación actual

- Advertencias existentes de `compute_sudo/store` mezclados: `stock.lot.mc_ficha_*`
  y `mc.rov.revision.software_difiere/software_diferencias`. Reproducir y delimitar
  antes de corregir; no son fallos del despliegue ni cambios hechos en esta entrega.
- Catálogos editables de motores/periféricos: propuesta histórica; el código actual
  conserva una Selection de motores y textos de brazo/dispositivos. Revalidar necesidad
  con taller antes de convertirlos en catálogos. No bloquea los recorridos actuales.
- Tolerancias por modelo, trazabilidad de piezas y vínculo cotización/configuración:
  propuestas históricas a revisar al definir operación y carga; no implementar por inercia.
- Fotos de Hallazgos: aplazadas, sin petición actual de implementación.

## Descartado o sin necesidad actual

- Panel Guía + chatter: retirado con su código y pruebas; duplicaba las pestañas.
- Chequeos por luz/cámara individual: no hay necesidad actual confirmada. Mantener
  luces internas/externas y chequeos generales; no abrir esta ampliación automáticamente.
- Historial adicional de ficha técnica y batería duplicada de armado: no reintroducir
  propuestas descartadas ni copiar las mediciones de RND/TRN a controles de MO.

## Historial y referencias

Las notas anteriores, ensayos, decisiones y estados intermedios se conservaron en
[Historial hasta 2026-10-07](pendientes-historial-2026-10-07.md). Sus casillas antiguas
no son tareas vigentes. Ante contradicción prevalecen este estado confirmado, el código
actual y las decisiones más recientes del usuario.

Procedimientos: [Pruebas](runbooks/testing.md), [STAGING](runbooks/staging.md) y
[Despliegue](runbooks/deploy.md).


## Pendiente nuevo: agente IA en Odoo y Telegram — 2026-10-15

- [ ] Analizar y diseñar un agente que ayude a ejecutar tareas sobre registros reales de Odoo, accesible desde el chat de Odoo (Discuss) y Telegram. Solicitud del usuario: registrar el pendiente y evaluar viabilidad; todavía no implementar ni instalar.
- Auditar primero módulos IA nativos disponibles en la instalación Odoo 19, edición/licencia y herramientas extensibles antes de elegir desarrollo propio. Referencia: https://www.odoo.com/documentation/19.0/applications/productivity/ai/agents.html
- Propuesta inicial, pendiente de diseño: un agente con dos canales, mismas reglas y permisos; comenzar con consultas/resúmenes de trabajo y luego creación/reparto/reprogramación de actividades ligadas al origen. Mantener validadores existentes, auditoría y confirmación explícita de cambios sensibles.
- No requiere por principio una BD de negocio aparte. Odoo conserva órdenes, actividades, tareas y proyectos como fuente de verdad; evaluar tablas de conversación/vinculación/auditoría en su BD. Servicio externo opcional para procesar mensajes/colas/modelo; almacenamiento separado solo si la arquitectura lo justifica, sin duplicar datos operativos.
- Telegram exige vincular identidad Telegram con cuenta Odoo y persona/empleado autorizado, especialmente por las cuentas compartidas de Taller/Dev/Supervisor. No deducir identidad por nombre visible ni conceder al bot permisos globales de administrador. Prevenir que reintentos de mensajes dupliquen acciones.
- Definir acciones permitidas, proveedor/modelo y coste, privacidad de los datos enviados, retención de conversaciones y acceso por empresa. Distinguir propuesta del agente de cambio aplicado y revisión confirmada por persona responsable.
- Integración Telegram mediante Bot API oficial: https://core.telegram.org/bots/api . Primer piloto en STAGING. Estimación preliminar: consulta/resumen dificultad media; ejecución fiable de tareas entre módulos y ambos canales dificultad media-alta. No hay plazo ni arquitectura cerrados.
- Este pendiente no sustituye el cierre del piloto de actividades automáticas: suite general, concurrencia aislada, revisión y QA operativa siguen pendientes.


## Pendiente nuevo: Inventario desde Centro de trabajo — 2026-10-15

- [ ] Diseñar acceso a Inventario desde el Centro de trabajo, reutilizando acciones/vistas nativas y permisos existentes. Usuario solicita registrarlo y evaluar otros faltantes; no implementar todavía.
- Alcance candidato: consultar existencias/disponibilidad por producto y ubicación, componentes/repuestos además de equipos ROV, recepciones, entregas y transferencias internas. Distinguir existencia física de disponibilidad para uso; no aplicar filtro exclusivo de vehículos.
- Mantener relación de materiales/movimientos con órdenes de reparación y fabricación cuando ya exista. Consultar un equipo sigue dedicado a serie/configuración/historial, no sustituye inventario.
- Auditar fuentes y permisos instalados antes de cerrar el alcance. Elegir presentación sin romper los siete accesos iguales aprobados: posible octavo acceso con adaptación de ancho; propuesta visual pendiente.
- Revisar como candidatos posteriores Compras/reabastecimiento (por materiales faltantes) y entregas/retiros (preferentemente dentro de Inventario). KPIs ya son pendiente independiente; documentos/informes mediante sus procesos salvo necesidad transversal confirmada. Estos candidatos son recomendaciones para discutir, no funcionalidades aprobadas para implementar.
- Conservar la prioridad del cierre del piloto de actividades automáticas y tratar IA/Telegram posteriormente.


### Compras en Odoo y futuro reemplazo de Defontana — alcance corregido

- Aclaración posterior del usuario: Defontana se usa actualmente solo para cotizaciones comerciales y facturación con el SII; NO para compras/abastecimiento. Esta aclaración sustituye la propuesta anterior de sincronizar compras con Defontana.
- [ ] Auditar y diseñar Compras y abastecimiento en Odoo, conectados con necesidades de reparación/fabricación e Inventario: solicitudes de cotización a proveedores, órdenes de compra y recepciones. No duplicar inventarios ni confundir compra aprobada con material disponible.
- [ ] Como última etapa de la hoja de ruta, evaluar reemplazar también cotizaciones comerciales y facturación de Defontana por Odoo. No iniciar migración ni retirar Defontana antes de estabilizar procesos operativos y verificar requisitos tributarios, localización chilena, DTE, certificados/folios y habilitación aplicables con fuentes oficiales y responsables de la empresa.
- Referencia aportada por el usuario para esa etapa: https://facele.cl/integracion-erp-con-la-facturacion-electronica-sii-en-chile-guia-tecnica-para-empresas/ . Guardada como recurso de proveedor; acceso directo no disponible en la consulta actual, contenido no verificado. No supone elección de Facele ni aprobación de contratación.
- Prioridad actual: terminar piloto de actividades automáticas. GREEN focalizado55 aprobado; suite general preparada y todavía sin salida recibida. Luego concurrencia aislada, revisión y QA operativa antes de entrega. Inventario/Compras, KPIs e IA siguen como pendientes separados; sustitución comercial/tributaria de Defontana al final.

### Inventario: filtro de actividades GREEN315; navegador66 preparado (2026-10-30)
STAGING confirmó 315/315, sin cambios de configuración/existencias/PDFs; pruebas temporales retiradas y servicio activo. Intento 20261030-160430-943, respaldo f2Ugyc. Preparado `.tmp/staging-inventory-activity-process-browser-tests.ps1`: carga 3 controles del filtro Inventario más los 63 anteriores; falta ejecución real en navegador y revisión claro/oscuro. No hay cambios visuales nuevos ni activación real. Task4 sigue pendiente de navegador/restauración; Task5 conserva suite integral, concurrencia, QA aislado, revisión independiente y entrega. Producción sigue 19.0.25.5.0.

Inventario 2026-10-30: navegador66/66 aprobado por Codex, filtro revisado claro/oscuro y tema oscuro original restaurado. Evidencia process-browser-green66.png; respaldo de pruebas sZu3d5. Siguiente retirar pruebas con staging-inventory-activity-process-browser-restore.ps1; Task4 no cerrado hasta confirmarlo. Task5 integral/QA/revisión/entrega aún pendiente.

Inventario: retirada nativa HOOT confirmada (dos hashes OK, sZu3d5 restored=true, STAGING activo). Filtro listo: backend315/315 + navegador66/66 + temas. Preparada suite integral1120 por nombre (979 previos y141 nuevos); todavía NO ejecutada. Sigue staging-inventory-activity-regression.ps1 y después concurrencia/QA aislado/revisión final. Producción sin cambios.

Inventario 2026-10-30: suite completa1120/1120 confirmada, intento20261030-162819-515, respaldomFRLuB, pruebas restauradas/fuentes y snapshot intactos/STAGING activo. Preparada concurrencia6 nativa aislada con confirmación/repetición/validación/cancelación/parcial/restante; falta ejecutarla con staging-inventory-activity-concurrency.ps1. QA operativo/revisión independiente/entrega pendientes; producción sigue5.0 sin activación real.

Inventario 2026-10-30: concurrencia6 nativa aprobada, intento20261030-164035-599, copiafTWDqQ bloqueada, fuentes intactas/STAGING activo, cero huérfanas y plazos conservados. QA operativo aislado preparado (empresa propia, dos cuentas, 8 operaciones, política apagada3días laborables); aún NO creado. Ejecutar staging-inventory-activity-qa-users.ps1, luego QA/cierre/revisión independiente final/entrega. Producción no modificada.

### Prioridad: corregir cierre de TODOS los pendientes automáticos — 2026-11-02
Usuario aprobó «Abrir trabajo» y cierre solo por resultado real para Reparación/Fabricación/Aceptación/Calidad/Ingeniería/Inventario. Hecho manual de actividad no debe hacer desaparecer trabajo abierto. Actividades manuales generales y aprobaciones nativas no son los recordatorios propios. Retirada excepcional solo coordinación, motivo obligatorio, actor/fecha/historia y etiqueta distinta de trabajo terminado. Protección también servidor/RPC/archivo/borrado y paneles nativos, no solo Centro.
Diseño: docs/superpowers/specs/2026-11-02-automatic-activity-real-completion-design.md. Builder independiente completion_builder_check: sin dudas importantes ni contradicciones. Solo auditoría/diseño escritos; producto aún NO corregido. Consulta instalada preparada: staging-automatic-activity-completion-source.ps1 (READ ONLY, sin reinicio). Inventario sigue sin entrega a producción; versión de producción19.0.25.5.0. No recrear escenario QA wamR0o ni reescribir manual_done históricos.
QA Inventario confirmado por usuario: recepción normal completada con cierre automático; entrega cancelada ausente del Centro (aparición previa solo panel de orden); transferencia original apareció en Centro, parcial dejó una restante, completar restante retiró pendiente; comparación de fecha original del parcial pendiente lectura técnica. FUTURO previsto06-11-2026 16:46:49 vence11-11-2026 confirmado. Pausa y reactivación conservan FUTURO sin reconstruir PAUSA/retroactivos. Caso MANUAL se detuvo para corregir confusión Hecho; no afirmarlo aprobado. REPARTO/devolución/cierre QA pendientes.

Cierre real todos los flujos: consulta nativa de35 métodos y49 assets Mail confirmada READ ONLY. Preparado RED1180 (1120 anteriores+60 nuevos;42fallos esperados,1138verdes,0errores). Script staging-automatic-activity-completion-red.ps1. Producto aún intacto; no afirmar corregido ni usar1120 como prueba de nueva semántica. Diseño/plan2026-11-02 guardan alcance y adaptación explícita de pruebas manuales anteriores.

Cierre real todos los flujos: RED1180 confirmado (42fallos previstos/1138verdes/0errores), intento20261102-094833-883/respaldoBOQx1b/STAGING activo. Guard común implementado solo localmente en2archivos; GREEN104 preparado con60nuevos+44cierres/eventos reales. Ejecutar staging-automatic-activity-completion-green.ps1. Todavía no corregido en servidor ni terminado: faltan retiro excepcional, interfaz y adaptación explícita de contratos antiguos/manuales, suite integral, QA y revisión. Producción sin cambios.

Cierre real: protección común104/104 nativa y MRO confirmados, intento20261102-101504-439/respaldoKmXV9A, guard guardadoac7f620. Retirada excepcional preparada en RED176 (104previos+72nuevos,60fallos esperados/116verdes). Script staging-automatic-activity-withdrawal-red.ps1. No existe asistente nuevo todavía; no cambios adicionales de producto. Resultado previsto exception_withdrawn para preservar withdrawn anterior de Ingeniería/Inventario. Interfaz, adaptación contratos antiguos, suite integral, QA y revisión pendientes.

### Retirada excepcional: RED176 confirmado; GREEN preparado (2026-11-02)

RED nativo exacto176 confirmado (60 ausencias esperadas,116 verdes,0 errores), intento20261102-103532-002. Preparado el asistente de retirada con motivo, reconocimiento de trabajo abierto e historial para los seis flujos. Paquete GREEN176 revisado localmente, pendiente de SSH/STAGING; no se declara instalado ni terminado. Respalda y pausa la copia QA existente wamR0o antes del cambio de esquema, conservando su escenario para actualizarlo después. Producción intacta; interfaz, adaptación de contratos antiguos y verificación integral pendientes.

### Alcance confirmado: sin retirada ni botones redundantes (2026-11-02)

El usuario descartó la retirada excepcional y aprobó automáticas sin Hecho/Cancelar/Abrir redundante. Tarjeta/referencia abre la operación; el resultado real cierra el pendiente. Manuales/aprobaciones nativas intactas. Restaurados solo12paths locales propios del asistente nunca instalado; eliminados72 contratos del alcance sustituido. Instaladores antiguos de retirada bloqueados antes de SSH. Evidencia RED176 conservada como histórica, no requisito vigente.

Preparado RED158:54 contratos nuevos de presentación/identidad/store/navegación (42 ausencias esperadas y12 controles nativos), conserva104 comprobados. Descubrimiento local1234; selección exacta158. Producto STAGING sigue134/guard104 sin cambios; no se ejecutó GREEN de retirada ni se pausó QA. Pendiente SSH de presentación, luego indicador/interfaz y adaptación explícita de los contratos antiguos. Producción intacta.

### Presentación automática: RED158 confirmado y GREEN preparado (2026-11-02)

Intento nativo20261102-112101-823: exact158,42ausencias esperadas/116verdes/0errores. Incluye104anteriores+54nuevos; doce controles de apertura real sin cierre y ausencia de retirada incluso para administrador pasaron. Fuentes134 e historial/stock/permisos/config intactos, pruebas restauradas, backup31ylsE, STAGING activo.

Implementado localmente solo models/automatic_activity_completion.py: mc_automatic_pending readonly/no almacenado/sin compute sudo, identifica runs pendientes por vínculo, origen legible y empresa autorizada. Lectura sin bloqueos de cierre ni ACL privadas. Store nativo comprueba acceso actual e invalida caché de identidad antes de serializar. Conserva guard aprobado y prohíbe asistente/gateway/outcome excepcional. Preparado staging-automatic-activity-presentation-green.ps1 para158; pendiente ejecución SSH. Recupera preindicador134 en base nueva si falla, conserva guard y DBfallida. No modifica interfaz ni producción; QA aislado se conserva para actualización posterior.

### Presentación GREEN v1: corregido fixture nativo de temporales (2026-11-02)

Intento20261102-113412-631 exact158:0fallos/6errores, exclusivamente test_temporary_record_never_borrows_persistent_origin en los seis flujos. Stack nativo models.py:6454 espera origin.id; la prueba pasaba un entero. Los152otros casos pasaron. Recuperación verificada, STAGING activo; base fallida preservada odoo_staging_failed_auto_prs_AJXKxt, backupAJXKxt. No GREEN confirmado.

Corrección única de prueba: origin=activity.id → origin=activity. Mismos158 nombres/aserciones, producto byte por byte intacto respecto al intento. Conservados log/paquete/prueba v1; alias revisado en presentation-native-fixture-fix.json con hashes antes/después, excepción del constructor limitada a ese único cambio. Paquete actualizado native-new-origin-record-fixture158-v2; Black99/pylint10/replay158/clasificador7/AST/Bash/PS/hash gates pasan localmente. Pendiente nueva ejecución SSH; interfaz y producción sin cambios.

### Presentación nativa GREEN158 verificada (2026-11-02)

Intento20261102-114104-319:158exactos,0fallos/0errores; READ ONLY de store/MRO/sin retirada y hashes134 actuales verificados. Historial/permisos/stock/config intactos, pruebas restauradas, STAGING activo, backupc0pSgQ. Incluye corrección nativa origin=registro sin relajar comprobaciones; producto un archivo. Pendiente interfaz en todas las superficies, adaptación de contratos viejos, suite completa/concurrencia/QA/revisión final. Producción intacta.

### Vistas automáticas: RED170 preparado (2026-11-02)

Indicador/guard158 guardados en20723ab con todos los hooks. Nuevos12contratos sobre vistas combinadas con cuenta Taller: cinco cargas de identidad, cuatro condiciones sobre botones y controlador de lista que depende de selección; dos controles verdes conservan apertura nativa sin botón duplicado. Selección exacta170 (158 anteriores+12), esperan10fallos concretos/160verdes/0errores; descubrimiento local1246. No cambia producto todavía.

Paquete staging-automatic-activity-ui-red.ps1 también recoge fuentes instaladas de listas/calendario y ejemplos de pruebas Mail, solo lectura+rollback, para basar la integración en las firmas reales. Solo pruebas Python temporales; restablece sus archivos y reinicia STAGING, snapshot ampliado de historial/ACL sin exclusiones. Conserva copia QA y producción. Black99/pylint10, replay170, ocho verificaciones del clasificador, AST, Bash/PowerShell y hash gates locales aprobados. Pendiente SSH nativo; después código visual y HOOT de superficies.

### Interfaz: RED170 confirmado; navegador RED94 preparado (2026-11-02)

Intento nativo20261102-115407-635:10fallos de vista esperados/160verdes/0errores exact170. Producto134/historial/permisos/stock/config intactos, pruebas restauradas, STAGING activo, backupMbSnbU. Fuentes de listas/calendario/Mail obtenidas en solo lectura y rollback. Navegación nativa confirmada sin botón adicional.

Preparadas28pruebas HOOT nuevas en embedded_work.test.js, conservando los66anteriores byte a byte (work_center50+embedded16). Total94; esperan22fallos específicos y72verdes. Cubren selección manual/automática/mixta/dominio, modificadores de cabecera y menú Eliminar, chatter/popover/Hecho-y-siguiente/calendario y callbacks que no deben retirar automáticas. Se montan componentes nativos de Mail con su arranque de pruebas oficial; controles mantienen manuales y apertura anual. No hay código visual de producto escrito aún.

Cargador staging-automatic-activity-ui-browser-red.ps1 solo cambia dos archivos de pruebas, preserva respaldo original incluso en reintentos, verifica134fuentes y snapshot completo y reinicia STAGING. Restaurador preparado con coincidencia exacta de archivos instalados y recuperación idempotente; sin exigir ficticiamente GREEN para retirar pruebas. Se corrigió localmente la coincidencia de prefijos de respaldo antes de ejecutar. Node/AST/replay94/nombres únicos/Bash/PS/recibos y hashes actuales aprobados. Pendiente SSH y RED real en navegador. Túnel8070 confirmado por usuario; copia QA y producción intactas.

### RED94 real confirmado; interfaz GREEN170 preparada (2026-11-02)

En Edge, host127.0.0.1:8070 y suite conocida id=f92f0bf0:94completadas/72verdes/22fallos previstos, sin errores de preparación. Primer/último fallo2026-11-02T18:28:02.154Z/.909Z; DOM y mensajes de consola comparados por nombre exacto con la lista preparada. Los66anteriores y seis controles manuales/navegación pasaron. Recibo ui-browser-red-result.json y captura ui-browser-red-proof.jpg. Dos ejecuciones de búsqueda aproximada previas incluyeron otros módulos y se abortaron; no se usan como evidencia del producto. El identificador de suite evita esa ambigüedad.

Producto local5paths: vistas de actividad +manifest y3assets nuevos. Condiciones del indicador en kanban/lista/formulario/calendario; controlador derivado del nativo sin archivar limita cierres/Eliminar a selección manual visible. Contexto del modificador solo de presentación, no autorización RPC. Dominio con registros no cargados se trata de forma conservadora. Chatter/popover enlazan el resumen, calendario día/semana/mes enlaza referencia del cuerpo (incluido móvil); anual conserva su apertura nativa. Sin botón Abrir adicional ni asistente/retirada. Callbackguards impiden cierres/encadenado y el unlink manual espera RPC antes de retirar de pantalla. Store registra atributo reactivo; no se bloquea remove nativo de resultados reales.

Preparado staging-automatic-activity-ui-green.ps1: exige170nativos, conserva los94HOOT y su respaldo35ucjV, respaldo de BD/código y recuperación fresca preUI134 si falla. Antes de cambiar assets compartidos respalda y pausa solo QA wamR0o, bloquea conexiones y conserva límite previo/unidad/DB/historia/filestore original, sin recrear escenario. QA no se reinicia con registro viejo; se actualizará después. Código postUI137, sin activar destinatarios ni tocar producción.

Node, XML,12targets exactos de herencia cliente y9servidor contra fuentes instaladas, replay170,7mutaciones de clasificador, AST/Bash/PS/hashes y protección de HOOT94 aprobados localmente. Se corrigió antes de instalar el nombre del callback de borrado al nativo onDeleteSelectedRecords, obtenido de su fuente. GREEN170 nativo pendiente; después GREEN94 de navegador, contratos antiguos/suite completa/concurrencia/QA y revisión independiente. No producto marcado terminado ni cometido como aprobado todavía.


### 2026-11-02 — GREEN170 v1 recuperado; herencia de botones corregida
Intento 20261102-155600-770: 1 fallo/0 errores de 170, test_list_rows_hide_done_and_cancel_for_automatics. Recuperacion RC0, STAGING activo, QA wamR0o pausada con respaldo /var/tmp/mc-rov-auto-ui-green-I7KNxs/qa-database.dump. Causa reproducida localmente: cada XPath de herencia nativa modifica solo el primer nodo coincidente; separar action_done/unlink de fila y action_done/action_cancel de cabecera protege 2/2 y 2/2 frente a 1/2 y 1/2. Mismos 170 tests intactos. Paquete v2 regenerado: replay170, 7 controles del verificador, sintaxis Bash/PowerShell y diff-check verdes. Native GREEN y HOOT94 pendientes; sin cambios a produccion.


### 2026-11-02 — Interfaz nativa GREEN170 y navegador independiente GREEN94
Intento nativo 20261102-160229-020: 170/170 exactos, fuentes instaladas verificadas, configuraciones intactas, pruebas Python restauradas, STAGING activo. Respaldo /var/tmp/mc-rov-auto-ui-green-e32F75; QA wamR0o respaldada/pausada sin recreacion. Banner mostrado v1 desactualizado: se verifica contenido por hashes y coincide exactamente con XML corregido y resto de los cinco archivos (manifiesto normalizado a runtime2.0). HOOT en navegador integrado de Codex, sesion independiente de Edge: 94/94 en4s, sin errores/advertencias; recibo ui-browser-green-result.json y captura ui-browser-green-proof.jpg. Pasada Edge minimizada descartada por throttling; preferencia del usuario: usar exclusivamente navegador propio/integrado, nunca tocar Edge/pestanas personales. Se usa API tabs.get de IAB porque wrapper cua.getTab llama user no disponible. Falta retirar dos archivos HOOT temporales mediante restaurador registrado, adaptar expectativas antiguas de cierre manual con mapa explicito, suite completa, concurrencia, retomar mismo QA y revision independiente final. Ningun cambio de produccion.


### 2026-11-02 — Pruebas HOOT retiradas; regresion1246 preparada
Restaurador verificado: ambos archivos originales OK, AUTOMATIC_UI_BROWSER_TESTS_RESTORED=True, STAGING activo; QA propia continua pausada. Mapeo explicito35 contratos antiguos uno-a-uno en10 archivos, sin eliminar tests ni cambiar producto. Sustituye cierres manuales exitosos por UserError exacto (no acepta AccessError), pendiente/enlace/actor/plazo/historial/fuente intactos; mantiene controles de cambios de etapa, cierre real, parciales, pausas y reprogramacion atomica. Mapa revisionable docs/qa/automatic-activity-legacy-contract-map.json. Suite1246=1120 previos con35 reemplazos+126 nuevos. Paquete staging-automatic-activity-regression.ps1 preparado, NO ejecutado: replay1246 exactos,6 pruebas positivas/negativas del verificador, AST,Bash,PowerShell y gates locales verdes,137 fuentes exactas con47 alias de formato previamente auditados. Snapshot completo sin exclusiones ACL; protege archivos HOOT originales; exige QA DB bloqueada y servidor apagado. Black pasa11archivos; pylint solo reporta2 C8107 ya existentes en tests de rollback Repair/Manufacturing, pendientes de comprobacion respecto a baseline antes de commit. Sin produccion/cuentas reales. Siguiente: usuario ejecuta regresion1246 porSSH; diagnosticar evidencia del intento antes de cualquier reintento.


### 2026-11-02 — Diagnostico regresion1246 v1; correccion solo de pruebas v2
Intento 20261102-165431-119: descubrimiento1246 exacto,1238 pasan,8 fallan,0 errores. Snapshot/configuraciones/producto intactos, pruebas restauradas, STAGING activo; respaldo /var/tmp/mc-rov-automatic-completion-regression-PNflvT. Siete fallos comparaban message_ids antes de materializar tracking diferido de fixtures; el savepoint del rechazo vaciaba tracking previo. Se conserva la igualdad estricta del historial, pero se ejecuta env.flush_all + cr.precommit.run antes del snapshot, patron nativo ya usado en test_automation_control.test_pause_is_recorded_in_native_chatter. Octavo: Calidad esperaba que unlink capturara plazo editado; ahora unlink es rechazado, por tanto run conserva compromiso capturado y actividad su fecha editada; se agregan cierre real de alerta y aserciones business_done/plazo actualizado, sin quitar controles de fecha ni historial. Solo tests/automatic_completion_assertions.py y test_quality_activity_lifecycle.py modificados; los137 archivos de producto iguales. Mismos1246 casos/35 mapeos. V1 wire/prepared/logs conservados; v2 native-tracking-baseline-real-deadline-full1246-v2 regenerado/replay1246/6 verificadores/sintaxis Bash-PS/gates locales verdes. Black y pylint10/10 en los dos archivos corregidos. Native v2 NO ejecutado; QA continua pausada; sin produccion.


### 2026-11-02 — Suite completa1246 GREEN; revalidacion stock preparada
Intento 20261102-171010-454:1246/1246 exactos,0 fallos/errores; producto137/configuraciones intactos, pruebas temporales restauradas, STAGING activo; respaldo /var/tmp/mc-rov-automatic-completion-regression-Y5vAJB. Verificador independiente ejecutado contra log timestamped. Siguen pendientes carreras especificas cierre generico/cierre real/reprogramacion/rollback y QA copia existente/revision independiente final; NO declarar correccion integral terminada. Primero revalidar los seis eventos nativos de Inventario bajo guard/interfaz nuevos: paquete staging-automatic-activity-inventory-concurrency.ps1 desde este recibo1246 y137 hashes. Probador original sin modificaciones; checker8 controles positivos/negativos,AST,Bash,PowerShell y gates locales pasan; ejecucion nativa pendiente. Copia nueva sin cron/correo, conexiones bloqueadas al finalizar; no reinicia STAGING ni toca wamR0o/produccion.


### 2026-11-02 — Stock6 revalidado; cuatro carreras especificas listas
Concurrencia stock6 intento20261102-174030-725 PASSED: confirm/duplicate_confirm/validate/cancel/partial/remaining,0 huerfanas,plazos conservados,conexiones copia mc_rov_inventory_ci_p6pfaG bloqueadas,STAGING activo/producto intacto. Respaldo/work /var/tmp/mc-rov-inventory-concurrency-p6pfaG. Nuevo probador scripts/qa/automatic_activity_completion_concurrency.py conserva fixture/validacion nativos exactos mediante bundle de funciones fijado por hash, sin alterar modelos ni los seis casos anteriores. Cuatro carreras nuevas sobre Inventario para el guard compartido: generic_pair (dos conexiones del titular: feedback/cancel), generic_vs_real (titular frente a otro operador que valida), reprogram_vs_real (solo cuenta ficticia recibe coordinacion en copia), rollback_vs_real (cierre real revertido tras mutacion y otro iniciado; gana otro actor). Verifica run/ciclo unico, pendientes/actividades equivalentes,cero huerfanas,original inmutable,fecha final/ciclo coherente,autor real,estado y cantidades nativas. Caso generic_pair exige UserError exacto y conserva estado/cantidades; rollback exige resultado rolled_back, no acepta un supuesto cierre idempotente. Paquete staging-automatic-activity-completion-concurrency.ps1 listo desde1246+stock6; checker11 positivos/negativos,AST,Bash,PS/gates locales,Black/pylint10 pasan. NO ejecutado nativamente aun. Nueva copia sin cron/correo,exige wamR0o pausada,al terminar bloquea conexiones. No instala/reinicia ni toca produccion. Restan QA misma copia, auditoria historica/manual_done,revision independiente,integracion y entrega.


### 2026-11-03 — Cuatro carreras GREEN y reanudacion misma QA preparada
Recibo nativo20261102-175247-493 confirmado por verify-completion-races.py:4/4, dos cierres genericos bloqueados mantienen pending; cierre real prevalece ante feedback/reprogramacion; rollback explicito revertido seguido de cierre del otro actor,0 huerfanas,original preservado/fecha final coherente. Copia mc_rov_auto_close_ci_SLIXN2 bloqueada; producto/STAGING intactos. Se retoma preparacion que quedo entre turnos, sin repetir pruebas ya aprobadas ni usar Edge. Paquete staging-automatic-activity-qa-resume.ps1 listo (same-owned-copy-preserved-history-readonly-audit-v1), todavia NO ejecutado. Exclusivo mc_rov_inventory_qa_wamR0o/compania1157/cuentas11428-11429/unidadmc-rov-inventory-qa-wamR0o.service, sin reseed ni cambios de clave. Respalda BD antes de abrir conexiones; actualiza solo DB QA con cron/correo apagados y red solo localhost; compara snapshots completos de datos/historial,usuarios incluidos hashes de clave,empleados,grupos/empresas,stock/permisos/PDFmetadatos y bytes emitidos. Permite solo write_date de series como en baseline auditada anterior. Conserva scenario.json exacto y filestore original; no copia STAGING de nuevo. Verificacion READ ONLY prueba cinco vistas con ambos roles, indicador/origen autorizado,audita parcial/restante,MANUAL/REPARTO y manual_done historicos sin reapertura. Mantiene QA bloqueada/detenida si falla incluso en controles finales. Comparacion de PID/snapshot de STAGING y137 hashes; no toca produccion. AST,Bash,PS,gates locales y checker de alcance/payload/fallo pasan; falta ejecucion SSH y revision visual QA antes de revision independiente final/commits/integracion.


### 2026-11-03 — Misma QA reanudada; extractor local reparado sin repetir SSH
Intento20261103-094703-719 termino remoto RC0 (Exit status0 del logSSH comprobado),READY/VERIFY/PDF/usuarios-datos-historial/STAGING/producto intactos todosPASSED,work /var/tmp/mc-rov-automatic-qa-resume-qvuRix. Wrapper local v1 perdio backslashes de regexLOG/REPORT y no extraia JSON, por eso dio QA no confirmado0. Solo se corrige Pythonbuilder/PSlocal, se demuestra wire remoto byte-identico SHA antes/despues, y se revalida respuesta original sin nuevas conexiones ni otra actualizacion. qa-resume-result.json confirmado y audit/logs originales decodificados. Regresion real PowerShell14casos reproduce extractor roto y rechaza SSHerror/marcadores ausentes/informes con DB incorrecta/readonlyfalse/reapertura. Mismas cuentas/claves/operaciones/permisos y PDFs preservados. Auditoria parcial865/restante871,runs513-514, ambos current_deadline2026-11-04 (same_deadlineTrue). MANUAL868 sigue assigned con run516 manual_done archivado heredado, no se reabre; REPARTO869 draft sin run; FUTURO866 assigned/pendingactivo. Otro manual_done copiado de Calidad run461 alerta1484 requiere revision, no implica datos reales de produccion ni se altera. QAvisual pendiente. Usuario reconecto tunel8071; IABtab5 quedo paginaerror dataURI y politica no permite recargar ese contexto, se uso pestana nueva6 al destino autorizado localhost8071/web/login. Login disponible; usuario mcqa.inventory.taller prellenado, solicitar solo clave temporal en pagina/botonUsuario (noSuperusuario). Perfil QA localhost separado de sesionSTAGING127.0.0.1. Handler qaLoginTab id6, isolatedBrowser IAB; no tocar Edge ni pestanas personales. Captura qa-taller-login.jpg,tab marcadaHandoff; esperando usuario. No repetir instalador. Despues probar lectura FUTURO866 enCentro/chatter/lista/calendario sinHecho/Cancelar y crear pendiente confirmando REPARTO869 existente; completar por operacion real. Verificar recordatorio manual conserva acciones; luegoSupervisor/reparto/reprogramacion/temas y cierreQA/finalreview/commits.

### 2026-11-03 — QA Taller: cierre real y manuales comprobados; calendario movil pendiente
En IAB propio (sin Edge), misma copia wamR0o y cuenta mcqa.inventory.taller. FUTURO866 mantiene Preparado/pending, vencimiento11-11-2026. Kanban sin Hecho/Cancelar; lista con Reagendar; chatter automatico solo Editar y resumen/referencia que abre el origen. Se creo/completo recordatorio manual QA — recordatorio manual de control por flujo nativo (Listo/comentario), manteniendo recepcion866 pendiente y Preparado. Evidencia qa-manual-versus-automatic.jpg y qa-manual-completed-automatic-pending.jpg.
REPARTO869 se confirmo nativamente a las10:33:47: Preparado, una Gestionar recepcion paraTaller/vencimiento06-11-2026. Aparecio como segunda tarjeta; tarjeta abrio fuente869; Validar10:34:43 produjo Realizado y cierre business con autorTaller. Al regresarCentro solo quedo866 (1/1). Evidencia qa-real-reception-before.jpg, qa-real-reception-done.jpg, qa-real-reception-after-center.jpg. No cambios a STAGING/produccion/cuentas/permisos ni resiembra.
Calendario escritorio1280: cuadrice visible al crear pestaña nueva; popover automatico sin Hecho/Cancelar y referencia abrio866 sin cerrarla (qa-calendar-automatic-popover.jpg). La observacion anterior de escritorio vacio no se reproduce en nueva pestaña; no declararla defecto confirmado escritorio. En435x800 SI reproduce: widget/ActionSwiper altura0, renderer/wrapper0.8px, contenedor82.5px, controlador559.2px dentro wrapper560px. o_view_controller display:block y o_content sin altura definida, flex no aplica a sus hijos; investigar contrato de layout nativo antes de corregir. Captura qa-calendar-mobile-zero-height.jpg. Overrideviewport restaurado. Sin cambio de producto/test todavia; no aprobar QA calendario movil.
SesionTaller cerrada; IABtab7 deja login mcqa.inventory.supervisor prellenado, esperando clave privada del usuario. No restablecer claves ni usar superusuario. Faltan Supervisor/reprogramacion/reparto/temas, corregir calendario movil con prueba, cierreQA/revision independiente final/commits/integracion. Full1246/stock6/races4 previos siguen validos para producto actual, no repetir sin cambios.

### 2026-11-03 — Supervisor QA GREEN; calendario movil corregido localmente, instalador pendiente
Usuario inicio sesion Supervisor privadamente en IABtab7. AlcanceTrabajo del equipo/ProcesoInventario/lista: una automatica866 sinDone/Cancel. Reagendar nativo -> Mañana rechazo con UserError humano Use Repartir actividades e indique el motivo para reprogramar; vencimiento11-11 intacto. Escritorio1280 permite checkbox, seleccion automatica noofreceHecho/Cancelar/Eliminar, Acciones soloDuplicar/Repartir. WizardRepartir cambia cuentaTaller->Supervisor y fecha11->12nov con motivoQA; mantuvo mismo pendiente/empleadoTaller. Segundo wizard restituyo cuentaTaller/plazo11nov con motivo. Fuente866 siguePreparado; chatter registra autorSupervisor,ambas cuentas/fechas/motivos. Capturas qa-supervisor-reprogrammed.jpg y qa-supervisor-restored-audit.jpg. No completar/cancelar866.
Calendario movil: CSS nativo cargado se exporto por capacidadpageAssets a archivo temporal, sin fetch alternativo. Confirma ActionSwiper ya tieneheight100%; causa en host incrustado: controlador displayblock y main.o_content sin alto/resolucionflex. SCSSlocal agrega solo .mc_assignment_native > .o_calendar_view displayflex/column, hijo.o_content flex1/minheight0. ReproduccionRED real435x800 guardada antes; no nuevotest espejodelCSS ni cambiosbackend. NativeGREENvisual aunpendiente.
Paquete .tmp/staging-automatic-activity-calendar-layout.ps1 y Q/build-calendar-layout.py listos. Antes137hash exactos desde qa-resume; despues soloSCSS, hash02d6dfd7e19e4537a13f40e2442b73a52c85580d90485333146dfcaa29ab98fb. Respalda ambasBD y SCSS, pausa/reinicia odoo-staging y mismaunidadQA; no upgradeesquema/reseed/conexiones/permisos. Compara snapshot completoREADONLY offline en ambasBD, conserva2tests yscenarioexactos,4archivosprodSHA; falla->restaurasoloSCSS/reiniciaservicios. Bash/PowerShell/4ASTPython/gatesalcance/diffcheckPASS; REMOTE_EXECUTED=False. FaltaejecucionuserSSH, verificarcalendario435y1280/eventos/lista/kanban y temas. Overrideviewportreset, IABtab7HandoffconSupervisorautenticado. No repetir1246/races porCSSsinriesgonuevo; nueva revisionfinal independiente aunpendiente. Produccionintacta.

### 2026-11-03 — Preflight calendario reparado: bytes Windows frente a payload Linux
Primer intento local aborto antesSSH en hashSCSS. Causa: builderread_text normalizabaCRLF->LF y wrappercomparaba Get-FileHash bytesWindows con hashpayloadLinux. Se agrega local_source_sha256 de read_bytes; after conserva hashLF que verificara servidor. Misma hojaSCSS sin editar; wireSHAantes/despues identico, sin actividadremota. Guardrealextraido delwrapper probado con bytescorrectosPASS, hashLFincorrectoparaarchivoCRLFREJECT (reproduccion), hashcerosREJECT; sintaxisPSPASS. Builderregenerado y preflightlocalPASS. No quitarni relajarcontroldehashes; solo distinguir los dosartefactos. Usuario puede repetir staging-automatic-activity-calendar-layout.ps1; nativeGREENvisual pendiente.

### 2026-11-03 — Calendario intento110608 recuperoSCSS pero detuvoQA; arranque temporal corregido
Respuesta20261103-110608-726: baseline137/exact-single-file/snapshotambasBDPASSED; systemctlstartQA fallo Unitnotfound. TraprestauroSCSS original,STAGINGactive,QAinactive;backup /var/tmp/mc-rov-calendar-layout-eyX8nc, historial/BDsin cambios. Causa: unidad systemd-run transitoria se descargaal detenerse; wrappernuevo habiausadosystemctlstart asumiendo persistencia. Errornuestro, no cambiodatos. Wire/preparedfallidos preservados con sufijo-failed-20261103-110608-726.
Recuperacionv2 preparada en mismo staging-automatic-activity-calendar-layout.ps1. SiQAesta inactiva, exige backupdump previo,hashSCSSoriginal,prod/test/scenarioSHAprevios,QA snapshotbefore=after=actualREADONLY y8071libre; no aceptacopiaajena/modificada. Helperstart-owned-qa-calendar.sh derivado delqa-resume nativoyaaprobado: validapropiedades siunidadexiste, siunidadseperdio systemd-run con mismaDB/unit/usuarioodoo/config,loopback8071,cron0,nodatabaselist,IPAddressDenyany/Allowlocalhost/MemoryMax1200M. No cambia claves/cuentas/BD/conexionlimite ni debilita aislamiento. Usado tambientraprecuperacionarchivo; sin modulo-upgrade. Cinco regresiones Bashconcomandosmock (sinservidor) reproducenmissingunit y pruebanrecrear/reusarcargada/rechazarredampliada/falloarranque/puertoocupado. Bash/PS/5ASTPython/hashwire/scopePASS. PendienteejecucionSSHuser yGREENvisual; nocontarintentoanteriorcomoinstalado. QAseencuentradetenidahastarecuperacion;produccionintacta.

### 2026-11-03 — Calendario movil/temas GREEN; review independiente y ultimo ajuste de resize
Nativev2 intento20261103-111612-291: previouscopy/baseline137/exactsinglefile/snapshotambasBDPASSED, STAGINGyQAactive, backup /var/tmp/mc-rov-calendar-layout-krDmoy. Reciboprepared/wire preservados calendar-layout-installed-v2.*. UI en IABnuevo8 (handlerqaWorkTab) misma sesionSupervisor:435x800 widget419.3px (antes0),event14420 abre modal con referencia866 yfecha11nov,sinDone/Cancel; desktop1280x900 freshCalendar522.4px/eventopens. Claro yOscuro ambosvalidos, capturas qa-calendar-mobile-green.jpg,qa-calendar-desktop-green.jpg,qa-calendar-desktop-light.jpg,qa-calendar-mobile-light.jpg. TemaSupervisor originalSistema restaurado yviewportreset. QAdatos operativos conservados.
HallazgoP2enresizeenmismaCalendar: mobile->desktop conservaActionSwiper, regladealtura nativaesmobile-only, wrappers0 aunque renderer522.4. Remontarvista funcionaba pero no basta. Revisionindependiente automatic_completion_final_review contra mergebase6b08308 incluyendoWIPconfirmoP2, sinotros hallazgosproducto/seguridad/negocio. Fixlocal4lineasSCSSscope mc_assignment_native.o_calendar_renderer da100% a3wrappers entodosanchos; reviewerloaprobocomo minimo. FaltaGREENnativo resize435->1280->435 manteniendomismavista/event. Scriptmismo nombre ahora reviewed-live-mobile-desktop-resize-v3 usa baseline137exacto delrecibov2instalado, exigeQAactive, nofallbackbackupeyXobsoleto; helpertransientunit probado5casos y utilizado rollback. Bash/PS/preflightlocal/hashPASS;v3NOejecutado. No repetirSuite1246/racesporCSSsolo salvo nueva evidencia. DosC8107baselinetests verificarp antesclaimsCIclean. Faltan nativevisualv3, cierreQAconhistorial, hooks/commits/integracion. Produccionno tocada.

### 2026-11-03 — QA visual final aprobado e integracion local limpia; cerrar copia pendiente
CalendarioV3 nativo intento20261103-112505-085 PASSED: baseline/exactsinglefile/businessdataunchanged,STAGINGyQAactivos,backup /var/tmp/mc-rov-calendar-layout-4MKCOH. IABtab9/sessionSupervisor: mismavistaCalendar435x800->1280x900->435x800 sinremontar; widget419.3->522.4->419.3px,un evento14420 enlostres. Eventoabreenescritorioymovil con866/Taller/vencimiento11nov/sinDoneCancel. qa-calendar-resize-proof.json y qa-calendar-resize-final.jpg. P2reviewindependiente cerrado conprueba real; nootros hallazgosproducto. TemaSistema yviewportreset. CierreTallerreal869/manualreminder y repartoSupervisor/reprogramacion/restauracion866 yaaprobados, sin repetir.
Integracionprecommit sobre todoslosarchivosWIP PASSED (whitespace/EOF/XML/largefiles/conflicts/case/pylint_odoo/Black). ConfirmadosdosC8107enHEADpreexistente: testsrepair/manufacturing tenianValidationErrorQA literal; ahora _() sin cambiar tipodeerror niaserciones/casos. ScriptQAraces comenta unknown-option-value comoprobadorstockexistente paracompatibilidad entrepylints; sinlogicachanges. EOFmapjson corregido; mismos35mapeos y1246casos, noseborra ninguntest. Full1246/HOOT94/stock6/races4nativosprevios se conservan; desdeellos solocambiosproductoCSSvalidadosvisualmente, traduccionliteralQA/comentariolint/EOFtestsinsemanticanueva. No seafirma suitesremotasejecutadasdenuevo sobrebytesdistintos deesosartefactostest.
Falta cerrar mismaQA sinborrarhistorial con .tmp/staging-inventory-activity-qa-close.ps1 (registroconfirmadoworkwamR0o/dbmc_rov_inventory_qa_wamR0o),detenerunidad ybloquearconexiones. Despuesprepararversion/PR/CI/entrega; no merge ni produccionactualizadospor esta correccion. Noactivarpoliticasreales.
