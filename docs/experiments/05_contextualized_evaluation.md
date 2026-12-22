# Contextualized single-turn and multiturn evaluation

[Versión en español](05_contextualized_evaluation.es.md) | [Project home](../../README.md) | [Experiment index](README.md)

Retrospective record, 2026-12-17. Metrics come from the local inventory; case-level observations come from previously shared run and audit logs, unless otherwise indicated. See [evidence inventory](evidence_inventory_2026-12-17.csv). Raw CSVs and agent state have not been independently inspected in this documentation session.

## Methodological correction

The original single-turn protocol mislabeled four page-specific interview cases as failures when the relevant route was not active. A route inventory found Entrevistas leading into Seleccionar profesional entrevista; the professional-specific intents were defined there.

The updated test plan retains 52 test cases: 48 single-turn and 4 multiturn (TU014, TU015, TU017, TU021). Each multiturn case starts with Quiero solicitar una entrevista, then the original utterance in the same session. Each test has its own session. The current version runner uses the specified flow version and disables webhooks.

| Protocol | Correct | Accuracy |
|---|---:|---:|
| V1 original single-turn | 31/52 | 59.62% |
| V1 contextualized | 35/52 | 67.31% |
| Contextualized single-turn | 31/48 | 64.58% |
| Contextualized multiturn | 4/4 | 100% |

The 4 additional correct cases correspond to the 4 contextualized cases. This is a **protocol correction**, not a demonstrated training improvement. Psychopedagogy probes confirmed the setup and destination pages, and the shared extended multiturn summary reported 40/40 successes.

## Limitations

The benchmark runner's intent_correct compares the final predicted intent to expected_agent_intent. It records setup intent/page but does not require correct setup or destination page for its accuracy metric; the later duplicate probe explicitly verifies setup. Full end-to-end conversational QA is a separate assessment. Do not describe 4/4 as general conversation success.

## Reproduction

```powershell
.\.venv\Scripts\python.exe -m src.nlu_runner_version_param --version-id 1 --output results\nlu_v1_reproduction.csv
```

Inputs: `data/evaluation/nlu_test_plan_contextualized.csv`; evidence: `nlu_evaluation_results_version_1_run1_2026-11-13.csv`, `nlu_contextual_version1_run1_2026-11-13.csv`, `nlu_contextualized_v1_run1_2026-11-16.csv` and repetitions. Earlier contextual CSVs use test_mode rather than evaluation_mode; the inventory does not count modes from that older schema. Scripts: `src/build_contextualized_test_plan.py`, `src/test_psychoped_multiturn_v1.py`, `src/validate_page_only_multiturn_v1.py`.

**Published evidence:** [case-level predictions](../../results/public/nlu_predictions.csv) · [run summaries](../../results/public/nlu_run_summary.csv) · [evidence guide](../../results/public/README.md). Original references to historical CSVs, logs and scripts in the reports identify local artifacts; not all are published. Test input: [contextualized 52-case plan](../../data/evaluation/nlu_test_plan_contextualized.csv).
