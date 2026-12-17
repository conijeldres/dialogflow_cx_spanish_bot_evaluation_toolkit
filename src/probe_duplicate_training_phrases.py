
import argparse
import csv
import uuid
from collections import Counter, defaultdict
from pathlib import Path

from google.cloud.dialogflowcx_v3.services.sessions import (
    SessionsClient,
)

from src.config import load_dialogflow_cx_config
from src.nlu_runner_version_param import detect, FLOW_ID


INPUT = Path(
    "results/global_training_phrase_duplicates_2026-12-17.csv"
)

VERSIONS = [1, 4, 5, 6]

CONTEXT_GROUPS = {"6", "7"}

SETUP_TEXT = "Quiero solicitar una entrevista"
SETUP_INTENT = "Entrevistas"
SETUP_PAGE = "Seleccionar profesional entrevista"


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--output",
        required=True,
    )

    args = parser.parse_args()

    config = load_dialogflow_cx_config()
    client = SessionsClient()

    with INPUT.open(encoding="utf-8-sig") as file:
        records = list(csv.DictReader(file))

    groups = defaultdict(list)

    for record in records:
        groups[record["group_id"]].append(record)

    if set(groups) != {str(i) for i in range(1, 8)}:
        raise RuntimeError(
            "Unexpected duplicate groups. Review input CSV."
        )

    probes = []

    for group_id, group_records in sorted(
        groups.items(),
        key=lambda item: int(item[0]),
    ):
        texts = sorted({
            record["text"]
            for record in group_records
        })

        candidates = sorted({
            record["intent"]
            for record in group_records
        })

        modes = ["START"]

        if group_id in CONTEXT_GROUPS:
            modes.append("INTERVIEW")

        for index, text in enumerate(texts, start=1):
            for mode in modes:
                probes.append({
                    "probe_id": (
                        f"G{group_id}-T{index}-{mode}"
                    ),
                    "group_id": group_id,
                    "duplicate_type": (
                        group_records[0]["duplicate_type"]
                    ),
                    "text": text,
                    "context": mode,
                    "candidates": " | ".join(candidates),
                })

    print("=" * 100)
    print("DUPLICATE TRAINING PHRASES - CONTROLLED PROBES")
    print("=" * 100)

    print("Versions:", VERSIONS)
    print("Probes per version:", len(probes))
    print("Total probes:", len(probes) * len(VERSIONS))

    rows = []

    for probe in probes:
        print()
        print("-" * 100)
        print("Probe:", probe["probe_id"])
        print("Text:", ascii(probe["text"]))
        print("Context:", probe["context"])
        print("Candidates:", ascii(probe["candidates"]))

        for version_id in VERSIONS:

            version_name = (
                f"projects/{config.project_id}/"
                f"locations/{config.location}/"
                f"agents/{config.agent_id}/"
                f"flows/{FLOW_ID}/"
                f"versions/{version_id}"
            )

            session_path = client.session_path(
                project=config.project_id,
                location=config.location,
                agent=config.agent_id,
                session=str(uuid.uuid4()),
            )

            record = {
                **probe,
                "version_id": version_id,
                "tested_flow_version": version_name,
                "setup_predicted_intent": "",
                "setup_page": "",
                "setup_valid": "",
                "predicted_intent": "",
                "confidence": "",
                "match_type": "",
                "current_page": "",
                "status": "",
            }

            if probe["context"] == "INTERVIEW":

                setup = detect(
                    client,
                    config,
                    session_path,
                    SETUP_TEXT,
                    version_name,
                )

                setup_valid = (
                    setup["predicted_intent"] == SETUP_INTENT
                    and setup["current_page"] == SETUP_PAGE
                )

                record.update({
                    "setup_predicted_intent": (
                        setup["predicted_intent"]
                    ),
                    "setup_page": setup["current_page"],
                    "setup_valid": setup_valid,
                })

                if not setup_valid:
                    record["status"] = "SETUP_FAILED"
                    rows.append(record)

                    print(
                        f"V{version_id}: SETUP_FAILED"
                        f" | intent={ascii(setup['predicted_intent'])}"
                        f" | page={ascii(setup['current_page'])}"
                    )

                    continue

            result = detect(
                client,
                config,
                session_path,
                probe["text"],
                version_name,
            )

            record.update({
                "predicted_intent": (
                    result["predicted_intent"]
                ),
                "confidence": result["confidence"],
                "match_type": result["match_type"],
                "current_page": result["current_page"],
                "status": "OBSERVED",
            })

            rows.append(record)

            print(
                f"V{version_id:<2} | "
                f"{ascii(result['predicted_intent']):<45} | "
                f"{result['confidence']:.6f} | "
                f"{result['match_type']} | "
                f"page={ascii(result['current_page'])}"
            )

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    with output.open(
        "w",
        encoding="utf-8-sig",
        newline="",
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(rows[0].keys()),
        )
        writer.writeheader()
        writer.writerows(rows)

    print()
    print("=" * 100)
    print("CROSS-VERSION PREDICTION SUMMARY")
    print("=" * 100)

    for probe in probes:
        observed = [
            row["predicted_intent"]
            for row in rows
            if row["probe_id"] == probe["probe_id"]
            and row["status"] == "OBSERVED"
        ]

        counts = Counter(observed)

        print()
        print(
            probe["probe_id"],
            "|",
            ascii(probe["text"]),
        )

        for intent, count in counts.most_common():
            print(
                f"  {ascii(intent)}: "
                f"{count}/{len(observed)} valid versions"
            )

    print()
    print("=" * 100)
    print("EXPERIMENT COMPLETE")
    print("=" * 100)

    print("Output rows:", len(rows))

    print(
        "Invalid setups:",
        sum(
            row["status"] == "SETUP_FAILED"
            for row in rows
        ),
    )

    print("Output:", output)
    print("No agent changes were made.")


if __name__ == "__main__":
    main()
