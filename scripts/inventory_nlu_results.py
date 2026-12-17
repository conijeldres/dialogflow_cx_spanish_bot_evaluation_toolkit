
import csv
import hashlib
import io
import re
from collections import Counter
from pathlib import Path


RESULTS_DIR = Path("results")

OUTPUT = RESULTS_DIR / (
    "portfolio_nlu_inventory_2026-12-17.csv"
)


def find_column(headers, candidates):
    for candidate in candidates:
        if candidate in headers:
            return candidate
    return None


def parse_bool(value):
    value = str(value).strip().lower()

    if value in {"true", "1", "yes"}:
        return True

    if value in {"false", "0", "no"}:
        return False

    return None


def inspect_file(path):

    raw = path.read_bytes()

    record = {
        "filename": path.name,
        "sha256": hashlib.sha256(raw).hexdigest(),
        "cases": "",
        "single_turn": "",
        "multiturn": "",
        "correct_reported": "",
        "correct_recalculated": "",
        "accuracy_pct": "",
        "version_ids": "",
        "expected_column": "",
        "predicted_column": "",
        "correct_column": "",
        "columns": "",
        "review_notes": "",
    }

    notes = []

    if re.match(
        r"nlu_contextualized_v[23]_run[12]_",
        path.name,
    ):
        notes.append("SUPERSEDED_WRONG_VERSION_RUNNER")

    if path.name == "nlu_evaluation_results.csv":
        notes.append("UNVERSIONED_LOCAL_ARTIFACT")

    try:
        content = raw.decode("utf-8-sig")

        reader = csv.DictReader(io.StringIO(content))

        headers = reader.fieldnames or []
        rows = list(reader)

    except Exception as error:
        record["review_notes"] = (
            f"READ_ERROR: {error}"
        )
        return record

    record["columns"] = " | ".join(headers)
    record["cases"] = len(rows)

    expected_col = find_column(
        headers,
        [
            "expected_agent_intent",
            "expected_intent",
            "expected",
        ],
    )

    predicted_col = find_column(
        headers,
        [
            "predicted_intent",
            "predicted_agent_intent",
            "predicted",
        ],
    )

    correct_col = find_column(
        headers,
        [
            "intent_correct",
            "is_correct",
            "correct",
        ],
    )

    record["expected_column"] = expected_col or ""
    record["predicted_column"] = predicted_col or ""
    record["correct_column"] = correct_col or ""

    if "evaluation_mode" in headers:

        modes = Counter(
            row["evaluation_mode"] for row in rows
        )

        record["single_turn"] = modes["single_turn"]
        record["multiturn"] = modes["multiturn"]

    versions = set()

    if "tested_flow_version" in headers:

        for row in rows:

            value = row.get(
                "tested_flow_version", ""
            ) or ""

            match = re.search(
                r"/versions/(\d+)$",
                value,
            )

            if match:
                versions.add(match.group(1))

    record["version_ids"] = " | ".join(
        sorted(versions, key=int)
    )

    reported = None
    recalculated = None

    if correct_col:

        values = [
            parse_bool(row.get(correct_col))
            for row in rows
        ]

        if all(value is not None for value in values):
            reported = sum(values)
            record["correct_reported"] = reported

        else:
            notes.append("INVALID_BOOLEAN_VALUES")

    if expected_col and predicted_col:

        if all(
            row.get(expected_col) not in (None, "")
            and row.get(predicted_col) not in (None, "")
            for row in rows
        ):
            recalculated = sum(
                row[expected_col] == row[predicted_col]
                for row in rows
            )

            record[
                "correct_recalculated"
            ] = recalculated

        else:
            notes.append("MISSING_INTENT_VALUES")

    if (
        reported is not None
        and recalculated is not None
        and reported != recalculated
    ):
        notes.append("ACCURACY_MISMATCH")

    if "test_id" in headers:

        unique_ids = {
            row["test_id"] for row in rows
        }

        if len(unique_ids) != len(rows):
            notes.append("DUPLICATE_TEST_IDS")

    correct = (
        recalculated
        if recalculated is not None
        else reported
    )

    if correct is not None and rows:

        record["accuracy_pct"] = round(
            100 * correct / len(rows),
            4,
        )

        if recalculated is None:
            notes.append("REPORTED_METRIC_ONLY")

    else:
        notes.append("METRIC_NOT_AVAILABLE")

    record["review_notes"] = " | ".join(notes)

    return record


def main():

    files = sorted(
        RESULTS_DIR.glob("nlu_*.csv")
    )

    if not files:
        raise RuntimeError(
            "No NLU evaluation CSV files found."
        )

    records = [
        inspect_file(path)
        for path in files
    ]

    with OUTPUT.open(
        "w",
        encoding="utf-8-sig",
        newline="",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(records[0].keys()),
        )

        writer.writeheader()
        writer.writerows(records)

    print("=" * 100)
    print("PORTFOLIO NLU RESULTS INVENTORY")
    print("=" * 100)

    print("CSV files inspected:", len(records))

    print(
        "Files with calculated accuracy:",
        sum(
            record["accuracy_pct"] != ""
            for record in records
        ),
    )

    print(
        "Files flagged for review:",
        sum(
            bool(record["review_notes"])
            for record in records
        ),
    )

    print()

    for record in records:

        print(record["filename"])

        print(
            "  Cases:",
            record["cases"],
            "| Accuracy:",
            record["accuracy_pct"],
            "| Version:",
            record["version_ids"],
        )

        if record["review_notes"]:
            print(
                "  Review:",
                record["review_notes"],
            )

    print()
    print("Output:", OUTPUT)
    print("No Dialogflow agent changes were made.")
    print("No API requests were performed.")


if __name__ == "__main__":
    main()
