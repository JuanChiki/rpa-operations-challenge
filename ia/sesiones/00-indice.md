# Sesiones de Codex y ChatGPT · RPA Operations Challenge

Este directorio reúne los registros de trabajo recuperados para el proyecto. Los archivos de Codex F0–F8 siguen el orden cronológico de los intercambios; los archivos de ChatGPT se organizan por tema y etapa. No todos los archivos representan una sesión independiente.

## Recorrido de Codex

- [F0 — Preparación del entorno](01-codex-f0.md)
- [F1 — Diagnóstico operativo](02-codex-f1.md)
- [F2 — Triage y decisión operativa](03-codex-f2.md)
- [F3 — Comunicaciones](04-codex-f3.md)
- [F4 — Desarrollo y revisión del analizador](05-codex-f4.md)
- [F5 — Mejora preventiva](06-codex-f5.md)
- [F7.1 — Auditoría general](07-codex-f7-1.md)
- [F8 — Revisión previa a la entrega](08-codex-f8.md)

## Registros de ChatGPT

Los archivos `chatgpt_01` a `chatgpt_08` documentan el trabajo por etapas. `chatgpt_09_revision_externa.md` recoge la revisión externa y la conversación asociada a F8.

## Procedencia y edición

Los registros de Codex F0–F7.1 se recuperaron de un hilo local de VS Code asociado al directorio del proyecto. En conjunto contienen 26 solicitudes, 26 respuestas finales, 30 avances y dos pares de pregunta y aclaración. Las horas corresponden al historial de la conversación y no a las fechas del escenario simulado.

Esos registros recibieron correcciones ortotipográficas y medidas de anonimización. En los mensajes del candidato se redujeron líneas vacías repetidas y se delimitaron algunos comandos de Git para distinguirlos de la puntuación. Se conservaron las instrucciones, los textos aprobados, las decisiones, los desacuerdos y los resultados, incluso cuando hubo correcciones posteriores.

En F0–F7.1 se sustituyeron por `[REDACTADO POR PRIVACIDAD]` fragmentos de logs, códigos, referencias internas de anexos y algunos ejemplos de prueba. Se mantuvieron el análisis, las cifras agregadas, las referencias a líneas y los hashes de commit. No se exportaron archivos de historial completos, resultados de herramientas, contexto automático, rutas personales ni identificadores de sesión.

En F8 se transcribieron 11 solicitudes, 10 respuestas finales y 13 avances. Se anonimizaron identificadores técnicos de servidor, ejecución y cola. El registro termina en el segundo avance de F8.5.1, a las 16:19:12 del 22 de diciembre de 2026 (hora de Colombia, UTC−5). La respuesta final de esa solicitud y los mensajes posteriores no forman parte del archivo.

**Excepción de formato.** En `08-codex-f8.md` se conservan los espacios finales de 32 líneas. Se cotejaron con los mensajes originales de Codex y se mantienen para preservar la fidelidad de la transcripción.

El registro `chatgpt_09_revision_externa.md` procede de un PDF de la conversación, no de una exportación nativa. Su nota editorial explica las correcciones y omisiones aplicadas. Las transcripciones de conversación conservan su contenido histórico; las notas editoriales describen cómo se prepararon.

## Cobertura y límites

No se encontró un intercambio de Codex identificado como F6, por lo que no se reconstruyó esa fase. Las revisiones automáticas de permisos no se cuentan como conversaciones del candidato. La recuperación de Codex cubre F0–F5, F7.1 y F8; no incluye los intercambios entre F7.1 y F8.0 ni los posteriores al corte de F8.5.1. La recuperación se limita al historial local disponible.
