# 14. Held-out evaluation of V1

[Versión en español](14_holdout_evaluation.es.md) | [Experiment index](README.md) | [Project home](../../README.md)

**Date:** 27 December 2026 · **Status:** completed and validated offline; no promotion or retraining.

## 1. Design and prior freeze

After closing exploratory optimization in [Experiment 13](13_certificate_delivery_boundary_analysis.md), V1 was retained as the reference before holdout results were observed. Selection was not adjusted after observing these data. The aim was to test recognition of new requests against the available development material, not to improve the known development score again.

The private inventory recovered from the 22 December V1 snapshot verified 36 intents, 426 training phrases, 52 contextualized development cases and 384 distinct historical texts extracted from 95 local sources. Their normalized union contained 584 distinct texts. Normalization uses NFKD, casefold, removal of diacritics and punctuation, and whitespace collapse. All 40 target texts are mutually unique and have no normalized matches in the inventory. Textual similarities were also reviewed descriptively; absolute semantic independence and coverage of every historical interaction are not claimed.

The [frozen plan](../../data/evaluation/nlu_holdout_v1_2026-12-27.csv) contains 35 in-domain cases (one per intent with training phrases) and five out-of-scope or ambiguous cases with NO_MATCH expected. Default Negative Intent is excluded because it has no training examples or direct routes in the snapshot. There are 34 single-turn and six multi-turn cases. Seven setup turns deliberately use known phrases, not novel targets: five professional-selection cases need one setup turn and HU009, interview procedure, needs two. The snapshot audit found no unresolved direct intent references or route groups; planned direct scope was checked offline, not fulfillment success.

Texts, labels, version and scoring rule were fixed before requests. The runner checked plan and inventory fingerprints and required explicit approval of the plan hash after a no-request dry run. Two runs used the same V1, with a fresh session per case and one shared session within each case's setup and target turns. Webhooks were disabled through the existing versioned runner. Repetition evaluates stability within that version, not two new samples or two training runs.

- **Case success:** valid setup (expected intent, INTENT match type and expected page when required) plus correct target. Invalid setup skips the target and counts as a failed case.
- **Correct target:** exact expected label and INTENT match type; for NO_MATCH, actual NO_MATCH match type is required. The trailing space in `Seguimiento derivación ` is preserved.
- **Executed-target accuracy:** correct targets / executed targets, reported separately from case success. Final destination, response text, entity extraction and task completion are not scored.

| Frozen artifact | SHA-256 |
|---|---|
| Canonical V1 configuration JSON | `4c76f6b6098071d6891c2ee06d568c33703375d93a87984f25cb2c9be4cc17f5` |
| Private reference inventory (bytes) | `ac5e3b34e41a2bfbd20ec89b73a40324f8a504786a6c44b5c49122347c50fcaa` |
| Frozen CSV plan (bytes; UTF-8 with BOM, LF) | `82a0e3735a03712dddae1d926bf8e25d490e56787a2656cc070d8e2d978c2507` |

Fingerprints neither identify nor verify model weights. The runner records the requested version, not a fingerprint of the service's inference parameters.

## 2. Results per run

The offline validator checked both original CSVs against the plan, verified 40 case IDs, hashes, the common requested V1 resource path, scoring, setup pages, flags, confidence values and call counts. Both runs executed 40 targets, had 7/7 valid setup turns and made 47 application-level detect calls each. These are 80 file-case rows for **40 unique cases** and 94 calls in total, not 94 evaluation cases.

| Measurement | Run 1 | Run 2 |
|---|---:|---:|
| Case success (setup + target) | 15/40 = 37.50% | 15/40 = 37.50% |
| Executed-target accuracy | 15/40 = 37.50% | 15/40 = 37.50% |
| Single-turn | 13/34 = 38.24% | 13/34 = 38.24% |
| Multi-turn | 2/6 = 33.33% | 2/6 = 33.33% |
| In-domain | 10/35 = 28.57% | 10/35 = 28.57% |
| Expected NO_MATCH (out-of-scope or ambiguous) | 5/5 = 100% | 5/5 = 100% |
| Valid setup turns | 7/7 | 7/7 |
| Unexpected in-domain NO_MATCH | 22/35 | 22/35 |
| In-domain intent confusions | 3/35 | 3/35 |
| Out-of-scope/ambiguous requests assigned to INTENT | 0/5 | 0/5 |

### Descriptive breakdown (Run 1)

| Family | Correct/cases |
|---|---:|
| Greeting | 0/1 |
| Support services | 0/1 |
| Interviews | 3/7 |
| Contact | 2/6 |
| Documentation | 0/5 |
| Absences | 1/5 |
| Schedules | 1/5 |
| Referrals | 3/5 |
| Out-of-scope or ambiguous | 5/5 |

The second run has identical counts. The 22 unexpected NO_MATCH results account for 22/25 = 88% of errors, with three intent confusions accounting for the remainder. Overall accuracy includes five correctly rejected targets; in-domain accuracy is reported separately to expose weak recognition coverage.

## 3. Stability, confidence and linguistic analysis

Selected labels, match types, returned pages and setup fields did not change (0/40 paired cases for each comparison). Only one target-confidence cell changed: HU007, from 0.8009913564 to 0.7939800620 (absolute difference 0.0070112944). The CSVs are not byte-identical. This establishes observed label stability in these two runs, not universal determinism.

| Case | Expected → predicted intent (both runs) | Confidence |
|---|---|---:|
| HU002 | Servicios de apoyo → Horario de clases | 0.586409 |
| HU004 | Entrevista Psicopedagogía → Contacto equipo de apoyo | 0.516771 |
| HU033 | Derivación interna → Derivación externa | 0.923371 |
| HU018 | Entrega de documentos → NO_MATCH | 0.676865 |

HU002 mentions support for following lessons, yet shifts towards class schedules. HU004 has valid professional-selection context, but the selected label is contact rather than interview. HU033 explicitly says "del mismo colegio, sin salir del establecimiento" (within the same school), yet the external referral label has high confidence. HU018 asks where to deliver a certificate already obtained, but returns NO_MATCH despite the reported confidence. These cases show that confidence does not guarantee correct classification; it is not treated as a calibrated probability, and a hidden underlying intent score is not inferred for NO_MATCH. Of the 22 unexpected NO_MATCH cases, 21 return approximately 0.3 and one (HU018) returns 0.676865. All five expected NO_MATCH cases return approximately 0.3.

All documentation targets failed (0/5) and four of six multi-turn targets failed despite valid setup. This is observed weak recognition on this set, not proof that architecture or any one linguistic phenomenon causes all failures. The active page does not demonstrate that the requested service was provided. Five expected NO_MATCH outcomes do not establish the quality, privacy or safety of fallback text; those require conversational QA.

## 4. Comparison and decision

V1 achieved 35/52 (67.31%) on the contextualized development benchmark. The holdout obtains 15/40 (37.50%), a descriptive difference of (15/40 − 35/52) × 100 = −29.81 percentage points. This is not a controlled generalization comparison: intent distribution, difficulty, NO_MATCH proportion and scoring rule differ (the holdout requires valid setup and match type). The difference is not evidence of temporal degradation of the same model.

The holdout was drafted with AI assistance in the same workflow that studied the benchmark, and approved before requests; coverage was purposive; it is not a random or blinded sample of real requests. Each trained intent has only one target case and the historical corpus may omit prior tests. This does not support per-intent accuracy estimates, population inference or causal conclusions. Retain the frozen reference with its limitations; do not promote or retrain any version, retune against the holdout or deploy to production. The next phase evaluates end-to-end conversational behavior, including fallback and escalation, without reusing the holdout result as an optimization target.

## 5. Evidence and reproducibility

- [Frozen dataset](../../data/evaluation/nlu_holdout_v1_2026-12-27.csv): 40 cases, seven planned setup turns.
- [Public prediction projection](../../results/public/holdout_v1_predictions_2026-12-27.csv): 80 rows from two runs; omit only `tested_flow_version` (private resource path) and add `run` and `version_id`. All other original fields and values are retained.
- [Run-validation summary](../../results/public/holdout_v1_run_validation_2026-12-27.csv): two rows with recalculated metrics and stability versus Run 1.
- [Inventory preparer](../../src/prepare_holdout_reference.py), [holdout runner](../../src/nlu_runner_holdout_v1.py) and [offline validator](../../src/validate_holdout_results.py). The first two require the corresponding private artifacts; the inventory hash pins the archived original file, which may not be recreated byte-for-byte after local sources change. The runner does not make requests without `--execute` and the approved hash.

From the repository root, `python -m src.validate_holdout_results` checks the public plan, recalculates metrics and checks stability and the summary without credentials. With `--raw`, it also verifies the two archived original CSVs and their common requested V1 resource. `--raw --export-dir NEW_DIRECTORY` regenerates the two public CSVs without overwriting existing files. Public mode cannot check removed paths, original bytes or the private inventory and does not verify current agent state. The plan's line-ending rule preserves its hash at checkout. No additional API requests were made for publication.

| CSV | SHA-256 of bytes |
|---|---|
| Original Run 1 | `fa340bb7442b7939c3c67b9964c3da37633ae4b3ff01d27add4afe668b2ae59c` |
| Original Run 2 | `e925cae4e62a2a033d4a05160bafb9ff02945e20574e58639303cdca09f5a2b3` |
| Public projection (UTF-8, LF, quoted fields) | `79d9522ea168fbb5efd1a0c85eda27e7b9c442a309187f30c5bc6e5d2fb14ca1` |
| Public summary (UTF-8, LF, quoted fields) | `309c96bb06076c82ab726f997f1507e000664a2546c1bb5bd3e887b369526500` |

The original CSVs, private inventory, configuration snapshots and credentials are outside GitHub. The 80 holdout rows remain separate from the historical 3,380 development records and diagnostic probes.
