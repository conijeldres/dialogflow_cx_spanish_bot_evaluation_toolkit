# 13. Certificate and document delivery boundary analysis

[Versión en español](13_certificate_delivery_boundary_analysis.es.md) | [Experiment index](README.md) | [Project home](../../README.md)

**Date:** 27 December 2026 · **Status:** read-only diagnostic completed; no candidate promoted.

## Objective and historical evidence

[Experiment 12](12_documentation_intent_boundary_refinement.md) improved the four-version development aggregate from 128/208 (61.54%) to 136/208 (65.38%), but TU023 («Me solicitaron un certificado, ¿dónde se entrega?») regressed from 4/4 to 0/4 correct versions. This follow-up tests whether the choice of document noun and the explicit communicative purpose are associated with intent selection. It does not change training data or routing.

The 22 December structural audit recorded 10 phrases and 2 annotated parts for `Entrega de documentos`, 14 and 16 for `Certificados e informes`, and 11 and 12 for `Certificado por inasistencia` (35 phrases and 30 annotated parts across the three intents). All three contained the exact phrase «Necesito entregar un certificado» and had unconditional direct flow-level intent routes. The first route's fulfillment discusses delivery channels, the second accepted certificates/reports and presentation, and the third evidence supporting absence. These topical overlaps are potential sources of ambiguity, not demonstrated causal mechanisms. The [17 December duplicate probes](10_duplicate_training_phrase_audit.md) selected `Entrega de documentos` in four of four references for this duplicate, confidence 1.0; the duplicate is not TU023. The historical audit is not a new cloud snapshot.

## Protocol

Eight conditions were examined across V1/V4/V5/V6 and V15–V18 (8 × 8 = 64 application-level detect calls, one per condition/version, fresh sessions, Start Page at entry). The script uses the existing version-parameterized runner with explicit requested versions and disabled webhooks. No training, intent, route, version or deployment changes were made. C01 is observation-only because of its three historical exact owners. C02–C04 are exact training controls; the remaining utterances are selected diagnostic conditions, not a holdout. Semantic agreement means both match type INTENT and equality with the predeclared target; NO_MATCH does not count as agreement. No mixed-probe accuracy is calculated.

## Results

| ID | Original Spanish utterance | Semantic target | Reference | Candidate |
|---|---|---|---:|---:|
| C01 | Necesito entregar un certificado | Observe duplicate | Delivery 4/4 | Delivery 4/4 |
| C02 | ¿Dónde entrego los documentos? | Entrega de documentos | 4/4 | 4/4 |
| C03 | ¿Dónde puedo pedir un certificado de notas? | Certificados e informes | 4/4 | 4/4 |
| C04 | ¿Cómo entrego un certificado por inasistencia? | Certificado por inasistencia | 4/4 | 4/4 |
| TU023 | Me solicitaron un certificado, ¿dónde se entrega? | Entrega de documentos | 4/4 | 0/4 |
| C05 | Me solicitaron un documento, ¿dónde se entrega? | Entrega de documentos | 3/4 | 1/4 |
| C06 | Me solicitaron un certificado para justificar una inasistencia, ¿dónde se entrega? | Certificado por inasistencia | 4/4 | 4/4 |
| C07 | ¿Qué certificados acepta el colegio? | Certificados e informes | 4/4 | 4/4 |

C01 selected `Entrega de documentos` with reported confidence 1.0 across all eight versions; it is **not** scored as correct. All 24 exact-control trials C02–C04 were correct. C02 and C04 confidence was 1.0 throughout; C03 confidence varied despite correct labels.

| Version | TU023 | C05 | Result page for C05 |
|---|---|---|---|
| V1 | Entrega de documentos | Entrega de documentos | Start Page |
| V4 | Entrega de documentos | Documentación | Opciones de documentación |
| V5 | Entrega de documentos | Entrega de documentos | Start Page |
| V6 | Entrega de documentos | Entrega de documentos | Start Page |
| V15 | NO_MATCH | Documentación | Opciones de documentación |
| V16 | Certificados e informes | Documentación | Opciones de documentación |
| V17 | Certificados e informes | Entrega de documentos | Start Page |
| V18 | Certificados e informes | Documentación | Opciones de documentación |

The TU023 selected label in each of the eight versions agrees with the Experiment 12 cross-version comparison. Changing only *certificado* to *documento* in C05 shifts the candidate distribution from three certificate matches and one NO_MATCH to three generic documentation matches and one delivery match. In the reference cohort, the same change reduces correct versions from four to three. Therefore noun substitution changes the observed labels but does not systematically recover the delivery goal. The four C05 selections of `Documentación` (one reference, three candidates) also end on `Opciones de documentación`, instead of Start Page for the four delivery selections. This is a measured page outcome, not a full end-to-end fulfillment assessment. TU023 ends on Start Page in all eight trials.

Adding the explicit purpose «para justificar una inasistencia» in C06 selects the absence-certificate intent in all eight versions. C07 likewise identifies the certificate category in all eight versions. These contrasts are consistent with sensitivity to lexical cues and communicative purpose. They do not establish an internal classifier mechanism or prove that the triple duplicate caused the regression.

## Decision at the end of exploratory NLU optimization

Do not make another training change just to recover TU023. Exact ownership and correct exact controls do not establish robust generalization, while the prior broad-intent deletion had a metadata change and affected other intents. Preserve V1 as reference and V15–V18 as experimental candidates; do not promote any of these candidates. For the next independent evaluation, the recommended frozen version is V1: both V1 and V15 obtain 35/52 on the development benchmark; comparing their per-case correctness shows 34 shared successes, TU023 correct only in V1 and TU025 correct only in V15. In this focused diagnostic V1 also correctly classifies C05 while V15 does not. This is a conservative selection recommendation based on the available development evidence, not a claim of superior holdout performance or a production deployment. It requires agreement before the independent test is executed. The current draft need not be loaded, restored or trained to evaluate a specified immutable version.

Next: predefine an untouched holdout and conduct end-to-end conversational QA on the selected version. Keep the development cases and diagnostic paraphrases separate from the holdout and do not tune against holdout errors. One target trial per condition/version and historically related versions limit conclusions about generalization and independence.

## Evidence and privacy

- [Public 64-row diagnostic CSV](../../results/public/certificate_delivery_controlled_probes_2026-12-27.csv): every condition/version appears exactly once, all exact case definitions, semantic targets, intent labels, confidence bounds, match types, observation flags and correctness statuses were cross-checked against the script and console. Records: 48 OK, 8 FAIL, 8 OBSERVE (status counts only).
- Private source: `results/certificate_delivery_controlled_probes_2026-12-27.csv`; SHA-256 `a88d9112dd91ddbb42698391efacfa5755cada05314c4fa09de24a9621856031`. The requested flow-version paths were checked for consistent flow identity and correct version suffix; this verifies recorded request metadata, not the trained backend selected by an independently audited server.
- Public projection SHA-256: `16b7e98ac1330d0b3681d43880d31f420d525890d16bf11b6ec591f6fb2973fc` (UTF-8 without BOM, LF, all CSV fields quoted). Only `tested_flow_version` was removed because it includes cloud project/agent identifiers. The other 15 fields and all 64 rows match the uploaded source cell for cell; no sessions, credentials or raw cloud exports are published.
- [Probe runner](../../src/probe_certificate_delivery_boundary.py): defaults to offline preview; explicit `--execute --output` runs live calls and refuses to overwrite existing results. Offline analysis and publication preparation performed no new API requests.
- Prior evidence: [Experiment 10](10_duplicate_training_phrase_audit.md), [Experiment 11](11_documentation_intent_boundary_analysis.md), and [Experiment 12 case comparison](../../results/public/documentation_boundary_cross_version_comparison_2026-12-22.csv). Historical local audit `documentation_intents_diagnostic_2026-12-22.txt`, SHA-256 `64d66f9ccd00f24c70b7f520e185d319bc029511c5ff94107832856f70b708b5`.
