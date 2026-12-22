# Cross-version repeatability and variability

[Versión en español](06_cross_version_variability.es.md) | [Project home](../../README.md) | [Experiment index](README.md)

Retrospective record, 2026-12-17. Metrics come from the local inventory; case-level observations come from previously shared run and audit logs, unless otherwise indicated. See [evidence inventory](evidence_inventory_2026-12-17.csv). Raw CSVs and agent state have not been independently inspected in this documentation session.

## Experiment design

V1, V4, V5 and V6 are baseline versions reported to have identical configuration JSON in compare_versions. Each version was evaluated twice; both runs had identical predictions according to the shared comparisons. V2 and V3 share a different configuration (other professional +3) and their corrected results differ despite the reported content equality.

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

The baseline group totals **128/208 = 61.54%** (one run per version). The 208 observations are the same 52 cases evaluated across four versions; they are not 208 independent utterances. Baseline range 55.77–67.31%. V2 34/52 and V3 35/52 with eight changed predictions in the corrected comparison (three improved, two regressed, three wrong-to-wrong in V3).

## Cross-version case analysis

27/52 correct in every baseline version; 16/52 wrong in every version; 9/52 variable (correctness between 1 and 3 versions). Case-specific priorities include TU038/039/040 (human contact), TU011/012/013 (support services) and TU022/024/025 (required documents). Variable cases: TU001, TU005, TU031, TU034, TU014, TU027, TU041, TU019, TU050.

## Interpretation

The observed output differences are compatible with training or serving variation, but the underlying mechanism is not established. Configuration comparison does not establish equality of trained model parameters. Repeat-run equality of intent predictions does not mean confidence values are identical.

Evidence: `results/baseline_cross_version_case_analysis_2026-11-16.csv`; `src/create_baseline_replicates_v4_v6.py`, `src/compare_v2_v3_content.py`, `src/audit_nlu_settings_draft_versions.py`; source CSV prefixes in table. Do not include invalid original V2/V3 files.

**Published evidence:** [case-level predictions](../../results/public/nlu_predictions.csv) · [run summaries](../../results/public/nlu_run_summary.csv) · [evidence guide](../../results/public/README.md). Original references to historical CSVs, logs and scripts in the reports identify local artifacts; not all are published. See also the [case-by-cohort comparison](../../results/public/cross_version_case_comparison.csv).
