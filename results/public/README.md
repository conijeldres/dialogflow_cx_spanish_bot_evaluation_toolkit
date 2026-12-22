# Public evaluation evidence

[Versión en español](README.es.md) | [Project home](../../README.md) | [Experiment index](../../docs/experiments/README.md)

The local public-data export on 17 December 2026 used the [exporter](../../scripts/export_public_nlu_results.py) and the [historical evidence inventory](../../docs/experiments/evidence_inventory_2026-12-17.csv). It checked source SHA-256 hashes, case counts and intent correctness. No Dialogflow API requests were made by the exporter.

## Files

| File | Content | Data rows |
|---|---|---:|
| [nlu_predictions.csv](nlu_predictions.csv) | Case-level predictions across 65 included source CSVs | 3,380 |
| [nlu_run_summary.csv](nlu_run_summary.csv) | Source filenames, SHA-256 hashes, case counts and metrics | 65 |
| [cross_version_case_comparison.csv](cross_version_case_comparison.csv) | Correct-version counts per case across three four-version cohorts | 52 |
| [duplicate_group_members.csv](duplicate_group_members.csv) | Duplicate group ID, type and member intent | 15 |
| [duplicate_probes.csv](duplicate_probes.csv) | Controlled probe metadata and predictions | 52 |

The 70 source CSVs were verified; four mislabelled V2/V3 runs and one mutable local artifact were excluded. The 3,380 prediction rows are 65 × 52 file-case records, not independent observations. Cohort comparisons use one run per version after checking agreement between repeated predictions.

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

## Scope and reproducibility

Full original utterances from the historical logs, session/resource paths, raw agent snapshots, parameter values and credentials are outside this public export. The original CSVs remain local. The export alone does not establish the absence of personal information in user-defined intent or page labels, so future releases require privacy review.

The public CSVs support analysis of the documented development benchmark, not independent holdout performance or end-to-end conversational success. Reproducing live predictions requires an authorized equivalent agent and matching configuration/version; the public export is not itself the trained agent. Re-running the exporter requires the original local CSVs and generates the English evidence README; the Spanish guide is maintained alongside it as documentation.

See [evaluation methodology](../../docs/evaluation_methodology.md), [metrics](../../docs/evaluation_metrics.md) and the [technical glossary](../../docs/glossary.md).
