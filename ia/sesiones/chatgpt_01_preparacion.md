# ChatGPT — 01 preparacion

> Transcripción editorial del PDF de 257 páginas. Se conserva el orden y la autoría; se corrige la ortografía del candidato, se retiran elementos de interfaz y se redactan datos privados. Los adjuntos se referencian, no se reproducen. La extracción puede perder formato, gráficos y texto no visible. Los informes de Codex pegados por el candidato siguen siendo de Codex.

## Tú — páginas 1–1

[Adjuntos visibles en PDF: Markdown pega… Documento]

Ayúdame a realizar esto. Primero explícame qué tengo que hacer. Es para una oferta laboral.

## ChatGPT — páginas 1–11

¡Claro, [NOMBRE_CANDIDATO]! He leído el reto técnico completo. La oferta es para RPA Operations Analyst en DSI Factory, y
la prueba combina programación, análisis de incidentes, resolución de problemas, atención al cliente y manejo
de inteligencia artificial.

Por lo que estás estudiando de Ingeniería Informática y tu experiencia trabajando con código y repositorios de
GitHub, tienes conocimientos que puedes aprovechar bastante en esta prueba.

Además, hay algo favorable: la empresa permite expresamente utilizar inteligencia artificial y quiere
evaluar cómo trabajas con ella, no solamente el resultado final.

1. Información importante de la prueba

     Fecha límite de entrega

     Miércoles 23 de diciembre
     2026 · 6:00 p. m. · Hora de Colombia

     Tiempo estimado                                           Partes del reto

     5 horas                                                   5 + bitácora
     Entrega                                                   Lenguaje recomendado
     GitHub público                                            Python

Tienes cinco días hasta la fecha de entrega. Podemos trabajar por etapas para que comprendas todo lo que
hagamos y puedas defenderlo durante la entrevista.

2. ¿En qué consiste el trabajo de RPA Operations Analyst?
RPA significa Robotic Process Automation, o automatización robótica de procesos.

Imagina que una clínica tiene miles de facturas que debe registrar ante una EPS. En lugar de tener empleados
realizando manualmente cada registro, utiliza programas llamados bots que automatizan ese trabajo.

Tu función sería supervisar que estos programas funcionen correctamente y actuar cuando algo falle.

                                                    Clínica / IPS
                                               Facturas pendientes

                                                Cola de trabajo
                                                        RabbitMQ

                                             Bot automatizado
                                                Procesa las facturas

              Registro exitoso                                                 Error / Incidente

      Tú: analista de operaciones
      Supervisas, investigas, priorizas, escalas y comunicas los incidentes.

No necesariamente eres quien repara el código del bot. Eres quien identifica el problema, determina su
gravedad, coordina su solución y mantiene informado al cliente.

3. ¿Qué situación te plantean?
La empresa simula que llegas a trabajar el lunes 19 de octubre a las 7:30 a. m. y encuentras varios problemas en
producción.

Te entregan tres anexos con toda la información necesaria.

Anexo      Contenido                                                              Para qué sirve

A          Registro de eventos del bot (logs)                                     Investigar por qué falló

B          Archivo CSV con siete días de ejecuciones                              Detectar fallos y pérdida de rendimiento

C          Estado de las colas, errores, correo del cliente y reglas operativas   Evaluar el impacto y tomar decisiones

Al revisar los anexos, ya se pueden identificar varios hallazgos importantes.

        Bot de radicación de facturas
        Tres días sin completar una ejecución.

    Memoria del servidor                                              Facturas pendientes en la cola

    99%                                                               1.030

    Progreso de la ejecución fallida del 17 de octubre

    812 de 1.842 facturas                                                                                                    44,1%

        Facturación electrónica
        3.200 mensajes en una cola de errores por una regla relacionada con el NIT.

        Bot de autorizaciones
        100% de éxito, pero tarda el doble de lo habitual.

        Bot de informes internos
        Errores relacionados con una plantilla no encontrada.

Fíjate en que no todos los problemas tienen la misma gravedad. Incluso hay un bot que parece estar fallando
durante el fin de semana, pero realmente no tenía ejecuciones programadas.

Precisamente quieren evaluar tu capacidad para distinguir estas situaciones.

4. ¿Qué tienes que hacer exactamente?

Parte 1. Diagnóstico — 45 minutos
Crear un archivo llamado DIAGNOSTICO.md .

Aquí debes actuar como un investigador técnico:

    Construir una línea de tiempo de los acontecimientos.
    Identificar la causa raíz del incidente principal.
    Diferenciar las causas de las consecuencias.
    Identificar cuáles problemas están relacionados y cuáles son independientes.
    Comprobar al menos dos hipótesis utilizando los datos.

Por ejemplo, esta sería una hipótesis inicial del incidente principal:

                                            Aumento del consumo de memoria

                                             Agotamiento de la memoria RAM

                                        El sistema termina el proceso del bot (OOM)

                                          Reinicios fallidos y errores de conexión

                                            Facturas acumuladas sin procesar

                                             Hipótesis inicial basada en el Anexo A.

Tenemos evidencia del agotamiento de memoria, pero todavía no sabemos qué provocó ese consumo excesivo.
No debemos inventar que existe una fuga de memoria, por ejemplo, sin comprobarlo.

También debemos convertir correctamente las horas de UTC a Colombia, teniendo en cuenta que Colombia
utiliza UTC-5.

Parte 2. Triage y decisión — 35 minutos
Crear TRIAGE.md .

Triage significa clasificar los problemas según su gravedad para determinar cuáles atender primero.

Una clasificación preliminar podría ser:

Prioridad                  Incidente

P1                         Caída del bot de radicación Elite

P2                         Errores de facturación electrónica Critical

P2                         Degradación del bot de autorizaciones Elite

P3                         Fallos de informes internos Standard

Esta clasificación es provisional. El enunciado no establece una equivalencia exacta entre cada nivel de servicio y
las prioridades, por lo que tendremos que justificarla.

También debes crear un plan para tus primeras dos horas de trabajo, establecer a quién contactar y explicar qué
acciones no realizarías.

Hay una pregunta especial en la que debes decidir qué hacer si son las tres de la mañana, un bot crítico está
caído y ninguno de tus superiores responde.

Quieren evaluar tu autonomía, pero también si respetas los límites de tus permisos.

Parte 3. Comunicación con el cliente — 60 minutos
Crear CLIENTE.md .

Debes redactar tres mensajes profesionales.

     1 7:50 a. m. — Escalamiento técnico
        Solicitar ayuda a la Dirección de Operaciones de Producto.

        Máximo 8 líneas.

     2 8:00 a. m. — Respuesta al cliente
        Explicar qué está pasando, sin utilizar términos demasiado técnicos ni prometer tiempos de solución que
        desconoces.

        Máximo 8 líneas.

     3 11:00 a. m. — Reporte proactivo
        Informar sobre el avance, decidir cómo gestionar la radicación manual y responder a una solicitud de
        descuento económico.

        Máximo 15 líneas, más 3 líneas explicando tus decisiones.

Aquí debes demostrar que sabes comunicarte con personas técnicas y no técnicas, además de tomar decisiones
sin generar riesgos adicionales.

Parte 4. Programación y pruebas — 60 minutos
Esta es la parte más relacionada con tu carrera.

Debes desarrollar un programa, preferiblemente en Python, que lea los tres anexos y genere automáticamente
un reporte de operaciones.

El programa debe cumplir cinco funciones obligatorias:

Función                   Qué debe hacer

1. Analizar logs          Contar DEBUG, INFO, WARN, ERROR y FATAL. Mostrar el primer error y su hora.

2. Proteger datos         Detectar información de pacientes y ocultar nombres, documentos y diagnósticos.

3. Analizar rendimiento   Detectar bots cuya duración aumentó más del 50%.

4. Detectar fallos        Mostrar días con éxito inferior al 100%, excluyendo días sin ejecuciones esperadas.

5. Analizar colas         Detectar trabajo acumulado sin consumidores y colas de errores con más de 100
                          mensajes.

Por ejemplo, para la tercera función tenemos estos datos reales del anexo B:

  Duración del bot de autorizaciones
  Minutos por ejecución durante los siete días

  Promedio inicial                         Último día                      Incremento

  22 min                                   44 min                          100%

Tu programa debe detectar automáticamente este problema.

Además, debes crear al menos tres pruebas automatizadas, incluyendo una que compruebe que ningún dato
sensible de pacientes aparece en la salida.

No puedes instalar librerías externas. Podemos utilizar las que ya incluye Python, como csv , re , datetime ,
pathlib y unittest .

Parte 5. Iniciativa propia — 45 minutos
Crear MEJORA.md y desarrollar una mejora adicional que no te hayan solicitado.

Esta parte busca evaluar tu iniciativa.

Una posible mejora sería implementar una alerta temprana de agotamiento de memoria.

  Ejemplo de alerta preventiva

  Consumo de memoria del servidor                                                                        91%

      Advertencia preventiva
      Investigar el consumo antes de que el bot se detenga.

Puedes mover el control para entender cómo funcionaría.

Los umbrales del 85% y 95% son ejemplos que propongo, no reglas establecidas por la empresa. Tendríamos que
justificar los valores si elegimos esta mejora.

Lo importante es que la mejora esté implementada, no solamente descrita.

Parte 6. Bitácora de inteligencia artificial — 30 minutos
Crear BITACORA.md .

Debes documentar cómo utilizaste la IA durante el desarrollo, qué tareas delegaste, cómo comprobaste los
resultados, qué errores encontraste, qué decisiones tomaste por tu cuenta y cómo protegiste los datos.

También debes guardar las conversaciones con la IA y, si utilizas un agente de programación, incluir un archivo
de instrucciones llamado AGENTS.md .

Esta conversación ya forma parte del proceso.

Importante: el texto que compartiste contiene los anexos originales, incluidos datos sintéticos de pacientes.
Aunque sean ficticios, la empresa exige tratarlos como reales. Debemos reconocer en la bitácora que se
compartieron antes de enmascararlos y, a partir de ahora, trabajar con versiones anonimizadas. Tampoco
debemos publicar esta conversación sin eliminar esos datos.

5. ¿Cómo debe quedar el proyecto?
Te propongo utilizar Python y GitHub, con una estructura sencilla como esta:

     rpa-operations-challenge/
        README.md                                                                        Instrucciones de ejecución

        DIAGNOSTICO.md                                                                        Investigación técnica

        TRIAGE.md                                                                          Prioridades y decisiones

        CLIENTE.md                                                                                  Comunicaciones

        MEJORA.md                                                                                   Mejora adicional

        BITACORA.md                                                                       Registro de trabajo con IA

        AGENTS.md                                                                             Reglas para el agente

        SALIDA.txt                                                                         Resultado del programa

        .gitignore                                                                  Protección de archivos privados

        analizador.py                                                                             Programa principal

       tests/
             test_analizador.py
       ia/
             sesiones/
       anexos/
    Excluido de Git
             anexo_a.log
             anexo_b.csv
             anexo_c.txt

Los nombres del proyecto y del programa son propuestas mías; la empresa te permite elegirlos.

Los anexos originales nunca deben subirse al repositorio, ni siquiera durante la etapa privada.

6. ¿Cómo vamos a organizar el trabajo?
No te recomiendo generar todos los archivos de una sola vez. La empresa revisará el historial de Git y durante la
entrevista tendrás que defender y modificar el código en vivo.

Te propongo el siguiente plan de trabajo.

  Nuestro plan de trabajo                                                                                  0 / 16

  18 de diciembre

  Preparación del proyecto

       Crear repositorio y estructura

       Configurar Python y Git

       Proteger y anonimizar los anexos

       Preparar instrucciones para la IA

  19 de diciembre

  Análisis operativo

       Realizar el diagnóstico

       Comprobar las hipótesis

       Construir el plan de triage

  20 de diciembre

  Desarrollo

       Programar el analizador

       Crear pruebas automatizadas

       Verificar los resultados

  21 de diciembre

  Comunicación y mejora

       Redactar los tres mensajes

       Implementar la mejora adicional

       Completar la bitácora

     22 de diciembre

     Validación y entrega

         Revisar privacidad y seguridad

         Simular la entrevista técnica

         Publicar repositorio y enviar el correo

Así tendríamos el día 23 como margen de seguridad.

7. Tecnologías que necesitas conocer
No necesitas dominar todas estas tecnologías para presentar la prueba.

Tecnología             Dificultad necesaria               Para qué la utilizaremos

Python                 Básica-intermedia                  Programar el analizador

Git                    Básica                             Registrar el progreso

GitHub                 Básica                             Entregar el proyecto

Markdown               Básica                             Redactar los informes

RabbitMQ               Conceptual                         Comprender las colas

AWS EC2                Conceptual                         Comprender el servidor

RPA                    Conceptual                         Comprender la automatización

IA                     Práctica                           Delegar y verificar tareas

No necesitas contratar servidores, instalar RabbitMQ, crear una cuenta de AWS ni gastar dinero para realizar la
prueba.

8. ¿Por dónde empezamos?
Como ya has trabajado con GitHub, VS Code, Linux y proyectos de programación, podemos aprovechar tu
entorno actual.

Mi recomendación es utilizar Python + VS Code + GitHub + un agente de programación como Codex, ya que la
empresa valora especialmente el uso de agentes que trabajan directamente dentro del repositorio.

Yo te ayudaré a comprender cada concepto, preparar las instrucciones para el agente, revisar el código, verificar
los resultados y prepararte para las posibles preguntas de la entrevista.

Nuestro objetivo no será únicamente entregar la prueba, sino que puedas explicar y defender cada
decisión que aparezca en ella.

Empecemos desde cero con la preparación del entorno, la creación del repositorio y el archivo de instrucciones
para el agente. Después pasaremos al diagnóstico técnico, estudiando los anexos juntos.

## Tú — páginas 11–11

Ya hice los archivos y ya puse a Codex en Visual Studio. Dime cómo comienzo y qué hago, aparte de qué le voy pasando a Codex.

## ChatGPT — páginas 11–18

Perfecto, [NOMBRE_CANDIDATO]. Vamos a trabajar como si fuéramos un equipo de desarrollo profesional, porque
precisamente eso es lo que quiere evaluar la empresa.

Vamos a dividir las responsabilidades de esta manera:

Responsable           Función

Tú                    Líder del proyecto, analista y responsable de las decisiones.

ChatGPT (yo)          Orientación técnica, enseñanza, planificación y revisión de resultados.

Codex                 Implementación de código, pruebas y tareas dentro del repositorio.

No vamos a pasarle todo el reto a Codex para que lo resuelva de golpe. Le vamos a delegar tareas pequeñas,
verificar sus resultados y registrar nuestro progreso.

Fase 0. Preparación del proyecto

Paso 1. Verificar el entorno
Abre la carpeta del proyecto en Visual Studio Code y, desde su terminal, ejecuta:

python3 --version
git --version
git status

Si todavía no has inicializado el repositorio, ejecuta:

git init -b main

No necesitas crear un entorno virtual porque el reto únicamente permite utilizar la biblioteca estándar de
Python.

Paso 2. Proteger los anexos
Esto es lo más importante antes de empezar a utilizar Codex.

En el archivo .gitignore coloca lo siguiente:

# Anexos privados
/anexos/
/anexos_privados/

# Registros de IA sin anonimizar
/ia/privado/

# Python
__pycache__/
*.py[cod]
.venv/
venv/
.pytest_cache/

# Archivos locales
.env
.env.*
.vscode/
.idea/

Los anexos contienen datos de pacientes. Aunque sean sintéticos, la empresa exige tratarlos como información
real.

Ten presente que .gitignore evita que Git suba los archivos, pero no impide que Codex los lea. Por eso, te
recomiendo guardar los originales fuera de la carpeta de trabajo de Codex y preparar copias anonimizadas antes
de darle acceso.

Paso 3. Crear el archivo AGENTS.md
Este archivo es especialmente importante porque la empresa lo solicita como evidencia del uso de agentes de
inteligencia artificial.

Codex debe conocer las reglas del proyecto antes de empezar.

Copia lo siguiente dentro de AGENTS.md :

   Escritura

   AGENTS.md
   1. Contexto del proyecto

   Este repositorio corresponde a una prueba técnica individual para el cargo de RPA Operations Analyst en DSI Factory.

   El objetivo es analizar incidentes operativos de procesos automatizados, identificar causas, establecer prioridades,
   comunicar decisiones y desarrollar herramientas de apoyo a la operación.

   El candidato es responsable de todas las decisiones, conclusiones y entregables.

   2. Rol del agente

   Actuar como asistente técnico de programación y análisis, bajo la supervisión del candidato.

   El agente debe:

      Trabajar únicamente en las tareas que se le asignen explícitamente.
      Explicar sus propuestas y decisiones técnicas.
      Identificar supuestos, riesgos e inconsistencias.
      Proponer formas de verificar sus resultados.
      Mantener el código sencillo, legible y fácil de explicar.
      Informar sobre los archivos modificados y las pruebas realizadas.

   3. Restricciones técnicas

      Utilizar Python 3 y exclusivamente su biblioteca estándar.
      No instalar dependencias externas.
      No agregar funcionalidades que no hayan sido autorizadas.
      No inventar datos, resultados, políticas ni evidencias.
      Diferenciar hechos comprobados, hipótesis y recomendaciones.
      No modificar archivos ajenos a la tarea asignada.

   4. Privacidad y seguridad

      No acceder a los anexos originales ni a directorios que contengan información privada.
      Trabajar únicamente con datos previamente anonimizados y autorizados.
      No mostrar nombres, documentos de identidad ni diagnósticos de pacientes.
      No copiar información sensible a archivos, registros, pruebas, conversaciones o commits.
      Utilizar datos ficticios independientes para las pruebas automatizadas.
      Detener la tarea e informar al candidato si se detecta información sensible.

   5. Control de versiones

      No realizar commits sin autorización explícita del candidato.
      Los commits realizados por el agente deben comenzar con el prefijo [agente].
      No ejecutar git push sin autorización.
      No reescribir el historial del repositorio.
      No ejecutar comandos destructivos.
      No agregar automáticamente todos los archivos mediante git add .

   6. Metodología de trabajo

   Para cada tarea:

    1. Comprender el objetivo y las restricciones.
    2. Presentar un plan breve antes de implementar.
    3. Identificar los archivos que se modificarán.
    4. Esperar la autorización del candidato antes de implementar.
    5. Ejecutar las verificaciones correspondientes.
    6. Presentar resultados, limitaciones y posibles errores.
    7. Esperar la revisión del candidato antes de continuar.

   7. Criterios de calidad

      Priorizar la exactitud sobre la complejidad.
      Mantener trazabilidad entre los datos y las conclusiones.
      Verificar los resultados mediante pruebas reproducibles.
      Respetar los límites de responsabilidad de un analista de operaciones.
      No asumir autorización para intervenir sistemas de producción.

   El agente es una herramienta de apoyo. La responsabilidad final corresponde al candidato.

Este archivo establece una metodología de trabajo que podrás defender durante la entrevista.

Fase 1. Primera interacción con Codex

Paso 4. Enviarle su primera instrucción
Una vez guardados AGENTS.md y .gitignore , abre Codex y envíale exactamente este mensaje:

   Escritura

   Hola. Vamos a trabajar juntos en una prueba técnica para el cargo de RPA Operations Analyst en DSI Factory.

   Yo seré el responsable del proyecto y de las decisiones técnicas y operativas. Tú actuarás como mi asistente de
   desarrollo.

   Antes de comenzar, lee el archivo AGENTS.md y respeta todas sus instrucciones.

   Actualmente estamos en la fase F0: preparación del entorno.

   Tu primera tarea consiste exclusivamente en:

    1. Revisar AGENTS.md y .gitignore.
    2. Inspeccionar la estructura del repositorio sin acceder a los anexos originales ni a información privada.
    3. Verificar la disponibilidad de Python 3 y Git.
    4. Identificar archivos o carpetas faltantes.
    5. Revisar si existe algún riesgo de publicar información privada accidentalmente.
    6. Proponer una estructura sencilla para el proyecto.

   No implementes todavía el analizador, no resuelvas el diagnóstico, no modifiques archivos, no instales dependencias
   y no realices commits.

   Al finalizar, entrégame un reporte con:

      Estado del entorno.
      Estructura actual.
      Problemas encontrados.
      Riesgos de privacidad.
      Cambios recomendados.
      Propuesta para la siguiente tarea.

   Espera mi autorización antes de realizar cualquier modificación.

La idea de esta primera interacción es comprobar que Codex comprende las restricciones y no comienza a
modificar cosas sin autorización.

Paso 5. Registrar la sesión
La empresa solicita evidencia de las conversaciones con la IA.

Te recomiendo organizar las sesiones de la siguiente manera:

     ia/
           sesiones/
              01-chatgpt-planificacion.md

              02-codex-revision-entorno.md

              03-codex-diagnostico.md

            04-codex-analizador.md

            05-codex-pruebas.md

            06-codex-mejora.md

            07-chatgpt-validacion-final.md

No es necesario crear todas las sesiones ahora. Las iremos creando conforme avancemos.

Guarda las conversaciones reales, incluyendo los errores que encontremos. No fabriques registros ni elimines
errores para aparentar que todo salió bien. Sí debes eliminar datos sensibles antes de publicar las sesiones,
indicando que fueron enmascarados.

Fase 2. Organización general del desarrollo
Vamos a manejar el proyecto mediante hitos, de una manera similar a como hemos trabajado en Primordia y
ASCII3D.

  Progreso del reto técnico                                                                                     9%

       F0 — Preparación del entorno
       Repositorio, privacidad e instrucciones.

       F1 — Diagnóstico
       Análisis de los anexos y comprobación de hipótesis.

       F2 — Triage
       Prioridades, escalamiento y plan operativo.

       F3 — Comunicación
       Mensajes técnicos y mensajes al cliente.

       F4.1 — Analizador de logs
       Niveles, fechas y enmascaramiento.

       F4.2 — Analizador CSV
       Rendimiento y tasas de éxito.

       F4.3 — Analizador de colas

        Mensajes pendientes y dead-letter.

        F4.4 — Pruebas automatizadas
        Validación funcional y privacidad.

        F5 — Mejora adicional
        Implementación de una iniciativa propia.

        F6 — Bitácora
        Evidencia del uso de IA y decisiones.

        F7 — Validación final
        Revisión, publicación y preparación de entrevista.

Cada hito tendrá su propia validación y sus commits correspondientes. No pasaremos al siguiente sin
comprender los resultados del anterior.

Ejemplo de cómo manejaremos los commits

Autor        Mensaje del commit

Tú            chore: inicializar repositorio y reglas de privacidad

Tú            docs: definir instrucciones del agente

Codex         [agente] feat: implementar analisis de niveles del log

Codex         [agente] test: verificar enmascaramiento de pacientes

Tú            docs: registrar validacion del analizador

Estos son ejemplos de futuros commits, no commits que debas crear ahora ni evidencias de trabajo ya realizado.

Lo que debes hacer ahora mismo

        Verificar Python y Git.

        Configurar el archivo .gitignore.

        Guardar los anexos originales fuera del alcance de Codex.

        Copiar las instrucciones en AGENTS.md.

        Enviar el primer mensaje a Codex.

          Compartirme el reporte que genere Codex.

Por ahora no le pases los anexos ni el enunciado completo a Codex. Primero vamos a comprobar el entorno y
preparar los datos de manera segura.

Cuando Codex te responda, pásame su respuesta completa (sin información sensible). La revisaremos juntos y te
prepararé la siguiente instrucción para comenzar el diagnóstico.

También te iré explicando conceptos como OOM, RabbitMQ, DLQ, SLA, triage y escalamiento conforme los
necesitemos, para que no solamente completes la prueba, sino que estés preparado para la entrevista laboral.

## Tú — páginas 18–18

Listo, ya hice todo. Lo único que me falta es hacer el commit de F0.

## ChatGPT — páginas 18–20

¡Excelente, [NOMBRE_CANDIDATO]! Entonces estamos a punto de cerrar la F0 — Preparación del entorno. Vamos a realizar el
primer commit nosotros mismos, sin delegárselo a Codex.

1. Revisar los archivos
Desde la terminal de Visual Studio Code, ejecuta:

git status --short

Comprueba que los anexos están siendo ignorados:

git status --short --ignored

Los directorios privados deberían aparecer con !! , lo que significa que Git los está ignorando.

2. Preparar el primer commit
Agrega únicamente los archivos que hayas preparado y revisado personalmente:

git add .gitignore AGENTS.md

Si ya tienes un README.md inicial, también puedes agregarlo:

git add README.md

Antes de realizar el commit, verifica exactamente qué vas a guardar:

git diff --cached --stat
git diff --cached

Asegúrate de que no aparezcan datos de pacientes ni anexos originales.

3. Realizar el commit de F0

git commit -m "chore: inicializar proyecto y establecer reglas de privacidad y uso de IA"

Este commit no lleva el prefijo [agente] porque lo estás realizando tú y corresponde a la preparación que has
hecho personalmente.

4. Verificar el resultado

git log --oneline
git status

Si todo está correcto, podemos dar por finalizada la F0.

Siguiente fase: F1 — Diagnóstico
Ahora comenzaremos con la primera parte oficial del reto. Sin embargo, antes de pedirle a Codex que escriba el
diagnóstico, quiero que tú comprendas los acontecimientos.

     F0 — Preparación del entorno                                                         Por cerrar con commit

     F1 — Diagnóstico                                                                                 Siguiente

     F2 — Triage y decisión

     F3 — Comunicación con el cliente

     F4 — Código y pruebas

     F5 — Mejora adicional

     F6 — Bitácora

     F7 — Validación y entrega

Lo que vamos a aprender en F1
       Interpretar los registros de un sistema (logs).
       Comprender qué es un OOM (Out of Memory).
       Convertir las horas UTC a hora colombiana.
       Diferenciar una causa raíz de sus consecuencias.
       Interpretar las colas de RabbitMQ.
       Formular y comprobar hipótesis técnicas.

Después prepararemos el siguiente mensaje para Codex, en el que le delegaremos tareas concretas de análisis y
verificación, sin entregarle información sensible.

Cuando termines el commit, pásame la salida de git log --oneline y el reporte que te entregó Codex
durante la F0, previamente revisado para que no contenga información privada.

Así podremos validar la preparación y comenzar inmediatamente con la F1.

## Tú — páginas 20–20

[Adjuntos visibles en PDF: README(2).md Documento]

Mira "git log --oneline
 git status
bf71306 (HEAD -> main) chore: inicializar proyecto y establecer reglas de
privacidad y uso de IA
En la rama main
Archivos sin seguimiento:
 (usa "git add <archivo>..." para incluirlo a lo que será confirmado)
    BITACORA.md
    CLIENTE.md
    DIAGNOSTICO.md
    MEJORA.md
    SALIDA.txt
    TRIAGE.md
    analizador.py
    tests/

no hay nada agregado al commit pero hay archivos sin seguimiento presentes
(usa "git add" para hacerles seguimiento)" y ya alladi el reamde

## ChatGPT — páginas 20–27

¡Muy bien, [NOMBRE_CANDIDATO]! El primer commit se realizó correctamente.

       F0 — Completada
       Preparación del entorno

  Commit                                                                                              bf71306

  Rama                                                                                                    main

  Estado del commit                                                                                   Correcto

Los archivos sin seguimiento no representan un error. Simplemente significa que Git todavía no los está
registrando. Los agregaremos conforme completemos cada fase, para tener un historial de desarrollo auténtico.

1. Una corrección importante en tu README
Revisé el README que adjuntaste. Está bien organizado, tiene una presentación profesional y explica
correctamente los objetivos del proyecto.

Sin embargo, hay un requisito explícito de la empresa:

El README.md debe tener un máximo de 10 líneas.

Tu README actual tiene 175 líneas. Por muy bien presentado que esté, incumple esa restricción. Te recomiendo
reemplazarlo por una versión más corta y en español, para mantener la coherencia con los demás entregables.

   Escritura

   RPA Operations Challenge
   Prueba técnica individual para el cargo de RPA Operations Analyst — DSI Factory.
   Analizador operativo desarrollado en Python 3, sin dependencias externas.

   Ejecución

      Anexos locales: anexos/anexo_a.log, anexos/anexo_b.csv y anexos/anexo_c.txt.
      Ejecutar analizador: python3 analizador.py
      Ejecutar pruebas: python3 -m unittest discover -s tests -v
      Los anexos originales están excluidos del control de versiones.
      Los informes documentan el diagnóstico, triage, comunicación y mejora operativa.
      Proyecto desarrollado con asistencia de IA y validación humana.

Esta versión tiene exactamente 10 líneas. Las rutas y los comandos son los que utilizaremos como convención
durante el desarrollo.

Una vez reemplazado, realiza otro commit:

git add README.md
git commit -m "docs: ajustar README al limite de diez lineas del reto"

No modifiques el commit anterior. La empresa quiere ver cómo trabajaste, incluyendo las correcciones que
realizaste durante el proceso.

2. F1 — Diagnóstico operativo

  Progreso por fases

  12,5%

      F0 — Preparación del entorno

      F1 — Diagnóstico operativo                                                                         Actual

      F2 — Triage y decisión

      F3 — Comunicación con el cliente

      F4 — Código y pruebas

      F5 — Mejora adicional

      F6 — Bitácora

      F7 — Validación y entrega

Tiempo asignado por la empresa: 45 minutos.

En esta fase vamos a investigar qué ocurrió en el sistema. Todavía no vamos a programar el analizador definitivo.

3. Conceptos que debes entender antes de continuar

Concepto      Explicación

Log           Registro cronológico de lo que ocurre en un programa.

OOM           Agotamiento de memoria RAM. El sistema puede terminar un proceso para protegerse.

Worker        Proceso encargado de ejecutar tareas.

RabbitMQ       Sistema que distribuye tareas mediante mensajes y colas.

Consumer       Programa que recibe y procesa mensajes de una cola.

DLQ            Cola donde se almacenan mensajes que no pudieron procesarse correctamente.

Timeout        Tiempo máximo de espera superado.

Causa raíz     Problema que origina un incidente.

El incidente principal

En el anexo A encontramos que el consumo de memoria aumentó progresivamente antes de que el sistema
terminara el proceso del bot.

  Consumo de memoria antes del fallo
  16 GB de RAM disponibles · Horas de Colombia

      21:31:14 — OOM
      16 de octubre de 2026, hora colombiana.
      El sistema termina el proceso Python.

Es importante observar que el log está fechado el 17 de octubre en UTC, pero en Colombia todavía era el 16 de
octubre.

¿Cómo se relacionan los problemas?

                                             Agotamiento de memoria RAM
                                           Causa inmediata comprobada de la caída

                                              Terminación del proceso Python

                                        Intentos de reinicio y errores de conexión

                                          Bot detenido sin completar su trabajo

                                                1.030 mensajes pendientes
                                              Cola de radicación sin consumidores

Tenemos evidencia de esta secuencia temporal, pero no podemos afirmar todavía que el agotamiento de
memoria sea directamente responsable de los errores posteriores de conexión a la base de datos. Eso requiere
comprobaciones adicionales.

4. Preparar los anexos para Codex
Antes de enviarle la siguiente instrucción, debes tener tres copias anonimizadas disponibles.

La estructura que propongo es:

     anexos/

        anexo_a.log

        anexo_b.csv

        anexo_c.txt
  Carpeta ignorada por Git. Solo contiene las copias autorizadas para Codex.

En el anexo A, sustituye localmente los nombres, documentos y diagnósticos de los pacientes por marcadores
como estos:

Antes (ejemplo ficticio):

paciente_id=123456 nombre="PACIENTE EJEMPLO" dx=A00.0

Después:

paciente_id=[OCULTO] nombre="[OCULTO]" dx=[OCULTO]

Conserva las fechas, niveles de log y demás datos operativos necesarios para el análisis. Revisa también los
anexos B y C antes de compartirlos.

Los originales deben permanecer fuera del alcance del agente.

5. Segundo mensaje para Codex
Una vez tengas los anexos anonimizados, envíale el siguiente mensaje.

   Escritura

   Iniciamos la fase F1 — Diagnóstico operativo.

   La fase F0 está completada y registrada en Git. Lee AGENTS.md antes de continuar.

   Objetivo: investigar los incidentes operativos presentes en los tres anexos anonimizados de la carpeta anexos/.

   La situación simulada corresponde al lunes 19 de octubre de 2026 a las 7:30 a. m., hora de Colombia.

   El entregable final de esta fase será DIAGNOSTICO.md, que debe responder:

    1. ¿Qué pasó? Construir una línea de tiempo con horas, convirtiendo UTC a UTC-5 cuando corresponda y respetando
      los cambios de fecha.
    2. ¿Cuál es la causa raíz del incidente principal? Diferenciar causas comprobadas, consecuencias e hipótesis
      pendientes.
    3. ¿Qué hallazgos pertenecen al mismo incidente y cuáles son independientes? Agruparlos y justificarlo.
    4. ¿Qué parece un problema y no lo es? ¿Qué no parece un problema y sí lo es?
    5. Formular y comprobar al menos dos hipótesis utilizando los datos disponibles, incluyendo una sobre la causa raíz.

   Para esta primera tarea de F1:

      Analiza únicamente los anexos anonimizados.
      Identifica los eventos relevantes y su evidencia.
      Calcula las variaciones de rendimiento necesarias.
      Identifica inconsistencias, información faltante y limitaciones de los anexos.
      No inventes relaciones causales ni datos.
      Distingue claramente los hechos comprobados de las hipótesis.
      No presupongas que existe una fuga de memoria.
      No confundas los días sin ejecuciones programadas con fallos.

      No atribuyas una zona horaria al anexo B si no está especificada.

   Puedes utilizar comandos locales de solo lectura y cálculos con Python estándar para comprobar los resultados.

   Por ahora, no escribas DIAGNOSTICO.md ni modifiques ningún archivo. No hagas commits.

   Entrégame un informe preliminar que contenga:

    1. Línea de tiempo.
    2. Causa principal y evidencia.
    3. Incidentes relacionados e independientes.
    4. Falsas alarmas y problemas ocultos.
    5. Hipótesis y procedimientos de comprobación.
    6. Información faltante.
    7. Propuesta de estructura para DIAGNOSTICO.md.

   Explica los resultados de manera que yo pueda comprenderlos y defenderlos durante una entrevista técnica.

   Espera mi revisión y autorización antes de redactar el entregable definitivo.

6. Resultados que vamos a comprobar
Para que puedas evaluar la respuesta de Codex, estos son algunos resultados de referencia que he obtenido de
los anexos.

Hallazgo                                                  Resultado esperado

Primer ERROR en UTC                                       17 oct., 02:31:14

Primer ERROR en Colombia                                  16 oct., 21:31:14

Facturas procesadas                                       812 de 1.842

Facturas restantes del lote                               1.030

Consumidores de radicación                                0

DLQ de facturación electrónica                            3.200 mensajes

Duración inicial de autorizaciones                        22 minutos

Duración final de autorizaciones                          44 minutos

Incremento de duración                                    100%

Kardex durante el fin de semana                           No tenía ejecuciones programadas

No le pases esta tabla a Codex todavía. Nos servirá como referencia independiente para verificar su análisis.

7. Tus tareas actuales

     F0 y comienzo de F1                                                                                      1/7

         Realizar el commit inicial de F0.

         Reducir el README a 10 líneas.

         Realizar el commit de corrección del README.

         Preparar los tres anexos anonimizados.

         Enviar el segundo mensaje a Codex.

         Guardar la sesión de Codex, revisando su privacidad.

         Compartir el informe preliminar de Codex con ChatGPT.

Cuando Codex te entregue su informe preliminar, pásamelo. Vamos a revisar cada conclusión, detectar posibles
errores, comprobar sus cálculos y decidir qué debe quedar finalmente en DIAGNOSTICO.md .

Así también tendremos evidencia real para la bitácora de cómo supervisaste y verificaste el trabajo de la
inteligencia artificial.
