from __future__ import annotations

from google.api_core.client_options import ClientOptions
from google.cloud.dialogflowcx_v3 import IntentsClient
from google.cloud.dialogflowcx_v3.types import ListIntentsRequest

from src.config import load_dialogflow_cx_config


def build_intents_client(location: str) -> IntentsClient:
    if location == "global":
        return IntentsClient()

    return IntentsClient(
        client_options=ClientOptions(
            api_endpoint=f"{location}-dialogflow.googleapis.com:443"
        )
    )


def training_phrase_text(training_phrase) -> str:
    """Join all parts of one Dialogflow CX training phrase."""

    return "".join(
        part.text
        for part in training_phrase.parts
    )


def main() -> None:
    config = load_dialogflow_cx_config()

    client = build_intents_client(
        config.location
    )

    parent = (
        f"projects/{config.project_id}/locations/{config.location}/"
        f"agents/{config.agent_id}"
    )

    request = ListIntentsRequest(
        parent=parent,
        language_code=config.language_code,
    )

    intents = client.list_intents(
        request=request
    )

    count = 0

    for intent in intents:
        count += 1

        print()
        print("=" * 70)
        print(f"{count:02d}. {intent.display_name}")
        print("-" * 70)

        phrases = [
            training_phrase_text(phrase)
            for phrase in intent.training_phrases
        ]

        if not phrases:
            print("  [No training phrases]")
            continue

        for phrase in phrases:
            print(f"  - {phrase}")

    print()
    print("=" * 70)
    print(f"Total intents: {count}")


if __name__ == "__main__":
    main()