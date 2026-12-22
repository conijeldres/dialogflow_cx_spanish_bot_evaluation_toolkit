# Evaluación contextualizada single-turn y multiturn

[Versión en inglés](05_contextualized_evaluation.md) | [Inicio del proyecto](../../README.es.md) | [Índice de experimentos](README.es.md)

Registro retrospectivo, 17-12-2026. Las métricas proceden del inventario local; las observaciones por caso, de los logs de ejecución y auditoría compartidos previamente, salvo indicación contraria. Véase el [inventario de evidencia](evidence_inventory_2026-12-17.csv). Los CSV originales y el estado del agente no se han inspeccionado de forma independiente durante esta sesión de documentación.

## Corrección metodológica

El protocolo original single-turn reportaba cuatro casos de entrevista específicos de página como errores cuando la ruta pertinente no estaba activa. El inventario de rutas identificó Entrevistas como entrada a Seleccionar profesional entrevista, página donde se definían los intents de cada profesional.

El plan español actualizado mantiene 52 casos: 48 single-turn y 4 multiturn (TU014, TU015, TU017, TU021). Cada caso multiturn comienza con Quiero solicitar una entrevista y continúa con el enunciado original en la misma sesión. Cada prueba usa su propia sesión. El runner parametrizado usa la versión especificada y desactiva webhooks.

| Protocolo | Aciertos | Exactitud |
|---|---:|---:|
| V1 single-turn original | 31/52 | 59,62% |
| V1 contextualizado | 35/52 | 67,31% |
| Single-turn contextualizado | 31/48 | 64,58% |
| Multiturn contextualizado | 4/4 | 100% |

Los cuatro aciertos adicionales corresponden a los cuatro casos contextualizados. Es una **corrección del protocolo**, no una mejora demostrada del entrenamiento. Las pruebas psicopedagógicas verificaron páginas de entrada y destino; el resumen multiturn extendido compartido reportó 40/40 aciertos.

## Limitaciones

La métrica intent_correct del runner compara el intent final predicho con expected_agent_intent. Registra intent y página de preparación, pero no exige que la preparación ni la página de destino sean correctas para calcular su métrica; el probe posterior de duplicados sí valida la preparación. El QA conversacional de extremo a extremo constituye una evaluación distinta. No se debe describir 4/4 como éxito conversacional general.

## Reproducción

```powershell
.\.venv\Scripts\python.exe -m src.nlu_runner_version_param --version-id 1 --output results\nlu_v1_reproduction.csv
```

Entrada: `data/evaluation/nlu_test_plan_contextualized.csv`; evidencia: `nlu_evaluation_results_version_1_run1_2026-11-13.csv`, `nlu_contextual_version1_run1_2026-11-13.csv`, `nlu_contextualized_v1_run1_2026-11-16.csv` y repeticiones. Los antiguos CSV contextualizados usan test_mode en lugar de evaluation_mode; el inventario no calcula modos con ese esquema. Scripts: `src/build_contextualized_test_plan.py`, `src/test_psychoped_multiturn_v1.py`, `src/validate_page_only_multiturn_v1.py`.

**Acceso a la evidencia publicada:** [predicciones por caso](../../results/public/nlu_predictions.csv) · [resumen por ejecución](../../results/public/nlu_run_summary.csv) · [guía de evidencias](../../results/public/README.es.md). Las referencias originales a CSV, logs y scripts históricos de los informes identifican artefactos locales; no todos se publican. Plan utilizado: [52 casos contextualizados](../../data/evaluation/nlu_test_plan_contextualized.csv).
