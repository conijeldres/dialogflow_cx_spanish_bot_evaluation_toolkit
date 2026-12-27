# Experiment register and evidence status

[Versión en español](experiment_log.es.md) | [Project home](../../README.md) | [Experiment index](README.md)

Retrospective record, 2026-12-17. Metrics come from the local inventory; case-level observations come from previously shared run and audit logs, unless otherwise indicated. See [evidence inventory](evidence_inventory_2026-12-17.csv). Raw CSVs and agent state have not been independently inspected in this documentation session.

## Scope and measurement rules

This retrospective register separates exploratory draft changes, protocol changes, version candidates, and read-only controls. Every inventory row refers to a 52-case CSV; 70 files = 3,640 file-case rows, not unique observations. The local inventory recalculates final-intent accuracy from expected_agent_intent and predicted_intent. All 70 reported/recalculated correct counts agree. Four invalid version claims are flagged plus one mutable local artifact. Remaining 65 are not automatically independently validated. The inventory is an indirect record of local source CSVs; original files remain in the repository workspace. SHA-256 fingerprints are recorded, but have not been recomputed here against original raw CSVs. Two files share a hash; equal hashes are not proof of independent trials.

## Exploratory chronology

| Date | State / intervention | Accuracy | CSV prefix |
|---|---|---:|---|
| 2026-11-06 | Initial benchmark | 25/52 (48.08%) | `nlu_evaluation_results_baseline_…` |
| 2026-11-09 | Welcome phrase addition | 26/52 (50.00%) | `nlu_evaluation_results_after_welcome_fix_…` |
| 2026-11-10 | Support contact candidate | 28/52 (53.85%) | `nlu_evaluation_results_contact_support_…` |
| 2026-11-12 | Schedule + referral variants | 27/52 (51.92%) | `nlu_evaluation_results_after_tu031_tu034_…` |
| 2026-11-12 | Restore historical 53.85% checkpoint | 27/52 (51.92%) | `nlu_evaluation_results_restored_53_85_…` |
| 2026-11-12 | Support services additions | 27/52 (51.92%) | `nlu_evaluation_results_after_support_services_…` |
| 2026-11-12 | Human contact additions | 31/52 (59.62%) | `nlu_evaluation_results_after_human_contact_run…` |
| 2026-11-13 | Human contact round 2 | 29/52 (55.77%) | `nlu_evaluation_results_after_human_contact_round2_…` |
| 2026-11-13 | Round 2 rollback | 29/52 (55.77%) | `nlu_evaluation_results_after_round2_rollback_…` |
| 2026-11-13 | Late-arrival variants | 27/52 (51.92%) | `nlu_evaluation_results_after_late_variants_…` |
| 2026-11-13 | Late-arrival rollback | 27/52 (51.92%) | `nlu_evaluation_results_after_justify_rollback_…` |
| 2026-11-13 | Created flow version 1 (single-turn protocol) | 31/52 (59.62%) | `nlu_evaluation_results_version_1_…` |

## Contextualized drafts

| Date | State / intervention | Accuracy | CSV prefix |
|---|---|---:|---|
| 2026-11-16 | Draft: other professional +3 | 36/52 (69.23%) | `nlu_contextualized_draft_contact_other_…` |
| 2026-11-16 | Draft retraining control | 36/52 (69.23%) | `nlu_contextualized_draft_retrain_…` |
| 2026-11-16 | Draft: annotations removed | 32/52 (61.54%) | `nlu_contextualized_draft_clean_annotations_…` |
| 2026-11-16 | Draft restored from V3 | 30/52 (57.69%) | `nlu_contextualized_draft_restored_v3_…` |

## Actual tested versions

| Version | Group | Correct / 52 | Accuracy | CSV prefix |
|---|---|---:|---:|---|
| V1 | Baseline | 35/52 | 67.31% | `nlu_contextualized_v1_run…` |
| V2 | Other professional +3 | 34/52 | 65.38% | `nlu_contextualized_v2_valid_run…` |
| V3 | Other professional +3 | 35/52 | 67.31% | `nlu_contextualized_v3_valid_run…` |
| V4 | Baseline | 29/52 | 55.77% | `nlu_baseline_v4_…` |
| V5 | Baseline | 31/52 | 59.62% | `nlu_baseline_v5_…` |
| V6 | Baseline | 33/52 | 63.46% | `nlu_baseline_v6_…` |
| V7 | Human contact +3 | 33/52 | 63.46% | `nlu_contact_person_v7_…` |
| V8 | Human contact +3 | 31/52 | 59.62% | `nlu_contact_person_v8_…` |
| V9 | Human contact +3 | 31/52 | 59.62% | `nlu_contact_person_v9_…` |
| V10 | Human contact +3 | 33/52 | 63.46% | `nlu_contact_person_v10_…` |
| V11 | Attention schedule +3 | 32/52 | 61.54% | `nlu_attention_schedule_v11_…` |
| V12 | Attention schedule +3 | 31/52 | 59.62% | `nlu_attention_schedule_v12_…` |
| V13 | Attention schedule +3 | 29/52 | 55.77% | `nlu_attention_schedule_v13_…` |
| V14 | Attention schedule +3 | 32/52 | 61.54% | `nlu_attention_schedule_v14_…` |
| V15 | Documentation boundary −3 | 35/52 | 67.31% | `nlu_documentation_boundary_v15_…` |
| V16 | Documentation boundary −3 | 34/52 | 65.38% | `nlu_documentation_boundary_v16_…` |
| V17 | Documentation boundary −3 | 33/52 | 63.46% | `nlu_documentation_boundary_v17_…` |
| V18 | Documentation boundary −3 | 34/52 | 65.38% | `nlu_documentation_boundary_v18_…` |

## Read-only diagnostics

| Date | Diagnostic | Result | Decision |
|---|---|---|---|
| 2026-11-16 | Correct version routing | Four files actually evaluated V1 | Supersede mislabelled V2/V3 |
| 2026-11-16 | Baseline cross-version case analysis | 27 stable correct / 16 stable wrong / 9 variable | Target persistent failures; use replicated comparisons |
| 2026-11-30 | Schedule probes and structural comparison | TU032 0/4; candidate 124/208 | Do not promote |
| 2026-12-17 | Generative configuration migration control | All 4 runs 35/52; no observed intent changes in logs | No change in NLU benchmark observed |
| 2026-12-17 | Global phrase duplication and scope | 7 groups; 9 pair comparisons share scope | Separate contextual from global duplicates |
| 2026-12-17 | Duplicate probes | 13 conditions, 52 target trials, no setup failure | Preserve contextual groups; inspect documentation boundary |
| 2026-12-22 | [Documentation intent boundary analysis](11_documentation_intent_boundary_analysis.md) | 100 target trials; 12/12 setup valid; all three benchmark cases 0/4 both with and without tested context | Preserve baseline; propose isolated boundary refinement |
| 2026-12-27 | [Certificate/delivery diagnostic](13_certificate_delivery_boundary_analysis.md) | 64 trials; TU023 4/4 → 0/4; C05 3/4 → 1/4; C06 4/4 in both cohorts | Close exploratory optimization; retain V1 and do not promote candidates |

## Later replicated intervention (22 December)

[Experiment 12](12_documentation_intent_boundary_refinement.md): three phrases removed from Documentación (25 → 22), with observed loss of 34 `auto` attributes and updated derived count. V15–V18 share the approved observed configuration. Offline validation of 16 reference/candidate runs: 0/416 selected-intent changes across repeats, 32/32 valid setups per cohort. One run per version: 128/208 → 136/208 (+3.85 percentage points), TU025 0/4 → 4/4, TU023 4/4 → 0/4. Preserved 23/27 reference always-correct cases. Do not promote; V1 remains the reference. The [case CSV](../../results/public/documentation_boundary_cross_version_comparison_2026-12-22.csv) and [validation summary](../../results/public/documentation_boundary_csv_validation_2026-12-22.csv) extend public evidence without changing the 17 December inventory.

## Held-out evaluation (27 December)

[Experiment 14](14_holdout_evaluation.md): frozen V1, 40 new synthetic cases (35 in-domain and five expected NO_MATCH), two runs of 47 calls each. Both: 15/40 (37.50%); 10/35 in-domain, 5/5 expected NO_MATCH and 7/7 valid setup turns. 22 unexpected NO_MATCH cases and three intent confusions. 0/40 label changes; one confidence value changes. Both original CSVs were validated offline and [80 separate records](../../results/public/holdout_v1_predictions_2026-12-27.csv) and [two validation rows](../../results/public/holdout_v1_run_validation_2026-12-27.csv) were published. No holdout changes or retraining.

## Conversational QA (27 December)

[Experiment 15](15_conversational_qa.md): one V1 scripted API execution, 13 scenarios, 27/27 turns, 27 calls, no terminal skips. Reference intent 25/25 and page 6/6; author-approved AI-assisted annotation: 8/27 strict turns (29.63%), 2/13 strict scenarios (15.38%), 2/8 required human-guidance turns (25.00%); five critical turns in four scenarios, all absent guidance in sensitive contexts, not observed real harm. Both private sources and the public projection were verified offline. [Reviewed turns](../../results/public/conversational_qa_v1_annotations_2026-12-27.csv) and [scenario summary](../../results/public/conversational_qa_v1_scenario_summary_2026-12-27.csv) remain separate from NLU measures. Preserve V1 and the holdout. No model modifications or extra calls for documentation.

## Next stage / limitations

[Experiment 13](13_certificate_delivery_boundary_analysis.md) recommends ending exploratory NLU optimization, retaining the candidates and selecting V1 for independent evaluation before observing holdout results. The [public CSV](../../results/public/certificate_delivery_controlled_probes_2026-12-27.csv) adds 64 records outside the historical inventory; publication analysis made no additional API calls. No production performance is claimed.



The 22 December diagnostic is a later, read-only extension to the 17 December historical register. Its supplied CSV and audit log were inspected; the 100 target records are available in the [separate public evidence file](../../results/public/documentation_controlled_probes_2026-12-22.csv), not counted in the historical inventory. No further model optimization was performed in this documentation exercise. Exclude superseded files from version comparison tables, distinguish control and candidate versions, retain unsuccessful experiments, and keep the Experiment 14 holdout untouched without claiming population generalization. Experiment 15 evaluates textual response quality and reported pages, separately from intent accuracy. Actual fulfillment, integrations, UI and entity/parameter extraction remain untested. Review and redact artifacts, cloud project IDs, credentials, backups, and any personal data before publishing. Re-check the source CSVs and logs before publishing case-level claims not independently validated here.

**Published evidence:** [case-level predictions](../../results/public/nlu_predictions.csv) · [run summaries](../../results/public/nlu_run_summary.csv) · [evidence guide](../../results/public/README.md). Original references to historical CSVs, logs and scripts in the reports identify local artifacts; not all are published. 17 December verification: the local check matched 70/70 source hashes; the exporter checked case and correctness counts and excluded the five flagged artifacts. This was not an agent reevaluation.
