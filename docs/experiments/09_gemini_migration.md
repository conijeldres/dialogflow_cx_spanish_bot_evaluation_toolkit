# Generative model migration control

[Versión en español](09_gemini_migration.es.md) | [Project home](../../README.md) | [Experiment index](README.md)

Retrospective record, 2026-12-17. Metrics come from the local inventory; case-level observations come from previously shared run and audit logs, unless otherwise indicated. See [evidence inventory](evidence_inventory_2026-12-17.csv). Raw CSVs and agent state have not been independently inspected in this documentation session.

## Context (2026-12-17)

The console displayed a retirement notice for Gemini 2.5 and recommended Gemini 3.1 Flash Lite. The pre-migration screenshot showed gemini-2.5-flash in Playbook settings (input 8k, output 512, temperature 0.9). The NLU flow setting was previously audited as MODEL_TYPE_ADVANCED with threshold 0.30; these are different settings. See [Google Cloud release notes](https://docs.cloud.google.com/dialogflow/docs/release-notes) and [NLU settings](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3/NluSettings).

## Pre/post benchmark

| Condition | Run 1 | Run 2 |
|---|---:|---:|
| Before migration | 35/52 | 35/52 |
| After migration (as labelled in logs) | 35/52 | 35/52 |

The four logs were compared case by case: no intent prediction differences; minor confidence changes occurred. All scores = 67.31%. 31/48 single-turn, 4/4 multiturn. The post-migration model selection was not independently verified a second time by the documentation author.

## Conclusion

No change was observed on this particular versioned NLU benchmark at the time of the comparison. This is not a qualification of all generative features, nor evidence that the selected generative model was invoked in each turn. Generative functionality, latency, costs and fallback output require separate checks.

Evidence: `results/nlu_v1_pre_gemini_migration_run{1,2}_2026-12-17.csv`, `results/nlu_v1_post_gemini_migration_run{1,2}_2026-12-17.csv`.

**Published evidence:** [case-level predictions](../../results/public/nlu_predictions.csv) · [run summaries](../../results/public/nlu_run_summary.csv) · [evidence guide](../../results/public/README.md). Original references to historical CSVs, logs and scripts in the reports identify local artifacts; not all are published.
