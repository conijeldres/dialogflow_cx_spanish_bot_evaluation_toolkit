# Experimental evaluation — portfolio case study

[Versión en español](README.es.md)

A retrospective case study of Spanish-language NLU evaluation, data quality, conversational scope and regression analysis. This independent demonstration concerns Chilean school administration; no deployment or real-user impact is claimed.

## Selected findings

- Initial single-turn benchmark: 25/52 (48.08%).
- V1 fixed-version contextualized benchmark: 35/52 (67.31%), compared with 31/52 using the original single-turn protocol; the difference is methodological.
- Four reference versions: 128/208 (61.54%); 27 stable-correct, 16 stable-wrong, nine variable cases.
- Contact-person +3: 128/208; attention-schedule +3: 124/208; neither promoted.
- 426 phrases across 36 intents audited; seven duplicate groups; 52 controlled probes.

## Methods and evidence

- [Initial benchmark](01_initial_baseline.md)
- [Exploratory interventions](02_training_phrase_optimization.md)
- [Annotation audits](03_entity_annotation_audit.md)
- [Checkpoints and runner controls](04_checkpoint_reproducibility.md)
- [Contextualized evaluation](05_contextualized_evaluation.md)
- [Cross-version variability](06_cross_version_variability.md)
- [Human contact +3](07_contact_person_experiment.md)
- [Attention schedule +3](08_attention_schedule_experiment.md)
- [Gemini migration control](09_gemini_migration.md)
- [Global duplication audit](10_duplicate_training_phrase_audit.md)
- [Experiment register](experiment_log.md)

[Local CSV evidence inventory](evidence_inventory_2026-12-17.csv).

This package is a draft for review, reconstructed from user-supplied inventory and logs; it includes no raw agent exports or credentials. Recheck original artifacts before publishing. Accuracy is a development benchmark metric, not independent holdout performance.
