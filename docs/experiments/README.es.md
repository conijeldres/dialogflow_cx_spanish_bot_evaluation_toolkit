# Evaluación experimental — caso de estudio de portafolio

[English version](README.md)

Caso de estudio retrospectivo de evaluación NLU en español, calidad de datos, ámbito conversacional y regresiones. Demostración independiente en administración escolar chilena; no se afirma despliegue ni impacto en usuarios reales.

## Hallazgos seleccionados

- Benchmark single-turn inicial: 25/52 (48,08 %).
- V1 contextualizado: 35/52 (67,31 %), frente a 31/52 bajo protocolo single-turn original; la diferencia es metodológica.
- Cuatro versiones de referencia: 128/208 (61,54 %); 27 siempre correctos, 16 siempre incorrectos, nueve variables.
- Contacto humano +3: 128/208; horario de atención +3: 124/208; ninguno promovido.
- 426 frases en 36 intents auditados; siete grupos duplicados; 52 pruebas controladas.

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
- [Registro experimental](experiment_log.es.md)

[Inventario local de CSV](evidence_inventory_2026-12-17.csv).

Paquete preliminar para revisión, reconstruido desde inventario y logs compartidos; no incluye exportaciones brutas ni credenciales. Contrastar artefactos originales antes de publicar. La exactitud corresponde al benchmark de desarrollo, no a rendimiento en holdout independiente.
