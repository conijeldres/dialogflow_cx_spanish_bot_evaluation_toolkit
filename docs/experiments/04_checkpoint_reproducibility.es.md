# Checkpoints, restauración y controles de evaluación

[Versión en inglés](04_checkpoint_reproducibility.md) | [Inicio del proyecto](../../README.es.md) | [Índice de experimentos](README.es.md)

Registro retrospectivo, 17-12-2026. Las métricas proceden del inventario local; las observaciones por caso, de los logs de ejecución y auditoría compartidos previamente, salvo indicación contraria. Véase el [inventario de evidencia](evidence_inventory_2026-12-17.csv). Los CSV originales y el estado del agente no se han inspeccionado de forma independiente durante esta sesión de documentación.

## Motivación

Mejoras focalizadas y pérdidas en intents no intervenidos motivaron respaldos y evaluaciones repetidas. Se guardaron exportaciones binarias con huellas SHA-256: una exportación conserva un artefacto, pero la equivalencia de predicciones se debe comprobar por separado.

| Checkpoint | Resultado histórico | Fecha de exportación | Hallazgo |
|---|---:|---|---|
| Contacto equipo de apoyo | 28/52 (53,85%) | 10-11-2026 | 27/52 al restaurar y entrenar |
| Horario/derivación | 27/52 (51,92%) | 12-11-2026 | Respaldo candidato, no promovido |
| Borrador histórico | 31/52 (59,62%) | 12-11-2026 | Artefacto de referencia conservado |

Evidencia: `nlu_evaluation_results_restored_53_85_2026-11-12.csv` y repetición; `src/backup_agent_checkpoint.py`, `src/backup_agent_checkpoint_59_62.py`, `src/restore_checkpoint_53_85.py`.

## Incidente de selección de versión

V2 y V3 fueron evaluadas inicialmente con runners copiados que aún apuntaban a V1. Cuatro CSV están invalidados para esa finalidad: `nlu_contextualized_v2_run1_2026-11-16.csv`, run2 y los correspondientes V3 run1/run2. El inventario confirma ID de versión 1 en cada archivo. No deben usarse como evidencia de V2 o V3.

Las ejecuciones corregidas apuntaron explícitamente a la versión deseada. El runner general `src/nlu_runner_version_param.py` acepta --version-id, registra el recurso en el CSV original, usa sesiones nuevas y desactiva webhooks. Aquí solo se muestran los IDs locales de versiones. No publicar credenciales ni respaldos binarios sin revisión de privacidad.

## Hallazgo

Igualdad de configuración, igualdad de puntuaciones e igualdad de predicciones son verificaciones diferentes. Restaurar y entrenar no reprodujo necesariamente la puntuación previa. Una versión constituye un control más sólido que reentrenar el borrador repetidamente, pero aun así hay que medir la reproducibilidad.

**Acceso a la evidencia publicada:** [predicciones por caso](../../results/public/nlu_predictions.csv) · [resumen por ejecución](../../results/public/nlu_run_summary.csv) · [guía de evidencias](../../results/public/README.es.md). Las referencias originales a CSV, logs y scripts históricos de los informes identifican artefactos locales; no todos se publican.
