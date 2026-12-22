# Benchmark NLU inicial

[Versión en inglés](01_initial_baseline.md) | [Inicio del proyecto](../../README.es.md) | [Índice de experimentos](README.es.md)

Registro retrospectivo, 17-12-2026. Las métricas proceden del inventario local; las observaciones por caso, de los logs de ejecución y auditoría compartidos previamente, salvo indicación contraria. Véase el [inventario de evidencia](evidence_inventory_2026-12-17.csv). Los CSV originales y el estado del agente no se han inspeccionado de forma independiente durante esta sesión de documentación.

## Objetivo y alcance

School Support Assistant es un agente demostrativo independiente en español para orientación administrativa a familias en un contexto escolar chileno. No es un directorio de producción ni está destinado a manejar datos reales de estudiantes. El benchmark contiene 52 identificadores de prueba, con intents esperados del agente, incluido NO_MATCH. El procedimiento inicial evaluaba en sesiones independientes.

El resultado inicial (06-11-2026) fue **25/52 = 48,08 %**. La exactitud es el número de predicciones correctas dividido por los casos evaluados; no es F1 ni una probabilidad calibrada. Las evaluaciones posteriores usan un plan contextualizado: sus cifras no deben interpretarse como ganancias puras del modelo.

## Desarrollo basado en errores

Se utilizaron análisis por intent, inventarios de frases, confianza, ámbito de rutas y comparación entre ejecuciones. La primera intervención exploratoria agregó Buen día al intent de bienvenida. Los saludos exactos se reconocieron con confianza 1,0; TU001 y TU003 mejoraron en el benchmark posterior, junto con ganancias y pérdidas no relacionadas.

## Evidencia

- `data/evaluation/nlu_test_set.csv`
- `results/nlu_evaluation_results_baseline_2026-11-06.csv`
- `results/nlu_evaluation_results_after_welcome_fix_2026-11-09.csv` y su repetición.
- `src/add_welcome_variant.py`, `src/nlu_runner.py`

El conjunto de prueba se consultó repetidamente durante la mejora. Es un benchmark de desarrollo, no un conjunto independiente reservado.

**Acceso a la evidencia publicada:** [predicciones por caso](../../results/public/nlu_predictions.csv) · [resumen por ejecución](../../results/public/nlu_run_summary.csv) · [guía de evidencias](../../results/public/README.es.md). Las referencias originales a CSV, logs y scripts históricos de los informes identifican artefactos locales; no todos se publican.
