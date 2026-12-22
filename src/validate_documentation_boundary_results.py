"""Experiment 12 offline CSV validation using the historical 52-case benchmark.

Run: python -m src.validate_documentation_boundary_results
Reads 16 CSVs (eight baseline and eight candidate runs), checks exact test
definitions and labels, and exports two derived CSVs. No cloud/API calls.
Historical accuracy is final selected intent equality, not end-to-end success.
Setup validity is reported separately, to preserve protocol comparability.
"""
from __future__ import annotations

import csv
from collections import Counter
import hashlib
from pathlib import Path
import sys

BASELINE = (1, 4, 5, 6)
EXPERIMENT = (15, 16, 17, 18)
IDS = tuple(f"TU{i:03d}" for i in range(1, 53))
CHECK = ("text", "expected_agent_intent", "evaluation_mode", "setup_text")
SETUP = ("setup_predicted_intent", "setup_current_page")
EXPECTED_SETUP = ("Entrevistas", "Seleccionar profesional entrevista")
FOCUS = ("TU022", "TU023", "TU024", "TU025")


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def read_indexed(path, fields):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        require(set(fields).issubset(reader.fieldnames or ()),
                f"{path}: missing required columns {set(fields)-set(reader.fieldnames or ())}")
        rows = list(reader)
    require(len(rows) == 52, f"{path}: expected 52 rows, got {len(rows)}")
    require(all(None not in r and all(v is not None for v in r.values()) for r in rows),
            f"{path}: malformed CSV row")
    by_id = {r["test_id"]: r for r in rows}
    require(tuple(sorted(by_id)) == IDS, f"{path}: missing or duplicate case IDs")
    return by_id


def path_for(root, version, run):
    if version == 1:
        filename = f"nlu_contextualized_v1_run{run}_2026-11-16.csv"
    elif version in BASELINE:
        filename = f"nlu_baseline_v{version}_run{run}_2026-11-16.csv"
    else:
        filename = f"nlu_documentation_boundary_v{version}_run{run}_2026-12-22.csv"
    return root / "results" / filename


def setup_ok(row):
    return tuple(row[k] for k in SETUP) == EXPECTED_SETUP


def validate_run(path, version, plan):
    fields = ("test_id", *CHECK, "predicted_intent", "confidence",
              "intent_correct", "match_type", *SETUP)
    rows = read_indexed(path, fields)
    version_field = "tested_flow_version" in rows[IDS[0]]
    flow_names = set()
    if not version_field:
        require(version == 1, f"{path}: missing tested_flow_version metadata")
        print("WARNING: V1 version metadata absent; historical log required:", path.name)
    for tid, r in rows.items():
        require(all(r[k] == plan[tid][k] for k in CHECK),
                f"{path}: case definition differs from test plan: {tid}")
        if version_field:
            name = r["tested_flow_version"]
            require(name.endswith(f"/versions/{version}") and name.startswith("projects/"),
                    f"{path}: mislabeled tested version: {tid}")
            flow_names.add(name.rsplit("/versions/", 1)[0])
        correct = r["intent_correct"].strip().lower()
        require(correct in ("true", "false"), f"{path}: invalid correctness flag {tid}")
        require((correct == "true") == (r["predicted_intent"] == r["expected_agent_intent"]),
                f"{path}: label equality differs from flag: {tid}")
        r["_correct"] = correct == "true"
        require(r["predicted_intent"] != "", f"{path}: empty prediction {tid}")
        confidence = float(r["confidence"])
        require(0 <= confidence <= 1, f"{path}: invalid confidence {tid}")
    if version_field:
        require(len(flow_names) == 1, f"{path}: inconsistent flow metadata")
    return rows, flow_names


def write_new(path, rows):
    require(bool(rows), "empty result")
    with path.open("x", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def run(root):
    root = Path(root)
    plan = read_indexed(root / "data/evaluation/nlu_test_plan_contextualized.csv", ("test_id", *CHECK))
    require(Counter(r["evaluation_mode"] for r in plan.values()) ==
            {"single_turn": 48, "multiturn": 4}, "unexpected test plan mode counts")
    require({t for t in plan if plan[t]["evaluation_mode"] == "multiturn"} ==
            {"TU014", "TU015", "TU017", "TU021"}, "multiturn cases changed")
    require(all(plan[t]["setup_text"] == "Quiero solicitar una entrevista"
                for t in plan if plan[t]["evaluation_mode"] == "multiturn"),
            "multiturn setup text changed")

    data, summary, all_flows = {}, [], set()
    print("=" * 100)
    print("EXPERIMENT 12 - FINAL OFFLINE CSV VALIDATION")
    print("=" * 100)
    for v in BASELINE + EXPERIMENT:
        for k in (1, 2):
            path = path_for(root, v, k)
            rows, flows = validate_run(path, v, plan)
            all_flows.update(flows)
            data[v, k] = rows
            multi = [r for r in rows.values() if r["evaluation_mode"] == "multiturn"]
            correct = sum(r["_correct"] for r in rows.values())
            multi_correct = sum(r["_correct"] for r in multi)
            valid_setups = sum(setup_ok(r) for r in multi)
            strict_multi = sum(setup_ok(r) and r["_correct"] for r in multi)
            invalid = [t for t in rows if rows[t]["evaluation_mode"] == "multiturn"
                       and not setup_ok(rows[t])]
            summary.append({
                "group": "baseline" if v in BASELINE else "documentation_boundary",
                "version_id": v,
                "run": k,
                "source_file": path.name,
                "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                "version_metadata_present": bool(flows),
                "cases": 52,
                "correct": correct,
                "accuracy_pct": f"{correct/52*100:.6f}",
                "single_turn_correct": correct - multi_correct,
                "multiturn_final_intent_correct": multi_correct,
                "multiturn_valid_setups": valid_setups,
                "multiturn_setup_and_final_intent_correct": strict_multi,
                "invalid_setup_case_ids": "|".join(invalid),
                "prediction_changes_vs_run1": 0,
            })
            if invalid:
                print(f"SETUP WARNING V{v} run{k}: {invalid}")
                for t in invalid:
                    print(" ", t, "setup intent/page:", repr(rows[t][SETUP[0]]),
                          repr(rows[t][SETUP[1]]))
    require(len(all_flows) == 1, "multiple or missing flow resource IDs across source CSVs")

    print("\nVERSION STABILITY (selected intent, not confidence)")
    for v in BASELINE + EXPERIMENT:
        a, b = data[v, 1], data[v, 2]
        changes = [t for t in IDS if a[t]["predicted_intent"] != b[t]["predicted_intent"]]
        setup_changes = [t for t in IDS if plan[t]["evaluation_mode"] == "multiturn"
                         and any(a[t][k] != b[t][k] for k in SETUP)]
        summary_row = next(r for r in summary if r["version_id"] == v and r["run"] == 2)
        summary_row["prediction_changes_vs_run1"] = len(changes)
        print(f"V{v:<2} | Run1: {sum(x['_correct'] for x in a.values())}/52"
              f" | Run2: {sum(x['_correct'] for x in b.values())}/52"
              f" | Prediction changes: {len(changes)}"
              f" | Setup intent/page changes: {len(setup_changes)}")
        if changes:
            print(" Changed case IDs:", changes)
        if setup_changes:
            print(" Changed setup cases:", setup_changes)

    # Official historical comparison uses one run per version, even if repeated
    # predictions differ. Do not average repeated runs as independent versions.
    rows = []
    for tid in IDS:
        baseline = sum(data[v, 1][tid]["_correct"] for v in BASELINE)
        candidate = sum(data[v, 1][tid]["_correct"] for v in EXPERIMENT)
        record = {
            "test_id": tid,
            "text": plan[tid]["text"],
            "evaluation_mode": plan[tid]["evaluation_mode"],
            "expected_intent": plan[tid]["expected_agent_intent"],
            "baseline_correct": baseline,
            "experiment_correct": candidate,
            "delta": candidate-baseline,
        }
        for v in BASELINE + EXPERIMENT:
            record[f"v{v}_predicted_intent"] = data[v, 1][tid]["predicted_intent"]
        rows.append(record)

    print("\nCROSS-VERSION CASE COMPARISON (RUN 1)")
    for r in rows:
        if r["delta"]:
            print(f'{r["test_id"]} | {r["expected_intent"]} | '
                  f'{r["baseline_correct"]}/4 -> {r["experiment_correct"]}/4 | delta {r["delta"]:+d}')
    bt = sum(r["baseline_correct"] for r in rows)
    et = sum(r["experiment_correct"] for r in rows)
    print(f"Baseline total: {bt}/208 = {bt/208*100:.2f}%")
    print(f"Experiment total: {et}/208 = {et/208*100:.2f}%")
    print(f"Net difference: {et-bt:+d} cases; {(et-bt)/208*100:+.2f} percentage points")
    print("Baseline always-correct:", sum(r["baseline_correct"] == 4 for r in rows))
    print("Preserved always-correct:", sum(r["baseline_correct"] == r["experiment_correct"] == 4 for r in rows))
    for label,key in [("Baseline","baseline_correct"),("Experiment","experiment_correct")]:
        print(label, "always correct / variable / always wrong:",
              sum(r[key]==4 for r in rows), sum(0<r[key]<4 for r in rows), sum(r[key]==0 for r in rows))
    print("\nFOCUS CASES")
    for t in FOCUS:
        r = next(row for row in rows if row["test_id"] == t)
        print(t, f"{r['baseline_correct']}/4 -> {r['experiment_correct']}/4")
        for v in EXPERIMENT:
            first, second = data[v,1][t],data[v,2][t]
            print(f" V{v}: {first['predicted_intent']!r} / {second['predicted_intent']!r} "
                  f"(confidence {first['confidence']} / {second['confidence']})")

    print("\nSETUP VALIDITY ACROSS BOTH RUNS (supplementary, not historical accuracy)")
    for group in ("baseline","documentation_boundary"):
        subset=[r for r in summary if r["group"]==group]
        print(group, "valid setup turns:", sum(r["multiturn_valid_setups"] for r in subset), "/32",
              "| setup + final intent correct:",sum(r["multiturn_setup_and_final_intent_correct"] for r in subset),"/32")
    out1=root/"results/documentation_boundary_cross_version_comparison_2026-12-22.csv"
    out2=root/"results/documentation_boundary_csv_validation_2026-12-22.csv"
    require(not out1.exists() and not out2.exists(), "output file already exists; preserve it and do not rerun blindly")
    write_new(out1,rows)
    write_new(out2,summary)
    print("\nOutputs:", out1, out2, sep="\n")
    print("CSV VALIDATION COMPLETE. No agent changes or API requests.")
    return rows, summary


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    run(Path("."))
