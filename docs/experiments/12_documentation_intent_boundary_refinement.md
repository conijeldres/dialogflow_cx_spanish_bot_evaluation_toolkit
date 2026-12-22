# 12. Documentation intent boundary refinement (−3)

[Versión en español](12_documentation_intent_boundary_refinement.es.md) | [Experiment index](README.md) | [Project home](../../README.md)

**Date:** 22 December 2026 · **Status:** completed and validated offline; candidates not promoted.

## 1. Hypothesis and experimental design

The [previous diagnostic](11_documentation_intent_boundary_analysis.md) showed systematic errors where general documentation and specific document requirements overlap. The hypothesis was that narrowing the generic `Documentación` intent could improve selection of `Documentos requeridos` without adding examples from the development benchmark. The intervention was compared with the historical four-version reference cohort (V1, V4, V5, V6), using the unchanged [contextualized test plan](../../data/evaluation/nlu_test_plan_contextualized.csv): 48 single-turn cases and four multiturn cases.

Three existing, unannotated training phrases were selected for removal from `Documentación` only:

- «¿Qué papeles tengo que llevar?»
- «Necesito saber qué documentos debo presentar»
- «¿Debo llevar algún documento?»

The dry-run audit found exactly one occurrence of each in that intent, no exact owners outside it, and preserved the generic menu and specific exact controls. No phrase was added. The known exact duplicate «Quiero saber qué documentos piden» was deliberately retained in both documentation intents. The broad intent decreased from 25 to 22 phrases; `Documentos requeridos` retained 17. The planned total decreased from 426 to 423 across 36 intents.

## 2. Configuration audit and controlled stop

The pre-edit draft matched V1's returned configuration JSON. A private checkpoint was saved. A single intent update returned successfully, but strict post-update comparison with the simulated configuration failed. The script stopped rather than retrying, training the draft explicitly, or restoring automatically.

The subsequent offline forensic check identified two differences from the simulated result:

1. The derived `numTrainingPhrases` field changed from the stale expected value 25 to the actual count 22.
2. All 34 `auto: true` attributes in the retained training-phrase parts were absent in the returned configuration.

All 22 retained phrase texts, their order, part segmentation and parameter IDs matched the intended result. The other intents, pages, flow, and remaining fields were unchanged in the compared JSON. Correcting the count and removing precisely those 34 attributes from the simulated snapshot made it exactly equal to the observed snapshot. This is an explicit observed metadata change, not proof that the attributes are irrelevant to training. The intervention is therefore a three-phrase removal **with an accompanying metadata change**, not a perfectly isolated deletion.

| Configuration snapshot | SHA-256 recorded in the local audit |
|---|---|
| Original V1-equivalent draft | `4c76f6b6098071d6891c2ee06d568c33703375d93a87984f25cb2c9be4cc17f5` |
| Simulated deletion | `09f0a87c61a385b2e23717cad48360478637ac17d7a4beadc1ef59940f2ba1c4` |
| Observed post-update configuration | `7d6a60238caf5adfe4f7b4c5cd3cf51ae91e2461c3b91df93e30756f34cd4b20` |

After review of this exact delta, four versions (V15–V18) were created separately. Each returned state SUCCEEDED and the same approved observed configuration hash. V1 remained unchanged in the recorded checks. These hashes fingerprint the returned configuration, not trained model weights or model state. No production deployment was performed.

## 3. Evaluation integrity and repeatability

The local offline validator checked 16 CSVs (8 versions × 2 runs × 52 cases = 832 file-case records) against the same case IDs, text, expected intent, evaluation mode and setup text. It checked version metadata and shared flow identity, label equality against the saved correctness flag, and confidence bounds. Every run retained version metadata. There were no selected-intent changes between the two runs for any of the eight versions (0/416 paired cases, including 0/208 candidate pairs). Setup intent/page also remained unchanged. This is label stability, not identical confidence scores; the supplied logs include small confidence differences.

The primary metric is final-intent accuracy. Multiturn setup validity additionally requires `Entrevistas` and page `Seleccionar profesional entrevista` after the setup utterance; this check does not assert correct final destination or fulfillment. All 32 setup turns per cohort were valid across both runs; setup and final intent were both correct for 28/32 reference and 30/32 candidate turns. The historical scoring rule is retained for comparison.

## 4. Benchmark results

Each row gives the same correct count in run 1 and run 2. Cohort totals use run 1 only.

| Version | Cohort | Correct / 52 | Accuracy | Single-turn / 48 | Multiturn / 4 |
|---|---|---:|---:|---:|---:|
| V1 | Reference | 35 | 67.31% | 31 | 4 |
| V4 | Reference | 29 | 55.77% | 26 | 3 |
| V5 | Reference | 31 | 59.62% | 28 | 3 |
| V6 | Reference | 33 | 63.46% | 29 | 4 |
| V15 | Candidate | 35 | 67.31% | 31 | 4 |
| V16 | Candidate | 34 | 65.38% | 30 | 4 |
| V17 | Candidate | 33 | 63.46% | 30 | 3 |
| V18 | Candidate | 34 | 65.38% | 30 | 4 |

| Metric | Reference | Candidate |
|---|---:|---:|
| Overall | 128/208 (61.54%) | 136/208 (65.38%) |
| Single-turn | 114/192 (59.38%) | 121/192 (63.02%) |
| Multiturn (final intent) | 14/16 (87.50%) | 15/16 (93.75%) |
| Always correct (of 52 cases) | 27 | 30 |
| Variable correctness | 9 | 6 |
| Always wrong | 16 | 16 |

Net improvement: 8 correct case/version combinations, or (136 − 128) / 208 × 100 = **+3.85 percentage points**. Eight case IDs improved, six regressed (+17 and −9 correct-version counts). Only 23 of 27 previously always-correct cases remained correct in all four candidates, despite the higher aggregate. V15 ties V1; no individual candidate exceeds V1's score. Compared with the earlier contact-person +3 (128/208) and attention-schedule +3 (124/208) cohorts, this is the highest observed four-version aggregate so far.

## 5. Linguistic error and regression analysis

| Case | Original utterance | Expected | Reference → candidate | Candidate outcome |
|---|---|---|---:|---|
| TU022 | ¿Qué papeles piden para hacer la derivación? | Documentos requeridos | 0/4 → 0/4 | Seguimiento derivación (4/4) |
| TU023 | Me solicitaron un certificado, ¿dónde se entrega? | Entrega de documentos | 4/4 → 0/4 | NO_MATCH (V15); Certificados e informes (V16–V18) |
| TU024 | ¿Hay que llevar algo para la entrevista? | Documentos requeridos | 0/4 → 0/4 | NO_MATCH (4/4) |
| TU025 | No cacho qué documentos tengo que presentar | Documentos requeridos | 0/4 → 4/4 | Documentos requeridos (4/4) |

The four reference versions assigned TU025 to `Documentación`; the four candidates assigned it to `Documentos requeridos` in both runs. Run-1 confidence was 0.867, 0.767, 0.915 and 0.787 (V15–V18, rounded to three decimals). No colloquial phrase was added, so the result supports further investigation of semantic intent boundaries rather than attributing the original failure solely to Chilean lexical variation. It does not isolate the effect of deletion from metadata or cross-training variability.

TU022 still follows the referral topic instead of the document-requirement goal, and TU024 remains unmatched. The loss of TU023 in all candidates is a substantial regression: document delivery was previously correct across all four references. The exact training duplicate «Necesito entregar un certificado» shared across `Certificado por inasistencia`, `Certificados e informes` and `Entrega de documentos` motivates a separate boundary diagnostic; it is not the TU023 utterance, nor evidence that the duplicate caused the regression.

The full regression list is TU002, TU005, TU017, TU023, TU030 and TU031. TU017 fails in V17 despite valid setup. The improved cases are TU001, TU014, TU019, TU025, TU027, TU034, TU041 and TU050.

## 6. Decision and limitations

Retain V1 as the reference and V15–V18 as experimental candidates. Do not promote a candidate based solely on the aggregate increase. Investigate the document-delivery/certificate boundary first, using existing evidence before deciding whether further API calls are warranted. A future unchanged-text rewrite control could help investigate the metadata effect; it has not been performed. Keep the benchmark fixed and develop a separate untouched holdout before asserting generalization.

The reference results were collected in November and the candidates in December; this is a descriptive historical comparison, not a contemporaneous randomized experiment. Four versions with matching configuration do not guarantee independent model training or statistically independent observations. Repeated runs test within-version label stability, not reproducibility of training. The same development dataset guides the intervention and measures it. Neither the result nor the configuration audit establishes causality, end-to-end success or impact on real users.

## Evidence and offline reproducibility

The two supplied derived CSVs were checked against each other: all 52 case IDs, exact label-equality counts, mode and total checks per run, cohort totals and reported setup counts agree. The transcript additionally reported configuration and setup comparisons. The underlying 16 raw CSVs and private configuration snapshots remain local and have not been independently re-read for this report. The recorded source hashes can be used to check those files locally.

- [Cross-version case comparison](../../results/public/documentation_boundary_cross_version_comparison_2026-12-22.csv) — 52 rows; original Spanish text, expected label, eight selected labels and per-case correctness counts.
- [Run validation summary](../../results/public/documentation_boundary_csv_validation_2026-12-22.csv) — 16 rows; version IDs, raw source filenames and SHA-256, accuracy, setup counts and prediction stability.
- [Offline validator](../../src/validate_documentation_boundary_results.py) — standard-library script; run from the repository root with `python -m src.validate_documentation_boundary_results` when all original local CSVs are available. It refuses existing output paths. It does not call the API. The public derived files alone suffice to recompute run-1 label equality and cohort aggregates, not to revalidate raw hashes, repeat-run confidences or actual setup pages.

Both public CSVs preserve every cell from the supplied derived files, including trailing spaces in intent labels, with quoted CSV fields, UTF-8 without BOM and LF line endings. The checksums below distinguish supplied derived files from their normalized public copies, rather than the raw source hashes contained in the validation summary.

| File | Rows | Supplied SHA-256 | Public LF SHA-256 |
|---|---:|---|---|
| [documentation_boundary_cross_version_comparison_2026-12-22.csv](../../results/public/documentation_boundary_cross_version_comparison_2026-12-22.csv) | 52 | `b00ad1e2e8ac342a31143d74efffb5c793fe743aab679583e3a94e507cd479aa` | `10cd39bf0cf0333a25a7bac1af6643fc9d85700d3e123cce2bba2e29850c2661` |
| [documentation_boundary_csv_validation_2026-12-22.csv](../../results/public/documentation_boundary_csv_validation_2026-12-22.csv) | 16 | `05dbc1dbe940771cfaed245358d78ac95c5e52a9c1402b30cfea435b4e867623` | `618e5bbe92d3385fd6ab0fc9d8241393a61a5965786434929007a6c9c134addd` |

The new evidence is separate from the 17 December inventory and the Experiment 11 controlled probes. No additional agent changes or API calls were made during the offline validation or preparation of this report.
