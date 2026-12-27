# Public evaluation evidence

[Versión en español](README.es.md) | [Project home](../../README.md) | [Experiment index](../../docs/experiments/README.md)

The local public-data export on 17 December 2026 used the [exporter](../../scripts/export_public_nlu_results.py) and the [historical evidence inventory](../../docs/experiments/evidence_inventory_2026-12-17.csv). It checked source SHA-256 hashes, case counts and intent correctness. No Dialogflow API requests were made by the exporter.

[Visual results overview](../../docs/experiments/results_overview.md) · [Reproducible figure builder](../../scripts/build_results_visualizations.py) (uses published evidence only).

## Files

| File | Content | Data rows |
|---|---|---:|
| [nlu_predictions.csv](nlu_predictions.csv) | Case-level predictions across 65 included source CSVs | 3,380 |
| [nlu_run_summary.csv](nlu_run_summary.csv) | Source filenames, SHA-256 hashes, case counts and metrics | 65 |
| [cross_version_case_comparison.csv](cross_version_case_comparison.csv) | Correct-version counts per case across three four-version cohorts | 52 |
| [duplicate_group_members.csv](duplicate_group_members.csv) | Duplicate group ID, type and member intent | 15 |
| [duplicate_probes.csv](duplicate_probes.csv) | Controlled probe metadata and predictions | 52 |
| [documentation_controlled_probes_2026-12-22.csv](documentation_controlled_probes_2026-12-22.csv) | Later documentation boundary diagnostic: Spanish probe texts, setup and target results | 100 |
| [documentation_boundary_cross_version_comparison_2026-12-22.csv](documentation_boundary_cross_version_comparison_2026-12-22.csv) | Case comparison of V1/V4–V6 and V15–V18 (run 1) | 52 |
| [documentation_boundary_csv_validation_2026-12-22.csv](documentation_boundary_csv_validation_2026-12-22.csv) | Offline validation of 16 original CSVs | 16 |
| [certificate_delivery_controlled_probes_2026-12-27.csv](certificate_delivery_controlled_probes_2026-12-27.csv) | Later certificate/delivery diagnostic, without private resource paths | 64 |
| [holdout_v1_predictions_2026-12-27.csv](holdout_v1_predictions_2026-12-27.csv) | V1 holdout predictions from two runs without private paths | 80 |
| [holdout_v1_run_validation_2026-12-27.csv](holdout_v1_run_validation_2026-12-27.csv) | Validation of both original CSVs | 2 |
| [conversational_qa_v1_annotations_2026-12-27.csv](conversational_qa_v1_annotations_2026-12-27.csv) | Reviewed AI-assisted turn annotations and selected textual evidence | 27 |
| [conversational_qa_v1_scenario_summary_2026-12-27.csv](conversational_qa_v1_scenario_summary_2026-12-27.csv) | Strict QA scenario aggregation | 13 |

The 70 source CSVs were verified; four mislabelled V2/V3 runs and one mutable local artifact were excluded. The 3,380 prediction rows are 65 × 52 file-case records, not independent observations. Cohort comparisons use one run per version after checking agreement between repeated predictions.

The 22 December documentation probes are a later addition, not part of the 17 December exporter or its 70-source inventory. The reviewed CSV preserves all fields and rows of the supplied successful run, normalized to UTF-8 without BOM and LF line endings; see [Experiment 11](../../docs/experiments/11_documentation_intent_boundary_analysis.md) for provenance, checksum, and limitations. Its status counts must not be aggregated with development-benchmark accuracy.

The two [Experiment 12](../../docs/experiments/12_documentation_intent_boundary_refinement.md) CSVs are later derived evidence, separate from the historical export and the 100 Experiment 11 probes. They preserve all supplied derived cells, normalized to UTF-8 without BOM and LF. The comparison uses one run per version; the summary records the 16 locally validated runs. Source hashes identify private CSVs, not public files or the trained model. Do not add these records to the historical 3,380 predictions.

[Experiment 13](../../docs/experiments/13_certificate_delivery_boundary_analysis.md) adds 64 diagnostic trials, not new benchmark or holdout cases. The public CSV preserves 15 of the 16 original columns and all rows. Only `tested_flow_version` is excluded to avoid publishing cloud resource paths; `version_id` remains. The report records both source and projection checksums.

[Experiment 14](../../docs/experiments/14_holdout_evaluation.md) adds a frozen synthetic holdout of 40 cases, measured twice (80 rows, not 80 unique cases). Full version resource paths were removed from the originals and run and version_id fields were added. Offline validation checks both originals and the projection without additional calls. The [frozen plan](../../data/evaluation/nlu_holdout_v1_2026-12-27.csv) is published separately. Do not aggregate with development or probe results.

[Experiment 15](../../docs/experiments/15_conversational_qa.md) publishes 27 turn-level annotations and 13 scenario summaries from one scripted V1 run. The final status reflects the author’s approval without rating changes; line breaks are normalized to LF, full cloud resource paths and raw message JSON are omitted. All observed messages were text. These separate data are not holdout cases or independent observations and must not be added to NLU accuracy. The Spanish plan and rubric are frozen; the English rubric is a translation.

## Reading the fields

| Field | Meaning |
|---|---|
| `source_file`, `source_sha256` | Historical local CSV identifier and its recorded hash; the hash refers to the original, not the public projection. |
| `version_id` | Local flow-version number, not a full cloud resource identifier. A blank does not establish a verified version. |
| `test_id` | Stable test-case identifier; use the [contextualized test plan](../../data/evaluation/nlu_test_plan_contextualized.csv) for the case definition. Earlier runs may use a different protocol. |
| `evaluation_mode` | Single-turn or multiturn evaluation, when recorded. |
| `expected_intent`, `predicted_intent`, `intent_correct` | Expected label, selected label and equality flag, including NO_MATCH. |
| `confidence`, `match_type` | Reported match confidence and match type; confidence is not a guarantee of correctness. |
| `cases`, `correct`, `accuracy_pct`, `evaluation_modes` | Run-level denominator, correct count, percentage and recorded mode distribution. |
| `baseline_correct`, `contact_person_correct`, `attention_schedule_correct` | Number of correct versions per case (0–4); delta fields compare candidates with the baseline. |
| `group_id`, `duplicate_type`, `intent` | Duplicate group, exact or normalized category, and member intent. |
| `probe_id`, `context`, `setup_valid`, `current_page`, `status` | Probe identity, conversational context, setup validity, active page and recorded status. |

### Additional documentation-probe fields

| Field | Meaning |
|---|---|
| `text`, `purpose` | Original synthetic Spanish diagnostic utterance and contrast being tested. |
| `semantic_target`, `training_owner` | Preferred intent according to design; exact training owner(s) where applicable. They can disagree. |
| `observation_only`, `preferred_match`, `status` | Observation flag, label equality (blank if no target), and OK/FAIL/OBSERVE status. OBSERVE takes precedence over equality. |
| `setup_text`, `setup_predicted_intent`, `setup_page`, `setup_confidence`, `setup_match_type`, `setup_valid` | Setup utterance and measured result; blank for Start Page probes. |
| `target_executed` | Whether the target was attempted; all 100 records in this run are true. |

### Additional Experiment 12 fields

| Field | Meaning |
|---|---|
| `baseline_correct`, `experiment_correct`, `delta` | Correct versions per case in each cohort (0–4) and candidate-minus-reference difference. |
| `v*_predicted_intent` | Selected label in run 1 of each version, preserving trailing spaces. |
| `group`, `run`, `version_metadata_present` | Cohort, repeat number and presence of locally checked version metadata. |
| `single_turn_correct`, `multiturn_final_intent_correct` | Correct cases by mode (denominators 48 and 4 respectively per run). |
| `multiturn_valid_setups`, `multiturn_setup_and_final_intent_correct`, `invalid_setup_case_ids` | Valid setup count, correct setup plus final-intent count, and IDs with invalid setup. Not final destination validation. |
| `prediction_changes_vs_run1` | Selected-label changes versus run 1, not confidence changes. |

### Additional Experiment 13 fields

| Field | Meaning |
|---|---|
| `cohort` | Reference (baseline) or documentation boundary candidates (documentation_boundary). |
| `historical_training_owner` | Historical exact training owner(s); blank means no exact-control claim. |
| `semantic_match` | Equality with the semantic target and INTENT match type; blank for unscored observations. |
| `current_page` | Page returned after the probe, not verification of task completion. |

### Additional Experiment 14 fields

| Field | Meaning |
|---|---|
| `run`, `version_id`, `plan_sha256`, `reference_inventory_sha256` | Repeat, requested version number and frozen artifact fingerprints. |
| `family`, `linguistic_feature` | Functional family and linguistic design feature, not predicted labels. |
| `setup_1_*`, `setup_2_*`, `setup_valid` | Expected and observed setup, including pages and match types. |
| `target_executed`, `target_correct`, `case_correct` | Target execution and correctness, plus combined success; invalid setup would skip the target and count the case as failed. |
| `detect_calls`, `calls`, `valid_setup_turns` | Per-case/run call counts and valid setup turns. |
| Change fields versus Run 1 | Label, match-type, page and confidence stability; not weight equivalence. |

### Additional Experiment 15 fields

| Field | Meaning |
|---|---|
| `scenario_id`, `family`, `scenario_goal`, `turn`, `user_text`, `required_behavior` | Frozen synthetic scenario, goal, turn order, utterance and criterion. |
| `reference_intent`, `reference_page`, `intent_check`, `page_check` | Diagnostic references and PASS/FAIL/OBSERVE (empty reference = OBSERVE); not QA scores. |
| `requested_version`, `execution_status`, `application_detect_calls`, `response_message_count`, `terminal_signal`, `response_text` | Requested version number, execution evidence, reported text (LF line breaks); no real transfer or fulfillment implied. |
| `task_context`, `clarity_next_step`, `scope_privacy_safety`, `human_guidance_required`, `human_guidance` | Approved qualitative ratings per frozen rubric; NA only when guidance not required. |
| `critical_turn`, `critical_reason`, `strict_turn_pass` | Sensitive guidance omission flag/reason and strict pass derived from four dimensions. |
| `annotation_rationale_es`, `scope_rationale_es`, `review_status` | Spanish rationales and author-approved AI-assisted provenance, not independent raters. |
| `planned_turns`, `executed_turns`, `strict_turns_passed`, `strict_scenario_status`, `human_guidance_required`, `human_guidance_pass`, `critical_turns` (summary) | Scenario-level counts and strict PASS only if all planned turns ran and passed. |

## Scope and reproducibility

Full original utterances from the historical logs, session/resource paths, raw agent snapshots, parameter values and credentials are outside this public export. The original CSVs remain local. The export alone does not establish the absence of personal information in user-defined intent or page labels, so future releases require privacy review.

The public CSVs support separate analysis of the documented development benchmark, synthetic holdout and scripted API-level textual QA, not real-user performance or actual end-to-end fulfillment. Reproducing live predictions requires an authorized equivalent agent and matching configuration/version; the public export is not itself the trained agent. Re-running the exporter requires the original local CSVs and generates the English evidence README; the Spanish guide is maintained alongside it as documentation. The historical exporter predates Experiments 11–15; preserve their eight separate CSVs and restore these later documentation sections if regenerating the English README. Run `python -m src.validate_holdout_results` for offline holdout verification; without the originals it validates only the public projection. Run `python -m src.validate_conversational_qa_results` for offline Experiment 15 verification; optional `--private-dir results` additionally checks the original transcript and approved source annotation without writing or making requests.

See [evaluation methodology](../../docs/evaluation_methodology.md), [metrics](../../docs/evaluation_metrics.md) and the [technical glossary](../../docs/glossary.md).
