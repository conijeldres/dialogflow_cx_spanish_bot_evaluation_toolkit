# Experimento controlado horario de atención +3

[Versión en inglés](08_attention_schedule_experiment.md) | [Inicio del proyecto](../../README.es.md) | [Índice de experimentos](README.es.md)

Registro retrospectivo, 17-12-2026. Las métricas proceden del inventario local; las observaciones por caso, de los logs de ejecución y auditoría compartidos previamente, salvo indicación contraria. Véase el [inventario de evidencia](evidence_inventory_2026-12-17.csv). Los CSV originales y el estado del agente no se han inspeccionado de forma independiente durante esta sesión de documentación.

## Objetivo e intervención (30-11-2026)

Abordar TU032: ¿Atienden después de almuerzo? Añadir tres frases a Horario de atención: ¿Hay atención durante la mañana?, ¿Reciben apoderados por la tarde?, ¿Puedo hacer una consulta a media tarde? Comparación de cuatro referencias (V1/V4/V5/V6) con cuatro versiones experimentales (V11–V14), benchmark contextualizado de 52 casos y dos ejecuciones por versión.

| Grupo | Aciertos / 208 | Exactitud |
|---|---:|---:|
| Referencia | 128 | 61,54% |
| Candidato | 124 | 59,62% |
| Diferencia | −4 | −1,92 puntos porcentuales |

Las repeticiones de las ocho versiones produjeron predicciones idénticas de intent según validación CSV compartida. TU032 permaneció 0/4. H04 (¿Atienden en la tarde?) mejoró 0/4→4/4; H07 (¿Cuándo atiende la fono?) 3/4→4/4; TU031 descendió 3/4→2/4. Se conservaron 26/27 casos antes siempre correctos.

## Matiz de auditoría estructural

La comparación reportada encontró diferencias en la lista y el conteo de frases de Horario de atención, además de desaparición de un campo auto:true no documentado en las 20 partes de las frases originales tras actualizar. No se puede aislar el efecto de las nuevas frases respecto de este cambio de metadatos y la variabilidad entre entrenamientos. No se promovió al candidato; se restauró el contenido de referencia del borrador y se comprobó.

Evidencia: `results/attention_schedule_cross_version_comparison_2026-11-30.csv`, `results/attention_schedule_controlled_probes_2026-11-30.txt`, `results/attention_schedule_structural_audit_2026-11-30.txt`, `results/nlu_attention_schedule_v{11,12,13,14}_run{1,2}_2026-11-30.csv`; `src/add_attention_schedule_variants.py`, `src/validate_attention_schedule_results.py`. Los hallazgos estructurales y conteos de probes proceden de logs compartidos.

**Acceso a la evidencia publicada:** [predicciones por caso](../../results/public/nlu_predictions.csv) · [resumen por ejecución](../../results/public/nlu_run_summary.csv) · [guía de evidencias](../../results/public/README.es.md). Las referencias originales a CSV, logs y scripts históricos de los informes identifican artefactos locales; no todos se publican. Véase también la [comparación por caso y cohorte](../../results/public/cross_version_case_comparison.csv).
