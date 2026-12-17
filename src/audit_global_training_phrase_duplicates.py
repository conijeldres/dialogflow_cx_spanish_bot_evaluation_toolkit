
import csv
import re
import unicodedata
from collections import defaultdict
from datetime import date
from pathlib import Path

from google.cloud.dialogflowcx_v3 import IntentsClient
from google.cloud.dialogflowcx_v3.types import IntentView

from src.config import load_dialogflow_cx_config


def normalize_text(text):
    text = unicodedata.normalize("NFKC", text)
    text = text.casefold()
    text = re.sub(r"\s+", " ", text)
    return text.strip(" \u00bf?\u00a1!.,;:")


def main():
    config = load_dialogflow_cx_config()
    client = IntentsClient()

    agent_name = (
        f"projects/{config.project_id}/"
        f"locations/{config.location}/"
        f"agents/{config.agent_id}"
    )

    print("=" * 100)
    print("GLOBAL TRAINING PHRASE DUPLICATE AUDIT")
    print("=" * 100)
    print("Agent:", agent_name)
    print("Language:", config.language_code)

    intents = list(
        client.list_intents(
            request={
                "parent": agent_name,
                "language_code": config.language_code,
                "intent_view": IntentView.INTENT_VIEW_FULL,
            }
        )
    )

    exact = defaultdict(list)
    normalized = defaultdict(list)

    phrase_count = 0

    for intent in intents:
        for phrase in intent.training_phrases:
            text = "".join(part.text for part in phrase.parts)

            if not text.strip():
                continue

            phrase_count += 1

            record = {
                "intent": intent.display_name,
                "intent_id": intent.name,
                "text": text,
            }

            exact[text].append(record)

            key = normalize_text(text)

            if key:
                normalized[key].append(record)

    results = []
    group_counts = {
        "EXACT": 0,
        "NORMALIZED": 0,
    }

    group_id = 0

    for duplicate_type, index in [
        ("EXACT", exact),
        ("NORMALIZED", normalized),
    ]:
        for key, records in sorted(index.items()):

            intent_ids = {
                record["intent_id"] for record in records
            }

            if len(intent_ids) < 2:
                continue

            distinct_texts = {
                record["text"] for record in records
            }

            if (
                duplicate_type == "NORMALIZED"
                and len(distinct_texts) == 1
            ):
                continue

            group_id += 1
            group_counts[duplicate_type] += 1

            print()
            print("-" * 100)
            print(f"GROUP {group_id} | {duplicate_type}")
            print("Comparison key:", ascii(key))

            for record in sorted(
                records,
                key=lambda item: (
                    item["intent"],
                    item["text"],
                ),
            ):
                print(
                    f"  {ascii(record['intent'])}"
                    f" | {ascii(record['text'])}"
                )

                results.append({
                    "group_id": group_id,
                    "duplicate_type": duplicate_type,
                    "comparison_key": key,
                    **record,
                })

    output = Path(
        "results/"
        f"global_training_phrase_duplicates_{date.today()}.csv"
    )

    output.parent.mkdir(parents=True, exist_ok=True)

    with output.open(
        "w",
        encoding="utf-8-sig",
        newline="",
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "group_id",
                "duplicate_type",
                "comparison_key",
                "intent",
                "intent_id",
                "text",
            ],
        )
        writer.writeheader()
        writer.writerows(results)

    print()
    print("=" * 100)
    print("GLOBAL AUDIT SUMMARY")
    print("=" * 100)
    print("Intents audited:", len(intents))
    print("Non-empty training phrases:", phrase_count)
    print("Exact duplicate groups:", group_counts["EXACT"])
    print("Normalized duplicate groups:", group_counts["NORMALIZED"])
    print("Total groups:", group_id)
    print("CSV rows:", len(results))
    print("Output:", output)
    print()
    print("No agent changes were made.")


if __name__ == "__main__":
    main()
