from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Dict, List

from src.dialogflow_client_sample import detect_intent_text
from src.nlu_eval import evaluate_prediction


DEFAULT_INPUT = "data/evaluation/nlu_test_set.csv"
DEFAULT_OUTPUT = "results/nlu_evaluation_results.csv"


def load_nlu_test_set(
    path: str | Path,
) -> List[Dict[str, str]]:
    """Load the NLU evaluation CSV."""

    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(
            f"NLU test set not found: {path}"
        )

    with path.open(
        "r",
        encoding="utf-8-sig",
        newline="",
    ) as file:
        reader = csv.DictReader(file)
        return list(reader)


def evaluate_row(
    row: Dict[str, str],
) -> Dict[str, str]:
    """
    Send one independent utterance to Dialogflow CX
    and return the completed evaluation row.
    """

    api_result = detect_intent_text(
        row["text"]
    )

    raw_predicted_intent = api_result[
        "predicted_intent"
    ]

    predicted_intent = (
        raw_predicted_intent
        if raw_predicted_intent
        else "NO_MATCH"
    )

    predicted_page = api_result[
        "current_page"
    ]

    nlu_result = evaluate_prediction(
        test_id=row["test_id"],
        text=row["text"],
        expected_intent=row["expected_agent_intent"],
        predicted_intent=predicted_intent,
        difficulty=row.get("difficulty", ""),
        variant=row.get("variant", ""),
        confidence=api_result["confidence"],
        notes=row.get("notes", ""),
    )

    expected_page = row.get(
        "expected_page",
        "",
    ).strip()

    route_correct = ""

    if expected_page:
        route_correct = str(
            expected_page == predicted_page
        )

    output = dict(row)

    output["predicted_intent"] = predicted_intent
    output["intent_correct"] = str(
        nlu_result.intent_correct
    )
    output["confidence"] = (
        f"{api_result['confidence']:.6f}"
    )

    # Flow extraction is intentionally left blank
    # until flow metadata is retrieved explicitly.
    output["predicted_flow"] = ""

    output["predicted_page"] = predicted_page
    output["route_correct"] = route_correct

    output["failure_labels"] = ";".join(
        nlu_result.failure_labels
    )

    return output


def run_evaluation(
    input_path: str | Path,
    output_path: str | Path,
    limit: int | None = None,
) -> None:
    """
    Run the NLU evaluation and save results to CSV.
    """

    rows = load_nlu_test_set(
        input_path
    )

    if limit is not None:
        rows = rows[:limit]

    if not rows:
        raise ValueError(
            "The NLU test set contains no rows."
        )

    evaluated_rows = []

    total = len(rows)

    for index, row in enumerate(
        rows,
        start=1,
    ):
        print(
            f"[{index}/{total}] "
            f"{row['test_id']}: "
            f"{row['text']}"
        )

        result = evaluate_row(row)
        evaluated_rows.append(result)

        print(
            "  Expected agent intent: "
            f"{row['expected_agent_intent']}"
        )
        print(
            "  Predicted intent: "
            f"{result['predicted_intent'] or 'NO MATCH'}"
        )
        print(
            "  Confidence: "
            f"{result['confidence']}"
        )
        print(
            "  Page: "
            f"{result['predicted_page']}"
        )
        print()

    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    fieldnames = list(
        evaluated_rows[0].keys()
    )

    with output_path.open(
        "w",
        encoding="utf-8",
        newline="",
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
        )

        writer.writeheader()
        writer.writerows(
            evaluated_rows
        )

    print(
        f"Evaluation saved to: {output_path}"
    )


def main() -> None:
    """Command-line entry point."""

    parser = argparse.ArgumentParser(
        description=(
            "Run Dialogflow CX NLU evaluation "
            "against the automated test set."
        )
    )

    parser.add_argument(
        "--input",
        default=DEFAULT_INPUT,
        help=(
            "Input NLU test CSV "
            f"(default: {DEFAULT_INPUT})"
        ),
    )

    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=(
            "Output results CSV "
            f"(default: {DEFAULT_OUTPUT})"
        ),
    )

    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help=(
            "Evaluate only the first N rows. "
            "Useful for smoke tests."
        ),
    )

    args = parser.parse_args()

    run_evaluation(
        input_path=args.input,
        output_path=args.output,
        limit=args.limit,
    )


if __name__ == "__main__":
    main()