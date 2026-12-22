# Global training phrase duplication and contextual probes

[Versión en español](10_duplicate_training_phrase_audit.es.md) | [Project home](../../README.md) | [Experiment index](README.md)

Retrospective record, 2026-12-17. Metrics come from the local inventory; case-level observations come from previously shared run and audit logs, unless otherwise indicated. See [evidence inventory](evidence_inventory_2026-12-17.csv). Raw CSVs and agent state have not been independently inspected in this documentation session.

## Read-only audit (2026-12-17)

36 intents, 426 non-empty phrases, 5 exact duplicate groups and 2 normalized duplicate groups (15 group-member rows). Normalization: Unicode NFKC, casefold, collapse whitespace, strip outer punctuation without removing accents. A group requires multiple intent IDs. The route audit found 9 pair comparisons with common scopes, 8 unique pairs because G3/G5 compare the same intent pair. Global groups share 12 states; contextual pairs share only Seleccionar profesional entrevista.

| ID | Training phrase | Selected intent from Start Page | Shared scopes |
|---|---|---|---:|
| G1 | Necesito apoyo para mi hijo | Servicios de apoyo | 12 |
| G2 | Necesito entregar un certificado | Entrega de documentos | 12 |
| G3 | Necesito saber el horario de atención | Horarios | 12 |
| G4 | Quiero saber qué documentos piden | Documentos requeridos | 12 |
| G5 | ¿A qué hora atienden? | Horarios | 12 |
| G6 | Quiero hablar con convivencia escolar | Contacto convivencia escolar | 1 |
| G7 | Quiero hablar con la orientadora | Contacto orientación | 1 |

## Controlled probes

V1/V4/V5/V6; 13 conditions per version (nine Start probes including case variants, four contextual probes); 52 successful target trials, with 16 verified setup turns. All 13 conditions agreed across versions, with reported confidence 1.0. In the interview page, both capitalization variants in each of G6 and G7 led to the corresponding interview intent and destination (8/8 per group), rather than the contact intent that matched on Start Page.

Exact-match agreement is not accuracy on unseen paraphrases, nor does confidence 1 establish semantic correctness. Preserve contextual duplicates for now; investigate global intent boundaries. Proposed next read-only diagnostic: Documentación vs Documentos requeridos (TU022, TU024, TU025 were persistently wrong in baseline versions), inspect fulfillment, annotations and scope before any isolated edit. No change was made to training phrases in this audit.

Evidence: `results/global_training_phrase_duplicates_2026-12-17.csv`, `results/duplicate_training_phrase_probes_2026-12-17.csv`; `src/audit_global_training_phrase_duplicates.py`, `src/audit_duplicate_intent_scopes.py`, `src/probe_duplicate_training_phrases.py`. Scope counts derive from the shared textual audit; they indicate potential coexistence, not route condition satisfaction or reachability.

**Published evidence:** [case-level predictions](../../results/public/nlu_predictions.csv) · [run summaries](../../results/public/nlu_run_summary.csv) · [evidence guide](../../results/public/README.md). Original references to historical CSVs, logs and scripts in the reports identify local artifacts; not all are published. See [duplicate-group members](../../results/public/duplicate_group_members.csv) and [duplicate probes](../../results/public/duplicate_probes.csv).
