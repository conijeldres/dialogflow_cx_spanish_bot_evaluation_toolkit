"""Offline Experiment 14 validation, scoring and optional public projection.

Default: validate the public 80-row projection and its run summary.
--raw: validate the two private original CSVs including recorded SHA-256 hashes.
--raw --export-dir NEW_DIR: create the sanitized public evidence in a new folder.
No credentials, network calls, or private inventory required for public validation.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import math
import re
from collections import Counter
from pathlib import Path

from src.nlu_runner_holdout_v1 import (
    PLAN, PLAN_FIELDS, PLAN_SHA, INVENTORY_SHA, RESULT_FIELDS,
)

DATE = "2026-12-27"
PRED_NAME = f"holdout_v1_predictions_{DATE}.csv"
SUMMARY_NAME = f"holdout_v1_run_validation_{DATE}.csv"
PUBLIC = Path("results/public")
SOURCE_HASHES = {
    1: "fa340bb7442b7939c3c67b9964c3da37633ae4b3ff01d27add4afe668b2ae59c",
    2: "e925cae4e62a2a033d4a05160bafb9ff02945e20574e58639303cdca09f5a2b3",
}
PUBLIC_FIELDS = ["run", "version_id", *(k for k in RESULT_FIELDS if k != "tested_flow_version")]
VERSION = re.compile(r"projects/[^/]+/locations/[^/]+/agents/[^/]+/flows/00000000-0000-0000-0000-000000000000/versions/1")
PRIVATE = re.compile(r"projects/[^/\s]+/locations/|[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}|https?://|[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|-----BEGIN .*PRIVATE KEY", re.I)


def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path, expected_fields=None):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if expected_fields is not None:
            require(tuple(reader.fieldnames or ()) == tuple(expected_fields), f"Bad schema: {path.name}")
        rows = list(reader)
    require(all(None not in r and all(v is not None for v in r.values()) for r in rows), f"Malformed CSV: {path.name}")
    return rows


def flag(s):
    require(s in ("True", "False"), "Invalid Boolean flag")
    return s == "True"


def confidence(s):
    c = float(s)
    require(math.isfinite(c) and 0 <= c <= 1, "Invalid confidence")
    return c


def validate_run(rows, plan):
    require(len(rows) == 40 and [r["test_id"] for r in rows] == [q["test_id"] for q in plan], "Bad case count/order")
    counter = Counter()
    for r, q in zip(rows, plan):
        tid = r["test_id"]
        require(all(r[k] == q[k] for k in PLAN_FIELDS), f"Plan changed: {tid}")
        require(r["plan_sha256"] == PLAN_SHA and r["reference_inventory_sha256"] == INVENTORY_SHA, "Hash metadata mismatch")
        valid, calls, setup_success = True, 0, 0
        for n in (1, 2):
            setup = r[f"setup_{n}_text"]
            values = [r[f"setup_{n}_{k}"] for k in ("predicted_intent", "match_type", "confidence", "current_page")]
            if not setup or not valid:
                require(not any(values), f"Unexpected setup result: {tid}")
                continue
            require(all(values), f"Missing setup result: {tid}")
            calls += 1
            counter["setup_attempts"] += 1
            confidence(values[2])
            valid = (values[0] == r[f"setup_{n}_intent"] and values[1] == "INTENT"
                     and values[3] == r[f"setup_{n}_page"])
            setup_success += valid
        counter["valid_setup_turns"] += setup_success
        require(flag(r["setup_valid"]) == valid and flag(r["target_executed"]) == valid, f"Invalid setup/target flags: {tid}")
        if valid:
            calls += 1
            counter["executed"] += 1
            confidence(r["confidence"])
            require(bool(r["current_page"] and r["predicted_intent"] and r["match_type"]), f"Missing target result: {tid}")
            in_domain = r["expected_intent"] != "NO_MATCH"
            ok = (r["match_type"] == ("INTENT" if in_domain else "NO_MATCH")
                  and r["predicted_intent"] == r["expected_intent"])
            require(flag(r["target_correct"]) == ok and r["status"] == ("OK" if ok else "FAIL"), f"Invalid target scoring: {tid}")
            if in_domain and r["match_type"] == "NO_MATCH":
                counter["unexpected_no_match"] += 1
            if in_domain and r["match_type"] == "INTENT" and not ok:
                counter["wrong_intent"] += 1
            if not in_domain and r["match_type"] == "INTENT":
                counter["out_of_scope_intent_matches"] += 1
        else:
            ok = False
            require(r["status"] == "SETUP_FAIL" and not any(r[k] for k in ("predicted_intent", "match_type", "confidence", "current_page", "target_correct")), f"Invalid skipped result: {tid}")
            counter["setup_failures"] += 1
        require(flag(r["case_correct"]) == ok and int(r["detect_calls"]) == calls, f"Invalid case scoring/call count: {tid}")
        counter["calls"] += calls
        counter["correct"] += ok
        counter[r["evaluation_mode"] + "_correct"] += ok
        counter["no_match_correct" if r["expected_intent"] == "NO_MATCH" else "in_domain_correct"] += ok
    return counter


def differences(first, second, fields):
    return sum(any(a[k] != b[k] for k in fields) for a,b in zip(first,second))


def write_csv(path, fields, rows):
    with path.open("x",encoding="utf-8",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=fields,lineterminator="\n",quoting=csv.QUOTE_ALL)
        writer.writeheader()
        writer.writerows(rows)


def project(rows, run):
    projection = [{"run": str(run), "version_id": "1",
                   **{k:r[k] for k in RESULT_FIELDS if k!="tested_flow_version"}} for r in rows]
    require(not any(PRIVATE.search(str(v)) for r in projection for v in r.values()), "Potential private identifier")
    return projection


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", action="store_true")
    parser.add_argument("--raw-dir", type=Path, default=Path("results"))
    parser.add_argument("--public-dir", type=Path, default=PUBLIC)
    parser.add_argument("--export-dir", type=Path)
    args = parser.parse_args()
    require(not args.export_dir or args.raw, "Export requires --raw.")
    require(sha(PLAN) == PLAN_SHA, "Frozen plan SHA-256 mismatch; check exact bytes/line endings.")
    plan = read_csv(PLAN,PLAN_FIELDS)
    require(len(plan)==40 and [p["test_id"] for p in plan]==[f"HU{i:03d}" for i in range(1,41)], "Wrong frozen plan")
    versions = set()
    if not args.raw:
        public_rows = read_csv(args.public_dir / PRED_NAME, PUBLIC_FIELDS)
        require(len(public_rows)==80 and all(r["run"] in ("1","2") and r["version_id"]=="1" for r in public_rows), "Invalid public metadata")
    all_rows, summary = [], []
    for run in (1,2):
        source = f"nlu_holdout_v1_run{run}_{DATE}.csv"
        if args.raw:
            path = args.raw_dir / source
            require(sha(path)==SOURCE_HASHES[run], f"Original source SHA-256 mismatch: {source}")
            rows = read_csv(path,RESULT_FIELDS)
            for r in rows:
                require(bool(VERSION.fullmatch(r["tested_flow_version"])), "Unexpected requested resource/version")
                versions.add(r["tested_flow_version"])
            projection = project(rows,run)
        else:
            projection = [r for r in public_rows if r["run"]==str(run)]
        counts = validate_run(projection,plan)
        all_rows.append(projection)
        first = all_rows[0]
        s = {"run":str(run),"version_id":"1","source_file":source,"source_sha256":SOURCE_HASHES[run],
             "cases":"40","correct":str(counts["correct"]),"accuracy_pct":f"{counts['correct']/40*100:.2f}",
             **{k:str(counts[k]) for k in ("executed","setup_attempts","valid_setup_turns","setup_failures","calls",
                                          "single_turn_correct","multiturn_correct","in_domain_correct","no_match_correct",
                                          "unexpected_no_match","wrong_intent","out_of_scope_intent_matches")},
             "intent_changes_vs_run1":str(differences(first,projection,["predicted_intent"])),
             "match_type_changes_vs_run1":str(differences(first,projection,["match_type"])),
             "target_page_changes_vs_run1":str(differences(first,projection,["current_page"])),
             "setup_changes_vs_run1":str(differences(first,projection,[f"setup_{n}_{k}" for n in (1,2) for k in ("predicted_intent","match_type","current_page")])),
             "target_confidence_changes_vs_run1":str(differences(first,projection,["confidence"])),
             "setup_confidence_changes_vs_run1":str(differences(first,projection,["setup_1_confidence","setup_2_confidence"])),
             "max_absolute_target_confidence_delta_vs_run1":f"{max(abs(float(a['confidence'])-float(b['confidence'])) for a,b in zip(first,projection) if a['target_executed']=='True' and b['target_executed']=='True'):.10f}"}
        summary.append(s)
        print(f"Run {run}: {s['correct']}/40 = {s['accuracy_pct']}%; setups {s['valid_setup_turns']}/{s['setup_attempts']}; calls {s['calls']}; labels changed vs run1 {s['intent_changes_vs_run1']}; confidence changed {s['target_confidence_changes_vs_run1']}")
    if args.raw:
        require(len(versions)==1, "Different requested flow resources")
    else:
        require(read_csv(args.public_dir / SUMMARY_NAME, list(summary[0]))==summary, "Public run summary mismatch")
    if args.export_dir:
        args.export_dir.mkdir(parents=True,exist_ok=False)
        write_csv(args.export_dir/PRED_NAME,PUBLIC_FIELDS,[row for run in all_rows for row in run])
        write_csv(args.export_dir/SUMMARY_NAME,list(summary[0]),summary)
    print("Both runs validated offline. Raw resource/hash checks:", "performed" if args.raw else "not available in public mode")
    print("No API calls, training or agent changes.")


if __name__=="__main__":
    main()
