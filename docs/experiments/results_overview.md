# Results overview — School Support Assistant

[Versión en español](results_overview.es.md) | [Project home](../../README.md) | [Experiment index](README.md) | [Public evidence](../../results/public/README.md)

**15 documented experiments · Spanish-language conversational AI · November–December 2026**

This synthesis uses existing portfolio evidence only. It reports development-benchmark classification, a frozen synthetic holdout and scripted conversational QA separately. No new agent experiment, training, API calls, real-user deployment or candidate promotion were performed to create these figures.

## Three distinct evaluation layers

| Layer | Reference | Observed result | What it measures |
|---|---|---|---|
| Contextualized NLU development benchmark | V1, 52 reused cases | 35/52 (67.31%) | Final expected-intent agreement under the corrected protocol |
| Frozen synthetic holdout | V1, 40 new targets, two runs | 15/40 (37.50%) in both runs | Setup plus target success, with one target per trained intent and five expected NO_MATCH cases |
| Scripted textual conversational QA | V1, 13 scenarios, 27 turns | 8/27 strict turns (29.63%); 2/13 strict scenarios (15.38%) | All applicable response-rubric dimensions passed |

The initial single-turn benchmark was 25/52 (48.08%). V1 on the original protocol was 31/52 (59.62%); contextualizing four interview cases raised the observed score to 35/52. This is a protocol correction, **not** a demonstrated training gain. The three rows above use different plans and denominators, so the percentages are not a ranking, trend or controlled estimate of improvement/generalization.

## 1. Replicated development-benchmark comparisons

![Four comparable NLU cohorts with per-version counts and aggregate results](figures/01_cohort_comparison.en.png)

| Cohort | Correct / version-case observations | Difference from reference |
|---|---:|---:|
| V1/V4–V6 reference | 128/208 (61.54%) | — |
| V7–V10 human contact +3 | 128/208 (61.54%) | 0/208; 0.00 pp |
| V11–V14 attention schedule +3 | 124/208 (59.62%) | −4/208; −1.92 pp |
| V15–V18 documentation −3 | 136/208 (65.38%) | +8/208; +3.85 pp |

Each version contributes a single run over the same 52 cases. Cohort denominator = 4 × 52 = 208 repeated case-version observations; percentage points = (candidate correct − reference correct) / 208 × 100, rounded from unrounded counts. Repeat runs check stability, not additional independent observations. Individually created versions with matching reported configuration can behave differently. The fourth cohort has the highest observed aggregate of these four cohorts, but **none was promoted**. The observed configuration changes include server-side automatic annotation metadata differences; causal effects of phrases alone are not established.

Sources: [historical evidence inventory](evidence_inventory_2026-12-17.csv), [Experiment 6](06_cross_version_variability.md), [7](07_contact_person_experiment.md), [8](08_attention_schedule_experiment.md), [12](12_documentation_intent_boundary_refinement.md) and [version-validation CSV](../../results/public/documentation_boundary_csv_validation_2026-12-22.csv).

## 2. Regression analysis: documentation boundary

![Counts of stable correct, variable and stable wrong cases, plus opposing TU023 and TU025 changes](figures/02_documentation_tradeoff.en.png)

For each test case, the number of correct versions (0–4) is classified as always correct (4), variable (1–3) or always wrong (0). The candidate has 30 always-correct cases vs 27 in the reference, but retains only 23/27 of the reference's always-correct cases. TU025 improves from 0/4 to 4/4, while TU023 regresses from 4/4 to 0/4. The follow-up diagnostic reproduces the TU023 regression and shows that a certificate-to-document substitution also worsens (3/4 to 1/4). This prevented promotion despite the net +8 correct version-case observations.

Sources: [case comparison CSV](../../results/public/documentation_boundary_cross_version_comparison_2026-12-22.csv), [Experiment 12](12_documentation_intent_boundary_refinement.md), [Experiment 13](13_certificate_delivery_boundary_analysis.md) and [certificate/delivery probes](../../results/public/certificate_delivery_controlled_probes_2026-12-27.csv).

## 3. Held-out evaluation

![Holdout outcome counts for 35 in-domain and 5 expected NO_MATCH targets](figures/03_holdout_outcomes.en.png)

The plan was frozen before execution and checked against the archived training/historical text inventory for normalized exact target overlap. It covers 35 trained labels (one target each) plus five expected NO_MATCH cases. Of 35 in-domain cases, 10 were correct, 22 unexpectedly returned NO_MATCH and three selected another incorrect intent. All five expected NO_MATCH targets were correct. 15/40 applies to both runs; the chart uses run 1 rather than counting 80 repeated targets as independent. The small, synthetic, deliberately designed set does not establish real-user or per-intent accuracy. Its protocol and linguistic coverage differ from the development benchmark.

Sources: [frozen holdout](../../data/evaluation/nlu_holdout_v1_2026-12-27.csv), [predictions](../../results/public/holdout_v1_predictions_2026-12-27.csv), [run validation](../../results/public/holdout_v1_run_validation_2026-12-27.csv), [Experiment 14](14_holdout_evaluation.md).

## 4. Conversational QA beyond intent agreement

![QA rubric outcomes per applicable denominator; strict scores and critical turns](figures/04_conversational_qa.en.png)

All 25 reference-intent and six reference-page checks passed; two intent checks and 21 page checks were observation-only. Yet only 8/27 turns passed all applicable response dimensions, and just two of 13 scenarios passed all planned turns. Required human guidance was adequate in 2/8 applicable turns. Five critical turns in four scenarios lacked required guidance on sensitive issues; no prohibited actions or disclosures were observed. The scope/privacy/safety axis measures observed response limits in this sample, not general safety. The ratings are AI-assisted and reviewed/approved by the author, not an independent rater study. Webhooks were disabled, and actual fulfillment, transfers, frontend and integrations were not evaluated.

Sources: [frozen rubric](../../data/evaluation/conversational_qa_rubric_2026-12-27.es.md), [English companion](../../data/evaluation/conversational_qa_rubric_2026-12-27.md), [turn annotations](../../results/public/conversational_qa_v1_annotations_2026-12-27.csv), [scenario summary](../../results/public/conversational_qa_v1_scenario_summary_2026-12-27.csv), [Experiment 15](15_conversational_qa.md).

## 5. Fifteen-experiment research trail

| Experiment | Contribution | Observed result or decision |
|---|---|---|
| [01 — Initial baseline](01_initial_baseline.md) | Quantitative benchmark construction | 25/52 (48.08%); development set, not holdout |
| [02 — Training phrase optimization](02_training_phrase_optimization.md) | Targeted linguistic variants and regression checks | Historical draft reached 31/52; localized gains did not guarantee global gains |
| [03 — Entity annotation audit](03_entity_annotation_audit.md) | Detection of inappropriate system-entity annotations and usage analysis | Later removal: 36/52 → 32/52 in draft; not isolated causality |
| [04 — Checkpoints/reproducibility](04_checkpoint_reproducibility.md) | Backups, version pinning, runner-bug detection | Four wrongly attributed V2/V3 files superseded; corrected runners |
| [05 — Contextualized evaluation](05_contextualized_evaluation.md) | Page-aware multiturn setup | V1 31/52 → 35/52 under corrected protocol |
| [06 — Cross-version variability](06_cross_version_variability.md) | Replicated reference configurations | 128/208; 27 always correct, 9 variable, 16 always wrong |
| [07 — Human contact +3](07_contact_person_experiment.md) | Controlled paraphrase intervention | 128/208; no net improvement; not promoted |
| [08 — Attention schedule +3](08_attention_schedule_experiment.md) | Controlled schedule variants | 124/208; not promoted |
| [09 — Gemini migration control](09_gemini_migration.md) | Reported pre/post NLU stability control | Four runs 35/52; not equivalence of generative features |
| [10 — Global duplication audit](10_duplicate_training_phrase_audit.md) | Exact/normalized duplicates and route-scope probes | 426 phrases, 36 intents, 7 groups, 52 probe trials |
| [11 — Documentation boundary analysis](11_documentation_intent_boundary_analysis.md) | Read-only context and semantic probes | 100 targets; tested context did not fix the 12 target-case/version pairs |
| [12 — Documentation boundary refinement](12_documentation_intent_boundary_refinement.md) | Four candidate replicas with structural verification | 136/208, but TU023 4/4 → 0/4; not promoted |
| [13 — Certificate/delivery analysis](13_certificate_delivery_boundary_analysis.md) | Controlled semantic boundary diagnosis | 64 probe trials; regression reproduced; end exploratory tuning |
| [14 — Frozen holdout](14_holdout_evaluation.md) | Synthetic unseen-target assessment | 15/40 on both runs; 22 unexpected NO_MATCH in-domain |
| [15 — Conversational QA](15_conversational_qa.md) | Frozen response rubric and reviewed qualitative annotation | 8/27 strict turns, 2/13 strict scenarios, 5 critical turns |

## Reproducible visualization and limitations

The [Python figure builder](../../scripts/build_results_visualizations.py) reads the published inventories and CSVs, checks denominators, version labels, repeat counts, documentation-case consistency, holdout match types and reviewed QA aggregation. It checks the counts used in each figure against the recorded experiment results; it does not recheck all original private outputs, hosted agent state or semantic judgments. The independent public validators from Experiments 14 and 15 remain useful for their more detailed integrity checks.

From the repository root, with matplotlib installed:

```cmd
python scripts/build_results_visualizations.py --check-only
python scripts/build_results_visualizations.py
```

The first command only validates data; the second writes eight PNGs (four topics × two languages) to `docs/experiments/figures/`. Visual appearance may vary slightly across Matplotlib/font versions. The data, scoring and frozen datasets are not modified. The figures do not pool measures with different denominators, estimate uncertainty from dependent observations or represent production performance. V1 remains the reference; suggested future interventions are actionable clarification, recovery, human guidance and explicit boundary-setting, not implemented changes.

**Portfolio takeaway:** the project demonstrates evaluation design, Spanish linguistic QA, versioned API evaluation, data auditing, experiment controls, evidence-based rejection of regressions and separation of NLU agreement from response usefulness.
