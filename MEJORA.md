# Mejora preventiva — Riesgo de agotamiento de memoria

## Problema y justificación
El bot de radicación EPS sufrió una terminación por agotamiento de memoria.
Me enfoqué en este riesgo porque el Anexo A muestra señales previas al OOM y permite calcular cuánto tiempo había para investigar y escalar el incidente P1.\
La Parte 4 ya detecta colas sin consumidores. Sin embargo, una sola captura no permite saber cuánto tiempo llevan en ese estado.

## Mejora implementada
Amplié el analizador para detectar y clasificar las mediciones de memoria.
Definí tres niveles: normal (<85 %), advertencia (85–94 %) y crítico (≥95 %).
El programa identifica el OOM explícito y calcula la anticipación de las alertas observadas.

## Resultados y verificación
- Primera advertencia (91 %): 17 minutos y 6 segundos antes del OOM.
- Primera alerta crítica (96 %): 8 minutos y 34 segundos antes del OOM.
- Consumo máximo observado: 99 %.
Comprobé los resultados con pruebas automatizadas y cálculos independientes hechos sobre el anexo anonimizado.

## Limitaciones
El análisis es retrospectivo; requiere integración con monitoreo en tiempo real y validación operativa de los umbrales. No garantiza que el incidente pudiera evitarse.