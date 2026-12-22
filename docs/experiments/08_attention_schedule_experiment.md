# Controlled attention schedule +3 experiment

[Versión en español](08_attention_schedule_experiment.es.md) | [Project home](../../README.md) | [Experiment index](README.md)

Retrospective record, 2026-12-17. Metrics come from the local inventory; case-level observations come from previously shared run and audit logs, unless otherwise indicated. See [evidence inventory](evidence_inventory_2026-12-17.csv). Raw CSVs and agent state have not been independently inspected in this documentation session.

## Objective and intervention (2026-11-30)

Address failure TU032: ¿Atienden después de almuerzo? Add three phrases to Horario de atención: ¿Hay atención durante la mañana?, ¿Reciben apoderados por la tarde?, ¿Puedo hacer una consulta a media tarde? Compare four baseline versions (V1/V4/V5/V6) with four experimental versions (V11–V14), all with a 52-case contextualized benchmark and two runs per version.

| Group | Correct / 208 | Accuracy |
|---|---:|---:|
| Baseline | 128 | 61.54% |
| Candidate | 124 | 59.62% |
| Difference | −4 | −1.92 percentage points |

All eight versions' repetitions had identical predicted intents in the shared CSV validation. The targeted case TU032 remained 0/4. H04 (¿Atienden en la tarde?) improved 0/4→4/4; H07 (¿Cuándo atiende la fono?) 3/4→4/4; TU031 decreased 3/4→2/4. 26/27 previously always-correct cases remained always correct.

## Structural audit qualification

The reported comparison found differences in Horario de atención's phrase list/count, plus disappearance of an undocumented auto:true field on the 20 original phrase parts following the update. The experiment cannot isolate the effect of new phrases from this metadata change and cross-training variability. The candidate was not promoted; baseline draft content was restored and checked.

Evidence: `results/attention_schedule_cross_version_comparison_2026-11-30.csv`, `results/attention_schedule_controlled_probes_2026-11-30.txt`, `results/attention_schedule_structural_audit_2026-11-30.txt`, `results/nlu_attention_schedule_v{11,12,13,14}_run{1,2}_2026-11-30.csv`; `src/add_attention_schedule_variants.py`, `src/validate_attention_schedule_results.py`. Structural findings and probe counts come from previously shared logs.

**Published evidence:** [case-level predictions](../../results/public/nlu_predictions.csv) · [run summaries](../../results/public/nlu_run_summary.csv) · [evidence guide](../../results/public/README.md). Original references to historical CSVs, logs and scripts in the reports identify local artifacts; not all are published. See also the [case-by-cohort comparison](../../results/public/cross_version_case_comparison.csv).
