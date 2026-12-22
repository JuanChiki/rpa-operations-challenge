# Comunicaciones internas y externas

Lunes 19 de octubre de 2026 · Hora de Colombia (UTC−5)

## 1. Comunicación interna a Dirección — 07:50

Solicito una decisión antes de las 08:15 sobre la ampliación temporal de memoria del servidor [SERVIDOR_RADICACION], que ejecuta la radicación EPS del Cliente A (Elite).\
Es urgente: el servicio sigue detenido y el atraso pone en riesgo el cierre de facturación del miércoles 21.\
El viernes 16 a las 21:31, el sistema operativo terminó el proceso Python de la ejecución [ID_EJECUCION] por agotamiento de memoria, tras registrarse un consumo del 99 %.\
Durante los cinco intentos de recuperación aparecieron errores de conexión a la base de datos y el supervisor agotó los reintentos.\
A las 07:20 había 1.030 mensajes pendientes en [COLA_RADICACION] y ningún consumidor activo. Debemos conciliar las transacciones con el portal antes de reprocesarlas.\
Se desconoce el origen del consumo excesivo. No hay una fuga comprobada y la ampliación por sí sola no garantiza la recuperación.\
Solicito investigar en paralelo la conectividad con la base de datos y verificar la estabilidad del procesamiento antes de dar por restablecido el servicio.\
Si se aprueba la ampliación, solicito confirmar condiciones, responsable y hora estimada de intervención. Si faltan datos, indicar cuáles y cuándo se tomará la decisión.

## 2. Comunicación externa al Cliente A — 08:00

Buenos días.\
Entiendo su preocupación por el cierre del miércoles 21 y lamento la afectación de estos días.\
El viernes en la noche, el servidor del sistema de radicación automática se quedó sin memoria y el proceso se detuvo.\
Los intentos de recuperación fallaron y, según la última información disponible, el servicio continúa detenido.\
Ya escalamos el caso como crítico a nuestros equipos técnicos y de operaciones para investigar y coordinar su recuperación.\
Nuestro sistema reportó 812 facturas radicadas de un lote de 1.842. A las 07:20 también identificamos 1.030 mensajes pendientes de procesamiento.\
¿Pueden ayudarnos a revisar cuáles facturas aparecen radicadas en el portal de la EPS? Así podremos identificar posibles faltantes y evitar duplicados.\
Todavía no tengo una hora confirmada de recuperación. Les escribiré a las 09:00 con una actualización del estado del servicio.

## 3. Comunicación externa al Cliente A — 11:00

Buen día. Agradezco su disposición para colaborar y entiendo la urgencia del cierre del miércoles 21.\
Nuestra Dirección confirmó que hoy se ampliará la memoria del servidor de radicación.\
Todavía no hay una hora confirmada de intervención ni de recuperación, y la ampliación por sí sola no garantiza el restablecimiento.\
Sobre su consulta de las 10:40, les pido que por ahora no inicien la radicación manual.\
Si el sistema automático se reactiva mientras radican manualmente, o si repiten facturas ya registradas, podrían generarse duplicados.\
Necesitamos una contingencia coordinada y autorizada que excluya del procesamiento automático las facturas asignadas al equipo manual.\
Solicitaré ahora al equipo técnico y a Dirección que definan la viabilidad y autorización de esta alternativa antes de las 11:30.\
Si para entonces no hemos recibido respuesta, volveré a escalar la solicitud.\
Mientras tanto, sus dos trabajadores pueden verificar en el portal qué facturas ya están radicadas\
y preparar una lista de las pendientes, dentro de sus permisos habituales.\
Utilicemos únicamente los identificadores necesarios para la conciliación, por un canal autorizado y sin compartir datos personales ni clínicos.\
Sobre el descuento solicitado a las 10:52, entiendo el impacto que esta situación está generando en su operación.\
Registraré su solicitud y la trasladaré al responsable autorizado para que evalúe si corresponde aplicar una compensación.\
Les informaré tan pronto como reciba una respuesta.\
A las 12:00 les enviaré una nueva actualización, incluso si continúa pendiente la decisión sobre la contingencia o la hora de recuperación.

## 4. Justificación adicional de decisiones

Decidí autónomamente recomendar que se aplace la radicación manual, aprovechar los dos trabajadores para la conciliación, establecer un plazo de seguimiento y gestionar la solicitud de descuento sin resolverla unilateralmente.\
Antes de redactar, contaba con la confirmación de Dirección sobre la ampliación de memoria durante el día; el escenario no acredita otras consultas realizadas ni confirma una hora de intervención.\
Debo consultar al RPA Developer, al líder y a Dirección para evaluar y autorizar una contingencia que evite duplicados, y trasladar el descuento al responsable autorizado porque carezco de atribuciones comerciales confirmadas.
