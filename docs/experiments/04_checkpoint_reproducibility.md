# Checkpoints, restoration and evaluation controls

[Versión en español](04_checkpoint_reproducibility.es.md) | [Project home](../../README.md) | [Experiment index](README.md)

Retrospective record, 2026-12-17. Metrics come from the local inventory; case-level observations come from previously shared run and audit logs, unless otherwise indicated. See [evidence inventory](evidence_inventory_2026-12-17.csv). Raw CSVs and agent state have not been independently inspected in this documentation session.

## Motivation

Targeted improvements and losses in unrelated intents motivated backup checkpoints and repeated evaluations. Binary agent exports were saved locally with SHA-256 fingerprints; an export preserves an artifact, but observed prediction equivalence must be tested separately.

| Checkpoint | Historical score | Export date | Restoration finding |
|---|---:|---|---|
| Contact support | 28/52 (53.85%) | 2026-11-10 | 27/52 after restore + train |
| Schedule/referral | 27/52 (51.92%) | 2026-11-12 | Candidate backup, not promoted |
| Historical draft | 31/52 (59.62%) | 2026-11-12 | Retained as a reference artifact |

Evidence: `nlu_evaluation_results_restored_53_85_2026-11-12.csv` and repeat; `src/backup_agent_checkpoint.py`, `src/backup_agent_checkpoint_59_62.py`, `src/restore_checkpoint_53_85.py`.

## Version selection incident

V2 and V3 were initially evaluated with copied runners whose configuration still referenced V1. Four CSV files are superseded: `nlu_contextualized_v2_run1_2026-11-16.csv`, run2, and the corresponding V3 run1/run2. The inventory confirms embedded version ID 1 in each. They must not be used as evidence for V2 or V3.

Corrected runs explicitly used the intended flow version. The general runner `src/nlu_runner_version_param.py` accepts --version-id, records the full resource in the source CSV, creates fresh sessions, and disables webhooks. In this report only local version IDs are shown. Never publish credentials or raw backup blobs without a privacy review.

## Finding

Configuration equality, identical scores and identical predictions are different checks. Restoration plus training did not necessarily reproduce a previous score. A version artifact is a stronger experimental control than repeated draft training, but reproducibility still must be measured.

**Published evidence:** [case-level predictions](../../results/public/nlu_predictions.csv) · [run summaries](../../results/public/nlu_run_summary.csv) · [evidence guide](../../results/public/README.md). Original references to historical CSVs, logs and scripts in the reports identify local artifacts; not all are published.
