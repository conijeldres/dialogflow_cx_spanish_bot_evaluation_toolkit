# Exploratory training phrase optimization

[Versión en español](02_training_phrase_optimization.es.md) | [Project home](../../README.md) | [Experiment index](README.md)

Retrospective record, 2026-12-17. Metrics come from the local inventory; case-level observations come from previously shared run and audit logs, unless otherwise indicated. See [evidence inventory](evidence_inventory_2026-12-17.csv). Raw CSVs and agent state have not been independently inspected in this documentation session.

## Method

Dry runs preceded mutations; selected intents were updated, retrained, checked with targeted probes, and evaluated globally. The API rejected an initial update with repeat count zero; the phrase was subsequently added and verified. Targeted success was not sufficient for acceptance.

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

## Diagnostic history

- TU020 (contacting PIE): initially internal referral 17/20 and NO_MATCH 3/20, then contact support 9/20 after cleaning its annotations. After cleaning the competing referral intent, internal referral was selected 20/20. Adding three non-identical contact-support variants produced the expected intent 20/20 at about 0.873 confidence.
- TU031 and TU034: schedule and referral additions each achieved targeted 20/20, but the joint global score fell from 28/52 to 27/52. A checkpoint was retained and restoration attempted.
- Support services +5: TU010 improved; TU011/TU012 still NO_MATCH and TU013 still classified as support schedule. Global score remained 27/52.
- Human contact +3: TU051 was correct 20/20, global result 31/52 (historical draft).
- Human contact round 2: TU038 and TU040 improved in probes; TU039 remained NO_MATCH. Global score fell to 29/52 and rollback did not recover the earlier score.
- Late-arrival variants: exact new phrases matched, but TU027 stayed NO_MATCH 20/20. Global score decreased from 29 to 27 correct; rollback did not recover the prior score.

## Interpretation

These are sequential exploratory states, not independent controlled treatment replicates. Retraining and rollback can change predictions beyond the targeted intents. The result table is calculated from the evidence manifest; targeted counts are from the shared diagnostic logs.

## Scripts and evidence

`src/add_*_variants.py`, `src/cleanup_contact_support_intent.py`, `src/cleanup_internal_referral_intent.py`, `src/remove_human_contact_variants_round2.py`, `src/remove_justify_late_variants.py`; all CSV prefixes in the table refer to local `results/`.

**Published evidence:** [case-level predictions](../../results/public/nlu_predictions.csv) · [run summaries](../../results/public/nlu_run_summary.csv) · [evidence guide](../../results/public/README.md). Original references to historical CSVs, logs and scripts in the reports identify local artifacts; not all are published.
