"""Experiment 14: offline reference inventory (no Dialogflow or network calls).

Run from the original local repository. Export only synthetic training/test
texts, intent labels, direct route scopes and file coverage; no full resource
paths, fulfillment payloads, or credentials. Review the JSON before sharing.
"""
from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

BASELINE_HASH = "4c76f6b6098071d6891c2ee06d568c33703375d93a87984f25cb2c9be4cc17f5"
BACKUP = Path("backups/documentation_boundary_v1_20261222T190745_269772Z/v1_reference.json")
OUTPUT = Path("backups/holdout_reference_inventory_2026-12-27.json")
TEST_PLAN = Path("data/evaluation/nlu_test_plan_contextualized.csv")
TEXT_FIELDS = {"text", "utterance", "phrase", "phrase_text", "training_phrase",
               "training_phrase_text", "test_text", "input_text", "user_text",
               "setup_text", "probe_text", "utterance_text"}
PRIVATE = re.compile(r"projects/[^/\s]+/locations/|[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}|"
                     r"https?://|\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b|"
                     r"-----BEGIN .*PRIVATE KEY|(?:AIza|ghp_|github_pat_|ya29\.)", re.I)


def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def canonical_sha(obj):
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True,
                                    separators=(",", ":")).encode("utf-8")).hexdigest()


def tail(s):
    return (s or "").rsplit("/", 1)[-1]


def extract_snapshot(snapshot, expected_hash=BASELINE_HASH):
    sha = canonical_sha(snapshot)
    require(sha == expected_hash, "V1 configuration hash mismatch; stopped.")
    intents = snapshot["intents"]
    pages = snapshot["pages"]
    flow = snapshot["flow"]
    require(len(intents) == 36, f"Unexpected intent count: {len(intents)}")
    names = {tail(i["name"]): i["displayName"] for i in intents}
    page_names = {tail(p["name"]): p["displayName"] for p in pages}
    require(len(names) == 36 and len(set(names.values())) == 36, "Duplicate intent labels/resource IDs")
    out = {}
    for intent in intents:
        phrases = ["".join(part["text"] for part in p["parts"])
                   for p in intent.get("trainingPhrases", [])]
        out[intent["displayName"]] = {"training_phrases": phrases, "direct_routes": []}
    count = sum(len(i["training_phrases"]) for i in out.values())
    require(count == 426, f"Unexpected V1 training phrase count: {count}")
    groups, unresolved = 0, 0
    for level, scope, obj in [("flow", flow["displayName"], flow)] + [
            ("page", p["displayName"], p) for p in pages]:
        groups += len(obj.get("transitionRouteGroups", []))
        for route in obj.get("transitionRoutes", []):
            if not route.get("intent"):
                continue
            owner = names.get(tail(route["intent"]))
            if owner is None:
                unresolved += 1
                continue
            target = route.get("targetPage")
            out[owner]["direct_routes"].append({
                "level": level, "scope": scope, "conditional": bool(route.get("condition")),
                "target_page": page_names.get(tail(target), "[unresolved or special page]") if target else None,
                "has_target_flow": bool(route.get("targetFlow")),
                "has_trigger_fulfillment": bool(route.get("triggerFulfillment")),
            })
    return {"version_id": 1, "configuration_sha256": sha,
            "intent_count": len(out), "training_phrase_count": count,
            "direct_route_group_references": groups, "unresolved_direct_intent_references": unresolved,
            "intents": out}


def historical_texts():
    texts = defaultdict(set)
    coverage = []
    skipped = []

    def include(value, path, field):
        if isinstance(value, str) and value.strip():
            texts[value].add(f"{path.as_posix()}:{field}")

    paths = sorted(set(Path("data").rglob("*.csv")) |
                   set(Path("data").rglob("*.jsonl")) |
                   set(Path("results").glob("*.csv")) |
                   set(Path("results/public").glob("*.csv")))
    for path in paths:
        if "holdout" in path.name.casefold():
            continue
        n = 0
        fields = set()
        if path.suffix.lower() == ".csv":
            with path.open(encoding="utf-8-sig", newline="") as f:
                reader = csv.DictReader(f)
                selected = sorted(TEXT_FIELDS.intersection(reader.fieldnames or []))
                if not selected:
                    skipped.append(path.as_posix())
                    continue
                for row in reader:
                    for key in selected:
                        value = row.get(key)
                        if isinstance(value, str) and value.strip():
                            include(value, path, key)
                            n += 1
                fields.update(selected)
        else:
            with path.open(encoding="utf-8-sig") as f:
                for line in f:
                    if not line.strip():
                        continue
                    row = json.loads(line)
                    if not isinstance(row, dict):
                        continue
                    for key in TEXT_FIELDS.intersection(row):
                        value = row.get(key)
                        if isinstance(value, str) and value.strip():
                            include(value, path, key)
                            fields.add(key)
                            n += 1
            if not fields:
                skipped.append(path.as_posix())
                continue
        coverage.append({"source": path.as_posix(), "fields": sorted(fields), "nonempty_cells": n})

    # These two historical diagnostics were executed with console output, not
    # necessarily CSV. Read TESTS statically, without importing/running scripts.
    for name in ("probe_schedule_intents.py", "probe_attention_schedule_experiment.py"):
        path = Path("src") / name
        if not path.is_file():
            skipped.append(path.as_posix() + " [missing]")
            continue
        tree = ast.parse(path.read_text(encoding="utf-8-sig"))
        values = [node.value for node in tree.body if isinstance(node, ast.Assign)
                  and any(isinstance(t, ast.Name) and t.id == "TESTS" for t in node.targets)]
        if len(values) != 1:
            skipped.append(path.as_posix() + " [no static TESTS]")
            continue
        tests = ast.literal_eval(values[0])
        for item in tests:
            require(isinstance(item, (tuple, list)) and len(item) >= 3, "Unknown TESTS tuple layout")
            require(isinstance(item[1], str), "Unknown test text")
            include(item[1], path, "TESTS")
        coverage.append({"source": path.as_posix(), "fields": ["TESTS"], "nonempty_cells": len(tests)})

    return ([{"text": t, "sources": sorted(sources)} for t, sources in sorted(texts.items())],
            coverage, skipped)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, default=BACKUP)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    require(not args.output.exists(), "Output already exists; use a new filename.")
    with args.snapshot.open(encoding="utf-8-sig") as f:
        reference = extract_snapshot(json.load(f))
    with TEST_PLAN.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    require(len(rows) == 52 and {r["test_id"] for r in rows} == {f"TU{i:03d}" for i in range(1, 53)},
            "Unexpected historical benchmark case inventory.")
    plan = [{k: r[k] for k in ("test_id", "text", "expected_agent_intent",
                            "evaluation_mode", "setup_text")} for r in rows]
    texts, sources, skipped = historical_texts()
    payload = {
        "reference": reference,
        "development_test_plan": plan,
        "historical_texts": texts,
        "historical_source_coverage": sources,
        "sources_without_selected_fields_or_missing_scripts": skipped,
        "coverage_note": "Available local CSV/JSONL text fields and two static schedule probe lists. "
                         "Not a reconstruction of all historical sessions or prior training edits. "
                         "Direct routes only; not a reachability proof. Hash covers configuration, not weights.",
    }
    serialized = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True)
    require(not PRIVATE.search(serialized), "Potential sensitive value in export; inspect locally; no output written.")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8", newline="\n") as f:
        f.write(serialized + "\n")
    print("EXPERIMENT 14 - OFFLINE REFERENCE INVENTORY")
    print("Reference version: 1")
    print("V1 configuration SHA-256 verified:", reference["configuration_sha256"])
    print("Intents:", reference["intent_count"])
    print("Training phrases:", reference["training_phrase_count"])
    print("Historical benchmark cases:", len(plan))
    print("Historical distinct texts collected:", len(texts))
    print("Sources with extracted texts:", len(sources))
    print("Direct route-group references:", reference["direct_route_group_references"])
    print("Unresolved direct intent references:", reference["unresolved_direct_intent_references"])
    for stem in ("documentation_controlled_probes", "certificate_delivery_controlled_probes",
                 "duplicate_training_phrase_probes"):
        present = any(stem in s["source"] for s in sources)
        print(f"Text coverage {stem}: {present}")
    print("Output:", args.output)
    print("No API requests, model training, configuration edits or deployments.")
    print("Review the exported synthetic text inventory before sharing; keep the full backup private.")


if __name__ == "__main__":
    main()
