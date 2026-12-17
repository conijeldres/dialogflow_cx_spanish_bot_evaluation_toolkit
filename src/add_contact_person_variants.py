from __future__ import annotations

import argparse

from google.cloud.dialogflowcx_v3 import IntentsClient

from src.config import load_dialogflow_cx_config


TARGET_INTENT = "Contacto con una persona"

NEW_PHRASES = [
    "Quiero que me comuniquen con una persona real",
    "Necesito atención directa de alguien del establecimiento",
    "Prefiero continuar esta conversación con una persona",
]


def phrase_text(phrase):
    return "".join(
        part.text
        for part in phrase.parts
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

    target = None

    for intent in client.list_intents(
        request={
            "parent": agent_path,
            "language_code": config.language_code,
        }
    ):
        if intent.display_name == TARGET_INTENT:
            target = intent
            break

    if target is None:
        raise RuntimeError(
            f"Intent not found: {TARGET_INTENT}"
        )

    existing = {
        phrase_text(p)
        for p in target.training_phrases
    }

    missing = [
        phrase
        for phrase in NEW_PHRASES
        if phrase not in existing
    ]

    print("=" * 90)
    print("CONTACTO CON UNA PERSONA - PROPOSED VARIANTS")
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
            "| exists =",
            phrase in existing,
        )

    print()
    print(
        "New phrases to add:",
        len(missing),
    )

    if not args.apply:
        print()
        print("=" * 90)
        print("DRY RUN ONLY")
        print("=" * 90)
        print("No changes were made.")
        return

    from google.cloud.dialogflowcx_v3.types import Intent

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
