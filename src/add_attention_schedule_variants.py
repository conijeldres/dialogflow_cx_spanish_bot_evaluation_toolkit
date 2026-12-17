import argparse

from google.cloud.dialogflowcx_v3 import IntentsClient
from google.cloud.dialogflowcx_v3.types import Intent

from src.config import load_dialogflow_cx_config


TARGET = "Horario de atención"

EXPECTED_COUNT = 10

NEW_PHRASES = [
    "¿Hay atención durante la mañana?",
    "¿Reciben apoderados por la tarde?",
    "¿Puedo hacer una consulta a media tarde?",
]


def phrase_text(phrase):
    return "".join(
        part.text for part in phrase.parts
    )


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--apply",
        action="store_true",
    )

    args = parser.parse_args()

    config = load_dialogflow_cx_config()
    client = IntentsClient()

    agent_path = (
        f"projects/{config.project_id}/"
        f"locations/{config.location}/"
        f"agents/{config.agent_id}"
    )

    intents = list(
        client.list_intents(
            request={
                "parent": agent_path,
                "language_code": config.language_code,
            }
        )
    )

    matches = [
        intent for intent in intents
        if intent.display_name == TARGET
    ]

    if len(matches) != 1:
        raise RuntimeError(
            "Expected exactly one target intent."
        )

    target = matches[0]

    existing = {
        phrase_text(p)
        for p in target.training_phrases
    }

    missing = [
        p for p in NEW_PHRASES
        if p not in existing
    ]

    print("=" * 90)
    print("ATTENTION SCHEDULE +3 EXPERIMENT")
    print("=" * 90)

    print("Intent:", target.display_name)

    print(
        "Current training phrases:",
        len(target.training_phrases),
    )

    print()
    print("PROPOSED PHRASES")
    print("-" * 90)

    for phrase in NEW_PHRASES:

        print(
            repr(phrase),
            "| exists:",
            phrase in existing,
        )

    print()
    print("New phrases:", len(missing))

    # Validate expected baseline state.

    if len(target.training_phrases) != EXPECTED_COUNT:
        raise RuntimeError(
            "Unexpected baseline phrase count. "
            "No changes made."
        )

    if len(missing) != 3:
        raise RuntimeError(
            "Expected exactly 3 new phrases. "
            "No changes made."
        )

    # Check for duplicates in other intents.

    collisions = []

    for intent in intents:

        if intent.name == target.name:
            continue

        for phrase in intent.training_phrases:

            text = phrase_text(phrase)

            if text in NEW_PHRASES:
                collisions.append(
                    (intent.display_name, text)
                )

    print(
        "Exact duplicates in other intents:",
        len(collisions),
    )

    if collisions:

        for collision in collisions:
            print(collision)

        raise RuntimeError(
            "Duplicate training phrases detected. "
            "No changes made."
        )

    print()
    print("Validation passed.")

    if not args.apply:

        print()
        print("=" * 90)
        print("DRY RUN ONLY")
        print("=" * 90)

        print("No agent changes were made.")
        return

    for phrase in missing:

        target.training_phrases.append(
            Intent.TrainingPhrase(
                parts=[
                    Intent.TrainingPhrase.Part(
                        text=phrase
                    )
                ],
                repeat_count=1,
            )
        )

    updated = client.update_intent(
        request={
            "intent": target,
            "language_code": config.language_code,
            "update_mask": {
                "paths": ["training_phrases"]
            },
        }
    )

    print()
    print("=" * 90)
    print("UPDATE COMPLETE")
    print("=" * 90)

    print(
        "Training phrases after update:",
        len(updated.training_phrases),
    )


if __name__ == "__main__":
    main()
