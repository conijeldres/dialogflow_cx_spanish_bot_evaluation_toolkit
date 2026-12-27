# Experimental evaluation — portfolio case study

[Versión en español](README.es.md) | [Project home](../../README.md)

A retrospective case study of Spanish-language NLU evaluation, data quality, conversational scope and regression analysis. This independent demonstration concerns Chilean school administration; no deployment or real-user impact is claimed.

## Selected findings

[Results overview and four bilingual figures](results_overview.md) — descriptive visualization of existing evidence, not a new experiment.

- Initial single-turn benchmark: 25/52 (48.08%).
- V1 fixed-version contextualized benchmark: 35/52 (67.31%), compared with 31/52 using the original single-turn protocol; the difference is methodological.
- Four reference versions: 128/208 (61.54%); 27 stable-correct, 16 stable-wrong, nine variable cases.
- Contact-person +3: 128/208; attention-schedule +3: 124/208; neither promoted.
- 426 phrases across 36 intents audited; seven duplicate groups; 52 controlled probes (17 December).
- Documentation boundary diagnostic (22 December): 100 target trials across four reference versions; 12/12 setup turns succeeded, but the tested context corrected none of the 12 target-case/version pairs.
- Documentation boundary −3 (22 December): 136/208 (65.38%), +3.85 percentage points versus reference; TU025 improves from 0/4 to 4/4, TU023 regresses from 4/4 to 0/4. Candidates not promoted.
- Certificate/delivery diagnostic (27 December): 64 trials; TU023 reproduces the regression (4/4 → 0/4), C05 3/4 → 1/4, C06 4/4 in both cohorts. Duplicate and exact controls retain their labels. Do not promote candidates.

- Conversational QA (27 December): 13 scenarios, 27 turns; 25/25 intent and 6/6 page checks, but 8/27 strict turns, 2/13 strict scenarios, 2/8 required human-guidance passes and five critical turns. AI-assisted annotation reviewed and approved by the author.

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
- [11. Documentation intent boundary analysis](11_documentation_intent_boundary_analysis.md)
- [12. Documentation intent boundary refinement](12_documentation_intent_boundary_refinement.md)
- [13. Certificate and document delivery boundary analysis](13_certificate_delivery_boundary_analysis.md)
- [14. Held-out evaluation of V1](14_holdout_evaluation.md)
- [15. Conversational QA of V1](15_conversational_qa.md)
- [Experiment register](experiment_log.md)

## Public evidence

- [Inventory of 70 historical CSVs](evidence_inventory_2026-12-17.csv).
- [Public results and field dictionary](../../results/public/README.md): 65 source files and 3,380 prediction records; five artifacts excluded.
- [Documentation controlled probes (22 December)](../../results/public/documentation_controlled_probes_2026-12-22.csv): 100 target records, separate from the historical 3,380 predictions.
- [Documentation cross-version comparison](../../results/public/documentation_boundary_cross_version_comparison_2026-12-22.csv) (52 rows) and [run validation](../../results/public/documentation_boundary_csv_validation_2026-12-22.csv) (16 rows), separate from the historical inventory.
- [Certificate/delivery controlled probes (27 December)](../../results/public/certificate_delivery_controlled_probes_2026-12-27.csv): 64 diagnostic records, separate from the benchmark.
- [Holdout plan](../../data/evaluation/nlu_holdout_v1_2026-12-27.csv), [predictions](../../results/public/holdout_v1_predictions_2026-12-27.csv) (80 rows) and [validation](../../results/public/holdout_v1_run_validation_2026-12-27.csv) (two rows).
- [Conversational QA plan](../../data/evaluation/conversational_qa_v1_2026-12-27.csv), [rubric](../../data/evaluation/conversational_qa_rubric_2026-12-27.md), [reviewed turn annotations](../../results/public/conversational_qa_v1_annotations_2026-12-27.csv) (27 rows) and [scenario summary](../../results/public/conversational_qa_v1_scenario_summary_2026-12-27.csv) (13 rows).
- [Technical glossary](../glossary.md).

Published case study reconstructed from the inventory and shared execution logs. On 17 December 2026 the local SHA-256 check verified all 70 source hashes and the public export was generated. Reports retain their original limitations: case-level findings derive from execution logs and have not all been independently reaudited. Complete source files, agent exports and credentials are outside this public selection. Historical accuracy measures the development benchmark. Experiment 14 adds a frozen synthetic holdout: 15/40 (37.50%), 10/35 in-domain and 5/5 expected NO_MATCH, with no label changes across two runs. This does not establish real-user performance.
