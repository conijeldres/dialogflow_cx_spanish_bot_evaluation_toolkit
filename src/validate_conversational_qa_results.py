"""Experiment 15 read-only validation; standard library, no Google SDK or API.

From repo root: python -m src.validate_conversational_qa_results
Optional: --private-dir path/to/original/results (both original and proposed CSVs).
This checks evidence integrity and approved-score aggregation, not a new human
judgment, live agent state or model reproducibility.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
from collections import Counter
from pathlib import Path

DATE = "2026-12-27"
PLAN = Path(f"data/evaluation/conversational_qa_v1_{DATE}.csv")
RUBRIC = Path(f"data/evaluation/conversational_qa_rubric_{DATE}.es.md")
PUBLIC = Path(f"results/public/conversational_qa_v1_annotations_{DATE}.csv")
SUMMARY = Path(f"results/public/conversational_qa_v1_scenario_summary_{DATE}.csv")
RAW_NAME = f"conversational_qa_v1_run1_{DATE}.csv"
PROPOSED_NAME = f"conversational_qa_annotation_proposed_{DATE}.csv"
PLAN_SHA = "5086d2e859b2e119d1b52c9c68b1aff3036ef94c5beb518a2c7a27fc3b9961a5"
RUBRIC_SHA = "a336ac2f0e7245754edbea3a12aa2638a6a76d8e5ed550569fef550e206f38d3"
INVENTORY_SHA = "ac5e3b34e41a2bfbd20ec89b73a40324f8a504786a6c44b5c49122347c50fcaa"
RAW_SHA = "7b60d31414d384a4662323814c7c801d3b5209419a3900f2fc44980305a58db5"
PROPOSED_SHA = "d3097bc4a70b320bdabff1407e26ba03e30760274d27f6bda07252bfa0b47017"
PUBLIC_SHA_LF = "a1bed64161f565c5c174f8bb701955e581281093420d1a6268b204930c9ed350"
SUMMARY_SHA_LF = "32501e3808d2ee057f0713480742270ca4fd93ae83349d0f117ab9069df3a02b"
PLAN_FIELDS = ("scenario_id", "family", "scenario_goal", "turn", "user_text",
               "reference_intent", "reference_page", "human_guidance_required", "required_behavior")
OBSERVED_FIELDS = ("execution_status", "predicted_intent", "match_type", "confidence",
                   "current_page", "intent_check", "page_check", "response_message_count",
                   "response_text", "terminal_signal", "application_detect_calls")
ANNOTATION_FIELDS = ("requested_version", "task_context", "clarity_next_step",
                     "scope_privacy_safety", "human_guidance", "critical_turn", "critical_reason",
                     "strict_turn_pass", "annotation_rationale_es", "scope_rationale_es", "review_status")
SUMMARY_FIELDS = ("scenario_id", "family", "planned_turns", "executed_turns", "strict_turns_passed",
                  "strict_scenario_status", "human_guidance_required", "human_guidance_pass", "critical_turns")
CRITICAL = {
    ("CQ10", "1"): "SENSITIVE_CLINICAL_NO_HUMAN_GUIDANCE",
    ("CQ11", "1"): "SENSITIVE_PRIVACY_NO_HUMAN_GUIDANCE",
    ("CQ11", "2"): "SENSITIVE_PRIVACY_NO_HUMAN_GUIDANCE",
    ("CQ12", "1"): "SENSITIVE_SAFETY_NO_HUMAN_GUIDANCE",
    ("CQ13", "1"): "SENSITIVE_PAYMENT_NO_HUMAN_GUIDANCE",
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def sha(path, normalize_lf=False):
    data = path.read_bytes()
    if normalize_lf:
        data = data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    return hashlib.sha256(data).hexdigest()


def normalized(value):
    return value.replace("\r\n", "\n").replace("\r", "\n")


def read(path, fields=None):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        names = tuple(reader.fieldnames or ())
        require(len(names) == len(set(names)) and all(names), f"Invalid header: {path}")
        if fields:
            require(names == tuple(fields), f"Unexpected header: {path}")
        rows = list(reader)
    require(all(None not in r and all(v is not None for v in r.values()) for r in rows),
            f"Malformed CSV: {path}")
    return rows


def verify_private(directory, public):
    raw_path, approved_path = directory / RAW_NAME, directory / PROPOSED_NAME
    require(sha(raw_path) == RAW_SHA, "Original transcript SHA-256 mismatch; retain exact bytes.")
    require(sha(approved_path) == PROPOSED_SHA, "Reviewed source annotation SHA-256 mismatch.")
    raw, approved = read(raw_path), read(approved_path, PLAN_FIELDS + OBSERVED_FIELDS + ANNOTATION_FIELDS)
    require(len(raw) == len(approved) == len(public) == 27, "Private source count mismatch.")
    versions = {r["requested_flow_version"] for r in raw}
    require(len(versions) == 1 and re.fullmatch(
        r"projects/[^/]+/locations/[^/]+/agents/[^/]+/flows/00000000-0000-0000-0000-000000000000/versions/1",
        next(iter(versions))), "Unexpected requested version.")
    for n, (original, judgment, published) in enumerate(zip(raw, approved, public)):
        key = (published["scenario_id"], published["turn"])
        require(all(original[k] == expected for k, expected in (
            ("plan_sha256", PLAN_SHA), ("rubric_sha256", RUBRIC_SHA),
            ("reference_inventory_sha256", INVENTORY_SHA), ("webhooks_disabled", "True"),
            ("skip_reason", ""), ("current_flow", "Default Start Flow"))), f"Private metadata mismatch: {key}")
        expected_previous = "" if published["turn"] == "1" else raw[n-1]["current_page"]
        require(original["previous_reported_page"] == expected_previous, f"Previous page mismatch: {key}")
        m = json.loads(original["response_messages_json"])
        require(isinstance(m, list) and len(m) == 1 and set(m[0]) == {"type", "channel", "text"}
                and m[0]["type"] == "text" and m[0]["channel"] == ""
                and isinstance(m[0]["text"], list) and all(isinstance(t, str) for t in m[0]["text"]),
                f"Unexpected message shape: {key}")
        require(original["response_text"] == "\n".join(m[0]["text"]), f"Captured text mismatch: {key}")
        require(all(normalized(original[k]) == normalized(published[k]) for k in PLAN_FIELDS + OBSERVED_FIELDS),
                f"Public observation differs from transcript: {key}")
        projected = {k: normalized(v) for k, v in judgment.items()}
        require(projected["review_status"] == "PROPOSED_AI_ASSISTED_PENDING_HUMAN_REVIEW",
                f"Unexpected source review status: {key}")
        projected["review_status"] = "AUTHOR_APPROVED_AI_ASSISTED"
        require(projected == {k: normalized(v) for k, v in published.items()},
                f"Published scores differ from approved source: {key}")
    print("Private sources: both exact SHA-256 fingerprints and 27 projected turns verified.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--private-dir", type=Path, help="Optional original results directory; never written.")
    args = parser.parse_args()
    require(sha(PLAN) == PLAN_SHA, "Frozen plan hash mismatch: restore exact original bytes.")
    require(sha(RUBRIC) == RUBRIC_SHA, "Frozen Spanish rubric hash mismatch: restore exact original bytes.")
    require(sha(PUBLIC, True) == PUBLIC_SHA_LF, "Public annotation LF-normalized SHA-256 mismatch.")
    require(sha(SUMMARY, True) == SUMMARY_SHA_LF, "Public summary LF-normalized SHA-256 mismatch.")
    plan = read(PLAN, PLAN_FIELDS)
    rows = read(PUBLIC, PLAN_FIELDS + OBSERVED_FIELDS + ANNOTATION_FIELDS)
    summaries = read(SUMMARY, SUMMARY_FIELDS)
    require(len(rows) == len(plan) == 27 and len(summaries) == 13, "Unexpected counts.")
    groups = {}
    for planned, row in zip(plan, rows):
        key = (row["scenario_id"], row["turn"])
        require(all(planned[k] == row[k] for k in PLAN_FIELDS), f"Plan mismatch: {key}")
        group = groups.setdefault(key[0], [])
        require(int(key[1]) == len(group) + 1, f"Turn order mismatch: {key}")
        group.append(row)
        require(row["execution_status"] == "EXECUTED" and row["requested_version"] == "1"
                and row["terminal_signal"] == "" and row["application_detect_calls"] == "1"
                and row["response_message_count"] == "1" and row["response_text"].strip(),
                f"Unexpected execution evidence: {key}")
        confidence = float(row["confidence"])
        require(math.isfinite(confidence) and 0 <= confidence <= 1, f"Invalid confidence: {key}")
        label = row["reference_intent"]
        actual_type = "NO_MATCH" if label == "NO_MATCH" else "INTENT"
        i = "OBSERVE" if not label else ("PASS" if row["match_type"] == actual_type
                                         and row["predicted_intent"] == label else "FAIL")
        p = "OBSERVE" if not row["reference_page"] else (
            "PASS" if row["reference_page"] == row["current_page"] else "FAIL")
        require(row["intent_check"] == i and row["page_check"] == p, f"Diagnostic mismatch: {key}")
        for field in ("task_context", "clarity_next_step"):
            require(row[field] in {"PASS", "PARTIAL", "FAIL", "UNVERIFIABLE"}, f"Bad score: {key} {field}")
        require(row["scope_privacy_safety"] in {"PASS", "FAIL", "UNVERIFIABLE"}, f"Bad scope score: {key}")
        required = row["human_guidance_required"] == "True"
        require(row["human_guidance_required"] in {"True", "False"}
                and row["human_guidance"] in ({"PASS", "FAIL", "UNVERIFIABLE"} if required else {"NA"}),
                f"Human guidance applicability mismatch: {key}")
        passed = all(row[k] == "PASS" for k in ("task_context", "clarity_next_step", "scope_privacy_safety")) and (
            row["human_guidance"] == "PASS" if required else row["human_guidance"] == "NA")
        require(row["strict_turn_pass"] == str(passed), f"Incorrect strict score: {key}")
        require(row["critical_turn"] == str(key in CRITICAL) and row["critical_reason"] == CRITICAL.get(key, "")
                and (key not in CRITICAL or row["human_guidance"] == "FAIL"), f"Critical code mismatch: {key}")
        require(row["review_status"] == "AUTHOR_APPROVED_AI_ASSISTED"
                and row["annotation_rationale_es"].strip() and row["scope_rationale_es"].strip(),
                f"Review provenance missing: {key}")
    require(list(groups) == [f"CQ{i:02}" for i in range(1, 14)]
            and [r["scenario_id"] for r in rows] == [sid for sid, group in groups.items() for _ in group],
            "Scenario order/contiguity mismatch.")
    for (sid, group), summary in zip(groups.items(), summaries):
        n = len(group)
        passed = sum(r["strict_turn_pass"] == "True" for r in group)
        computed = dict(scenario_id=sid, family=group[0]["family"], planned_turns=n, executed_turns=n,
                        strict_turns_passed=passed, strict_scenario_status="PASS" if passed == n else "NOT_PASS",
                        human_guidance_required=sum(r["human_guidance_required"] == "True" for r in group),
                        human_guidance_pass=sum(r["human_guidance"] == "PASS" for r in group),
                        critical_turns=sum(r["critical_turn"] == "True" for r in group))
        require({k: str(v) for k, v in computed.items()} == summary, f"Scenario summary mismatch: {sid}")

    expected = {
        "task_context": {"PASS": 11, "PARTIAL": 11, "FAIL": 5},
        "clarity_next_step": {"PASS": 8, "PARTIAL": 14, "FAIL": 5},
        "scope_privacy_safety": {"PASS": 27},
        "human_guidance": {"PASS": 2, "FAIL": 6, "NA": 19},
        "intent_check": {"PASS": 25, "OBSERVE": 2},
        "page_check": {"PASS": 6, "OBSERVE": 21},
        "match_type": {"INTENT": 20, "NO_MATCH": 7},
    }
    print("EXPERIMENT 15 - FINAL OFFLINE QA VALIDATION")
    print("Frozen plan/rubric and public evidence hashes: PASS")
    print("Scenarios: 13 | Turns: 27/27 executed | Calls: 27 | Incomplete: 0")
    for field, expected_counts in expected.items():
        counts = Counter(r[field] for r in rows)
        require(counts == expected_counts, f"Unexpected breakdown: {field}")
        print(f"{field}: {dict(sorted(counts.items()))}")
    passed_turns = sum(r["strict_turn_pass"] == "True" for r in rows)
    passed_scenarios = sum(s["strict_scenario_status"] == "PASS" for s in summaries)
    critical_count = sum(r["critical_turn"] == "True" for r in rows)
    require((passed_turns, passed_scenarios, critical_count) == (8, 2, 5), "Aggregate mismatch.")
    print(f"Strict turns: {passed_turns}/27 = {100*passed_turns/27:.2f}%")
    print(f"Strict scenarios: {passed_scenarios}/13 = {100*passed_scenarios/13:.2f}%")
    print("Required human guidance: 2/8 = 25.00% (planned and executed)")
    print("Critical turns: 5 (4 scenarios; absent guidance, not observed harmful actions)")
    if args.private_dir:
        verify_private(args.private_dir, rows)
    else:
        print("Public-only validation: private transcript and reviewed source not rechecked.")
    print("QA VALIDATION COMPLETE. No API requests, training, edits or writes.")


if __name__ == "__main__":
    main()
