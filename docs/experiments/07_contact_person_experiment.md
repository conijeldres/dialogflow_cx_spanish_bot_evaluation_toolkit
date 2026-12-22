# Controlled human contact +3 experiment

[Versión en español](07_contact_person_experiment.es.md) | [Project home](../../README.md) | [Experiment index](README.md)

Retrospective record, 2026-12-17. Metrics come from the local inventory; case-level observations come from previously shared run and audit logs, unless otherwise indicated. See [evidence inventory](evidence_inventory_2026-12-17.csv). Raw CSVs and agent state have not been independently inspected in this documentation session.

## Hypothesis and intervention (2026-11-16)

Add three alternative utterances to Contacto con una persona (21 to 24 phrases):
- Quiero que me comuniquen con una persona real
- Necesito atención directa de alguien del establecimiento
- Prefiero continuar esta conversación con una persona

Four candidate versions V7–V10 were created; compare_versions reported the same experimental configuration for each. Compare to V1/V4/V5/V6, using one run per version and the same 52-case plan. Two runs per version checked repeatability.

| Group | Correct version-case observations | Accuracy |
|---|---:|---:|
| Baseline | 128/208 | 61.54% |
| Human contact +3 | 128/208 | 61.54% |

Target results: TU038 0/4→0/4; TU039 0/4→0/4; TU040 0/4→2/4. Improved correctness counts: TU014 +2, TU040 +2, TU050 +2, TU019 +1, TU025 +1, TU041 +1. Regressed: TU005 −1, TU017 −1, TU023 −2, TU027 −2, TU031 −3. Net zero.

## Decision

Do not promote the candidate. Restore baseline data for subsequent experiments and retain the versions. Improvement on a target is insufficient when unrelated cases regress and overall accuracy does not improve. A four-version comparison is descriptive rather than a formal causal or statistical claim.

## Evidence

`src/add_contact_person_variants.py`, `src/create_contact_person_experiment_replicates.py`; `results/nlu_contact_person_v{7,8,9,10}_run{1,2}_2026-11-16.csv` (pattern denotes individual files).

**Published evidence:** [case-level predictions](../../results/public/nlu_predictions.csv) · [run summaries](../../results/public/nlu_run_summary.csv) · [evidence guide](../../results/public/README.md). Original references to historical CSVs, logs and scripts in the reports identify local artifacts; not all are published. See also the [case-by-cohort comparison](../../results/public/cross_version_case_comparison.csv).
