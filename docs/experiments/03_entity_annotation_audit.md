# Training phrase and entity annotation audit

[Versión en español](03_entity_annotation_audit.es.md) | [Project home](../../README.md) | [Experiment index](README.md)

Retrospective record, 2026-12-17. Metrics come from the local inventory; case-level observations come from previously shared run and audit logs, unless otherwise indicated. See [evidence inventory](evidence_inventory_2026-12-17.csv). Raw CSVs and agent state have not been independently inspected in this documentation session.

## Observed cases

- Contacto equipo de apoyo: 10 phrases, 2 declared parameters and 4 annotated parts; PIE was annotated as currency-name, and un as number. After removal: 10 phrases, zero parameters and zero annotated parts.
- Derivación interna: 10 phrases, 5 declared parameters, 11 annotated parts, including PIE as currency-name, se as geo-city, profesionales as location and una as date-time. After removal: 10 phrases, zero parameters and zero annotations.
- Contacto otro profesional: 3 declared parameters (number, geo-city, location), 5 annotated parts, including el psicólogo as location, no/No as number and para as geo-city. Route/parameter usage audit found no textual references in the inspected flow. The route used static text rather than a webhook. Five annotations were removed and parameters retained in the later experiment.

## Results of the later draft experiment

| Date | State / intervention | Accuracy | CSV prefix |
|---|---|---:|---|
| 2026-11-16 | Draft: other professional +3 | 36/52 (69.23%) | `nlu_contextualized_draft_contact_other_…` |
| 2026-11-16 | Draft retraining control | 36/52 (69.23%) | `nlu_contextualized_draft_retrain_…` |
| 2026-11-16 | Draft: annotations removed | 32/52 (61.54%) | `nlu_contextualized_draft_clean_annotations_…` |
| 2026-11-16 | Draft restored from V3 | 30/52 (57.69%) | `nlu_contextualized_draft_restored_v3_…` |


The pre-cleaning draft score was 36/52; the post-cleaning result was 32/52 (one gained correct case, five regressed). Restoring V3 and training produced 30/52 despite matching configuration content in the reported comparison. These results do not isolate causal effects of incorrect annotations from training variability. Removing seemingly invalid annotations is not automatically a performance improvement.

## Evidence

`results/intent_parameter_annotations.csv`; `src/parameter_audit.py`, `src/parameter_usage_audit.py`, `src/audit_contact_other_professional_parameters.py`, `src/audit_contact_other_professional_usage_final.py`, `src/clean_contact_other_professional_annotations.py`; draft CSVs above. Field-by-field annotations are supported by the shared audit logs.

**Published evidence:** [case-level predictions](../../results/public/nlu_predictions.csv) · [run summaries](../../results/public/nlu_run_summary.csv) · [evidence guide](../../results/public/README.md). Original references to historical CSVs, logs and scripts in the reports identify local artifacts; not all are published.
