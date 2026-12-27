# Evaluación experimental — caso de estudio de portafolio

[Versión en inglés](README.md) | [Inicio del proyecto](../../README.es.md)

Caso de estudio retrospectivo de evaluación NLU en español, calidad de datos, ámbito conversacional y regresiones. Demostración independiente en administración escolar chilena; no se afirma despliegue ni impacto en usuarios reales.

## Hallazgos seleccionados

[Síntesis de resultados y cuatro gráficos bilingües](results_overview.es.md) — visualización descriptiva de la evidencia existente, no un experimento nuevo.

- Benchmark single-turn inicial: 25/52 (48,08 %).
- V1 contextualizado: 35/52 (67,31 %), frente a 31/52 bajo protocolo single-turn original; la diferencia es metodológica.
- Cuatro versiones de referencia: 128/208 (61,54 %); 27 siempre correctos, 16 siempre incorrectos, nueve variables.
- Contacto humano +3: 128/208; horario de atención +3: 124/208; ninguno promovido.
- 426 frases en 36 intents auditados; siete grupos duplicados; 52 pruebas controladas (17 de diciembre).
- Diagnóstico de fronteras de documentación (22 de diciembre): 100 pruebas objetivo en cuatro versiones de referencia; 12/12 turnos de preparación correctos, pero el contexto probado no corrigió ninguna de las 12 combinaciones caso objetivo/versión.
- Refinamiento documental −3 (22 de diciembre): 136/208 (65,38 %), +3,85 puntos porcentuales frente a referencia; TU025 mejora de 0/4 a 4/4, TU023 regresa de 4/4 a 0/4. Candidatas no promovidas.
- Diagnóstico entrega/certificados (27 de diciembre): 64 pruebas; TU023 reproduce la regresión (4/4 → 0/4), C05 3/4 → 1/4, C06 4/4 en ambas cohortes. Duplicado y controles exactos conservan sus etiquetas. No promover candidatas.

- Conversational QA (27 de diciembre): 13 escenarios, 27 turnos; 25/25 controles de intent y 6/6 de página, pero 8/27 turnos estrictos, 2/13 escenarios estrictos, 2/8 orientaciones humanas requeridas aprobadas y cinco turnos críticos. Anotación asistida por IA revisada y aprobada por la autora.

## Métodos y evidencia

- [Benchmark inicial](01_initial_baseline.es.md)
- [Intervenciones exploratorias](02_training_phrase_optimization.es.md)
- [Auditorías de anotaciones](03_entity_annotation_audit.es.md)
- [Checkpoints y controles del runner](04_checkpoint_reproducibility.es.md)
- [Evaluación contextualizada](05_contextualized_evaluation.es.md)
- [Variabilidad entre versiones](06_cross_version_variability.es.md)
- [Contacto humano +3](07_contact_person_experiment.es.md)
- [Horario de atención +3](08_attention_schedule_experiment.es.md)
- [Control de migración Gemini](09_gemini_migration.es.md)
- [Auditoría global de duplicados](10_duplicate_training_phrase_audit.es.md)
- [11. Análisis de fronteras entre intents de documentación](11_documentation_intent_boundary_analysis.es.md)
- [12. Refinamiento de fronteras entre intents de documentación](12_documentation_intent_boundary_refinement.es.md)
- [13. Análisis de fronteras entre entrega de documentos y certificados](13_certificate_delivery_boundary_analysis.es.md)
- [14. Evaluación reservada de V1](14_holdout_evaluation.es.md)
- [15. Conversational QA de V1](15_conversational_qa.es.md)
- [Registro experimental](experiment_log.es.md)

## Evidencias públicas

- [Inventario de los 70 CSV históricos](evidence_inventory_2026-12-17.csv).
- [Resultados públicos y diccionario de campos](../../results/public/README.es.md): 65 archivos fuente y 3.380 registros de predicción; cinco artefactos excluidos.
- [Pruebas controladas de documentación (22 de diciembre)](../../results/public/documentation_controlled_probes_2026-12-22.csv): 100 registros objetivo, separados de las 3.380 predicciones históricas.
- [Comparación documental entre versiones](../../results/public/documentation_boundary_cross_version_comparison_2026-12-22.csv) (52 filas) y [validación por ejecución](../../results/public/documentation_boundary_csv_validation_2026-12-22.csv) (16 filas), separadas del inventario histórico.
- [Pruebas controladas de entrega y certificados (27 de diciembre)](../../results/public/certificate_delivery_controlled_probes_2026-12-27.csv): 64 registros diagnósticos, separados del benchmark.
- [Plan holdout](../../data/evaluation/nlu_holdout_v1_2026-12-27.csv), [predicciones](../../results/public/holdout_v1_predictions_2026-12-27.csv) (80 filas) y [validación](../../results/public/holdout_v1_run_validation_2026-12-27.csv) (dos filas).
- [Plan de QA conversacional](../../data/evaluation/conversational_qa_v1_2026-12-27.csv), [rúbrica](../../data/evaluation/conversational_qa_rubric_2026-12-27.es.md), [anotación revisada por turno](../../results/public/conversational_qa_v1_annotations_2026-12-27.csv) (27 filas) y [resumen de escenarios](../../results/public/conversational_qa_v1_scenario_summary_2026-12-27.csv) (13 filas).
- [Glosario técnico](../glossary.es.md).

Caso de estudio publicado a partir del inventario y los logs compartidos. El 17 de diciembre de 2026 se verificaron localmente las 70 huellas SHA-256 y se generó la exportación pública. Los informes conservan sus limitaciones originales: los hallazgos por caso proceden de los registros de ejecución y no todos se han auditado nuevamente de forma independiente. Los archivos fuente completos, exportaciones del agente y credenciales no forman parte de esta selección pública. Las cifras históricas corresponden al benchmark de desarrollo. El experimento 14 añade un holdout sintético congelado: 15/40 (37,50 %), 10/35 dentro del dominio y 5/5 NO_MATCH esperados, sin cambios de etiqueta entre dos ejecuciones. No equivale a rendimiento en usuarios reales.
