# Triage y decisión operativa — lunes 19 de octubre de 2026

## Resumen para el relevo

- **Primero:** mantener INC-01 de radicación EPS en P1; hay 1.030 mensajes listos, ningún consumidor y riesgo para el cierre del miércoles 21.
- **Antes de reprocesar:** contrastar las 812 radicaciones reportadas, `[ULTIMA_FACTURA_CONFIRMADA]`, el portal y los identificadores de la cola; no asumir que la coincidencia de cantidades prueba el contenido del lote.
- **En paralelo:** revisar SEG-01 por los campos sensibles en DEBUG y contactar a Cliente B por los rechazos de NIT acumulados desde el 15 de octubre.
- **Decisión requerida:** Dirección debe definir la intervención de memoria y la investigación de conectividad; la ampliación no confirma por sí sola la recuperación.
- **Comunicación:** actualizar a Cliente A a las 09:00 y a Cliente B a las 08:30; son horas propuestas de seguimiento, no estimaciones de solución.

## Alcance y criterios de priorización

A las 07:30 de Colombia (UTC−5) doy prioridad a recuperar la radicación del Cliente A sin duplicar transacciones.
En paralelo, solicito revisar el riesgo de privacidad y gestionar los rechazos de facturación del Cliente B.

Este triage parte del [diagnóstico aprobado](DIAGNOSTICO.md). Las referencias A, B y C señalan el anexo anonimizado y las líneas correspondientes.
El nivel contratado determina la prioridad por defecto (C, 70–71). Los anexos no especifican su equivalencia con P1, P2 y P3.
Para este ejercicio propongo la siguiente equivalencia. Los anexos no demuestran que sea una política contractual de DSI Factory, por lo que pediría confirmación a la Dirección de Operaciones de Producto.

| Nivel contratado | Prioridad inicial propuesta |
|---|---|
| Elite | P1 |
| Critical | P2 |
| Standard | P3 |
| Standby | P3 provisional, si existe un incidente |

Para ordenar la atención considero también la interrupción efectiva, el impacto de negocio, el plazo disponible y las alternativas de recuperación.

- **P1 — Crítica.** Interrupción de una operación esencial con riesgo grave y sin alternativa eficaz conocida.
- **P2 — Alta.** Afectación parcial, deterioro sostenido o riesgo relevante que requiere investigación pronta.
- **P3 — Media.** Impacto conocido acotado que permite atender primero los incidentes más urgentes.

Los horarios de respuesta y seguimiento son propuestas operativas para este ejercicio. No se conocen tiempos contractuales de SLA.

**Límite de la evidencia.** El último corte de colas es de las 07:20 (C, 3). A las 07:30 verificaría si el estado cambió.
B carece de zona horaria y hora de corte. El lunes contabiliza 12 ejecuciones de facturación y 6 de autorizaciones, equivalentes a jornadas completas.
No puedo asegurar que esos totales estuvieran disponibles a las 07:30 ni equiparar las 02:00 programadas con las 01:50 UTC de A.
Véanse [las limitaciones del diagnóstico](DIAGNOSTICO.md#limitaciones-e-información-adicional-requerida), A, 9 y B, 10–19 y 40.

## Clasificación y orden de atención

El orden indica dónde concentro mi atención. Inicio SEG-01 en paralelo al P1 sin esperar a resolver INC-02.

| Orden | ID | Proceso | Cliente y nivel | Prioridad | Urgencia |
|---:|---|---|---|---|---|
| 1 | INC-01 | Radicación EPS | A · Elite | P1 | Inmediata |
| 2 | INC-02 | Facturación electrónica | B · Critical | P2 | Alta por rechazos persistentes |
| 3 | SEG-01 | Privacidad del log de radicación | A · Elite del proceso asociado | P2 | Aviso temprano en paralelo |
| 4 | INC-03 | Autorizaciones | A · Elite | P2 | Alta por deterioro sostenido |
| 5 | INC-04 | Informes internos | DSI interno · Standard | P3 | Media, sujeta al uso del informe |
| — | OBS-01 | Kardex de medicamentos | C · Standard | Sin incidente | Seguimiento ordinario |

### INC-01 — Radicación EPS

El agotamiento de memoria del servidor provocó la terminación de Python. Se desconoce el origen del consumo excesivo.
Los timeouts de base de datos aparecieron durante la recuperación. Su causa sigue abierta (A, 24–51).
A las 07:20 había 1.030 mensajes listos, cero consumidores y 57 horas de antigüedad máxima (C, 11). La cantidad coincide con la diferencia entre 1.842 recibidas y 812 reportadas como radicadas, pero falta validar los identificadores. El log señala `[ULTIMA_FACTURA_CONFIRMADA]` como última factura confirmada antes de la caída (A, 31); sirve como punto de partida para conciliar, no como prueba del orden de proceso.
El tablero también registra fallos de radicación el 18 y el 19. La nota del log menciona el mismo patrón, pero no aporta esos registros; hay que confirmar si entraron facturas nuevas o si existen pendientes en otro destino (A, nota final; B, 11–12).
El cliente advierte que perder el cierre del miércoles 21 podría desplazar la cartera un mes (C, 48–61).

- Escalo al RPA Developer por ticket y a Dirección de Operaciones de Producto por capacidad y conectividad.
- Mantengo P1 mientras persista el bloqueo o peligre el cierre. Si crece el alcance, intensifico el escalamiento.
- Bajo a P2 solo con procesamiento estable, conciliación suficiente y una previsión sustentada de recuperar el atraso a tiempo.

Como referencia de capacidad, 1.030 mensajes tomarían unos 27 minutos a 38 facturas/min o 94 minutos a 11 facturas/min, si el ritmo se mantuviera sin interrupciones. Son cálculos teóricos: el rendimiento cayó durante la ejecución y no incluyen conciliación, excepciones ni nuevas fallas. No los comunicaría como ETA ni promesa al cliente.

### INC-02 — Facturación electrónica

El resumen atribuye 3.200 mensajes rechazados a una discrepancia de NIT. La muestra cubre diez mensajes. Los registros abarcan del 15 al 19 de octubre; la cola principal conserva 14 mensajes listos y dos consumidores (C, 12–13 y 19–35).
Hay riesgo de retrasar la facturación, sin evidencia de bloqueo total ni de un cierre comprometido. Por eso priorizo la radicación, aunque facturación tenga más mensajes acumulados.

- A las **08:30** informo a Cliente B, por el canal autorizado: «Identificamos rechazos persistentes en la facturación electrónica desde el 15 de octubre. El resumen de la cola registra 3.200 mensajes con el código de validación de NIT del prestador. Estamos contrastando el dato registrado ante la EPS con la información enviada. Les pedimos validar el NIT por el canal autorizado y no reenviar las facturas rechazadas hasta confirmar la corrección y el procedimiento. Les enviaremos otra actualización a las 10:00, aunque la revisión siga en curso».
- Registro si el mensaje fue enviado o quedó pendiente por falta de autorización o contacto. La actualización de las 10:00 es un compromiso de comunicación, no de resolución.

- Solicito al RPA Developer revisar la transformación y al Cliente B validar el registro ante la EPS por el canal autorizado.
- Subo a P1 ante bloqueo generalizado o riesgo crítico para un cierre sin alternativa.
- Bajo a P3 si cesan los rechazos, se valida la corrección y queda un plan autorizado para el acumulado.

### SEG-01 — Seguridad y privacidad

Dos entradas DEBUG contienen cinco campos enmascarados cada una. La estructura podría exponer información sensible si faltaran controles en producción.
Las copias no acreditan una filtración (A, 19 y 21). El riesgo justifica aviso temprano sin demorar INC-01.

- Solicito al RPA Developer verificar el enmascaramiento antes de escribir logs. Informo al líder y al responsable de privacidad si está designado.
- Subo a P1 ante exposición activa grave o acceso indebido de alto impacto. Si detecto datos identificables, detengo su revisión y aviso sin copiarlos.
- Bajo a P3 si se descarta exposición y solo resta una mejora preventiva. Cierro tras verificar los controles y resolver los pendientes.

### INC-03 — Autorizaciones

La duración pasó de 22 minutos de media del 13 al 15 a 41 el domingo (+86,36 %). El lunes B indica 44 minutos (+100 %).
Aunque Elite parte de P1, clasifico Autorizaciones como **P2**. B reporta un 100 % de éxito y C registra dos consumidores activos. No hay evidencia de interrupción total (B, 34–40; C, 14).
La degradación del domingo y los 268 mensajes listos, con hasta 72 minutos de antigüedad, justifican atención urgente incluso sin contar el dato del lunes, cuyo corte se desconoce.

- Pido al RPA Developer tiempos por etapa y volúmenes, y a Dirección comprobar si comparte recursos con radicación.
- Verifico con el Cliente A si los retrasos afectan la atención de pacientes. Subo a P1 ante un impacto crítico confirmado o inminente, incluso sin interrupción total, o si el atraso compromete una obligación inmediata.
- Bajo a P3 si la duración se aproxima a la referencia y disminuyen sostenidamente el volumen pendiente y su antigüedad.

### INC-04 — Informes internos

B registra cinco fallos en siete ejecuciones. Solo tres de los 18 mensajes de la cola de errores (DLQ) documentan una plantilla ausente.
Puede faltar información para decisiones internas. Desconozco si bloquea una obligación urgente (B, 20–26; C, 16 y 38–43).

- Solicito al RPA Developer revisar la plantilla y los demás errores. Consulto al usuario interno qué decisión depende del informe.
- Subo a P2 si afecta un cierre o control crítico y a P1 si bloquea una operación esencial urgente sin alternativa.
- Cierro tras verificar la generación correcta y la gestión de los informes pendientes.

### OBS-01 — Kardex

El sábado 17 y el domingo 18 no había ejecuciones programadas. El 0 % mostrado no representa fallos.
B registra cinco éxitos en cinco ejecuciones previstas y C muestra la cola vacía con un consumidor (B, 27–33; C, 15 y 76–77).
Mantengo el monitoreo ordinario. Reevaluaría ante una ejecución programada omitida, un error o acumulación inesperada.

## Plan de actuación de 07:30 a 09:30

Como analista, coordino el seguimiento y registro horas, fuentes, solicitudes, respuestas y decisiones. No incluyo datos sensibles.
Si carezco de acceso de lectura, solicito la verificación al responsable y dejo constancia del bloqueo.

| Hora | Acción y responsable | Evidencia y resultado esperado | Dependencia |
|---|---|---|---|
| 07:30–07:40 | Verifico cola, consumidores, último error y ejecución. Registro INC-01 y aviso al líder. | Corte actualizado y ticket P1 con riesgo del cierre. | Consultas autorizadas o confirmación del responsable. |
| 07:40–07:50 | Escalo INC-01 al RPA Developer. En paralelo doy aviso separado de SEG-01 y preparo la solicitud a Dirección. | Registro destinatarios, horas y referencias anonimizadas para iniciar ambas revisiones. | Canales internos habilitados. No espero respuesta de privacidad para avanzar. |
| **07:50** | Elevo a Dirección la decisión sobre memoria y la investigación de conectividad descritas abajo. | Solicitud registrada con respuesta propuesta para las 08:15. | Dirección evalúa y coordina infraestructura. |
| 07:50–08:00 | Preparo el estado para el Cliente A y solicito al Developer trazabilidad del lote. | Resumen de impacto y cifras pendientes de conciliación. | Puedo informar hechos aun sin respuesta técnica. |
| **08:00** | Informo al Cliente A o traslado el mensaje al interlocutor autorizado. Solicito confirmaciones del portal. | Registro envío o entrega pendiente y próxima actualización a las 09:00. | Canal oficial y atribución para comunicar. |
| 08:00–08:15 | Registro INC-02 y solicito contraste de datos al Developer y al Cliente B. | Rechazos y alcance documentados, validación solicitada. | Contacto autorizado. Sin reintentar mensajes. |
| 08:15–08:30 | Reviso la respuesta de Dirección. Si falta, reitero y comunico el bloqueo al líder. Inicio la conciliación con lo disponible. | Decisión recibida o pendiente, transacciones confirmadas y casos inciertos separados. | Evidencia del portal y del lote. |
| **08:30** | Envío la actualización a Cliente B sobre los rechazos de NIT y solicito validar el dato por el canal autorizado. | Mensaje registrado y próxima actualización fijada para las 10:00, sin prometer solución. | Contacto y atribución autorizados. Si no están disponibles, dejo constancia del envío pendiente. |
| 08:30–08:45 | Registro INC-03 e INC-04, solicito métricas y revisión de plantilla. Verifico recepción de SEG-01. | Responsables contactados y evolución documentada. | Investigación paralela sin interrumpir el seguimiento del P1. |
| 08:45–09:00 | Contrasto memoria, conectividad, procesamiento y cola con el corte inicial. | Estado verificable para el cliente, incluso si persiste el bloqueo. | Si hubo intervención autorizada, solicito resultados posteriores. |
| **09:00** | Actualizo al Cliente A sobre avance, pendientes y siguiente revisión. | Comunicación registrada aun si el servicio sigue detenido. | Mismo canal y autorización de las 08:00. |
| 09:00–09:30 | Reevalúo prioridades, atraso y riesgo del cierre. Asigno seguimiento a cada solicitud pendiente. | Estado por incidente, responsables, decisiones pendientes y próximo control. | Solo recomiendo reproceso tras conciliación y autorización. |

**Decisión solicitada a las 07:50.** Pido a Dirección evaluar memoria por proceso, capacidad disponible y servicios afectados.
Solicito que indique **antes de las 08:15** si procede ampliar temporalmente la memoria, bajo qué condiciones y quién coordinaría la intervención.
Si faltan datos, solicito identificar la comprobación pendiente y proponer la hora de decisión.
Pido investigar en paralelo la conectividad con la base de datos, las conexiones disponibles y los timeouts durante los reinicios.
Una ampliación podría mitigar la presión de memoria, pero queda pendiente explicar el consumo y comprobar la recuperación.

**Comunicación de las 08:00 a Cliente A.** Reconozco el riesgo para el cierre, explico la interrupción y los escalamientos realizados. Distingo las cifras del bot de las confirmaciones del portal. Las **09:00** son la hora de actualización, sin promesa de recuperación.

**Comunicación de las 08:30 a Cliente B.** Informo que los rechazos aparecen desde el 15 y que el resumen de la DLQ clasifica 3.200 mensajes con error de NIT. Solicito validar el dato por el canal autorizado y no reenviar facturas hasta confirmar la corrección y el procedimiento. La próxima actualización se fija para las **10:00**, aunque no haya solución. Si no tengo atribución para contactar al cliente, preparo el texto para el interlocutor autorizado y registro el pendiente.

## Acciones que evitaría y justificación

Según C, 72–75, el RPA Developer realiza cambios de código previo ticket y la infraestructura se coordina con Dirección.

- No cambiaría código, plantillas ni validaciones por mi cuenta. Podría introducir fallos o alterar reglas de negocio.
- No reiniciaría EC2, el broker o la base de datos ni ampliaría memoria unilateralmente. Podría afectar otros servicios y generar costes.
- No repetiría reinicios a ciegas. La recuperación anterior agotó los intentos y podría volver a fallar.
- No purgaría colas ni eliminaría registros. Se perderían trabajo pendiente y evidencia de investigación.
- No reprocesaría el lote ni los 1.030 mensajes por coincidencia numérica. Podría duplicar radicaciones ya aceptadas.
- No reenviaría los rechazos por NIT sin validar la corrección. La misma regla podría rechazarlos otra vez.
- No copiaría registros sensibles ni los compartiría por canales informales. Limitaría la evidencia a referencias y agregados autorizados.
- No prometería plazos técnicos, cumplimiento del cierre ni compensaciones. Faltan respaldo técnico y atribuciones comerciales.

## Escenario nocturno de las 03:00

Clasifico provisionalmente como P1 la detención del bot Elite. La alternativa falló y el cierre es en dos días.
Los 40 minutos son una condición del escenario. Inicio el escalamiento desde el primer momento.

### De 03:00 a 03:40

- **03:00–03:05.** Verifico la detención y la última ejecución. Registro el P1 y contacto al RPA Developer, líder y Operaciones por los medios establecidos.
- **03:05–03:15.** Documento el fallo de la solución temporal y busco indicios de procesamiento parcial antes de considerar otro intento.
- **03:15–03:30.** Compruebo alcance, antigüedad del atraso y dependencias con consultas permitidas. Reitero el aviso con el riesgo para el cierre.
- **03:30–03:40.** Reviso la ruta de contingencia disponible, preparo el estado para el cliente y registro los intentos sin respuesta.

### A las 03:40 y mientras persista la interrupción

Mantengo P1 y dejo constancia de que los tres responsables siguen sin responder. Solicito una decisión urgente sobre recuperación segura.
Activo el siguiente nivel o guardia solo si figura en el procedimiento disponible. Para infraestructura solicito coordinación con Dirección.
Si no consta otra ruta, reitero por los canales conocidos y registro esa limitación. La ausencia de respuesta no concede permisos adicionales.

**Autonomía.** Puedo priorizar, consultar el estado dentro de mis accesos, preservar evidencia, reiterar avisos y organizar el seguimiento.
No habilito una contingencia manual, cambio infraestructura, modifico código ni reproceso transacciones sin la validación y autorización correspondientes.

**Comunicación.** En el ticket y canal interno habilitado detallo impacto, alternativa fallida, intentos de contacto y decisión requerida.
Si tengo atribución nocturna, informo al cliente por el canal oficial del impacto conocido, las gestiones y la próxima actualización.
En caso contrario, preparo el mensaje para el interlocutor autorizado y registro que el envío sigue pendiente.

**Seguimiento y relevo.** Cada 15 minutos reviso el estado, registro cambios, decisiones y respuestas, y actualizo el escalamiento si aumenta el riesgo.
Entrego al siguiente turno la cronología, último corte, riesgo de duplicados, contactos intentados, autorizaciones pendientes y próxima revisión.
Incluyo la última comunicación al cliente y solicito confirmación de recepción. Si falta relevo, documento el bloqueo y sigo la ruta de continuidad disponible.

## Criterios de recuperación, seguimiento y cierre

Para INC-01 separo tres decisiones. Un consumidor activo por sí solo no demuestra recuperación.

1. **Restauración técnica.** Verifico que el worker procese transacciones, mantenga conectividad y muestre memoria estable durante la observación.
2. **Recuperación del acumulado.** Concilio las 812 radicaciones reportadas de 1.842 con el portal y los mensajes. La diferencia de 1.030 coincide con la cola, pero falta validar identidades (A, 50; C, 11).
   Separo confirmadas, pendientes e inciertas. Solicito autorización solo para pendientes verificadas y controlo progreso, antigüedad y duplicados.
3. **Cierre definitivo.** Verifico el resultado en el portal, el tratamiento de excepciones y el impacto final sobre el cierre del cliente.
   Documento evidencia y comunicación final. Dejo seguimiento asignado a la investigación del consumo y los timeouts si siguen abiertos.

Si la cola vuelve a crecer, reaparece el fallo o el cierre sigue en riesgo, mantengo o restablezco P1 y actualizo el escalamiento.
