# Repetibilidad y variabilidad entre versiones

[Versión en inglés](06_cross_version_variability.md) | [Inicio del proyecto](../../README.es.md) | [Índice de experimentos](README.es.md)

Registro retrospectivo, 17-12-2026. Las métricas proceden del inventario local; las observaciones por caso, de los logs de ejecución y auditoría compartidos previamente, salvo indicación contraria. Véase el [inventario de evidencia](evidence_inventory_2026-12-17.csv). Los CSV originales y el estado del agente no se han inspeccionado de forma independiente durante esta sesión de documentación.

## Diseño experimental

V1, V4, V5 y V6 son versiones de referencia cuya igualdad de JSON de configuración fue reportada mediante compare_versions. Cada versión fue evaluada dos veces; las predicciones coincidieron en las comparaciones compartidas. V2 y V3 comparten otra configuración (otro profesional +3) y sus resultados corregidos difieren pese a la igualdad de contenido reportada.

| Versión | Grupo | Aciertos / 52 | Exactitud | Prefijo del CSV |
|---|---|---:|---:|---|
| V1 | Referencia | 35/52 | 67.31% | `nlu_contextualized_v1_run…` |
| V2 | Otro profesional +3 | 34/52 | 65.38% | `nlu_contextualized_v2_valid_run…` |
| V3 | Otro profesional +3 | 35/52 | 67.31% | `nlu_contextualized_v3_valid_run…` |
| V4 | Referencia | 29/52 | 55.77% | `nlu_baseline_v4_…` |
| V5 | Referencia | 31/52 | 59.62% | `nlu_baseline_v5_…` |
| V6 | Referencia | 33/52 | 63.46% | `nlu_baseline_v6_…` |
| V7 | Contacto humano +3 | 33/52 | 63.46% | `nlu_contact_person_v7_…` |
| V8 | Contacto humano +3 | 31/52 | 59.62% | `nlu_contact_person_v8_…` |
| V9 | Contacto humano +3 | 31/52 | 59.62% | `nlu_contact_person_v9_…` |
| V10 | Contacto humano +3 | 33/52 | 63.46% | `nlu_contact_person_v10_…` |
| V11 | Horario de atención +3 | 32/52 | 61.54% | `nlu_attention_schedule_v11_…` |
| V12 | Horario de atención +3 | 31/52 | 59.62% | `nlu_attention_schedule_v12_…` |
| V13 | Horario de atención +3 | 29/52 | 55.77% | `nlu_attention_schedule_v13_…` |
| V14 | Horario de atención +3 | 32/52 | 61.54% | `nlu_attention_schedule_v14_…` |

El grupo de referencia totaliza **128/208 = 61,54 %** (una ejecución por versión). Las 208 observaciones corresponden a los mismos 52 casos evaluados en cuatro versiones; no son 208 enunciados independientes. Rango de referencia: 55,77–67,31 %. V2 34/52 y V3 35/52, con ocho cambios de predicción en la comparación corregida (tres mejoras, dos regresiones y tres cambios entre errores en V3).

## Análisis por caso entre versiones

27/52 correctos en todas las referencias; 16/52 incorrectos en todas; 9/52 variables (correctos en 1 a 3 versiones). Prioridades: TU038/039/040 (contacto humano), TU011/012/013 (servicios de apoyo) y TU022/024/025 (documentos requeridos). Casos variables: TU001, TU005, TU031, TU034, TU014, TU027, TU041, TU019, TU050.

## Interpretación

Las diferencias observadas son compatibles con variación de entrenamiento o de servicio, pero no se ha establecido el mecanismo subyacente. Comparar configuración no demuestra igualdad de los parámetros del modelo entrenado. Iguales predicciones entre ejecuciones no implican idénticos valores de confianza.

Evidencia: `results/baseline_cross_version_case_analysis_2026-11-16.csv`; `src/create_baseline_replicates_v4_v6.py`, `src/compare_v2_v3_content.py`, `src/audit_nlu_settings_draft_versions.py`; prefijos CSV en la tabla. No incluir archivos V2/V3 originales invalidados.

**Acceso a la evidencia publicada:** [predicciones por caso](../../results/public/nlu_predictions.csv) · [resumen por ejecución](../../results/public/nlu_run_summary.csv) · [guía de evidencias](../../results/public/README.es.md). Las referencias originales a CSV, logs y scripts históricos de los informes identifican artefactos locales; no todos se publican. Véase también la [comparación por caso y cohorte](../../results/public/cross_version_case_comparison.csv).
