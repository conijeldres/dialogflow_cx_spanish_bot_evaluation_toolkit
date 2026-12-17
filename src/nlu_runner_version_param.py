from __future__ import annotations

import argparse
import uuid
from pathlib import Path

import pandas as pd

from google.cloud.dialogflowcx_v3.services.sessions import SessionsClient
from google.cloud.dialogflowcx_v3.types import session

from src.config import load_dialogflow_cx_config


INPUT = Path(
    "data/evaluation/nlu_test_plan_contextualized.csv"
)

FLOW_ID = "00000000-0000-0000-0000-000000000000"


def detect(
    client,
    config,
    session_path,
    text,
    version_name,
):
    request = session.DetectIntentRequest(
        session=session_path,
        query_input=session.QueryInput(
            text=session.TextInput(text=text),
            language_code=config.language_code,
        ),
        query_params=session.QueryParameters(
            flow_versions=[version_name],
            disable_webhook=True,
        ),
    )

    response = client.detect_intent(
        request=request
    )

    result = response.query_result
    match = result.match

    if (
        match.match_type.name == "INTENT"
        and match.intent
        and match.intent.display_name
    ):
        predicted = match.intent.display_name
    else:
        predicted = "NO_MATCH"

    current_page = (
        result.current_page.display_name
        if result.current_page
        else None
    )

    return {
        "predicted_intent": predicted,
        "confidence": match.confidence,
        "match_type": match.match_type.name,
        "current_page": current_page,
    }


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--version-id",
        required=True,
    )

    parser.add_argument(
        "--output",
        required=True,
    )

    args = parser.parse_args()

    config = load_dialogflow_cx_config()
    client = SessionsClient()

    version_name = (
        f"projects/{config.project_id}/"
        f"locations/{config.location}/"
        f"agents/{config.agent_id}/"
        f"flows/{FLOW_ID}/"
        f"versions/{args.version_id}"
    )

    df = pd.read_csv(INPUT)

    rows = []

    print("=" * 100)
    print("PARAMETERIZED VERSION BENCHMARK")
    print("=" * 100)
    print("Version:", version_name)
    print("Cases:", len(df))
    print()

    for _, row in df.iterrows():

        session_id = str(uuid.uuid4())

        session_path = client.session_path(
            project=config.project_id,
            location=config.location,
            agent=config.agent_id,
            session=session_id,
        )

        mode = row["evaluation_mode"]

        setup_predicted = None
        setup_confidence = None
        setup_page = None

        if mode == "multiturn":

            setup = detect(
                client,
                config,
                session_path,
                str(row["setup_text"]),
                version_name,
            )

            setup_predicted = setup["predicted_intent"]
            setup_confidence = setup["confidence"]
            setup_page = setup["current_page"]

        elif mode != "single_turn":
            raise RuntimeError(
                f"Unknown evaluation_mode: {mode}"
            )

        result = detect(
            client,
            config,
            session_path,
            row["text"],
            version_name,
        )

        expected = row["expected_agent_intent"]

        correct = (
            result["predicted_intent"]
            == expected
        )

        output_row = row.to_dict()

        output_row.update(
            {
                "setup_predicted_intent": setup_predicted,
                "setup_confidence": setup_confidence,
                "setup_current_page": setup_page,
                "predicted_intent": result["predicted_intent"],
                "confidence": result["confidence"],
                "match_type": result["match_type"],
                "current_page": result["current_page"],
                "intent_correct": correct,
                "tested_flow_version": version_name,
            }
        )

        rows.append(output_row)

        status = "OK" if correct else "FAIL"

        print(
            f"{row['test_id']:<6} "
            f"{mode:<12} "
            f"{status:<4} "
            f"expected={expected!r} "
            f"predicted={result['predicted_intent']!r} "
            f"confidence={result['confidence']:.6f}"
        )

    results = pd.DataFrame(rows)

    output_path = Path(args.output)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    results.to_csv(
        output_path,
        index=False,
    )

    correct = results["intent_correct"].astype(bool)

    print()
    print("=" * 100)
    print("CONTEXTUALIZED BENCHMARK RESULT")
    print("=" * 100)

    print(
        "Overall:",
        f"{int(correct.sum())}/{len(results)} "
        f"= {correct.mean() * 100:.2f}%"
    )

    print()
    print("BY EVALUATION MODE")

    for mode, group in results.groupby(
        "evaluation_mode"
    ):
        c = group["intent_correct"].astype(bool)

        print(
            f"{mode}: "
            f"{int(c.sum())}/{len(group)} "
            f"= {c.mean() * 100:.2f}%"
        )

    print()
    print("Output:", output_path)


if __name__ == "__main__":
    main()
