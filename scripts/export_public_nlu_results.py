"""Export allowlisted portfolio data from the local historical evidence.

Run at the repository root. No Dialogflow API calls. No source file changes.
The output directory must not already exist.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import re
from collections import Counter
from pathlib import Path

MANIFEST = Path("docs/experiments/evidence_inventory_2026-12-17.csv")
RESULTS = Path("results")
DEFAULT_OUTPUT = RESULTS / "public"

PREDICTION_FIELDS = [
    "source_file", "version_id", "test_id", "evaluation_mode",
    "expected_intent", "predicted_intent", "intent_correct",
    "confidence", "match_type",
]

RUN_FIELDS = [
    "source_file", "source_sha256", "version_id", "cases",
    "correct", "accuracy_pct", "evaluation_modes",
]

GROUPS = {
    "baseline": [1, 4, 5, 6],
    "contact_person": [7, 8, 9, 10],
    "attention_schedule": [11, 12, 13, 14],
}
CASE_FIELDS = [
    "test_id", "expected_intent", "baseline_correct",
    "contact_person_correct", "attention_schedule_correct",
    "contact_person_delta", "attention_schedule_delta",
]
DUPLICATE_FIELDS = ["group_id", "duplicate_type", "intent"]
PROBE_FIELDS = [
    "probe_id", "group_id", "context", "version_id",
    "setup_valid", "predicted_intent", "confidence",
    "match_type", "current_page", "status",
]


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def write_csv(path, fields, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def bool_value(value):
    value = str(value).strip().lower()
    if value in {"true", "1", "yes"}:
        return True
    if value in {"false", "0", "no"}:
        return False
    raise ValueError("Unrecognized correctness flag")


def txt(value):
    return "" if value is None else str(value)


def audit_public_values(rows):
    """Conservative check for resource paths, UUIDs, URLs, email addresses."""
    private_patterns = (
        r"projects/[^/]+/locations/",
        r"agents/[0-9a-f-]{20,}",
        r"[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}",
        r"https?://",
        r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b",
        r"-----BEGIN .*PRIVATE KEY",
    )
    for row in rows:
        for value in row.values():
            if any(re.search(pattern, txt(value), re.I)
                   for pattern in private_patterns):
                raise ValueError(
                    "Potential sensitive value in allowlisted output. "
                    "Inspect source locally."
                )


def expected_filename(version, run):
    if version == 1:
        return f"nlu_contextualized_v1_run{run}_2026-11-16.csv"
    if version in GROUPS["baseline"]:
        return f"nlu_baseline_v{version}_run{run}_2026-11-16.csv"
    if version in GROUPS["contact_person"]:
        return f"nlu_contact_person_v{version}_run{run}_2026-11-16.csv"
    return f"nlu_attention_schedule_v{version}_run{run}_2026-11-30.csv"


def compare_cohorts(predictions):
    by_file = {}
    for row in predictions:
        by_file.setdefault(row["source_file"], {})[row["test_id"]] = row
    reference = by_file[expected_filename(1, 1)]
    if set(reference) != {f"TU{i:03d}" for i in range(1, 53)}:
        raise RuntimeError("Unexpected reference test IDs")

    groups = {}
    for name, versions in GROUPS.items():
        groups[name] = []
        for version in versions:
            first = by_file[expected_filename(version, 1)]
            second = by_file[expected_filename(version, 2)]
            if set(first) != set(reference) or set(second) != set(reference):
                raise RuntimeError("Unaligned test IDs")
            for key in reference:
                expected = reference[key]["expected_intent"]
                if first[key]["expected_intent"] != expected or second[key]["expected_intent"] != expected:
                    raise RuntimeError("Expected-intent mismatch")
                if first[key]["evaluation_mode"] != reference[key]["evaluation_mode"] or second[key]["evaluation_mode"] != reference[key]["evaluation_mode"]:
                    raise RuntimeError("Evaluation-mode mismatch")
                if first[key]["predicted_intent"] != second[key]["predicted_intent"]:
                    raise RuntimeError(f"Unexpected repeat-run change: V{version}")
                if first[key]["version_id"] != str(version) or second[key]["version_id"] != str(version):
                    raise RuntimeError("Version metadata mismatch")
            groups[name].append(first)

    result = []
    for key in sorted(reference):
        counts = {name: sum(bool_value(run[key]["intent_correct"]) for run in runs)
                  for name, runs in groups.items()}
        result.append({
            "test_id": key,
            "expected_intent": reference[key]["expected_intent"],
            **{f"{name}_correct": count for name, count in counts.items()},
            "contact_person_delta": counts["contact_person"] - counts["baseline"],
            "attention_schedule_delta": counts["attention_schedule"] - counts["baseline"],
        })
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    output = args.output_dir
    if output.exists():
        raise FileExistsError(f"Output directory already exists: {output}")

    manifest = read_csv(MANIFEST)
    if len(manifest) != 70:
        raise RuntimeError("Expected the 70-file historical evidence inventory")

    predictions = []
    runs = []
    excluded = []
    source_names = set()

    for entry in manifest:
        filename = entry["filename"]
        if Path(filename).name != filename or filename in source_names:
            raise RuntimeError("Invalid or duplicate source filename")
        source_names.add(filename)
        path = RESULTS / filename
        if sha256(path) != entry["sha256"]:
            raise RuntimeError(f"Evidence hash mismatch: {filename}")

        if entry["review_notes"]:
            excluded.append((filename, entry["review_notes"]))
            continue

        records = read_csv(path)
        expected_col = entry["expected_column"]
        predicted_col = entry["predicted_column"]
        correct_col = entry["correct_column"]
        version_id = entry["version_ids"]
        if version_id and not re.fullmatch(r"\d+", version_id):
            raise RuntimeError("Unexpected version metadata")

        if len(records) != 52 or len(records) != int(entry["cases"]):
            raise RuntimeError(f"Case count mismatch: {filename}")

        ids = set()
        correct = 0
        modes = Counter()

        for row in records:
            test_id = row["test_id"]
            if not re.fullmatch(r"TU\d{3}", test_id) or test_id in ids:
                raise RuntimeError(f"Invalid test ID: {filename}")
            ids.add(test_id)
            expected, predicted = row[expected_col], row[predicted_col]
            if not expected or not predicted:
                raise RuntimeError(f"Missing intent: {filename}")
            flag = expected == predicted
            if bool_value(row[correct_col]) != flag:
                raise RuntimeError(f"Correctness mismatch: {filename}")
            correct += int(flag)
            mode = row.get("evaluation_mode") or row.get("test_mode") or "not_recorded"
            modes[mode] += 1
            # Explicit allowlist. No original text, setup_text, raw session
            # paths, parameters, or full tested_flow_version resources.
            predictions.append({
                "source_file": filename,
                "version_id": version_id,
                "test_id": test_id,
                "evaluation_mode": mode,
                "expected_intent": expected,
                "predicted_intent": predicted,
                "intent_correct": str(flag).lower(),
                "confidence": row.get("confidence", ""),
                "match_type": row.get("match_type", ""),
            })

        if correct != int(entry["correct_recalculated"]):
            raise RuntimeError(f"Manifest count mismatch: {filename}")

        runs.append({
            "source_file": filename,
            "source_sha256": entry["sha256"],
            "version_id": version_id,
            "cases": len(records),
            "correct": correct,
            "accuracy_pct": f"{100 * correct / len(records):.4f}",
            "evaluation_modes": " | ".join(f"{k}:{v}" for k,v in sorted(modes.items())),
        })

    if len(runs) != 65 or len(excluded) != 5:
        raise RuntimeError("Unexpected exclusion count")
    if len(predictions) != 3380:
        raise RuntimeError("Unexpected public prediction count")

    comparison = compare_cohorts(predictions)

    duplicate_rows = read_csv(RESULTS / "global_training_phrase_duplicates_2026-12-17.csv")
    duplicate_members = [{k: row[k] for k in DUPLICATE_FIELDS} for row in duplicate_rows]

    probe_rows = read_csv(RESULTS / "duplicate_training_phrase_probes_2026-12-17.csv")
    probes = [{k: row[k] for k in PROBE_FIELDS} for row in probe_rows]

    if len(duplicate_members) != 15 or len(probes) != 52:
        raise RuntimeError("Unexpected duplicate audit row counts")
    if any(row["status"] != "OBSERVED" for row in probes):
        raise RuntimeError("Unexpected probe setup failure")

    outputs = [
        ("nlu_predictions.csv", PREDICTION_FIELDS, predictions),
        ("nlu_run_summary.csv", RUN_FIELDS, runs),
        ("cross_version_case_comparison.csv", CASE_FIELDS, comparison),
        ("duplicate_group_members.csv", DUPLICATE_FIELDS, duplicate_members),
        ("duplicate_probes.csv", PROBE_FIELDS, probes),
    ]
    for _, _, data in outputs:
        audit_public_values(data)

    output.mkdir(parents=True)
    for name, fields, data in outputs:
        write_csv(output / name, fields, data)

    (output / "README.md").write_text(
        "# Public evaluation evidence\n\n"
        "Exported from the local historical evidence inventory using "
        "`scripts/export_public_nlu_results.py`. The exporter checks source "
        "SHA-256 hashes, case counts and intent correctness.\n\n"
        "- nlu_predictions.csv: 3,380 file-case rows across 65 unflagged "
        "source CSVs. Four mislabelled V2/V3 runs and one mutable local "
        "artifact excluded. Not independent observations.\n"
        "- nlu_run_summary.csv: source names, hashes and metrics.\n"
        "- cross_version_case_comparison.csv: correct-version counts for "
        "three four-version cohorts, one run per version, after checking "
        "repeat-run prediction agreement.\n"
        "- duplicate_group_members.csv / duplicate_probes.csv: "
        "allowlisted metadata and prediction results for the duplication audit.\n\n"
        "Full original utterances, session and resource paths, raw agent "
        "snapshots, parameter values and credentials are not exported. "
        "Version IDs are local flow version numbers, not global identifiers. "
        "Case IDs map to the contextualized test plan when that plan is "
        "included. Blank version or mode values in historical files do not "
        "identify a verified version. The original CSVs remain local.\n\n"
        "The export does not independently establish absence of personal "
        "information in user-defined intent or page labels; review those "
        "fields before public release. See the bilingual experiment "
        "documentation for scope, methodology and limitations.\n",
        encoding="utf-8",
    )

    print("PUBLIC EVIDENCE EXPORT COMPLETE")
    print("Source files verified:", len(manifest))
    print("Included source files:", len(runs))
    print("Excluded source files:", len(excluded))
    print("Prediction rows:", len(predictions))
    print("Duplicate group member rows:", len(duplicate_members))
    print("Duplicate probe rows:", len(probes))
    for key in GROUPS:
        count = sum(row[f"{key}_correct"] for row in comparison)
        print(f"{key}: {count}/208 = {100 * count / 208:.2f}%")
    print("Output:", output)
    print("Original files unchanged. No API requests made.")


if __name__ == "__main__":
    main()
