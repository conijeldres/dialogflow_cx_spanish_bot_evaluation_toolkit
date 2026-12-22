# Control de migración del modelo generativo

[Versión en inglés](09_gemini_migration.md) | [Inicio del proyecto](../../README.es.md) | [Índice de experimentos](README.es.md)

Registro retrospectivo, 17-12-2026. Las métricas proceden del inventario local; las observaciones por caso, de los logs de ejecución y auditoría compartidos previamente, salvo indicación contraria. Véase el [inventario de evidencia](evidence_inventory_2026-12-17.csv). Los CSV originales y el estado del agente no se han inspeccionado de forma independiente durante esta sesión de documentación.

## Contexto (17-12-2026)

La consola mostró un aviso de retiro de Gemini 2.5 y recomendó Gemini 3.1 Flash Lite. La captura previa mostró gemini-2.5-flash en ajustes de Playbook (entrada 8k, salida 512, temperatura 0,9). La configuración NLU del flujo fue auditada previamente como MODEL_TYPE_ADVANCED con umbral 0,30: son ajustes diferentes. Véanse las [notas de publicación de Google Cloud](https://docs.cloud.google.com/dialogflow/docs/release-notes) y [configuración NLU](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3/NluSettings).

## Benchmark antes/después

| Condición | Run 1 | Run 2 |
|---|---:|---:|
| Antes de migración | 35/52 | 35/52 |
| Después de migración (según etiquetas de logs) | 35/52 | 35/52 |

Se compararon los cuatro logs por caso: ninguna diferencia de intent predicho; hubo pequeñas variaciones de confianza. Todos obtuvieron 67,31 %. Single-turn 31/48 y multiturn 4/4. La selección posterior del modelo no se verificó independientemente por segunda vez durante la documentación.

## Conclusión

No se observaron cambios en este benchmark NLU versionado al momento de la comparación. No implica validación de todas las funciones generativas ni evidencia de que se invocó el modelo generativo seleccionado en cada turno. Funciones generativas, latencia, coste y respuesta de fallback requieren pruebas independientes.

Evidencia: `results/nlu_v1_pre_gemini_migration_run{1,2}_2026-12-17.csv`, `results/nlu_v1_post_gemini_migration_run{1,2}_2026-12-17.csv`.

**Acceso a la evidencia publicada:** [predicciones por caso](../../results/public/nlu_predictions.csv) · [resumen por ejecución](../../results/public/nlu_run_summary.csv) · [guía de evidencias](../../results/public/README.es.md). Las referencias originales a CSV, logs y scripts históricos de los informes identifican artefactos locales; no todos se publican.
