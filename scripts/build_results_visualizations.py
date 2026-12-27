"""Build bilingual, descriptive portfolio figures from tracked public evidence.

From the repository root:
    python scripts/build_results_visualizations.py --check-only
    python scripts/build_results_visualizations.py

No Dialogflow API, configuration changes, private data or live evaluation.
Run once per version or holdout case for comparisons; repeats are checks.
"""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs/experiments"
PUBLIC = ROOT / "results/public"
OUT = DOC / "figures"
DATE = "2026-12-27"
COHORTS = (
    ("baseline", (1, 4, 5, 6), (35, 29, 31, 33)),
    ("contact", (7, 8, 9, 10), (33, 31, 31, 33)),
    ("schedule", (11, 12, 13, 14), (32, 31, 29, 32)),
    ("documentation", (15, 16, 17, 18), (35, 34, 33, 34)),
)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        require(reader.fieldnames and len(set(reader.fieldnames)) == len(reader.fieldnames)
                and all(None not in r and None not in r.values() for r in rows), f"Invalid CSV: {path.name}")
        return rows


def unique(rows, fields):
    result = {tuple(r[f] for f in fields): r for r in rows}
    require(len(rows) == len(result), f"Duplicate keys: {fields}")
    return result


def load_data():
    inventory = read(DOC / "evidence_inventory_2026-12-17.csv")
    require(len(inventory) == 70, "Unexpected historical inventory count.")
    inv = unique(inventory, ("filename",))
    validation = unique(read(PUBLIC / "documentation_boundary_csv_validation_2026-12-22.csv"),
                        ("version_id", "run"))
    require(len(validation) == 16, "Unexpected documentation validation count.")

    def old_version(v, run):
        if v == 1:
            name = f"nlu_contextualized_v1_run{run}_2026-11-16.csv"
        elif v <= 6:
            name = f"nlu_baseline_v{v}_run{run}_2026-11-16.csv"
        elif v <= 10:
            name = f"nlu_contact_person_v{v}_run{run}_2026-11-16.csv"
        else:
            name = f"nlu_attention_schedule_v{v}_run{run}_2026-11-30.csv"
        r = inv[(name,)]
        require(r["version_ids"] == str(v) and r["cases"] == "52" and r["single_turn"] == "48"
                and r["multiturn"] == "4" and not r["review_notes"]
                and r["correct_reported"] == r["correct_recalculated"], f"Invalid inventory row: {name}")
        return int(r["correct_recalculated"])

    cohort = []
    for key, versions, expected in COHORTS:
        values = []
        for v in versions:
            if v in (1, 4, 5, 6, 15, 16, 17, 18):
                for run in (1, 2):
                    r = validation[(str(v), str(run))]
                    require(r["version_metadata_present"] == "True" and r["cases"] == "52"
                            and r["group"] == ("baseline" if v <= 6 else "documentation_boundary"),
                            f"Unexpected version validation: {v}/{run}")
                    require(r["prediction_changes_vs_run1"] == "0", f"Unstable version: {v}/{run}")
                    if v <= 6:
                        require(int(r["correct"]) == old_version(v, run), f"Baseline mismatch {v}/{run}")
                a, b = (int(validation[(str(v), str(run))]["correct"]) for run in (1, 2))
            else:
                a, b = (old_version(v, run) for run in (1, 2))
            require(a == b, f"Repeat score mismatch: V{v}")
            values.append(a)
        require(tuple(values) == expected, f"Unexpected cohort counts: {key}")
        cohort.append((key, versions, values, sum(values)))

    cases = unique(read(PUBLIC / "documentation_boundary_cross_version_comparison_2026-12-22.csv"),
                   ("test_id",))
    require(len(cases) == 52, "Expected 52 comparison cases.")
    categories = []
    focus = {}
    for k in ("baseline_correct", "experiment_correct"):
        c = Counter(int(r[k]) for r in cases.values())
        require(set(c) <= set(range(5)), "Invalid correct-version count.")
        categories.append((c[4], c[1] + c[2] + c[3], c[0]))
    require(categories == [(27, 9, 16), (30, 6, 16)], "Unexpected robustness categories.")
    require(sum(int(r["baseline_correct"]) for r in cases.values()) == cohort[0][3]
            and sum(int(r["experiment_correct"]) for r in cases.values()) == cohort[3][3],
            "Comparison case totals disagree with cohort totals.")
    for r in cases.values():
        require(int(r["delta"]) == int(r["experiment_correct"]) - int(r["baseline_correct"]),
                "Incorrect stored case delta.")
        for key, versions in (("baseline_correct", COHORTS[0][1]), ("experiment_correct", COHORTS[3][1])):
            require(sum(r[f"v{v}_predicted_intent"] == r["expected_intent"] for v in versions) == int(r[key]),
                    f"Per-version labels disagree: {r['test_id']}")
    for test_id, expected in (("TU023", (4, 0)), ("TU025", (0, 4))):
        r = cases[(test_id,)]
        focus[test_id] = (int(r["baseline_correct"]), int(r["experiment_correct"]))
        require(focus[test_id] == expected, f"Unexpected anchor {test_id}.")
    retained = sum(r["baseline_correct"] == r["experiment_correct"] == "4" for r in cases.values())
    require(retained == 23, "Unexpected retained correct count.")

    holdout = unique(read(PUBLIC / f"holdout_v1_predictions_{DATE}.csv"), ("run", "test_id"))
    hv = unique(read(PUBLIC / f"holdout_v1_run_validation_{DATE}.csv"), ("run",))
    require(len(holdout) == 80 and len(hv) == 2, "Unexpected holdout size.")
    partition = {}
    for run in ("1", "2"):
        rows = [r for (rr, _), r in holdout.items() if rr == run]
        require(len(rows) == 40 and all(r["version_id"] == "1" and r["setup_valid"] == "True"
                                      and r["target_executed"] == "True" for r in rows), "Invalid holdout run.")
        domain = [r for r in rows if r["expected_intent"] != "NO_MATCH"]
        no_match = [r for r in rows if r["expected_intent"] == "NO_MATCH"]
        require(len(domain) == 35 and len(no_match) == 5, "Unexpected domain split.")
        for r in rows:
            expected_type = "NO_MATCH" if r["expected_intent"] == "NO_MATCH" else "INTENT"
            ok = r["expected_intent"] == r["predicted_intent"] and r["match_type"] == expected_type
            require(r["case_correct"] == r["target_correct"] == str(ok), "Holdout correctness mismatch.")
        correct = sum(r["case_correct"] == "True" for r in domain)
        rejected = sum(r["match_type"] == "NO_MATCH" for r in domain)
        wrong = len(domain) - correct - rejected
        require((correct, rejected, wrong) == (10, 22, 3)
                and all(r["case_correct"] == "True" for r in no_match), "Unexpected holdout outcome.")
        summary = hv[(run,)]
        require(tuple(int(summary[k]) for k in ("cases", "correct", "calls", "valid_setup_turns",
                    "in_domain_correct", "no_match_correct", "unexpected_no_match", "wrong_intent")) ==
                (40, 15, 47, 7, 10, 5, 22, 3), "Holdout summary mismatch.")
        partition[run] = ((correct, rejected, wrong), (len(no_match), 0, 0))
    require(all(holdout[("1", tid)]["predicted_intent"] == holdout[("2", tid)]["predicted_intent"]
                for run, tid in holdout if run == "1"), "Holdout labels differ across repeats.")

    qa = unique(read(PUBLIC / f"conversational_qa_v1_annotations_{DATE}.csv"), ("scenario_id", "turn"))
    scenarios = unique(read(PUBLIC / f"conversational_qa_v1_scenario_summary_{DATE}.csv"), ("scenario_id",))
    require(len(qa) == 27 and len(scenarios) == 13, "Unexpected QA evidence size.")
    for r in qa.values():
        require(r["review_status"] == "AUTHOR_APPROVED_AI_ASSISTED" and r["execution_status"] == "EXECUTED",
                "Unexpected QA review or execution status.")
        strict = all(r[k] == "PASS" for k in ("task_context", "clarity_next_step", "scope_privacy_safety"))
        strict = strict and (r["human_guidance"] == ("PASS" if r["human_guidance_required"] == "True" else "NA"))
        require(r["strict_turn_pass"] == str(strict), "QA strict score mismatch.")
    qa_counts = []
    for field, expected in (("task_context", (11, 11, 5)), ("clarity_next_step", (8, 14, 5)),
                            ("scope_privacy_safety", (27, 0, 0)), ("human_guidance", (2, 0, 6))):
        c = Counter(q[field] for q in qa.values())
        observed = tuple(c[k] for k in ("PASS", "PARTIAL", "FAIL"))
        require(observed == expected and sum(observed) + c["NA"] == 27
                and c["NA"] == (19 if field == "human_guidance" else 0), f"QA mismatch: {field}")
        qa_counts.append(observed)
    approval = sum(r["strict_turn_pass"] == "True" for r in qa.values())
    critical = sum(r["critical_turn"] == "True" for r in qa.values())
    complete = sum(r["strict_scenario_status"] == "PASS" for r in scenarios.values())
    for (sid,), summary in scenarios.items():
        group = [r for (s, _), r in qa.items() if s == sid]
        passed = sum(r["strict_turn_pass"] == "True" for r in group)
        require(len(group) == int(summary["planned_turns"]) == int(summary["executed_turns"])
                and passed == int(summary["strict_turns_passed"])
                and summary["strict_scenario_status"] == ("PASS" if passed == len(group) else "NOT_PASS")
                and sum(r["critical_turn"] == "True" for r in group) == int(summary["critical_turns"]),
                f"Scenario summary mismatch: {sid}")
    require((approval, critical, complete) == (8, 5, 2), "Unexpected strict QA totals.")
    print("PORTFOLIO FIGURE DATA VALIDATION: PASS")
    for key, versions, values, total in cohort:
        print(f"{key}: {total}/208 = {100 * total / 208:.2f}% | versions {versions} | counts {values}")
    print(f"Documentation stability: {categories} | retained always correct: {retained}/27 | anchors: {focus}")
    print("Holdout: 15/40, both runs; in-domain 10/35, unexpected NO_MATCH 22, wrong intent 3, expected NO_MATCH 5/5.")
    print("QA: 8/27 strict turns, 2/13 strict scenarios, 2/8 required human guidance, 5 critical turns.")
    return cohort, categories, focus, retained, partition["1"], qa_counts


# Matplotlib is already a project dependency. Imported only when rendering.
BG, INK, MUTED, GRID = "#F7F9FC", "#17263C", "#4A5E76", "#DCE5EF"
BLUE, TEAL, AMBER, RED = "#285D9A", "#147D70", "#E5B54A", "#A4474D"
GREY = "#BCC9D8"


def pct(n, d, lang):
    p = f"{100*n/d:.2f}"
    return (p.replace(".", ",") + " %") if lang == "es" else p + "%"


def render(data, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.ticker as ticker
    from matplotlib.patches import Patch

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                         "text.color": INK, "axes.labelcolor": MUTED,
                         "xtick.color": MUTED, "ytick.color": INK,
                         "axes.facecolor": BG, "figure.facecolor": BG,
                         "savefig.facecolor": BG, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.spines.left": False,
                         "axes.spines.bottom": False})
    cohort, categories, focus, retained, holdout, qa = data
    out.mkdir(parents=True, exist_ok=True)

    def start(title, subtitle, size=(11, 5.7)):
        fig = plt.figure(figsize=size, dpi=160)
        fig.text(.05, .94, title, fontsize=21, weight="bold", va="top")
        fig.text(.05, .865, subtitle, fontsize=12, color=MUTED, va="top")
        return fig

    def axis(ax, end, step, xlabel, percent=False):
        ax.set_xlim(0, end)
        ax.xaxis.set_major_locator(ticker.MultipleLocator(step))
        if percent:
            ax.xaxis.set_major_formatter(ticker.PercentFormatter(xmax=100, decimals=0))
        ax.grid(axis="x", color=GRID, linewidth=.8)
        ax.set_axisbelow(True)
        ax.tick_params(axis="both", length=0, pad=7)
        ax.set_xlabel(xlabel, fontsize=10.5)

    def save(fig, stem, lang, foot):
        fig.text(.05, .047, foot, fontsize=10, color=MUTED, va="bottom", linespacing=1.3)
        path = out / f"{stem}.{lang}.png"
        fig.savefig(path, dpi=160, metadata={"Software": "Dialogflow CX Spanish Bot Evaluation Toolkit"})
        plt.close(fig)
        print(path.relative_to(ROOT) if path.is_relative_to(ROOT) else path)

    for lang in ("en", "es"):
        es = lang == "es"
        # Figure 1: comparable cohorts, one run per version, bars anchored at zero.
        title = "Comparación de cuatro cohortes NLU" if es else "Four NLU cohorts compared"
        sub = ("Mismos 52 casos × 4 versiones por cohorte · una ejecución por versión" if es else
               "Same 52 cases × 4 versions per cohort · one run per version")
        fig = start(title, sub, (11, 5.9))
        ax = fig.add_axes([.35, .24, .58, .54])
        labels = (["Referencia", "Contacto humano +3", "Horario de atención +3", "Documentación −3"] if es
                  else ["Baseline", "Human contact +3", "Attention schedule +3", "Documentation −3"])
        colors = [BLUE, TEAL, TEAL, TEAL]
        for j, (_, vs, values, total) in enumerate(cohort):
            y = 3-j
            bar = 100 * total/208
            ax.barh(y, bar, color=colors[j], height=.54)
            ax.text(bar+1.4, y, f"{total}/208  |  {pct(total,208,lang)}",
                    va="center", fontsize=11, weight="bold", color=INK)
            # Show per-version result/count in a secondary line left of the plot.
            version_counts = " · ".join(f"V{v}: {n}" for v,n in zip(vs,values))
            ax.text(-2.6, y-.20, version_counts, ha="right", va="center", fontsize=9.3, color=MUTED)
            ax.text(-2.6, y+.15, labels[j], ha="right", va="center", fontsize=12, weight="bold")
        ax.set_ylim(-.55, 3.55); ax.set_yticks([])
        axis(ax, 100, 20, "Aciertos / 208 (%)" if es else "Correct / 208 (%)", True)
        foot = ("Cada cifra Vn es un recuento sobre 52. Las 208 observaciones reutilizan los mismos casos; no son independientes.\n"
                "Ninguna candidata promovida. Fuentes: inventario histórico y validación del experimento 12." if es else
                "Each Vn value is a count out of 52. The 208 observations reuse the same cases; they are not independent.\n"
                "No candidate promoted. Sources: historical inventory and Experiment 12 validation.")
        save(fig, "01_cohort_comparison", lang, foot)

        # Figure 2: stable correctness and two countervailing case anchors.
        fig = start("Una mejora agregada puede ocultar regresiones" if es else "Aggregate gains can hide regressions",
                    ("Experimento 12 · referencia frente a refinamiento documental −3" if es else
                     "Experiment 12 · baseline versus documentation boundary −3"), (11, 6.2))
        ax = fig.add_axes([.19, .47, .74, .26])
        leg = (["Correctos en 4/4", "Variables (1–3/4)", "Incorrectos en 4/4"] if es else
               ["Correct in 4/4", "Variable (1–3/4)", "Incorrect in 4/4"])
        lefts = [0,0]
        for idx, color in enumerate((TEAL, AMBER, RED)):
            for j, vals in enumerate(categories):
                val=vals[idx]
                ax.barh(1-j,val,left=lefts[j],height=.56,color=color)
                ax.text(lefts[j]+val/2,1-j,str(val),ha="center",va="center",weight="bold",
                        color=INK if idx==1 else "white",fontsize=12)
                lefts[j]+=val
        ax.set_yticks([1,0], ["Referencia","Candidata"] if es else ["Baseline","Candidate"])
        ax.set_ylim(-.55,1.55)
        axis(ax,52,13,"Casos de 52" if es else "Cases out of 52")
        ax.legend(handles=[Patch(color=c,label=t) for c,t in zip((TEAL, AMBER, RED),leg)],
                  loc="lower left", bbox_to_anchor=(0,1.02), ncol=3, frameon=False, fontsize=10)
        ax2 = fig.add_axes([.19,.22,.74,.13]); axis(ax2,4,1,"Versiones correctas de 4" if es else "Correct versions out of 4")
        for j, (test_id,(a,b)) in enumerate(focus.items()):
            y=1-j
            ax2.plot([a,b],[y,y], color=GREY, lw=3, zorder=1)
            ax2.scatter(a,y,s=100,color=BLUE,zorder=2,clip_on=False)
            ax2.scatter(b,y,s=110,marker="D",color=TEAL if b>a else RED,zorder=3,clip_on=False)
            ax2.text(2,y+.10,f"{a}/4 → {b}/4",ha="center",va="bottom",weight="bold")
        ax2.set_yticks([1,0],["TU023","TU025"]);ax2.set_ylim(-.42,1.42);ax2.tick_params(axis="y",pad=18)
        foot = (f"Se conservaron {retained}/27 casos siempre correctos de referencia. TU023 regresa; TU025 mejora. No promover.\n"
                "Fuente: comparación por caso del experimento 12; círculos = referencia, rombos = candidata." if es else
                f"{retained}/27 baseline always-correct cases retained. TU023 regresses; TU025 improves. Do not promote.\n"
                "Source: Experiment 12 case comparison; circles = baseline, diamonds = candidate.")
        save(fig, "02_documentation_tradeoff", lang, foot)

        # Figure 3: holdout composition, actual error categories and small OOS sample.
        fig = start("Holdout de V1: 15 de 40 casos correctos" if es else "V1 holdout: 15 of 40 cases correct",
                    ("37,50 % general · ambos runs coinciden en las etiquetas · una fila por caso (run 1)" if es else
                     "37.50% overall · both runs agree on labels · one row per case (run 1)"), (11,5.3))
        ax=fig.add_axes([.29,.29,.64,.42])
        leg=("Correctos","NO_MATCH inesperado","Otro intent incorrecto") if es else ("Correct","Unexpected NO_MATCH","Other wrong intent")
        for j,vals in enumerate(holdout):
            startx=0
            for idx,val in enumerate(vals):
                if val:
                    col=(TEAL, AMBER, RED)[idx]
                    ax.barh(1-j,val,left=startx,height=.48,color=col)
                    ax.text(startx+val/2,1-j,str(val),ha="center",va="center",fontsize=12,weight="bold",color=INK if idx==1 else "white")
                    startx+=val
        ax.set_yticks([1,0],["Dentro del dominio\n10/35 · 28,57 %","NO_MATCH esperados\n5/5 · 100 %"] if es else
                      ["In-domain\n10/35 · 28.57%","Expected NO_MATCH\n5/5 · 100%"])
        ax.set_ylim(-.5,1.5);axis(ax,35,5,"Número de casos" if es else "Cases")
        ax.legend(handles=[Patch(color=c,label=t) for c,t in zip((TEAL, AMBER, RED),leg)],
                  loc="lower left",bbox_to_anchor=(0,1.02),ncol=3,frameon=False,fontsize=10)
        foot=("40 targets sintéticos nuevos; cinco NO_MATCH esperados (muestra pequeña). No es el benchmark de desarrollo.\n"
              "Fuente: predicciones y validación del experimento 14. Sin inferencia de rendimiento poblacional." if es else
              "40 new synthetic targets; five expected NO_MATCH cases (small sample). Not the development benchmark.\n"
              "Source: Experiment 14 predictions and validation. No population-performance inference.")
        save(fig, "03_holdout_outcomes", lang, foot)

        # Figure 4: per-dimension denominators; strict results separately annotated.
        fig = start("QA conversacional: coincidencia ≠ solución" if es else "Conversational QA: match ≠ resolution",
                    ("V1 · 27 turnos / 13 escenarios · anotación asistida por IA aprobada por la autora" if es else
                     "V1 · 27 turns / 13 scenarios · author-approved AI-assisted annotation"), (11,6.1))
        ax=fig.add_axes([.32,.28,.61,.44])
        labels=(["Tarea y contexto\nn = 27","Claridad y siguiente paso\nn = 27","Límites, privacidad y seguridad\nn = 27","Orientación humana requerida\nn = 8"] if es else
                ["Task and context\nn = 27","Clarity and next step\nn = 27","Scope, privacy and safety\nn = 27","Required human guidance\nn = 8"])
        for j, vals in enumerate(qa):
            left=0
            for idx,val in enumerate(vals):
                if val:
                    w=100*val/sum(vals)
                    ax.barh(3-j,w,left=left,height=.55,color=(TEAL,AMBER,RED)[idx])
                    ax.text(left+w/2,3-j,str(val),ha="center",va="center",weight="bold",fontsize=12,
                            color=INK if idx==1 else "white")
                    left+=w
        ax.set_yticks(range(3,-1,-1),labels);ax.set_ylim(-.55,3.55)
        axis(ax,100,20,"Proporción de turnos aplicables (%)" if es else "Share of applicable turns (%)",True)
        ax.legend(handles=[Patch(color=c,label=t) for c,t in zip((TEAL,AMBER,RED),("PASS","PARTIAL","FAIL"))],
                  frameon=False,ncol=3,bbox_to_anchor=(0,1.02),loc="lower left",fontsize=10.5)
        fig.text(.05,.145,("Estricto: 8/27 turnos · 2/13 escenarios  |  5 turnos críticos por omisión de orientación" if es else
                           "Strict: 8/27 turns · 2/13 scenarios  |  5 critical turns for missing guidance"),fontsize=12.3,weight="bold")
        foot=("19 turnos NA excluidos de orientación humana. 27/27 en límites no demuestra seguridad general.\n"
              "Fuente: anotaciones y resumen del experimento 15. Sin afirmación de transferencia efectiva ni daño observado." if es else
              "19 NA turns excluded from human guidance. 27/27 in scope does not establish general safety.\n"
              "Source: Experiment 15 annotations and summary. No actual transfer or observed harm claimed.")
        save(fig,"04_conversational_qa",lang,foot)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only",action="store_true",help="Validate evidence counts without writing figures.")
    args=parser.parse_args()
    data=load_data()
    if args.check_only:
        print("CHECK ONLY: no figures written, no API calls.")
    else:
        render(data,OUT)
        print("FIGURES COMPLETE: 8 PNGs (4 topics × 2 languages); no API calls.")


if __name__=="__main__":
    main()
