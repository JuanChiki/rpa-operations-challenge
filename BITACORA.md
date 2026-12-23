# Bitácora de desarrollo y uso de inteligencia artificial

## Registro 001 — Preparación y revisión de privacidad

**Fecha:** 19 de diciembre de 2026.

**Fase:** F1 — Diagnóstico operativo.

**Herramientas utilizadas:** ChatGPT como asistente de planificación y revisión técnica, y Codex como agente integrado en Visual Studio Code.

**Tarea delegada:** realizar una revisión preliminar de los anexos, identificar incidentes operativos y formular hipótesis verificables.

**Resultado:** Codex detectó dos registros DEBUG que contenían campos de identificación de pacientes, nombres y diagnósticos. El agente suspendió el análisis conforme a las restricciones establecidas en AGENTS.md y solicitó autorización para continuar.

**Incidencia de privacidad:** los anexos originales fueron compartidos inicialmente con ChatGPT y posteriormente Codex tuvo acceso a registros que todavía conservaban datos sin anonimizar. Aunque los datos son sintéticos, esto no cumple plenamente el criterio preventivo de tratarlos como información real.

**Decisión:** realizar una anonimización local antes de continuar, conservar la estructura operativa de los registros y mantener los originales fuera del alcance del agente.

**Aprendizaje:** excluir archivos mediante .gitignore no impide que un agente de IA pueda leerlos. La protección de datos debe realizarse antes de proporcionar acceso a cualquier herramienta de inteligencia artificial.

**Validación:** se verificó que Codex no reprodujo los valores sensibles en su respuesta, no modificó archivos y no realizó commits.

## Registro 002 — Revisión del diagnóstico preliminar

**Fecha:** 19 de diciembre de 2026.

**Fase:** F1 — Diagnóstico operativo.

**Tarea delegada:** analizar los anexos anonimizados, reconstruir la línea de tiempo, identificar incidentes y contrastar hipótesis mediante cálculos.

**Resultado:** Codex presentó un informe preliminar con cinco grupos de hallazgos, seis hipótesis y varias limitaciones de la evidencia disponible.

**Verificación:** utilicé ChatGPT como segunda herramienta de revisión para contrastar los resultados con los anexos originales. Revisé las conclusiones sobre agotamiento de memoria, facturas pendientes, degradación de rendimiento y errores independientes.

**Correcciones solicitadas:** reducir la extensión del documento, unificar el criterio de comparación de rendimiento, aclarar el número de campos enmascarados y especificar los responsables a quienes solicitar información adicional.

**Hallazgos adicionales del agente:** posibles inconsistencias en el corte temporal del tablero, duración de los timeouts y diferencias entre los registros técnicos y la percepción del cliente.

**Decisión:** aprobar el análisis preliminar con correcciones y autorizar exclusivamente la redacción de DIAGNOSTICO.md, manteniendo la revisión humana antes del commit.

**Estado:** pendiente de revisión del documento definitivo.

## Registro 003 — Validación y cierre del diagnóstico

**Fecha:** 19 de diciembre de 2026.

**Fase:** F1 — Diagnóstico operativo.

**Tarea delegada:** redactar DIAGNOSTICO.md siguiendo las observaciones realizadas durante la revisión del informe preliminar.

**Resultado:** documento de 108 líneas que responde las cinco preguntas obligatorias de la Parte 1 e incluye cuatro hipótesis contrastadas.

**Verificación:** revisión del documento con ChatGPT, comprobación de las variaciones de rendimiento, revisión de las conclusiones y evaluación de comprensión mediante cinco preguntas.

**Resultado de la evaluación de comprensión:** cinco respuestas correctas de cinco.

**Decisiones propias:** mantener el agotamiento de memoria como causa raíz operativa comprobada, no afirmar la existencia de una fuga de memoria sin evidencia suficiente y conservar las incertidumbres relacionadas con la recuperación y la conciliación de facturas.

**Correcciones finales realizadas:** - Latencia: se verificó que el anexo A utiliza p50 habitual. Se ajustó la denominación en el diagnóstico, conservando la aclaración de que corresponde a la mediana.
- Anonimización: se confirmaron cinco campos enmascarados en cada registro DEBUG. Se incorporaron sus nombres técnicos exactos, diferenciando los tres campos personales o clínicos de los dos adicionales.

**Commit del agente:** 72861c83c042dc055d1870608e541e81c99390cc.

**Estado:** diagnóstico aprobado tras las comprobaciones finales.

## Registro 004 — Triage y revisión de decisiones operativas

**Fecha:** 19 de diciembre de 2026.

**Fase:** F2 — Triage y decisión operativa.

**Herramientas utilizadas:** Codex y ChatGPT.

**Tarea delegada:** elaborar una propuesta de priorización de incidentes, plan de actuación durante las primeras dos horas, restricciones operativas y respuesta ante una emergencia nocturna.

**Resultado:** Codex presentó una clasificación de cinco hallazgos, un plan de actuación de 07:30 a 09:30 y una estrategia de escalamiento ante la ausencia de respuesta de los responsables.

**Verificación:** revisión de la propuesta mediante ChatGPT, contraste con el diagnóstico aprobado y evaluación de comprensión de cinco situaciones operativas.

**Resultado de la evaluación:** cinco respuestas correctas de cinco.

**Decisiones aprobadas:** clasificar radicación como P1; facturación electrónica, privacidad y autorizaciones como P2; informes internos como P3; y mantener Kardex bajo monitoreo ordinario.

**Aporte del agente:** priorizar el escalamiento de privacidad en paralelo y establecer criterios de recuperación que no dependan únicamente de la disponibilidad del worker.

**Correcciones solicitadas:** reducir la extensión, concretar las solicitudes de escalamiento, diferenciar recuperación técnica y operativa, y mantener las limitaciones de la evidencia.

**Criterio operativo adoptado:** la falta de respuesta de los responsables no constituye una autorización para exceder las atribuciones del analista.

**Estado:** propuesta preliminar aprobada y redacción de TRIAGE.md autorizada. Pendiente de revisión definitiva.

## Registro 005 — Validación y cierre del triage

**Fecha:** 19 de diciembre de 2026.

**Fase:** F2 — Triage y decisión operativa.

**Herramientas utilizadas:** Codex y ChatGPT.

**Tarea delegada:** redactar TRIAGE.md incorporando las decisiones de priorización, escalamiento, actuación operativa y respuesta ante una emergencia nocturna.

**Resultado:** documento de 170 líneas que responde los cuatro puntos obligatorios de la Parte 2.

**Verificación:** revisión del documento mediante ChatGPT, comprobación de la coherencia con DIAGNOSTICO.md y revisión de los límites de responsabilidad del analista.

**Decisiones aprobadas:**

- Mantener radicación EPS como incidente P1.
- Escalar el riesgo de privacidad tempranamente y en paralelo.
- Solicitar una decisión de Dirección antes de las 08:15.
- Actualizar al cliente a las 09:00 sin prometer una hora de recuperación.
- Realizar seguimiento cada 15 minutos durante el escenario nocturno.
- Diferenciar restauración técnica, recuperación del acumulado y cierre definitivo.

**Riesgo identificado durante la revisión:** BITACORA.md presentaba cambios preparados y sin preparar. Se solicitó un commit limitado exclusivamente a TRIAGE.md para evitar incluir archivos ajenos a la tarea delegada.

**Commit del agente:** 7841de1172f4132e085f19ee415bb6f3c99a21b1.

**Estado:** F2 aprobada y completada.

## Registro 006 — Comunicación operativa y redacción propia

**Fecha:** 19 de diciembre de 2026.

**Fase:** F3 — Comunicación con el cliente.

**Herramientas utilizadas:** Codex y ChatGPT.

**Tarea delegada:** generar una propuesta preliminar de las tres comunicaciones obligatorias y la justificación adicional, respetando los límites de extensión.

**Resultado del agente:** tres comunicaciones de 7, 7 y 11 líneas respectivamente, junto con tres líneas de justificación.

**Intervención propia:** elaboré personalmente una versión alternativa de las comunicaciones utilizando el diagnóstico, el triage y la propuesta preliminar de Codex como referencias.

**Aportes propios:**

- Solicitar condiciones, responsable y hora estimada de intervención a Dirección.
- Incorporar evidencia temporal más precisa.
- Utilizar un tono más cercano y transparente frente al cliente.
- Proponer actividades concretas para los dos trabajadores disponibles.
- Limitar la información compartida durante la conciliación para proteger los datos personales y clínicos.
- Establecer seguimiento explícito de la solicitud de descuento.

**Verificación:** revisión comparativa de ambas propuestas con ChatGPT, comprobación de los límites de líneas y revisión de la coherencia con las decisiones operativas anteriores.

**Evaluación de comprensión:** cinco respuestas correctas de cinco en el cuestionario de comunicación operativa.

**Correcciones realizadas:** ajustar expresiones para evitar presentar riesgos como certezas, precisar el alcance de la contingencia manual y mejorar el tono profesional.

**Decisión propia:** utilizar mi versión revisada como base del entregable definitivo, delegando a Codex su incorporación y validación en CLIENTE.md.

**Estado:** redacción definitiva autorizada, pendiente de revisión y commit.

## Registro 007 — Validación y cierre de las comunicaciones

**Fecha:** 19 de diciembre de 2026.

**Fase:** F3 — Comunicación con el cliente.

**Herramientas utilizadas:** Codex y ChatGPT.

**Tarea delegada:** incorporar los textos redactados por mí y revisados con ChatGPT en CLIENTE.md, preservando su contenido y formato.

**Resultado:** documento definitivo con tres comunicaciones de 8, 8 y 14 líneas, respectivamente, y una justificación adicional de tres líneas.

**Verificación:** revisión del archivo definitivo, comprobación de los límites de extensión mediante Python y evaluación de su coherencia con el diagnóstico y el triage.

**Intervención propia:** elaboración de una versión alternativa a la propuesta inicial del agente, incorporando solicitudes concretas, medidas preventivas de privacidad y seguimiento de las necesidades del cliente.

**Decisión propia:** mantener la conciliación previa a cualquier radicación manual, gestionar la solicitud de descuento sin asumir atribuciones comerciales y establecer actualizaciones periódicas sin prometer una recuperación no confirmada.

**Resultado de la revisión:** documento aprobado sin necesidad de correcciones adicionales.

**Commit del agente:** 56726eee713588f2fb03f6fe4aac0474fa1a34a2.

**Estado:** F3 completada.

## Registro 008 — Desarrollo propio del analizador en Python

**Fecha:** 19 de diciembre de 2026.

**Fase:** F4 — Código y pruebas automatizadas.

**Cambio de metodología:** decidí asumir personalmente el desarrollo del analizador y utilizar las herramientas de IA principalmente como revisores y asistentes técnicos.

**Herramientas utilizadas:** Python, Visual Studio Code, Codex y ChatGPT.

**Implementación propia:** desarrollo de un analizador para los tres anexos, incluyendo lectura de archivos, procesamiento de logs, conversión horaria, tratamiento de datos sensibles, análisis de rendimiento, detección de colas y generación de informes.

**Decisiones técnicas:** utilizar exclusivamente la biblioteca estándar de Python, separar las responsabilidades mediante funciones, representar resultados mediante dataclasses, utilizar Fraction para comparaciones porcentuales exactas y unittest para las pruebas automatizadas.

**Resultado de ejecución local:** los tres anexos fueron procesados correctamente y se generó SALIDA.txt.

**Pruebas automatizadas:** 50 pruebas superadas de 50, con un tiempo de ejecución local de 0,008 segundos.

**Verificación adicional:** ChatGPT revisó los tres archivos entregados y ejecutó independientemente las 50 pruebas, obteniendo resultado satisfactorio.

**Evaluación preliminar:** 91/100 según la rúbrica interna de revisión, no oficial de la empresa.

**Hallazgos pendientes:** revisar el alcance del enmascaramiento, los nombres sin comillas, la protección contra sobrescritura de anexos, las fechas inválidas y el criterio de selección de los días de referencia.

**Estado:** primera implementación funcional completada. Pendiente de revisión independiente mediante Codex y corrección de los hallazgos.

## Registro 009 — Revisión independiente y planificación de correcciones

**Fecha:** 19 de diciembre de 2026.

**Fase:** F4 — Revisión técnica del analizador.

**Herramientas utilizadas:** Codex y ChatGPT.

**Tarea delegada:** revisión independiente de la implementación, ejecución de pruebas automatizadas, recálculo de indicadores, evaluación de privacidad y búsqueda de casos límite.

**Resultado:** Codex confirmó las 50 pruebas exitosas, la exactitud de los cálculos y la reproducibilidad de SALIDA.txt. Identificó 14 hallazgos técnicos mediante revisión estática y pruebas adicionales con datos ficticios.

**Evaluaciones preliminares:** ChatGPT otorgó 91/100 y Codex 84/100 según la rúbrica interna. Se adoptó la evaluación de Codex como referencia provisional por el mayor alcance de sus verificaciones. Ninguna corresponde a una calificación oficial de la empresa.

**Hallazgo prioritario:** posibilidad de sobrescribir accidentalmente los anexos mediante rutas de salida coincidentes o enlaces al mismo archivo.

**Decisiones propias:** conservar la arquitectura existente, evitar una reescritura completa, priorizar la integridad y privacidad de los datos y realizar correcciones incrementales acompañadas de pruebas de regresión.

**Metodología aprobada:** dividir las correcciones en tres iteraciones: seguridad e integridad, robustez del procesamiento y precisión y documentación.

**Uso de IA:** mantener a Codex como tutor y revisor técnico, sin autorizar modificaciones automáticas durante esta etapa.

**Limitaciones:** queda pendiente contrastar literalmente la implementación con el enunciado oficial de la Parte 4. Las pruebas exitosas no garantizan ausencia de defectos.

**Estado:** revisión independiente completada. Inicio de F4.1.

## Registro 010 — Correcciones propias y ampliación de pruebas automatizadas

**Fecha:** 20 de diciembre de 2026.

**Fase:** F4 — Correcciones y validación técnica.

**Herramientas utilizadas:** Python, Visual Studio Code, Codex y ChatGPT.

**Problema encontrado:** durante la preparación de las pruebas de regresión se presentó un error relacionado con los valores redactados utilizados en las pruebas de enmascaramiento.

**Intervención propia:** corregí el problema y decidí avanzar en las soluciones de los hallazgos identificados durante las evaluaciones técnicas anteriores.

**Cambios realizados:**

- Protección contra sobrescritura de archivos de entrada desde el programa principal.
- Validación de nombres de bots, colas y antigüedad de mensajes.
- Prevención del doble conteo de campos sensibles.
- Manejo de fechas y horas inválidas.
- Recuperación de eventos ante anotaciones incompletas.
- Validación adicional de registros CSV.
- Detección de encabezados duplicados.
- Mejoras en la precisión de los resultados presentados.
- Incorporación de 19 pruebas automatizadas adicionales.

**Cambio de metodología:** avancé directamente en las correcciones y pruebas, en lugar de mantener separadas todas las etapas RED y GREEN inicialmente propuestas. No se afirma haber completado un ciclo TDD estricto para cada hallazgo.

**Verificación independiente:** ChatGPT ejecutó las 69 pruebas automatizadas, obteniendo 69 resultados satisfactorios en 0,062 segundos.

**Evaluación preliminar:** 94/100 según la rúbrica interna de ChatGPT.

**Limitaciones pendientes:** completar la revisión de H01, H02, H03, H08 y H13, y contrastar los requisitos con el enunciado original.

**Estado:** segunda implementación funcional completada, pendiente de una nueva revisión independiente de Codex.

## Registro 011 — Segunda evaluación técnica y contraste con el enunciado

**Fecha:** 20 de diciembre de 2026.

**Fase:** F4 — Consolidación técnica.

**Herramientas utilizadas:** Codex y ChatGPT.

**Tarea delegada:** segunda evaluación independiente del analizador, sus pruebas y el informe generado.

**Resultado:** Codex obtuvo 69 pruebas satisfactorias, verificó la conservación de las 50 pruebas originales y confirmó la reproducibilidad de SALIDA.txt byte por byte utilizando los anexos anonimizados autorizados.

**Evaluación orientativa:** Codex pasó de 84/100 a 93/100. ChatGPT pasó de 91/100 a 94/100.

**Hallazgos:** nueve corregidos, cuatro parcialmente corregidos y uno pendiente de decisión.

**Error identificado en las revisiones anteriores:** se había evaluado favorablemente la detección de campos sensibles sin comprobar completamente el requisito de mostrar las líneas de pacientes enmascaradas.

**Verificación:** contraste posterior de ChatGPT con el enunciado original de la Parte 4, identificando la diferencia entre contabilizar campos sensibles y mostrar las líneas enmascaradas.

**Acción propuesta:** completar la representación segura de las líneas sensibles, reforzar las pruebas de privacidad y definir el tratamiento de referencias históricas insuficientes.

**Limitaciones:** las evaluaciones numéricas son internas y no representan una calificación oficial de DSI Factory. La cobertura de privacidad se limita a los formatos admitidos y a los escenarios comprobados.

**Estado:** pendiente de consolidación final y validación contra el enunciado oficial.

## Registro 012 — Implementación propia del requisito de enmascaramiento

**Fecha:** 20 de diciembre de 2026.

**Fase:** F4 — Consolidación final.

**Herramientas utilizadas:** Python, VS Code y ChatGPT.

**Intervención propia:** implementé las modificaciones antes de solicitar una nueva revisión a Codex, manteniendo mi responsabilidad como desarrollador principal.

**Problema identificado:** la versión anterior contabilizaba los campos sensibles, pero no mostraba las líneas de pacientes enmascaradas, tal como exigía el enunciado.

**Solución implementada:** incorporación de una representación estructurada de las líneas sensibles, reconstrucción del informe utilizando etiquetas y marcas de enmascaramiento, y diferenciación entre información personal, clínica y transaccional.

**Decisión propia:** conservar únicamente los metadatos y etiquetas necesarios para el informe, descartando los valores originales de los mensajes.

**Pruebas:** incorporación de 13 pruebas adicionales, pasando de 69 a 82.

**Verificación independiente:** ChatGPT ejecutó la suite completa en un entorno temporal utilizando los datos ficticios de las pruebas. Resultado: 82 pruebas satisfactorias, sin errores ni fallos.

**Evaluación orientativa de ChatGPT:** 96/100.

**Limitaciones:** la detección depende de los patrones reconocidos y no constituye un sistema universal de anonimización. La reproducibilidad con los anexos locales todavía debe verificarse mediante Codex.

**Estado:** implementación actualizada, pendiente de revisión definitiva y cierre de F4.

## Registro 013 — Aprobación técnica definitiva de F4

**Fecha:** 20 de diciembre de 2026.

**Fase:** F4 — Validación y cierre.

**Herramientas utilizadas:** Codex y ChatGPT.

**Tarea delegada:** revisión técnica independiente de la implementación propia, comprobación de los requisitos oficiales, ejecución de pruebas y verificación de los resultados operativos.

**Resultado de Codex:** 82 pruebas automatizadas superadas, sin fallos, errores ni omisiones.

**Evaluación orientativa final:** Codex 96/100 y ChatGPT 96/100. Ambas evaluaciones recomiendan la aprobación técnica de F4.

**Verificación de requisitos:** las cinco funcionalidades principales fueron verificadas con los anexos anonimizados autorizados. Se confirmó el cumplimiento del límite de diez líneas del README.md.

**Hallazgo residual:** la reproducción del informe presentó una diferencia de un byte correspondiente al salto de línea final, sin afectar su contenido ni los resultados matemáticos.

**Limitaciones reconocidas:** la validación sintáctica de identificadores técnicos no garantiza por sí sola la ausencia de información sensible. El tratamiento de formatos anidados y magnitudes numéricas extremas presenta limitaciones conocidas.

**Decisión propia:** aceptar la implementación dentro del alcance del reto, evitar ampliaciones innecesarias y conservar las limitaciones como oportunidades de mejora futura.

**Acción delegada:** solicitar a Codex ajustes exclusivamente documentales sobre privacidad y regeneración de SALIDA.txt, sin modificar la lógica del analizador.

**Estado:** F4 aprobada técnicamente, pendiente de ajustes documentales y cierre mediante commits.

## Registro 014 — Cierre definitivo del analizador operativo

**Fecha:** 20 de diciembre de 2026.

**Fase:** F4 — Cierre definitivo.

**Herramientas utilizadas:** Python, Visual Studio Code, Git, Codex y ChatGPT.

**Desarrollo propio:** implementación del analizador operativo, correcciones de los hallazgos técnicos y ampliación progresiva de las pruebas automatizadas.

**Intervención de IA:** revisión técnica independiente, identificación de errores, orientación sobre posibles soluciones, verificación de resultados y ajustes documentales finales.

**Cambios finales delegados:** actualización de la declaración de privacidad, precisión de las instrucciones del README.md y regeneración de SALIDA.txt.

**Verificación final:**

- 82 pruebas automatizadas superadas.
- Cero errores y fallos.
- Reproducibilidad exacta del informe.
- Resultados operativos sin modificaciones.
- Integridad de los anexos autorizados conservada.
- README.md de diez líneas.
- Sin información sensible identificable detectada en el informe.
- Sin incidencias en git diff --check.

**Evaluación orientativa final:** 96/100 por Codex y 96/100 por ChatGPT.

**Decisión propia:** cerrar la implementación dentro del alcance establecido por el reto, documentando las limitaciones conocidas y evitando ampliaciones funcionales innecesarias.

**Aprendizaje:** una suite de pruebas satisfactoria no garantiza por sí sola el cumplimiento completo de los requisitos. Es necesario contrastar la implementación con el enunciado original y verificar independientemente las recomendaciones de las herramientas de IA.

**Commit de consolidación:** 323f70aae20055f08b94fe28611761c47b64242f.

**Estado:** F4 completada y validada. Preparación de F5.

## Registro 015 — Selección y diseño de una mejora preventiva

**Fecha:** 20 de diciembre de 2026.

**Fase:** F5 — Lo que nadie te pidió.

**Herramientas utilizadas:** ChatGPT y Codex.

**Punto de partida:** implementación estable del analizador consolidada mediante el commit 323f70aae20055f08b94fe28611761c47b64242f.

**Mejora seleccionada:** detección temprana del riesgo de agotamiento de memoria mediante análisis retrospectivo de logs.

**Justificación:** el diagnóstico identificó mediciones de memoria elevada anteriores al OOM que podrían haber permitido una escalación anticipada. Se prioriza esta mejora por su relación directa con el incidente principal y su potencial impacto operativo.

**Decisiones de diseño:** reutilizar el analizador existente, utilizar exclusivamente la biblioteca estándar y proponer umbrales de advertencia del 85 % y riesgo crítico del 95 %.

**Alcance:** análisis retrospectivo, clasificación de riesgo, cálculo de anticipación y presentación de resultados en el informe.

**Límites:** no implementar monitoreo en tiempo real, notificaciones externas ni acciones automáticas sobre infraestructura. Los umbrales no corresponden a políticas oficiales de la empresa.

**Tarea delegada:** solicitar a Codex una propuesta técnica, identificación de puntos de integración y diseño de pruebas, sin autorizar modificaciones automáticas.

**Metodología:** conservar el desarrollo propio y utilizar las herramientas de IA como asistentes técnicos y revisores.

**Estado:** mejora seleccionada, pendiente de diseño técnico e implementación.

## Registro 016 — Validación del diseño técnico de la mejora

**Fecha:** 20 de diciembre de 2026.

**Fase:** F5 — Diseño e inicio de implementación.

**Herramientas utilizadas:** Codex y ChatGPT.

**Tarea delegada:** revisión de la arquitectura existente, identificación de puntos de integración, recálculo de indicadores y diseño de pruebas para la mejora preventiva.

**Resultados:** Codex confirmó las tres mediciones de memoria, el máximo observado del 99 %, la anticipación de advertencia de 1.026 segundos y la anticipación crítica de 514 segundos.

**Verificación de regresiones:** Codex ejecutó las 82 pruebas existentes, obteniendo resultados satisfactorios antes de iniciar las modificaciones.

**Decisiones de diseño aprobadas:** reutilizar las estructuras existentes, extraer únicamente datos estructurados, procesar el anexo una sola vez y mantener independientes los niveles del log y las categorías de riesgo.

**Decisión operativa:** identificar el OOM mediante una firma explícita y no asumir que cualquier ERROR corresponde a agotamiento de memoria.

**Limitaciones:** los intervalos observados no representan necesariamente el instante exacto de cruce de los umbrales ni demuestran que el incidente pudiera evitarse.

**Metodología:** dividir la implementación en extracción y clasificación, procesamiento e integración, y validación final.

**Estado:** diseño aprobado. Inicio del desarrollo propio de F5.1.

## Registro 017 — Desarrollo propio y primera validación de la mejora

**Fecha:** 20 de diciembre de 2026.

**Fase:** F5 — Implementación y revisión técnica.

**Herramientas utilizadas:** Python, Visual Studio Code, Codex y ChatGPT.

**Desarrollo propio:** implementación de la extracción de mediciones de memoria, clasificación de riesgo, detección explícita de OOM, procesamiento cronológico, cálculo de anticipaciones e integración en el informe.

**Pruebas:** incorporación de 26 pruebas automatizadas específicas de la mejora, alcanzando un total de 108.

**Verificación independiente:** ChatGPT ejecutó las 108 pruebas en un directorio temporal, obteniendo cero fallos y cero errores en 0,038 segundos.

**Resultados reportados:** tres mediciones válidas, máximo observado del 99 %, anticipación de advertencia de 17 minutos y 6 segundos y anticipación crítica de 8 minutos y 34 segundos.

**Evaluación orientativa:** 94/100 por ChatGPT.

**Hallazgos pendientes:** precisión en la identificación del OOM, tratamiento excluyente de las categorías de riesgo, posible regresión de la declaración de privacidad y presentación individual de las mediciones.

**Decisión propia:** solicitar una revisión independiente de Codex y comparar la implementación con el commit estable de F4 antes de consolidar los cambios.

**Estado:** mejora implementada, pendiente de correcciones finales y documentación.

## Registro 018 — Corrección propia de los hallazgos de F5

**Fecha:** 20 de diciembre de 2026.

**Fase:** F5 — Consolidación técnica.

**Herramientas utilizadas:** Python, Visual Studio Code, Codex y ChatGPT.

**Revisión independiente:** Codex confirmó los hallazgos de la revisión anterior, ejecutó satisfactoriamente las 108 pruebas y otorgó una calificación provisional de 94/100.

**Intervención propia:** reproduje los comportamientos señalados antes de modificar el código y comprobé la existencia de los tres hallazgos principales.

**Correcciones implementadas:**
- Validación contextual de los eventos OOM y las mediciones de memoria.
- Selección independiente de las categorías de advertencia y crítico.
- Restauración de la declaración de privacidad aprobada en F4.
- Incorporación del listado individual de mediciones.
- Impresión del informe completo en consola.

**Pruebas:** incorporé nueve pruebas adicionales y corregí la expectativa de una prueba existente. La ejecución local alcanzó 117 pruebas satisfactorias.

**Resultados:** se mantienen las tres mediciones válidas, el máximo del 99 % y las anticipaciones de 17:06 y 08:34.

**Aprendizaje:** superar todas las pruebas no garantiza que la implementación sea correcta si las expectativas de las propias pruebas contradicen los requisitos funcionales.

**Decisión propia:** mantener la arquitectura existente y limitar las modificaciones a la mejora aprobada y a las correcciones necesarias.

**Estado:** pendiente de validación independiente definitiva, documentación y cierre de F5.

## Registro 019 — Validación independiente y preparación del cierre de F5

**Fecha:** 20 de diciembre de 2026.

**Fase:** F5 — Validación definitiva.

**Herramientas utilizadas:** Codex y ChatGPT.

**Tarea delegada:** verificar las correcciones realizadas personalmente, comprobar regresiones, reproducir los indicadores y evaluar el cumplimiento del alcance.

**Resultado:** Codex ejecutó satisfactoriamente las 117 pruebas automatizadas y confirmó que las 82 pruebas originales de F4 conservan sus implementaciones.

**Evaluación orientativa:** 98/100, frente a los 94/100 de la revisión anterior.

**Verificaciones:** los cuatro hallazgos principales fueron corregidos. Se confirmó la coincidencia entre el informe impreso y el generado, la restauración de la declaración de privacidad y la conservación de los resultados operativos anteriores.

**Hallazgos residuales:** aceptación parcial de porcentajes mal formados y ausencia del salto de línea final en el archivo SALIDA.txt guardado.

**Decisión propia:** realizar una última corrección localizada, añadir pruebas de regresión y regenerar el informe sin ampliar el alcance funcional.

**Documentación:** se revisó la propuesta de MEJORA.md para responder explícitamente las cinco preguntas del enunciado y respetar el límite de veinte líneas.

**Estado:** aprobación técnica condicionada a la verificación de los dos ajustes finales y al cierre mediante Git.

## Registro 020 — Cierre definitivo de la mejora operativa

**Fecha:** 20 de diciembre de 2026.

**Fase:** F5 — Cierre definitivo.

**Herramientas utilizadas:** Python, Visual Studio Code, Git, Codex y ChatGPT.

**Desarrollo propio:** implementación de la detección retrospectiva del riesgo de agotamiento de memoria, clasificación de mediciones, identificación contextual del OOM, cálculo de anticipaciones e integración en el informe.

**Corrección final:** validación de porcentajes mal formados mediante una condición adicional en la expresión regular e incorporación de cuatro pruebas de regresión.

**Intervención de IA:** orientación técnica, identificación de errores, revisión independiente, verificación de regresiones, regeneración del informe y apoyo documental.

**Verificación definitiva:**
- 121 pruebas automatizadas satisfactorias.
- 82 pruebas originales de F4 conservadas.
- 39 pruebas adicionales relacionadas con F5.
- Reproducibilidad exacta de SALIDA.txt.
- Coincidencia entre el informe impreso y guardado.
- Resultados operativos anteriores conservados.
- MEJORA.md de diecinueve líneas.
- README.md de diez líneas.
- Sin incidencias detectadas en git diff --check.

**Resultados de la mejora:** consumo máximo del 99 %, anticipación de advertencia de 17 minutos y 6 segundos y anticipación crítica de 8 minutos y 34 segundos.

**Evaluación orientativa:** última calificación de Codex de 98/100, seguida de la verificación satisfactoria de los ajustes pendientes.

**Decisión propia:** finalizar el desarrollo dentro del alcance establecido, evitando funcionalidades adicionales y conservando las limitaciones documentadas.

**Aprendizaje:** la validación de entradas, la reproducción independiente de errores y la comprobación de regresiones son fundamentales para construir herramientas operativas confiables.

**Commit de consolidación:** 94ee357808f6dcdb72e0e3e9e2c6b5c4d3128272.

**Estado:** F5 completada. Desarrollo finalizado y preparación de la entrega.

## Registro 021 — Recuperación de sesiones y evidencias de IA

**Fecha:** 20 de diciembre de 2026.

**Fase:** F7.2.1 — Recuperación documental.

**Herramientas utilizadas:** Codex, ChatGPT, Visual Studio Code y Git.

**Problema identificado:** durante la auditoría general se comprobó que la carpeta ia/sesiones/ todavía no contenía los registros independientes de las conversaciones utilizadas durante el desarrollo.

**Tarea delegada:** recuperación del historial original de Codex, organización cronológica por fases y preparación de copias anonimizadas en formato Markdown.

**Trabajo propio:** recuperación y preparación de las conversaciones de ChatGPT utilizadas durante el desarrollo del reto.

**Resultados reportados por Codex:**
- Un hilo original de conversación recuperado.
- 26 solicitudes del candidato y 26 respuestas finales.
- 30 mensajes intermedios de progreso.
- Ocho archivos Markdown generados, incluido el índice.
- Nueve redacciones explícitas por privacidad.
- Conservación de las instrucciones, errores, correcciones y decisiones originales.

**Limitaciones:** no se localizó una sesión independiente de Codex correspondiente a F6. No se reconstruyeron ni inventaron conversaciones para cubrir esta ausencia.

**Decisión propia:** conservar las conversaciones auténticas, declarar las modificaciones ortográficas y evitar la publicación de datos sensibles o contenido original de los anexos.

**Estado:** recuperación documental completada, pendiente de auditoría definitiva de privacidad y autorización de incorporación a Git.

## Registro 022 — Auditoría histórica y revisión de privacidad

**Fecha:** 20 de diciembre de 2026.

**Fase:** F7.2.2 — Auditoría definitiva de privacidad.

**Herramientas utilizadas:** Codex, ChatGPT y Git.

**Tarea delegada:** revisión de los entregables técnicos, sesiones de inteligencia artificial, historial de Git y posibles exposiciones de información sensible.

**Resultados reportados:**
- Nueve commits históricos examinados.
- Ningún anexo identificado en el historial alcanzable.
- 121 pruebas automatizadas satisfactorias.
- Dieciséis archivos de evidencias de IA identificados.
- Catorce archivos sin impedimentos de privacidad detectados.
- Cuatro posibles coincidencias sensibles en dos conversaciones de ChatGPT.
- Entregables técnicos conservados sin modificaciones.

**Observaciones:** se identificaron metadatos personales de autoría, objetos locales no alcanzables y una diferencia entre las páginas declaradas y las páginas documentadas de las conversaciones de ChatGPT.

**Decisión propia:** revisar los fragmentos señalados antes de incorporarlos a Git, conservar el historial original y evitar la distribución del directorio .git.

**Limitaciones:** la ausencia de coincidencias detectadas no constituye una garantía absoluta de privacidad.

**Estado:** auditoría histórica completada; publicación condicionada a la resolución de los hallazgos documentales y de privacidad.

## Registro 023 — Cierre de privacidad y consolidación documental

**Fecha:** 20 de diciembre de 2026.

**Fase:** F7.2 — Cierre definitivo.

**Herramientas utilizadas:** Codex, ChatGPT, Visual Studio Code y Git.

**Trabajo propio:** revisión de los fragmentos señalados durante la auditoría, identificación de ejemplos ficticios, anonimización de rutas personales y corrección de la referencia al número de páginas del documento de conversaciones.

**Tarea delegada:** verificación final de las correcciones de privacidad y consolidación de las evidencias autorizadas.

**Resultados reportados:**
- Cuatro hallazgos de privacidad resueltos.
- Dieciséis archivos de evidencias de IA aprobados.
- Nueve commits históricos examinados sin anexos identificados en el historial alcanzable.
- 121 pruebas automatizadas satisfactorias.
- Entregables técnicos conservados sin modificaciones.
- Sin nuevos impedimentos de privacidad identificados en el material revisado.

**Decisiones propias:** aceptar la visibilidad pública de mis metadatos de autoría de Git, conservar el historial original y publicar únicamente los materiales previamente revisados.

**Limitaciones:** la auditoría no garantiza la detección absoluta de información sensible ni certifica la fidelidad literal de todas las transcripciones respecto de sus fuentes privadas.

**Commit de evidencias:** 0b0c2bb6388b313b4654a1573a81edd1bd5f9731.

**Estado:** revisión de privacidad completada y evidencias de inteligencia artificial consolidadas. Proyecto preparado para la publicación y entrega definitiva.

## Registro 024 — Evaluación de revisión externa previa a la entrega (F8.0)

**Fecha:** 22/12/2026.

**Herramientas utilizadas:** ChatGPT, Codex, Visual Studio Code y Git.

**Contexto:** Antes de enviar la prueba técnica, solicité una revisión externa independiente del proyecto publicado. La revisión identificó oportunidades de mejora relacionadas principalmente con el criterio operativo, la comunicación y la interpretación de la evidencia.

**Tarea delegada:** Solicité a Codex evaluar cada observación, contrastarla con los anexos anonimizados y los requisitos del ejercicio, identificar riesgos y proponer cambios mínimos sin modificar archivos.

**Resultados:** Se evaluaron diez observaciones. Se confirmó que las correcciones podían limitarse a cinco documentos, sin necesidad de modificar el analizador ni las pruebas automatizadas.

**Verificación:** Contrasté las recomendaciones de la revisión externa con el informe de Codex y el análisis de ChatGPT. Revisé especialmente la correlación temporal entre los anexos, la causa raíz operativa y las limitaciones de la alerta alternativa de colas.

**Observaciones y desacuerdos:** No consideré adecuado afirmar que la coincidencia de duración demuestra la zona horaria del tablero, ni que la antigüedad de los mensajes demuestra una interrupción continua. Tampoco acepté garantizar la ausencia de facturas perdidas sin una conciliación previa.

**Decisiones:** Conservar la mejora preventiva de memoria y fortalecer su justificación, mantener íntegro el registro del error inicial de privacidad, reforzar el diagnóstico, explicitar los criterios de priorización y mejorar las comunicaciones y las reglas de uso de IA.

**Privacidad:** La evaluación utilizó exclusivamente los anexos anonimizados y autorizados. Se mantienen las restricciones establecidas en AGENTS.md.

**Integridad:** Codex informó que no modificó archivos, pruebas, índice de Git ni historial durante la evaluación. No realizó commits ni push.

**Estado:** F8.0 completada. F8.1 autorizada para realizar ajustes localizados en DIAGNOSTICO.md y TRIAGE.md.

## Registro 025 — Fortalecimiento del diagnóstico y triage (F8.1)

**Fecha:** 22/12/2026.

**Herramientas utilizadas:** Codex, ChatGPT, Visual Studio Code, Python y Git.

**Objetivo:** Incorporar las observaciones válidas de la revisión externa relacionadas con la causa raíz operativa, la correlación temporal entre los anexos y los criterios de priorización.

**Tarea delegada:** Autoricé a Codex realizar modificaciones localizadas exclusivamente en DIAGNOSTICO.md y TRIAGE.md, conservando la evidencia y las limitaciones previamente documentadas.

**Resultados:** Se reforzó la atribución de la interrupción inicial al OOM con un nivel de confianza alto y condiciones concretas de refutación. Se incorporó la coincidencia entre los 72 minutos y 48 segundos del Anexo A y los 73 minutos del Anexo B, sin asumir que esta demuestra la zona horaria del tablero.

**Decisiones operativas:** Se estableció una equivalencia provisional entre los niveles contratados y las prioridades. Se justificó la clasificación P2 de Autorizaciones y se incorporó el escalamiento a P1 ante un impacto asistencial crítico confirmado o inminente, incluso si el servicio continúa funcionando.

**Verificación:** Revisé los cambios presentados por Codex y contrasté las conclusiones con ChatGPT. Respondí correctamente las cinco preguntas de comprensión relacionadas con las decisiones adoptadas.

**Validación técnica:** Codex ejecutó las 121 pruebas automatizadas con resultados satisfactorios en 0,020 segundos. También verificó las referencias, los cálculos, la coherencia documental y el formato mediante git diff --check.

**Privacidad:** Se utilizaron exclusivamente las copias anonimizadas y autorizadas de los anexos.

**Integridad:** Las modificaciones se limitaron a los dos documentos autorizados, con 19 inserciones y 3 eliminaciones. El analizador, las pruebas y los demás entregables permanecieron intactos.

**Commit:** cd4b52d60f8e1551bdd72629754265a34b6c239b

**Estado:** F8.1 completada y validada.

## Registro 026 — Revisión de las comunicaciones operativas (F8.2)

**Fecha:** 22/12/2026.

**Herramientas utilizadas:** Codex, ChatGPT y Visual Studio Code.

**Objetivo:** Mejorar las comunicaciones operativas a partir de las observaciones de la revisión externa, conservando la estructura y las decisiones previamente aprobadas.

**Tarea delegada:** Solicité a Codex preparar propuestas de ajustes para las tres comunicaciones y su justificación, sin modificar archivos.

**Resultados:** Se presentaron cuatro propuestas que cumplen los límites de 8, 8, 15 y 3 líneas establecidos para el ejercicio.

**Verificación:** Revisé las propuestas y contrasté con ChatGPT la coherencia de las cifras, las decisiones operativas, los compromisos de comunicación y los límites de autorización.

**Decisiones propias:** Aprobé comunicar los 1.030 mensajes pendientes sin equipararlos directamente a facturas, solicitar una decisión sobre la contingencia manual antes de las 11:30 y mantener la actualización de las 12:00 aunque existan decisiones pendientes.

**Privacidad:** Codex identificó que no existía autorización expresa para publicar determinados identificadores técnicos. Decidí utilizar referencias anonimizadas en la comunicación interna del repositorio público.

**Ajustes solicitados:** Precisar el momento de solicitud de la decisión sobre la contingencia y distinguir la información confirmada de las consultas que todavía no están acreditadas.

**Integridad:** Codex informó que no modificó archivos, índice de Git ni historial durante la elaboración de las propuestas.

**Estado:** F8.2 completada. F8.2.1 autorizada exclusivamente para modificar CLIENTE.md.

## Registro 027 — Consolidación de las comunicaciones operativas (F8.2.1 y F8.2.2)

**Fecha:** 22/12/2026.

**Herramientas utilizadas:** Codex, ChatGPT, Visual Studio Code, Python y Git.

**Objetivo:** Implementar y consolidar los ajustes aprobados para las comunicaciones internas y externas del ejercicio.

**Tarea delegada:** Autoricé a Codex modificar exclusivamente CLIENTE.md, respetando las propuestas revisadas y los ajustes finales solicitados.

**Resultados:** Se incorporaron referencias técnicas anonimizadas en la comunicación interna, se precisó la información sobre los 1.030 mensajes pendientes y se estableció un plazo operativo para solicitar una decisión sobre la contingencia manual.

**Decisiones operativas:** Mantener la conciliación previa al reprocesamiento, solicitar una decisión antes de las 11:30, reiterar el escalamiento si continúa pendiente y conservar la actualización al cliente de las 12:00. La solicitud de descuento permanece bajo responsabilidad del personal autorizado.

**Verificación:** Revisé las comunicaciones definitivas y los cambios presentados por Codex con apoyo de ChatGPT. Respondí correctamente las cinco preguntas de comprensión relacionadas con las decisiones adoptadas.

**Validación técnica:** Codex comprobó los límites de 8, 8, 15 y 3 líneas, las referencias, las cifras y la coherencia documental. Las 121 pruebas automatizadas finalizaron satisfactoriamente en 0,021 segundos.

**Privacidad:** Se utilizaron marcadores anonimizados para evitar publicar nuevos identificadores técnicos sin autorización expresa. Se mantuvieron las restricciones sobre información personal y clínica.

**Integridad:** Durante la implementación se modificó exclusivamente CLIENTE.md. Las huellas de BITACORA.md y del índice de Git permanecieron intactas.

**Commit:** baada0d4a8843961d7afe588b9e6ba4c593c5507

**Estado:** F8.2 completada, validada y consolidada.

## Registro 028 — Fortalecimiento de la justificación de la mejora preventiva (F8.3 y F8.3.1)

**Fecha:** 22/12/2026.

**Herramientas utilizadas:** Codex, ChatGPT, Visual Studio Code, Python y Git.

**Objetivo:** Fortalecer la justificación de la mejora preventiva seleccionada en la Parte 5, considerando la alternativa propuesta durante la revisión externa.

**Tarea delegada:** Autoricé a Codex modificar exclusivamente MEJORA.md, incorporando una comparación entre la detección del riesgo de memoria y la detección de colas sin consumidores.

**Decisión propia:** Decidí conservar la mejora de memoria porque los anexos permiten identificar señales anteriores al OOM y cuantificar su anticipación. La captura de colas permite detectar mensajes pendientes sin consumidores, pero no demuestra cuánto tiempo ha persistido esa condición.

**Resultados:** Se fortaleció la justificación sin modificar la implementación existente ni incorporar una segunda mejora. El documento conserva los cinco elementos solicitados y cumple el límite de 20 líneas.

**Verificación:** Revisé el contenido definitivo y el diff presentado por Codex con apoyo de ChatGPT. Respondí correctamente las tres preguntas de comprensión sobre las limitaciones y el alcance de la mejora.

**Validación técnica:** Codex recalculó las anticipaciones de 17 minutos y 6 segundos y 8 minutos y 34 segundos. Las 121 pruebas automatizadas finalizaron satisfactoriamente en 0,020 segundos.

**Limitaciones:** La mejora continúa siendo retrospectiva. Su utilización en producción requiere integración con monitoreo en tiempo real, validación de los umbrales y procedimientos de respuesta autorizados. No garantiza que el incidente pudiera haberse evitado.

**Privacidad:** Se utilizaron exclusivamente las copias anonimizadas y autorizadas de los anexos.

**Integridad:** Se modificó únicamente MEJORA.md. Durante la implementación, las huellas de BITACORA.md y del índice de Git permanecieron intactas.

**Commit:** 0aa921ff4bd7b5c3cf6f930322f8acf721bda572

**Estado:** F8.3 completada, validada y consolidada.

## Registro 029 — Cierre de la bitácora y responsabilidad operativa (F8.4)

**Fecha:** 22/12/2026.

**Herramientas utilizadas:** ChatGPT y Visual Studio Code.

**Objetivo:** Fortalecer las reglas de uso responsable de inteligencia artificial y documentar las conclusiones de la revisión externa desde la perspectiva de la operación de sistemas clínicos en producción.

**Tarea delegada:** Solicité apoyo a ChatGPT para revisar la redacción de las tres reglas y evaluar su correspondencia con las responsabilidades de un analista de operaciones.

**Decisiones propias:** Conservé los registros históricos de la prueba, incluyendo los errores identificados durante el uso inicial de inteligencia artificial. Orienté las reglas hacia la protección de información clínica, los límites de autorización, la conciliación de transacciones y la verificación de las decisiones operativas.

**Observación de integridad:** Durante la consolidación de F8.1.1 y F8.3.1 se detectaron cambios concurrentes en la huella SHA-256 de la bitácora cuyo origen no pudo determinarse en ese momento. El agente informó que no realizó escrituras sobre el archivo. Las verificaciones posteriores confirmaron que los registros históricos se conservaron íntegramente y que los commits incluyeron exclusivamente los archivos autorizados.

**Reflexión sobre privacidad:** Reconozco que la anonimización posterior de los anexos y la separación de los archivos originales fueron medidas correctivas que redujeron el riesgo de nuevas exposiciones, pero no revierten el acceso inicial de las herramientas de inteligencia artificial a información que debía tratarse como sensible.

En un entorno real de producción, ante una situación similar, detendría el procesamiento, informaría al responsable de seguridad o privacidad mediante los canales establecidos, documentaría el alcance conocido del incidente y seguiría el procedimiento autorizado de contención y evaluación. No asumiría que eliminar o anonimizar posteriormente los archivos resuelve por completo la exposición inicial.

**Aprendizaje:** La inteligencia artificial puede facilitar el análisis y la documentación, pero sus respuestas requieren verificación independiente. Una conclusión técnicamente correcta no sustituye la autorización operativa ni garantiza que una intervención sea segura.

**Verificación:** Revisé personalmente las reglas definitivas y comprobé que representan las decisiones que aplicaría durante la operación de sistemas de producción.

**Integridad:** Se conservaron los registros anteriores y las evidencias históricas. No se modificaron el analizador, las pruebas ni los entregables técnicos consolidados.

**Estado:** F8.4 completada y validada. Los hallazgos BIT-01 y BIT-02 fueron resueltos, se confirmó la integridad de los 29 registros y no se identificaron impedimentos documentales ni de privacidad para su consolidación.

## Registro 030 — Revisión adicional y cierre de hallazgos

**Fecha:** 22 de diciembre de 2026.

**Fase:** F8.5 — Consolidación de evidencias y revisión final.

**Herramientas utilizadas:** ChatGPT, Codex, Visual Studio Code y Git.

**Objetivo:** Revisar los documentos y comprobar que el proyecto estuviera listo para su entrega.

**Trabajo propio:** Hice algunos ajustes en el diagnóstico, la estrategia de triage y las comunicaciones. Añadí referencias que ayudan a revisar las operaciones pendientes, incluí escenarios de recuperación y preparé un resumen para que otro operador pueda entender rápidamente el estado del proyecto. También revisé los documentos y organicé las evidencias de las conversaciones con las herramientas de inteligencia artificial.

**Uso de inteligencia artificial:** Utilicé ChatGPT y Codex para revisar el repositorio, buscar posibles errores, encontrar inconsistencias y revisar aspectos de privacidad y documentación. También le indiqué a Codex que realizara algunos cambios específicos en los documentos: anonimizar referencias de facturación, aclarar los cálculos teóricos de recuperación y dejar documentada una excepción de formato en las evidencias. El agente realizó estos cambios siguiendo las instrucciones y restricciones que establecí. Después revisé las modificaciones para comprobar que fueran correctas.

**Hallazgos identificados:**

- Encontré una referencia individual de facturación que debía anonimizarse.
- Era necesario explicar mejor los supuestos utilizados en los cálculos de recuperación.
- La conversación original de Codex contenía 32 líneas con espacios al final.
- Faltaba dejar registrados los últimos cambios realizados.

**Decisiones tomadas:** Decidí anonimizar las referencias de facturación sin perder la información necesaria para el análisis. También mantuve los cálculos de recuperación como escenarios teóricos, porque no hay información suficiente para asegurar que cada mensaje pendiente corresponda a una factura.

En cuanto a las conversaciones con las herramientas de IA, preferí conservar su contenido original en lugar de hacer correcciones de formato que pudieran modificar los registros.

**Aprendizaje:** Esta revisión me permitió entender que no basta con que un proyecto funcione. También hay que comprobar que las conclusiones estén respaldadas por datos, que no se exponga información innecesaria y que otra persona pueda entender las decisiones tomadas. Por eso, antes de entregar un proyecto, es importante revisar tanto la parte técnica como la documentación y las evidencias.

**Estado:** Ajustes finales solicitados. Pendientes de validación y consolidación.

## Mi forma de trabajar con herramientas de inteligencia artificial

Como estudiante de Ingeniería Informática, he ido aprendiendo a utilizar herramientas de inteligencia artificial para apoyarme en proyectos que requieren bastante organización y trabajo técnico.

Cuando trabajo con estas herramientas, primero intento explicarles bien qué quiero hacer, qué información deben tener en cuenta y cuáles son los límites del proyecto. También suelo dividir el trabajo en etapas más pequeñas, para poder revisar los resultados antes de continuar.

Durante este reto trabajé de esa manera. Organicé las tareas por fases, establecí reglas para evitar cambios no autorizados, utilicé Git para llevar un control de las modificaciones y realicé revisiones de privacidad y pruebas para comprobar que los resultados funcionaran correctamente.

Algo que he aprendido es que utilizar inteligencia artificial no significa aceptar todo lo que propone. Es necesario revisar el código, entender los cambios, detectar posibles errores y decidir si la solución realmente tiene sentido para el problema.

Todavía tengo mucho por aprender, pero me interesa seguir mejorando en el uso de estas herramientas y, sobre todo, en mis propios conocimientos técnicos para poder aprovecharlas de forma responsable en proyectos reales.

---

## Tres reglas para mi uso de inteligencia artificial en sistemas de producción

### 1. Qué delego

Utilizaría la inteligencia artificial como apoyo para analizar registros previamente anonimizados, identificar anomalías, contrastar hipótesis, preparar comunicaciones y evaluar posibles alternativas de recuperación. Su función sería ayudarme a comprender mejor los incidentes y tomar decisiones informadas, no sustituir mi criterio ni mi responsabilidad como operador.

### 2. Qué nunca delego

No compartiría con agentes información identificable de pacientes, datos clínicos sensibles ni credenciales sin los controles y autorizaciones correspondientes. Tampoco delegaría decisiones que impliquen reiniciar servicios, modificar infraestructura, eliminar mensajes o reprocesar transacciones sin autorización. Antes de intervenir, tendría que comprender las consecuencias y comprobar que la acción no genere pérdidas, duplicidades ni afectaciones adicionales.

### 3. Cómo verifico

Contrastaría las respuestas de la inteligencia artificial con los registros originales, las métricas disponibles y los procedimientos autorizados. Verificaría las cifras, fechas, zonas horarias y conclusiones antes de actuar. Si fuera necesario recuperar o reprocesar una operación, comprobaría qué transacciones fueron completadas, cuáles siguen pendientes y cuáles requieren conciliación con el sistema de destino. Documentaría las verificaciones realizadas y, si no tuviera evidencia suficiente o la autorización necesaria, escalaría el incidente en lugar de actuar sobre una suposición.