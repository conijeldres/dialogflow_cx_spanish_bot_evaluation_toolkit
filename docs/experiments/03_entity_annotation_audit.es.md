# Auditoría de anotaciones de entidades

[Versión en inglés](03_entity_annotation_audit.md) | [Inicio del proyecto](../../README.es.md) | [Índice de experimentos](README.es.md)

Registro retrospectivo, 17-12-2026. Las métricas proceden del inventario local; las observaciones por caso, de los logs de ejecución y auditoría compartidos previamente, salvo indicación contraria. Véase el [inventario de evidencia](evidence_inventory_2026-12-17.csv). Los CSV originales y el estado del agente no se han inspeccionado de forma independiente durante esta sesión de documentación.

## Casos observados

- Contacto equipo de apoyo: 10 frases, 2 parámetros y 4 partes anotadas; PIE fue anotado como currency-name y un como number. Tras la limpieza: 10 frases, cero parámetros y cero anotaciones.
- Derivación interna: 10 frases, 5 parámetros y 11 partes anotadas; PIE como currency-name, se como geo-city, profesionales como location y una como date-time. Tras la limpieza: 10 frases, cero parámetros y cero anotaciones.
- Contacto otro profesional: 3 parámetros (number, geo-city, location), 5 partes anotadas; el psicólogo como location, no/No como number y para como geo-city. La auditoría de uso no encontró referencias textuales en el flujo inspeccionado. La ruta usaba texto estático, no webhook. En el experimento posterior se eliminaron cinco anotaciones y se conservaron los parámetros.

## Resultados del experimento posterior de borrador

| Fecha | Estado / intervención | Exactitud | Prefijo del CSV |
|---|---|---:|---|
| 2026-11-16 | Borrador: otro profesional +3 | 36/52 (69.23%) | `nlu_contextualized_draft_contact_other_…` |
| 2026-11-16 | Control de reentrenamiento del borrador | 36/52 (69.23%) | `nlu_contextualized_draft_retrain_…` |
| 2026-11-16 | Borrador: anotaciones eliminadas | 32/52 (61.54%) | `nlu_contextualized_draft_clean_annotations_…` |
| 2026-11-16 | Borrador restaurado desde V3 | 30/52 (57.69%) | `nlu_contextualized_draft_restored_v3_…` |


El borrador previo a la limpieza obtuvo 36/52; después obtuvo 32/52 (un acierto ganado y cinco perdidos). Restaurar V3 y entrenar produjo 30/52 pese a la igualdad de contenido reportada. Los resultados no aíslan efectos causales de anotaciones incorrectas frente a la variabilidad de entrenamiento. Eliminar anotaciones aparentemente inválidas no garantiza una mejora.

## Evidencia

`results/intent_parameter_annotations.csv`; `src/parameter_audit.py`, `src/parameter_usage_audit.py`, `src/audit_contact_other_professional_parameters.py`, `src/audit_contact_other_professional_usage_final.py`, `src/clean_contact_other_professional_annotations.py`; CSV de borrador anteriores. Las anotaciones concretas proceden de los logs compartidos.

**Acceso a la evidencia publicada:** [predicciones por caso](../../results/public/nlu_predictions.csv) · [resumen por ejecución](../../results/public/nlu_run_summary.csv) · [guía de evidencias](../../results/public/README.es.md). Las referencias originales a CSV, logs y scripts históricos de los informes identifican artefactos locales; no todos se publican.
