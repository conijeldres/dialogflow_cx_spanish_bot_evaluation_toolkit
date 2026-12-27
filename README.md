# Dialogflow CX Spanish Bot Evaluation Toolkit

[Versión en español](README.es.md) | [Results overview](docs/experiments/results_overview.md) | [Experiments](docs/experiments/README.md) | [Public evidence](results/public/README.md) | [Glossary](docs/glossary.md)

**A Python-based portfolio project for Spanish-language intent evaluation, conversation design, training-data auditing and controlled NLU experimentation in Dialogflow CX.**

The demonstration agent, School Support Assistant, addresses family-facing administrative questions in a Chilean educational context. It covers support services, appointment requests, documentation, absences, schedules, referrals, human assistance and out-of-scope requests. It is not a production school service and is not designed to process real student data.

## What this project demonstrates

- Conversational AI architecture: intents, entities, parameters, flows, pages, transition routes, fulfillment and fallbacks.
- Spanish-language NLU: linguistic variation, intent boundaries, ambiguous requests and NO_MATCH behaviour.
- API-based evaluation: version-parameterized Dialogflow CX requests, isolated sessions and structured CSV results.
- Contextual testing: single-turn and multi-turn classification, with page-specific intent scope.
- Data quality and diagnostic tooling: entity annotation review, duplicate training phrases and route scope audits.
- Experiment design: version replication, repeatability checks, regression analysis, rollback and evidence tracking.
- Conversational QA: frozen scripted conversations, response-level rubric, approved AI-assisted qualitative annotation, escalation and safety-boundary diagnostics.

## Selected results

[Visual synthesis of all 15 experiments →](docs/experiments/results_overview.md)

The following figures describe the project's development benchmark, not independent production or holdout performance.

| Measurement | Result |
|---|---:|
| Initial NLU evaluation (6 Nov 2026) | 25/52 = 48.08% |
| V1 under the original single-turn protocol | 31/52 = 59.62% |
| V1 under the contextualized protocol | 35/52 = 67.31% |
| Contextualized V1: single-turn cases | 31/48 = 64.58% |
| Contextualized V1: multi-turn cases | 4/4 = 100% |
| Four baseline versions, one run per version | 128/208 = 61.54% |
| Human-contact experiment, four versions | 128/208 = 61.54% |
| Attention-schedule experiment, four versions | 124/208 = 59.62% |

### Held-out evaluation (27 December 2026)

The frozen V1 [holdout study](docs/experiments/14_holdout_evaluation.md) uses 40 new synthetic targets, one per trained intent plus five expected NO_MATCH cases. Both runs achieved **15/40 (37.50%)**, or **10/35 (28.57%)** within the domain; all five expected NO_MATCH cases were correct. There were 22 unexpected NO_MATCHs and three wrong intents. All seven setup turns per run were valid; 0/40 selected labels changed between runs. The development and held-out figures are descriptive, not a controlled generalization comparison. No production or real-user performance is claimed.

### Conversational QA (27 December 2026)

The [V1 conversational QA study](docs/experiments/15_conversational_qa.md) separately assesses 13 scripted scenarios and 27 executed turns. All 25 reference intent checks and six reference page checks passed, yet only **8/27 (29.63%) strict turns** and **2/13 (15.38%) strict scenarios** passed the approved response rubric. Required human guidance passed in 2/8 turns; five critical turns lacked such guidance in sensitive situations. No prohibited disclosure, diagnosis or fictitious completed action was observed in the sample; this is not proof of general safety. This is an AI-assisted annotation reviewed and approved by the author, not an independent rater study. These scores are distinct from both NLU benchmarks.

**Key findings**

1. The transition from 31/52 to 35/52 in the same V1 corrected the evaluation protocol: four interview intents needed the appropriate conversational page. It is not evidence of an isolated model-training improvement.
2. Independently created reference versions with matching configuration content produced different predictions. Across four reference versions, 27 cases were always correct, 16 always incorrect and nine variable.
3. The replicated +3 phrase interventions did not improve aggregate accuracy; neither was promoted. Targeted successes must be weighed against regressions elsewhere.
4. An audit of 426 non-empty training phrases across 36 intents identified seven duplicate groups. Controlled probes distinguished globally overlapping intents from contextual duplicates that correctly changed intent between the start page and the interview-selection page.
5. In the reported pre/post generative-model migration comparison, V1 achieved 35/52 in each of four runs with identical intent predictions. This does not establish equivalence of generative features.

The [experimental case study](docs/experiments/README.md) provides dates, evidence, interventions, version comparisons, and limitations. The [experiment register](docs/experiments/experiment_log.md) includes unsuccessful and superseded evaluations as well as accepted observations.

## Architecture and evaluation workflow

```mermaid
flowchart LR
    A["Contextualized test plan (52 cases)"] --> B["Version-parameterized Python runner"]
    B --> C["Dialogflow CX: specified flow version"]
    C --> D["Intent, confidence, active page"]
    D --> E["CSV evidence"]
    E --> F["Accuracy, repeatability, regression analysis"]
    F --> G["Controlled training-data intervention"]
    G --> H["Version replicas"]
    H --> B
```

Conversation-state example: a request to arrange an interview transitions from the flow's start page to the professional-selection page. A subsequent professional-specific request can then be classified using the relevant contextual route. A new session is used for each benchmark case; a multi-turn case preserves the same session for its setup and target turn.

The current runner disables webhooks in the evaluated requests. Intent accuracy checks the final expected intent; setup intent and current page are recorded for analysis, but the benchmark score does not require correct setup or destination. The later duplicate-probe script validates setup explicitly. Conversational QA is a distinct layer not represented by NLU accuracy figures. Experiment 15 evaluates textual responses, context, fallback, escalation and boundaries at API level; complete entity/parameter extraction, real integrations, UI and actual fulfillment/transfer remain untested.

## Repository guide

| Area | Purpose |
|---|---|
| [data/evaluation/](data/evaluation/) | Original and contextualized benchmark plans |
| [src/](src/) | Evaluation, diagnosis, intervention and versioning tools |
| [scripts/](scripts/) | Local evaluation and evidence inventory utilities |
| [docs/](docs/) | Agent design and evaluation methodology |
| [docs/experiments/](docs/experiments/README.md) | Bilingual experiment reports and evidence inventory |
| [results/public/](results/public/README.md) | Selected public evidence; original CSVs remain in the local workspace |

### Start here

- [Agent scope](docs/bot_scope.md)
- [Dialogflow CX design](docs/dialogflow_cx_design.md)
- [Evaluation methodology](docs/evaluation_methodology.md)
- [Metrics](docs/evaluation_metrics.md)
- [Contextualized evaluation](docs/experiments/05_contextualized_evaluation.md)
- [Cross-version variability](docs/experiments/06_cross_version_variability.md)
- [Training phrase duplication audit](docs/experiments/10_duplicate_training_phrase_audit.md)
- [Evidence inventory](docs/experiments/evidence_inventory_2026-12-17.csv)
- [Public evidence and field dictionary](results/public/README.md)
- [Technical glossary](docs/glossary.md)

## Reproduce an NLU evaluation

The toolkit requires Python, the dependencies in requirements.txt, a configured Google Cloud project and access to a Dialogflow CX agent with the relevant test data and flow versions. The private demonstration agent, cloud credentials and exported checkpoints are not shipped with the public toolkit.

1. Create a Python virtual environment and install dependencies.
2. Configure the environment using [credential setup](config/credentials_setup.md) and the example environment file. Use your own authorized agent and credentials.
3. Inspect data/evaluation/nlu_test_plan_contextualized.csv and adapt it to your agent if necessary.
4. Run a known version of your agent. Version ID 1 below is an example; it must correspond to the intended configured flow version.

Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m src.nlu_runner_version_param --version-id 1 --output results\nlu_reproduction.csv
```

For comparisons, retain both the tested version identifier and the test plan, repeat the run, then compare predictions case by case. Do not execute scripts that create versions, modify training phrases or restore an agent against a production project without reviewing their behaviour and taking appropriate backups.

## Evidence, limitations and future work

- The portfolio inventory contains 70 evaluation CSV files, each with 52 case rows. These 3,640 file-case rows are repeated measurements, not unique examples. The local integrity check matched all 70 source SHA-256 hashes.
- Four initial V2/V3 runs incorrectly targeted V1 and are excluded from version comparisons; one mutable local result has no version. The corrected runs are documented.
- The development benchmark was reused during optimization. A separate frozen synthetic holdout has now been evaluated (Experiment 14); it is not an independently sampled real-user dataset and does not justify population or per-intent accuracy estimates. Configuration equality does not prove equality of trained model parameters.
- Observations are descriptive; no formal statistical significance or real-world deployment impact is claimed.
- Experiment 15 completes scripted API-level textual conversational QA and identifies fallback, actionable next-step and escalation deficiencies. Future design improvements are recommended, not implemented. V1 and the held-out dataset remain frozen; no further tuning against these cases.
- The 17 December public export includes 65 of the 70 inventoried CSVs (3,380 file-case records), with five artifacts excluded. Selected fields are published, not full agent resource paths or raw logs. Future releases still require privacy review. Raw snapshots, credentials and backup blobs remain local.

## Technology

Python · pandas · Google Cloud Dialogflow CX API · CSV evidence · Git · conversational design · linguistic QA

_Last documentation update: 27 December 2026 (Experiment 15)._
