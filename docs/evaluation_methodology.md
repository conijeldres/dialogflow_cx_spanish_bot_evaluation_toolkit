# Evaluation Methodology

[Versión en español](evaluation_methodology.es.md) | [Project home](../README.md)

## Project

Dialogflow CX Spanish Bot Evaluation Toolkit

## Purpose

This methodology defines how the School Support Assistant is evaluated across NLU quality, entity extraction, conversational routing, fallback behavior, escalation, privacy, and user usefulness.

The evaluation combines quantitative and qualitative analysis.

The goal is not only to measure whether the bot selects the expected intent, but also whether the full conversational behavior is appropriate, safe, and useful.

## Evaluation Layers

The project evaluates the bot at three levels:

1. NLU Evaluation
2. Entity and Parameter Evaluation
3. Conversational QA

These layers are assessed independently and can also be analyzed together to understand end-to-end conversational performance.

---

## 1. NLU Evaluation

### Objective

Measure whether the system correctly identifies the expected user intent from Spanish-language utterances.

### Input

The evaluation uses:

- `training_phrases_es.jsonl`
- `test_utterances_es.jsonl`

Training phrases are used to define the intent space.

The initial design separates training phrases from test utterances. The 52-case benchmark was reused during development; it is not an independent holdout.

### Test Set Design

The test set includes:

- unseen paraphrases;
- formal and informal Spanish;
- Chilean lexical variation;
- abbreviated requests;
- minor spelling variation;
- implicit subjects;
- ambiguous utterances;
- overlapping intent boundaries;
- sensitive requests;
- out-of-scope requests;
- explicit human escalation requests.

### Primary Metric

#### Intent Accuracy

Intent accuracy measures the proportion of test utterances for which the predicted intent matches the expected intent.

```text
Intent Accuracy =
correct intent predictions / total test utterances
```

## 2. Automated NLU protocol used in experiments

The operational input is the [contextualized plan](../data/evaluation/nlu_test_plan_contextualized.csv), with 52 cases: 48 single-turn and 4 multiturn (TU014, TU015, TU017 and TU021). The original plan remains in [nlu_test_set.csv](../data/evaluation/nlu_test_set.csv). The [version-parameterized runner](../src/nlu_runner_version_param.py) creates a fresh session per case and disables webhooks. For multiturn cases, setup and target share the session.

The implemented metric compares the final predicted intent with the expected intent, including cases where NO_MATCH is expected. It records active page and setup but does not require both to be correct for a case to count as correct. Entity, page, escalation, privacy and usefulness assessments are complementary QA layers; their results cannot be inferred from intent accuracy.

Experimental comparisons use the same cases per version, with repeated runs and case-by-case analysis. The [case study](experiments/README.md) documents the methodological change and limitations. [Public evidence](../results/public/README.md) permits inspection of predictions and counts without access to the private agent.
