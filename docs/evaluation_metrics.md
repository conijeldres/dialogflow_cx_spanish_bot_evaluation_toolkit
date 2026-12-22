# Evaluation Metrics

[Versión en español](evaluation_metrics_es.md) | [Project home](../README.md)

**Scope:** Sections 1–10 describe the manual QA protocol and its proposed metrics. Section 11 distinguishes the automated experimental protocol.

This document defines the evaluation criteria used by the `dialogflow_cx_spanish_bot_evaluation_toolkit`.

The goal of the toolkit is to evaluate how reliably a Dialogflow CX agent classifies Spanish user utterances and routes them to the expected conversational state.

The evaluation separates:

- intent classification,
- page routing,
- no-match behavior,
- improvement after training changes,
- ambiguous utterances.

---

## 1. Intent Accuracy

Intent Accuracy measures how often the detected intent matches the expected intent.

Formula:

```text
Intent Accuracy =
Correct intent predictions
--------------------------
Total evaluable utterances
```

Example:

```text
Expected intent: Derivaciones
Detected intent: Derivaciones
Result: Correct
```

In the manual protocol, ambiguous cases are recorded separately from primary intent accuracy. The automated benchmark uses a different rule, described at the end of this document.

---

## 2. Page Accuracy

Page Accuracy measures whether the conversation reaches the expected Dialogflow CX page.

Formula:

```text
Page Accuracy =
Correct page predictions
------------------------
Total evaluable utterances
```

Example:

```text
Expected page: Opciones derivaciones
Actual page: Opciones derivaciones
Result: Correct
```

This metric complements Intent Accuracy because an intent can be correctly detected while the conversation still transitions to an unexpected page.

---

## 3. No Match Rate

No Match Rate measures how often Dialogflow CX fails to detect an intent.

A No Match occurs when:

```text
actual_intent = empty
```

Formula:

```text
No Match Rate =
No Match cases
--------------
Total evaluable utterances
```

Example:

```text
Utterance:
¿Quién podría orientarme en el colegio?

Detected intent:
None

Result:
No Match
```

A high No Match Rate may indicate insufficient semantic coverage in the training phrases.

---

## 4. Improvement Rate

Improvement Rate measures how many initially failing test cases become successful after modifying the training dataset.

A case is considered improved when the same `test_id` contains:

```text
Iteration 1 → FAIL
Iteration 2 → PASS
```

Example:

```text
DER-001 iteration 1
FAIL

DER-001 iteration 2
PASS
```

Formula:

```text
Improvement Rate =
Initially failing cases later corrected
---------------------------------------
Initially failing cases with reevaluation
```

This metric helps document whether changes to training phrases actually improve the agent.

---

## 5. Ambiguous Cases

Some user utterances may reasonably correspond to more than one intent.

These cases should not automatically be counted as classification errors.

Two categories are currently used:

### AMBIGUOUS_ACCEPTABLE

The agent chooses one of several semantically reasonable intents.

Example:

```text
Quiero hablar con alguien del colegio por mi hijo
```

Possible interpretations:

```text
Entrevistas
Contacto equipo de apoyo
```

If the agent selects one of these reasonable alternatives, the result can be marked:

```text
AMBIGUOUS_ACCEPTABLE
```

### AMBIGUOUS_NO_MATCH

The utterance is genuinely ambiguous and the agent produces no intent match.

Example:

```text
¿Quién podría orientarme en el colegio?
```

Possible interpretations:

```text
Contacto con una persona
Servicios de apoyo
```

These cases are recorded separately from the primary accuracy calculation.

---

## 6. Status Values

The manual evaluation dataset currently uses the following status values:

### PASS

The detected intent and conversational routing match the expected behavior.

### FAIL

The agent detects the wrong intent or produces a No Match for a case with a clear expected intent.

### AMBIGUOUS_ACCEPTABLE

The utterance has more than one reasonable interpretation and the agent selects an acceptable one.

### AMBIGUOUS_NO_MATCH

The utterance is genuinely ambiguous and the agent produces a No Match.

---

## 7. Iterations

Each test case has a stable `test_id`.

The `iteration` field records repeated evaluations after changes to the agent.

Example:

```text
DER-001, iteration 1 → FAIL
DER-001, iteration 2 → PASS
```

This allows the toolkit to preserve the complete evaluation history instead of overwriting previous results.

---

## 8. Primary Evaluation Dataset

The manual evaluation file is located at:

```text
results/manual_evaluation.csv
```

Its current structure is:

```text
test_id
iteration
utterance
expected_intent
actual_intent
expected_page
actual_page
status
change_applied
notes
```

---

## 9. Future Metrics

The automated pipeline now performs the intent and accuracy comparisons described at the end. Additional metrics proposed for reporting include:

- Precision per intent
- Recall per intent
- F1-score per intent
- Confusion matrix
- Confidence score statistics
- Intent-level No Match Rate
- Accuracy before and after training changes

These metrics should be calculated only on test cases with a single clearly defined expected intent.

Ambiguous cases should be reported separately.

---

## 10. Evaluation Principle

The toolkit should distinguish between:

```text
MODEL ERROR
```

The utterance has a clear expected intent, but the agent predicts another intent or produces No Match.

```text
DATASET COVERAGE ISSUE
```

The intent is appropriate, but the training phrases do not sufficiently represent the user's formulation.

```text
INTENT OVERLAP
```

Two or more intents contain semantically similar training phrases and compete for the same utterance.

```text
GENUINE AMBIGUITY
```

The user utterance can reasonably correspond to more than one intent.

The purpose of the toolkit is not only to measure accuracy, but also to help identify why an error occurred and whether changes to the training data improve the agent.

## 11. Automated NLU benchmark metrics

| Metric / concept | Operational definition |
|---|---|
| Intent accuracy | Cases where final expected intent = final predicted intent, divided by all 52 evaluated cases. Includes expected NO_MATCH. |
| Single-turn result | Correct cases divided by the 48 single-turn cases in the contextualized plan. |
| Multiturn result | Correct final intents divided by the 4 multiturn cases. Not equivalent to full conversational success. |
| Prediction change | Cases whose predicted intent changes across two comparable runs. |
| Improvement / regression | Incorrect-to-correct / correct-to-incorrect transition for the same case. |
| Cohort comparison | Sum of correct results over 52 cases × 4 versions = 208 version-case observations; not 208 independent utterances. |

The runner represents responses without a named intent match as NO_MATCH; match_type and confidence are retained for diagnostics. Expected NO_MATCH can be correct; unexpected NO_MATCH is an error. Confidence is not treated as a guarantee of correctness or a calibrated probability.

The manual ambiguity exclusion rule **does not apply** retrospectively to the 52-case benchmark. Automated intent accuracy does not require a correct page or setup. See [methodology](evaluation_methodology.md), [contextualized evaluation](experiments/05_contextualized_evaluation.md) and [public evidence](../results/public/README.md).
