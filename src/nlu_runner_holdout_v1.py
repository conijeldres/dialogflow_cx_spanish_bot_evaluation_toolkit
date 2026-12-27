"""Experiment 14: frozen V1 synthetic holdout, offline validation by default.

Approval is required before any detect_intent request. Each case starts a fresh
session; contextual cases use known setup controls. Never update/train/deploy.
The inventory and plan hashes refer to local artifacts, not model weights.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
import sys
import unicodedata
import uuid

PLAN = Path("data/evaluation/nlu_holdout_v1_2026-12-27.csv")
INVENTORY = Path("backups/holdout_reference_inventory_2026-12-27.json")
PLAN_SHA = "82a0e3735a03712dddae1d926bf8e25d490e56787a2656cc070d8e2d978c2507"
INVENTORY_SHA = "ac5e3b34e41a2bfbd20ec89b73a40324f8a504786a6c44b5c49122347c50fcaa"
BASELINE_CONFIG_SHA = "4c76f6b6098071d6891c2ee06d568c33703375d93a87984f25cb2c9be4cc17f5"
FLOW_ID = "00000000-0000-0000-0000-000000000000"
VERSION_ID = 1
PLAN_FIELDS = (
    "test_id", "family", "linguistic_feature", "evaluation_mode", "text",
    "expected_intent", "setup_1_text", "setup_1_intent", "setup_1_page",
    "setup_2_text", "setup_2_intent", "setup_2_page",
)
RESULT_FIELDS = [
    *PLAN_FIELDS, "plan_sha256", "reference_inventory_sha256",
    "tested_flow_version", "setup_1_predicted_intent", "setup_1_match_type",
    "setup_1_confidence", "setup_1_current_page", "setup_2_predicted_intent",
    "setup_2_match_type", "setup_2_confidence", "setup_2_current_page",
    "setup_valid", "target_executed", "predicted_intent", "match_type",
    "confidence", "current_page", "target_correct", "case_correct",
    "status", "detect_calls",
]


def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def normalize(text):
    # Conservative collision check: Unicode compatibility decomposition,
    # casefold, accent folding, discard punctuation, collapse whitespace.
    text = unicodedata.normalize("NFKD", text.casefold())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return " ".join("".join(c if c.isalnum() else " " for c in text).split())


def validation(plan_path=PLAN, inventory_path=INVENTORY):
    require(sha(plan_path) == PLAN_SHA, "Unapproved plan bytes. Stop; do not bypass the hash check.")
    require(sha(inventory_path) == INVENTORY_SHA, "Reference inventory differs from reviewed file.")
    with inventory_path.open(encoding="utf-8-sig") as f:
        inv = json.load(f)
    ref = inv["reference"]
    require(ref["version_id"] == VERSION_ID and ref["configuration_sha256"] == BASELINE_CONFIG_SHA,
            "Wrong V1 reference configuration.")
    require(len(ref["intents"]) == 36 and sum(len(x["training_phrases"]) for x in ref["intents"].values()) == 426,
            "Unexpected reference counts.")
    require(len(inv["development_test_plan"]) == 52 and len(inv["historical_texts"]) == 384,
            "Unexpected historical inventory counts.")
    require(len(inv["historical_source_coverage"]) == 95, "Unexpected historical source count.")
    historical = set()
    for i in ref["intents"].values():
        historical.update(normalize(t) for t in i["training_phrases"] if normalize(t))
    for row in inv["development_test_plan"]:
        historical.update(normalize(row[k]) for k in ("text", "setup_text") if normalize(row[k]))
    historical.update(normalize(r["text"]) for r in inv["historical_texts"] if normalize(r["text"]))
    require(len(historical) == 584, "Normalized comparison corpus changed.")
    with plan_path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        require(tuple(reader.fieldnames or ()) == PLAN_FIELDS, "Unexpected plan schema.")
        plan = list(reader)
    require(len(plan) == 40 and [r["test_id"] for r in plan] == [f"HU{i:03d}" for i in range(1, 41)],
            "Unexpected number/order of case IDs.")
    require(all(None not in r and all(v is not None for v in r.values()) for r in plan), "Malformed row.")
    targets = [normalize(r["text"]) for r in plan]
    require(all(targets) and len(set(targets)) == 40, "Empty or duplicate holdout text.")
    require(not set(targets) & historical, "Holdout target overlaps prior material.")
    require(Counter(r["expected_intent"] for r in plan) ==
            Counter({**{i: 1 for i in ref["intents"] if i != "Default Negative Intent"}, "NO_MATCH": 5}),
            "Intent coverage changed.")
    require(Counter(r["evaluation_mode"] for r in plan) == {"single_turn": 34, "multiturn": 6},
            "Evaluation modes changed.")
    for row in plan:
        label = row["expected_intent"]
        expected_context = label in ref["intents"] and not any(
            rt["level"] == "flow" and not rt["conditional"] for rt in ref["intents"][label]["direct_routes"])
        require(expected_context == (row["evaluation_mode"] == "multiturn"),
                f"{row['test_id']}: wrong direct-route context.")
        active_page = "Start Page"
        for n in (1, 2):
            t, i, p = (row[f"setup_{n}_{a}"] for a in ("text", "intent", "page"))
            require(not any((t, i, p)) or all((t, i, p)), f"{row['test_id']}: incomplete setup.")
            if not t:
                require(n != 1 or not row["setup_2_text"], "Nonconsecutive setup.")
                continue
            require(normalize(t) in historical, "Setup must be a known control.")
            require(i in ref["intents"] and t in ref["intents"][i]["training_phrases"], "Unknown exact setup control.")
            require(any((rt["level"] == "flow" or rt["scope"] == active_page)
                        and not rt["conditional"] and rt["target_page"] == p
                        for rt in ref["intents"][i]["direct_routes"]), "Invalid setup direct route.")
            active_page = p
        if expected_context:
            require(any(rt["level"] == "page" and rt["scope"] == active_page and not rt["conditional"]
                        for rt in ref["intents"][label]["direct_routes"]), "Target not in planned page scope.")
        else:
            require(not row["setup_1_text"] and not row["setup_2_text"], "Unexpected single-turn setup.")
    setup_calls = sum(bool(r[f"setup_{n}_text"]) for r in plan for n in (1, 2))
    require(setup_calls == 7, "Unexpected setup-call limit.")
    print("EXPERIMENT 14 - HOLDOUT PLAN VALIDATION")
    print("Pinned version:", VERSION_ID)
    print("Plan SHA-256:", PLAN_SHA)
    print("Verified inventory SHA-256:", INVENTORY_SHA)
    print("Configuration JSON SHA-256:", BASELINE_CONFIG_SHA)
    print("Comparison corpus normalized unique texts:", len(historical))
    print("Holdout target normalized duplicate/overlap count: 0")
    print("Cases:", len(plan), "| in-domain: 35 | NO_MATCH: 5")
    print("Single-turn: 34 | Multiturn: 6")
    print("Covered trained intent labels: 35/35 (one target each)")
    print("Setup controls:", setup_calls, "| max detect calls per run:", len(plan)+setup_calls)
    print("Direct route scope checks: PASS")
    return plan


def run_case(row, client, config, version_name, detect, session_path):
    result = {**row, "plan_sha256": PLAN_SHA, "reference_inventory_sha256": INVENTORY_SHA,
              "tested_flow_version": version_name, "setup_valid": True, "target_executed": False,
              "target_correct": "", "case_correct": False, "status": "SETUP_FAIL", "detect_calls": 0}
    for n in (1, 2):
        t = row[f"setup_{n}_text"]
        if not t:
            continue
        result["detect_calls"] += 1
        setup = detect(client, config, session_path, t, version_name)
        for source, dest in [("predicted_intent", "predicted_intent"), ("match_type", "match_type"),
                             ("confidence", "confidence"), ("current_page", "current_page")]:
            result[f"setup_{n}_{dest}"] = setup[source]
        if not (setup["match_type"] == "INTENT"
                and setup["predicted_intent"] == row[f"setup_{n}_intent"]
                and setup["current_page"] == row[f"setup_{n}_page"]):
            result["setup_valid"] = False
            return result
    result["detect_calls"] += 1
    target = detect(client, config, session_path, row["text"], version_name)
    result["target_executed"] = True
    result.update({k: target[k] for k in ("predicted_intent", "match_type", "confidence", "current_page")})
    label = row["expected_intent"]
    ok = (target["match_type"] == "NO_MATCH" and target["predicted_intent"] == "NO_MATCH") if label == "NO_MATCH" else (
        target["match_type"] == "INTENT" and target["predicted_intent"] == label)
    result.update(target_correct=ok, case_correct=ok, status="OK" if ok else "FAIL")
    return result


def summarize(results):
    n = len(results)
    ok = sum(r["case_correct"] for r in results)
    attempted = [r for r in results if r["target_executed"]]
    target_ok = sum(r["target_correct"] for r in attempted)
    print("\nHOLDOUT RESULT (SETUP + TARGET)")
    print(f"Case success: {ok}/{n} = {ok/n*100:.2f}%")
    print(f"Target intent accuracy among executed: {target_ok}/{len(attempted)}" +
          (f" = {target_ok/len(attempted)*100:.2f}%" if attempted else " (undefined)"))
    print("Setup failures (counted as failed cases):", n-len(attempted))
    for name, group in (("single_turn", [r for r in results if r["evaluation_mode"]=="single_turn"]),
                        ("multiturn", [r for r in results if r["evaluation_mode"]=="multiturn"]),
                        ("in_domain", [r for r in results if r["expected_intent"]!="NO_MATCH"]),
                        ("NO_MATCH", [r for r in results if r["expected_intent"]=="NO_MATCH"])):
        c = sum(r["case_correct"] for r in group)
        print(f"{name}: {c}/{len(group)} = {c/len(group)*100:.2f}%")
    print("Out-of-scope/ambiguous targets matched to any INTENT:",
          sum(r["expected_intent"]=="NO_MATCH" and r.get("match_type")=="INTENT" for r in attempted), "/ 5")
    print("In-domain executed targets with NO_MATCH:",
          sum(r["expected_intent"]!="NO_MATCH" and r.get("match_type")=="NO_MATCH" for r in attempted))
    print("Application-level detect calls:", sum(r["detect_calls"] for r in results))
    print("No training, agent configuration changes or deployments.")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--execute", action="store_true")
    parser.add_argument("--approved-sha256", default="")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    plan = validation()
    if not args.execute:
        require(args.output is None and not args.approved_sha256, "Remove execution-only arguments for dry run.")
        print("\nDRY RUN ONLY: 0 API requests, no CSV writes. Review the plan before approving.")
        return
    require(args.approved_sha256 == PLAN_SHA, "Explicit approval hash is required.")
    require(args.output is not None, "--output is required for execution.")
    path = args.output
    partial = path.with_suffix(".partial.csv")
    require(path.suffix.lower()==".csv" and not path.exists() and not partial.exists(),
            "Output/partial file exists or extension is not CSV; choose a new name.")
    # Imports are intentionally delayed until after all offline checks.
    from google.cloud.dialogflowcx_v3.services.sessions import SessionsClient
    from src.config import load_dialogflow_cx_config
    from src.nlu_runner_version_param import detect
    config = load_dialogflow_cx_config()
    client = SessionsClient()
    version_name = (f"projects/{config.project_id}/locations/{config.location}/agents/{config.agent_id}"
                    f"/flows/{FLOW_ID}/versions/{VERSION_ID}")
    require(config.language_code == "es", "Unexpected language; expected es.")
    print("Requested version:", version_name)
    results = []
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with partial.open("x", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=RESULT_FIELDS)
            writer.writeheader()
            f.flush()
            for row in plan:
                session_path = client.session_path(project=config.project_id, location=config.location,
                                                   agent=config.agent_id, session=str(uuid.uuid4()))
                result = run_case(row, client, config, version_name, detect, session_path)
                writer.writerow(result)
                f.flush()
                results.append(result)
                print(f"{row['test_id']} | {result['status']} | expected={row['expected_intent']!r} "
                      f"| predicted={result.get('predicted_intent', '[not executed]')!r} "
                      f"| calls={result['detect_calls']}", flush=True)
        require(not path.exists(), "Final output now exists; retaining partial.")
        partial.rename(path)
    except Exception:
        print("STOP: execution incomplete. Do not retry automatically. Inspect:", partial, file=sys.stderr)
        raise
    summarize(results)
    print("Output:", path)


if __name__ == "__main__":
    main()
