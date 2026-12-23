# Diagnóstico operativo — 19 de octubre de 2026

## Alcance y criterios de interpretación

Evaluación al lunes 19 de octubre, 07:30 en Colombia (UTC−5). Las referencias indican anexo y líneas de las copias anonimizadas.

- **A** — Log de radicación EPS, ejecución 8841. Se restan cinco horas a UTC. Los eventos del 17 de madrugada corresponden al viernes 16 en Colombia.
- **B** — Tablero del 13 al 19. Se conservan sus fechas sin asignar zona horaria. Las cifras del 19 se interpretan como valores publicados en el archivo, con hora de corte desconocida.
- **C** — Estado de RabbitMQ al 19 a las 07:20 en Colombia, muestras de colas de errores (DLQ), correo y contexto operativo.

## Resumen ejecutivo

El viernes 16 a las 21:31:14, el servidor agotó la memoria y el kernel terminó el proceso Python de radicación del Cliente A (Elite).
El supervisor agotó los reintentos. El lunes a las 07:20 la cola tenía 1.030 mensajes listos y ningún consumidor (A, 29–51; C, 11).

El cliente informó que había cuentas sin radicar y advirtió que incumplir el cierre del miércoles 21 podría desplazar la cartera un mes.
El alcance efectivo requiere conciliación con el portal EPS (C, 48–61).

## Línea de tiempo

Horas de Colombia. Las fechas del tablero se presentan por separado.

| Fecha | Hora | Evento | Evidencia |
|---|---|---|---|
| 14 oct | ≈06:20 | Antigüedad estimada del mensaje más antiguo en la DLQ de informes, al restar 5 días y 1 hora al corte. | C, 3 y 16 |
| 15 oct | 05:04 | Primer mensaje de la DLQ de facturación electrónica. | C, 34–35 |
| 16 oct | 20:50:02–20:50:11 | Comienza la ejecución 8841, se conecta a RabbitMQ y recibe 1.842 facturas. | A, 9–12 |
| 16 oct | 20:51:40–21:11:03 | El ritmo informado baja de 38 a 35 facturas/min. Se registran dos entradas DEBUG. | A, 16–23 |
| 16 oct | 21:14:08 y 21:22:40 | La memoria del servidor pasa del 91 % al 96 %. | A, 24–26 |
| 16 oct | 21:24:17 | El portal responde en 8,4 s frente a un p50 habitual de 1,2 s (mediana). | A, 27 |
| 16 oct | 21:26:03–21:29:58 | El bot reporta 812 radicaciones y 11 facturas/min. La memoria alcanza el 99 %. | A, 28–29 |
| 16 oct | 21:31:14 | El kernel termina Python por agotamiento de memoria (OOM). El worker informa su caída en el mismo segundo. | A, 30–31 |
| 16 oct | 21:31:15–21:31:22 | Primer reinicio y primer timeout registrado de conexión a la base de datos. | A, 32–33 |
| 16 oct | 22:02:12–22:02:50 | Quinto reinicio, otro timeout, agotamiento de reintentos y estado FAILED. | A, 47–51 |
| 19 oct | 06:58 | Último rechazo registrado en la DLQ de facturación electrónica. | C, 35 |
| 19 oct | 07:15 | El cliente comunica tres días sin movimiento aparente y riesgo para el cierre. | C, 50–61 |
| 19 oct | 07:20 | Radicación tiene 1.030 mensajes listos, cero sin confirmar y cero consumidores. El más antiguo lleva 2 días y 9 horas. | C, 3 y 11 |

B registra cuatro éxitos de radicación del 13 al 16 y tres fallos consecutivos del 17 al 19 (B, 6–12).
A indica que el patrón se repitió el 18 y el 19, sin incluir los logs de esas ejecuciones (A, 54–55).

## Causa raíz y consecuencias

**Causa raíz operativa comprobada de la caída inicial.** El agotamiento de memoria del servidor provocó la terminación del proceso Python.
La evidencia permite atribuir la interrupción inicial al OOM con **confianza alta**. Tras mediciones del 91 %, 96 % y 99 %, el kernel terminó Python 76 segundos después de la última alerta. El worker reportó su caída en ese mismo segundo (A, 24–31).
Pediría al RPA Developer el identificador del proceso del worker y a Dirección de Operaciones de Producto las trazas sincronizadas del servidor. Refutarían la atribución si mostraran que el proceso terminado era ajeno a la ejecución o que el worker ya había caído por otra causa.
Se desconoce el origen del consumo excesivo. Una fuga de memoria sigue sin demostrarse.

**Recuperación fallida.** Los timeouts de base de datos aparecen durante los reinicios. Transcurrieron 31 min 36 s entre la caída y el estado FAILED (A, 30–51).
El extracto no demuestra que el OOM causara los timeouts ni que la base de datos estuviera caída.

**Correspondencia entre A y B.** El 17 de octubre, desde el inicio a las 01:50:02 UTC hasta FAILED a las 03:02:50 UTC, transcurrieron 72 min 48 s, incluidos los reintentos (A, 9–51).
Al redondear al minuto más cercano se obtienen los 73 min de la única ejecución fallida de radicación del 17 en B (línea 10). La coincidencia refuerza la posible correspondencia entre registros sin demostrar la zona horaria del tablero.
Para confirmarla, pediría al responsable del tablero un identificador común, la definición de duración (incluidos reintentos y redondeo) y el criterio de agrupación por fecha.

**Alcance.** El supervisor reportó 812 de 1.842 facturas radicadas (44,08 %). Quedaron 1.030 por diferencia (55,92 %).
Falta verificar las 812 en el portal y conciliar individualmente el lote con los mensajes pendientes. El correo describe lo observado por el cliente (A, 50; C, 11 y 55–61).

**Última factura confirmada.** Antes de la caída, el worker registró `[ULTIMA_FACTURA_CONFIRMADA]` como última factura confirmada (A, 31). La usaría como referencia para iniciar la conciliación con el portal y la trazabilidad del lote. No asumiría que la numeración representa el orden de procesamiento ni que todas las facturas anteriores quedaron confirmadas.

**Ejecuciones de los días 18 y 19.** El tablero registra una ejecución fallida de radicación en cada uno de esos días (B, 11–12). El anexo A indica que los logs de ambos días repiten el patrón, pero no incluye esos registros (A, nota final). La cola observada el 19 contiene 1.030 mensajes, cantidad que coincide con la diferencia aritmética del lote; esa coincidencia no demuestra que no hayan llegado facturas nuevas ni que no existan pendientes en otra cola o sistema. Solicitaría los logs y la trazabilidad de los días 18 y 19, además de confirmar si hubo nuevas entradas y dónde quedaron registradas.

**Escenarios de duración, no compromiso de recuperación.** Si los 1.030 mensajes se procesaran de forma continua al ritmo inicial informado de 38 facturas por minuto, el cálculo simple daría unos 27 minutos. Al ritmo de 11 por minuto informado cerca de la caída, daría unos 94 minutos. Son referencias aritméticas, no una ETA: el ritmo se deterioró durante la ejecución, el worker está detenido al corte y faltan conciliación, validación de duplicados, excepciones y posibles nuevas caídas. No comunicaría ninguno de esos valores como hora prometida de recuperación.

Estos escenarios suponen un rendimiento constante y que cada mensaje pendiente corresponde a una factura procesable. Esta equivalencia todavía no está confirmada y requiere conciliación con el sistema de destino. Por tanto, los resultados son referencias teóricas de capacidad y no estimaciones comprometidas de recuperación.

## Agrupación de incidentes

| Hallazgo | Relación y fundamento |
|---|---|
| Radicación EPS, Cliente A | La caída y los reinicios pertenecen a la ejecución 8841. La cola suscrita, el saldo coincidente y el reclamo vinculan probablemente el atraso con ese incidente. La lentitud del portal fue concurrente y su contribución sigue abierta (A, 9–12 y 27–51; C, 11 y 48–61). |
| Facturación electrónica, Cliente B | Incidente independiente. Los rechazos aparecen desde el 15 y continúan hasta el 19. El resumen atribuye los 3.200 mensajes de la DLQ a una discrepancia de NIT del prestador ante la EPS. La cola principal conserva 14 mensajes listos y dos consumidores; falta localizar el origen de la discrepancia (B, 13–19; C, 12–13 y 19–35). |
| Informes internos | Incidente independiente. Cinco de siete ejecuciones fallaron. Tres mensajes de la DLQ indican que falta la plantilla `resumen_v2`. El primer fallo del tablero precede a la caída de radicación (B, 20–26; C, 16 y 38–43). |
| Autorizaciones, Cliente A | Degradación que se investiga por separado. Coinciden cliente y fechas del deterioro, pero faltan pruebas de una dependencia compartida con radicación (B, 34–40; C, 14). |
| Seguridad y privacidad | Riesgo independiente por la inclusión de campos sensibles en DEBUG. En cada registro se verificaron cinco campos enmascarados, tres personales o clínicos (`paciente_id`, `nombre` y `dx`) y dos adicionales (`payload` y `valor`). Las copias no acreditan una filtración real (A, 19 y 21). |

## Falsas alarmas y problemas ocultos

**Kardex.** El 0 % del sábado 17 y domingo 18 significa que la tasa no aplica. Se esperaban cero ejecuciones según el calendario de lunes a viernes.
Se completaron las cinco programadas y la cola estaba vacía (B, 27–33; C, 15 y 76–77).

**Duración frente a éxito.** Se compara el 19 con el promedio simple de las duraciones diarias del 13 al 15.
Variación = (duración del 19 / promedio inicial − 1) × 100. Se redondea solo el resultado.

| Bot | 13–15 (min) | Promedio (min) | 19 (min) | Variación | Evidencia |
|---|---|---:|---:|---:|---|
| Radicación | 71, 69, 74 | 71,33 | 71 | −0,47 % | B, 6–12 |
| Facturación electrónica | 8, 8, 9 | 8,33 | 10 | +20,00 % | B, 13–19 |
| Informes internos | 4, 2, 4 | 3,33 | 2 | −40,00 % | B, 20–26 |
| Kardex | 15, 14, 16 | 15,00 | 15 | 0,00 % | B, 27–33 |
| Autorizaciones | 22, 21, 23 | 22,00 | 44 | +100,00 % | B, 34–40 |

- **Autorizaciones** conserva el 100 % de éxito, pero duplica su duración. Al corte hay 268 mensajes listos, cuatro sin confirmar y una antigüedad máxima de 72 min (C, 14).
- **Facturación** muestra 11 de 12 éxitos diarios del 15 al 19 (91,67 %, redondeado al 92 %). La cola principal tiene 14 mensajes listos mientras la DLQ acumula 3.200. El éxito por ejecución oculta rechazos por transacción (C, 12–13 y 34).
- **Radicación e informes** muestran que una duración estable o menor puede acompañar un fallo. En radicación el ritmo informado bajó de 38 a 11 facturas/min (−71,05 %). La respuesta observada del portal fue siete veces el p50 habitual (A, 16 y 27–28).

## Hipótesis y comprobaciones

| Hipótesis | Procedimiento y datos utilizados | Resultado | Limitación |
|---|---|---|---|
| H1. El servidor agotó la memoria y terminó Python. | Ordenar mediciones de 91 %, 96 % y 99 % y cotejar el evento del kernel con la caída del worker (A, 24–31). | Confirmada para la caída inicial. Ambos eventos ocurren a las 21:31:14. | Falta explicar el crecimiento de memoria. |
| H2. La conexión a la base de datos provocó la caída inicial. | Comparar las 21:31:14 del OOM con las 21:31:22 del primer timeout registrado (A, 30–33). | Sin respaldo como causa inicial. El primer registro aparece 8 s después, durante la recuperación. | El timestamp del error no establece cuándo empezó el problema de conexión. |
| H3. La cola contiene el saldo del lote interrumpido. | Restar 812 de 1.842 y comparar con 1.030 mensajes listos y cero consumidores en la cola del bot (A, 11–12 y 50; C, 11). | Coincidencia exacta en cantidad. Relación probable. | Falta cotejar identificadores y confirmaciones del portal, y descartar entradas nuevas o pendientes en otros destinos. |
| H4. El rendimiento de autorizaciones se mantuvo estable. | Comparar la base de 22 min con 38, 41 y 44 min los días 17–19 (B, 34–40). | Refutada. Ya el 18 la duración superaba la base en 86,36 %, antes del dato del lunes. | Faltan volúmenes por ejecución y umbrales para valorar el impacto. |

## Limitaciones e información adicional requerida

Solicitudes propuestas para completar el diagnóstico, sin intervenir producción.

| Destinatario | Dato solicitado y motivo |
|---|---|
| RPA Developer | Logs anonimizados del 18 y 19, perfil de memoria por lote, definición del ritmo y configuración de DEBUG. Entre 780 y 812 facturas transcurren 431 s (4,45/min), frente a 11/min informadas al final. Falta conocer la ventana de cálculo (A, 25–28 y 54–55). |
| Dirección de Operaciones de Producto | Métricas por proceso, conexiones, red y dependencias compartidas. El primer timeout de 30 s aparece 7 s después del reinicio. Los 187 errores resumidos en 27 min 41 s tampoco encajan con esperas completas en serie (A, 32–44). Solicitar trazas para verificar concurrencia y tiempos. |
| Responsable del tablero | Zona horaria, corte e identificadores de ejecución. Las 02:00 programadas no se pueden equiparar a las 01:50 UTC de A. B contabiliza el lunes 12 ejecuciones de facturación y 6 de autorizaciones, jornadas completas cuya disponibilidad a las 07:30 es incierta (A, 9; B, 10–19 y 40). |
| Cliente A y RPA Developer | Confirmaciones del portal y trazabilidad anonimizada del lote para conciliar facturas y mensajes, detectar duplicados y precisar el impacto del cierre. |
| Cliente B y RPA Developer | Contrastar el registro del prestador ante la EPS con la entrada y su transformación. La muestra cubre 10 de 3.200 mensajes. La clasificación del total procede del resumen automático (C, 19–35). |
| RPA Developer y Dirección de Operaciones de Producto | Verificar disponibilidad de la plantilla y desglose de los 18 mensajes de informes. Solo se conocen tres detalles y falta relacionar mensajes, reintentos y ejecuciones (C, 16 y 38–43). |

## Conclusión

La caída inicial de radicación queda explicada por agotamiento de memoria. Las prioridades de investigación son conciliar el lote antes de considerar un reproceso, determinar el origen del consumo y aclarar por qué falló la recuperación.
Los demás hallazgos requieren seguimiento separado mientras no se demuestre una causa compartida.
