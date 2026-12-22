# Initial NLU benchmark

[Versión en español](01_initial_baseline.es.md) | [Project home](../../README.md) | [Experiment index](README.md)

Retrospective record, 2026-12-17. Metrics come from the local inventory; case-level observations come from previously shared run and audit logs, unless otherwise indicated. See [evidence inventory](evidence_inventory_2026-12-17.csv). Raw CSVs and agent state have not been independently inspected in this documentation session.

## Objective and scope

The School Support Assistant is an independent demonstration agent in Spanish for administrative guidance to families in a Chilean school context. It is not a production directory and is not intended to handle real student data. The benchmark contains 52 test IDs, with expected agent intents including NO_MATCH. The original pipeline evaluated utterances in separate sessions.

The initial result (2026-11-06) was **25/52 = 48.08%**. Accuracy is correct predictions divided by evaluated cases, not weighted F1 or a calibrated probability. Later evaluations use a contextualized plan; scores across different protocols must not be treated as pure model gains.

## Error-driven development

The project used intent-level error analysis, phrase inventory, confidence, route scope, and run-to-run comparison. The first exploratory intervention added Buen día to the welcome intent. Exact greetings were then recognized at confidence 1.0; TU001 and TU003 improved in the subsequent benchmark, alongside unrelated gains and losses.

## Evidence

- `data/evaluation/nlu_test_set.csv`
- `results/nlu_evaluation_results_baseline_2026-11-06.csv`
- `results/nlu_evaluation_results_after_welcome_fix_2026-11-09.csv` and its repeat.
- `src/add_welcome_variant.py`, `src/nlu_runner.py`

The test set was consulted repeatedly during improvement. It is a development benchmark, not an untouched holdout.

**Published evidence:** [case-level predictions](../../results/public/nlu_predictions.csv) · [run summaries](../../results/public/nlu_run_summary.csv) · [evidence guide](../../results/public/README.md). Original references to historical CSVs, logs and scripts in the reports identify local artifacts; not all are published.
