# 11. Documentation intent boundary analysis

[Versión en español](11_documentation_intent_boundary_analysis.es.md) | [Experiment index](README.md) | [Project home](../../README.md)

- **Date:** 22 December 2026
- **Status:** completed read-only diagnostic; no candidate training or promotion performed.
- **Reference cohort:** V1, V4, V5 and V6 (the four baseline versions from [Experiment 06](06_cross_version_variability.md)).

## Objective

Investigate three persistent development-benchmark errors involving `Documentos requeridos` (required documents): TU022, TU024 and TU025. The diagnostic distinguishes competition between a general and a specific intent, overlap between service domains, implicit references, Chilean lexical variation and conversational scope. It follows the [global duplication audit](10_duplicate_training_phrase_audit.md), rather than adding more training phrases immediately.

## 1. Read-only structural audit

The local audit on 22 December inspected 11 of 11 selected intents, 171 training phrases and 102 annotated phrase parts. The returned V1 and draft configuration JSON was identical and remained unchanged during this audit. This checks configuration, not equivalence of trained models. Two previously identified exact duplicate groups occurred among the selected intents: “Quiero saber qué documentos piden” (two intents) and “Necesito entregar un certificado” (three intents).

| Intent | Training phrases | Observed route behavior |
|---|---:|---|
| Documentación | 25 | Flow-level route opens `Opciones de documentación`, with a menu of document-related topics. |
| Documentos requeridos | 17 | Flow-level direct response; no target page. |
| Entrega de documentos | 10 | Flow-level direct response about submission channels; no target page. |

The general and specific document intents share the flow-level scope in V1. Neither of their inspected direct routes has a condition or a configured webhook. Their static messages describe a demonstration rather than actual school requirements. Direct-route inspection is not an exhaustive reachability or fulfillment evaluation. In particular, `Procedimiento entrevista` has five page-level routes, but the three benchmark texts here are expected to match `Documentos requeridos`.

Some entity annotations appear linguistically inappropriate (e.g., “sé” as a city, “no” as a number); their causal effect was not isolated. They are not changed in this diagnostic.

## 2. Controlled probe design

One target attempt per condition per frozen version, new session per condition/version; contextual probes reuse the session after a validated setup turn. The local probe script passes the selected flow version to the parameterized runner, with webhooks disabled. The setup utterance is “Quiero consultar sobre documentos”; required preparation: `Documentación` on `Opciones de documentación`. The target is skipped if setup fails.

- 25 conditions × 4 versions = 100 executed target trials (22 Start Page conditions and three contextual conditions).
- 12/12 preparation turns succeeded, with reported confidence 1.0.
- 35 `OK`, 49 `FAIL`, 16 `OBSERVE` records. The last category covers duplicate, conflicting training-owner/semantic-target and underspecified probes. A semantic preference is a design hypothesis, not an independent annotation consensus.
- Total completed turns represented: 100 target + 12 setup = 112. This is not an invoice or an account usage total.

The probe set intentionally includes exact training phrases and selected development cases. These status counts are **not** a new benchmark accuracy or holdout estimate. The source CSV contains one row for each unique (probe ID, version ID) pair; all targets executed.

## 3. General versus specific intent boundary

| Probe | Spanish utterance | Training owner | Prediction across V1/V4/V5/V6 |
|---|---|---|---|
| D01 | Quiero consultar sobre documentos | Documentación | Documentación, 4/4 |
| D02 | Quiero saber qué documentos piden | Both document intents | Documentos requeridos, 4/4 |
| D03 | ¿Qué papeles tengo que llevar? | Documentación | Documentación, 4/4 |
| D04 | ¿Qué papeles debo llevar? | Documentos requeridos | Documentos requeridos, 4/4 |
| D05 | Necesito saber qué documentos debo presentar | Documentación | Documentación, 4/4 |
| D06 | ¿Qué documentos debo presentar? | Documentos requeridos | Documentos requeridos, 4/4 |

All six conditions reported confidence 1.0 in all four versions. D02, D03 and D05 are observation-only, not scored errors. Near-equivalent requests for required documents receive different labels according to their training ownership, producing different routing behavior: the general intent opens a menu; the specific intent directly responds. This supports a boundary-refinement hypothesis, not proof that the duplicate or any particular phrase caused a benchmark error.

## 4. Contrastive linguistic analysis

The following counts measure matches to the stated semantic target, `Documentos requeridos`, across the four reference versions. All original Spanish utterances remain unchanged in both languages.

### TU022 — communicative objective versus referral topic

| Probe | Text | Target matches | Other predictions |
|---|---|---:|---|
| D10 | ¿Qué papeles piden? | 4/4 | — |
| TU022 | ¿Qué papeles piden para hacer la derivación? | 0/4 | Solicitar derivación (V1/V6); Seguimiento derivación (V4/V5) |
| D11 | ¿Qué papeles piden para la derivación? | 0/4 | Same split |
| D12 | ¿Qué documentos piden para hacer la derivación? | 0/4 | Same split |

The referral topic coincides with a systematic change in predictions, even when *papeles* is replaced by *documentos*. This is compatible with topic–intent competition; it does not reveal the internal decision mechanism.

### TU024 — implicit reference and interview context

| Probe | Text | Target matches | Other predictions |
|---|---|---:|---|
| D13 | ¿Hay que llevar algo? | Not scored | NO_MATCH (4/4) |
| TU024 | ¿Hay que llevar algo para la entrevista? | 0/4 | NO_MATCH (4/4) |
| D14 | ¿Hay que llevar algún documento para la entrevista? | 0/4 | Horario de entrevistas (V1/V4); Documentación (V5/V6) |
| D15 | ¿Hay que llevar algún documento? | 0/4 | Documentación (4/4) |

The explicit document reference changes the selected outcome but does not recover the semantic target. In D15, the general intent is selected with confidence 0.956–0.988 (rounded to three decimals), illustrating that high reported confidence does not guarantee semantic correctness.

### TU025 — Chilean lexical variation

| Probe | Text | Target matches |
|---|---|---:|
| TU025 | No cacho qué documentos tengo que presentar | 0/4 |
| D17 | No sé qué documentos tengo que presentar | 0/4 |
| D18 | ¿Qué documentos tengo que presentar? | 0/4 |
| D16 | no sé qué documentos solicitan | 4/4 (exact training phrase) |
| D19 | no cacho qué documentos solicitan | 3/4 |

The first three conditions all select `Documentación`; D19 selects that general intent only in V6. Replacing or removing *no cacho* alone does not correct the original case, while the colloquial variant of the exact training phrase is recognized in three versions. The evidence does not support attributing the error solely to Chilean lexical variation.

## 5. Conversational context

| Benchmark case | From Start Page | After validated documentation menu | Prediction agreement |
|---|---:|---:|---:|
| TU022 | 0/4 | 0/4 | 4/4 |
| TU024 | 0/4 | 0/4 | 4/4 |
| TU025 | 0/4 | 0/4 | 4/4 |
| **Total** | **0/12** | **0/12** | **12/12** |

All three original cases reproduce the historical baseline labels across the four versions, and none changes its selected intent when preceded by the tested setup (some confidence values differ). Unlike the page-scoped interview cases in [Experiment 05](05_contextualized_evaluation.md), the tested documentation context does not resolve these errors. This does not rule out other contexts or route designs.

## 6. Decision and proposed follow-up

The controlled evidence motivates testing a narrower general intent rather than adding another set of paraphrases. Proposed intervention: remove only these three existing phrases from `Documentación`:

- “¿Qué papeles tengo que llevar?”
- “Necesito saber qué documentos debo presentar”
- “¿Debo llevar algún documento?”

The first two are D03/D05; the third is an existing training phrase similar to D15, not D15 itself. Retain the exact duplicate D02 for now because all four reference versions selected the specific intent. Its treatment would be a separate intervention.

Before applying the proposal: recheck baseline/draft equality, preserve a checkpoint and use a dry run to validate exact phrase presence. If applied, preserve all other phrases, routes, entities, annotations and NLU settings; verify the structural delta, then evaluate independent candidate versions against the four reference versions with the unchanged 52-case contextualized development benchmark. Compare target-case correct-version counts, preserved always-correct cases and global regressions. Keep the original reference versions. No improvement is claimed and no candidate is promoted in Experiment 11.

## Evidence and reproducibility

- [Public controlled-probe CSV (100 rows)](../../results/public/documentation_controlled_probes_2026-12-22.csv), lossless field-and-row export from the supplied local `documentation_controlled_probes_run1_2026-12-22.csv` after reviewing its fields and contents (UTF-8 without BOM, LF line endings). Original SHA-256: `de3e2b62c66fd218dd76ccc973a2b577bccd7097c7df425cd243bdda2705af35`. Normalized LF public projection SHA-256: `ec45bc0a8ada861743823545b276e2ea05ffbfbdc86dd795aa1666a2cc220769`.
- Local audit: `documentation_intents_diagnostic_2026-12-22.txt` (SHA-256: `64d66f9ccd00f24c70b7f520e185d319bc029511c5ff94107832856f70b708b5`); structural findings above derive from that supplied log. The full audit and resource configuration are not included in the public selection.
- Local scripts: `src/diagnose_documentation_intents.py`, `src/probe_documentation_intents.py`; shared runner: [nlu_runner_version_param.py](../../src/nlu_runner_version_param.py). The first two scripts require separate review before publication; no new live run was performed to write this report.

The first probe attempt was blocked by a billing-disabled API error; the successful CSV was produced after the account update. Failed execution attempts are not classification failures and are excluded from these counts.

The published CSV permits offline reproduction of the reported counts and contrasts, not reproduction of the trained model. One target trial per condition/version, deliberately selected probes, the four related reference versions and subjective semantic targets limit generalization. No independent holdout, causal attribution, end-to-end conversation success or real-user performance is established.

[Public evidence guide](../../results/public/README.md) · [Experiment register](experiment_log.md)
