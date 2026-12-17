import uuid

from google.cloud.dialogflowcx_v3.services.sessions import SessionsClient

from src.config import load_dialogflow_cx_config
from src.nlu_runner_version_param import detect


FLOW_ID = "00000000-0000-0000-0000-000000000000"

VERSIONS = [11, 12, 13, 14]

TESTS = [
    (
        "H01",
        "Necesito saber el horario de atención",
        "DUPLICATE_TRAINING_PHRASE",
    ),
    (
        "H02",
        "¿A qué hora atienden?",
        "DUPLICATE_TRAINING_PHRASE",
    ),
    (
        "H03",
        "¿Desde qué hora atienden?",
        "Horario de atención",
    ),
    (
        "H04",
        "¿Atienden en la tarde?",
        "Horario de atención",
    ),
    (
        "TU032",
        "¿Atienden después de almuerzo?",
        "Horario de atención",
    ),
    (
        "H05",
        "¿Cuándo atiende la psicopedagoga?",
        "Horario profesionales de apoyo",
    ),
    (
        "H06",
        "¿Cuándo atiende la fonoaudióloga?",
        "Horario profesionales de apoyo",
    ),
    (
        "H07",
        "¿Cuándo atiende la fono?",
        "Horario profesionales de apoyo",
    ),
    (
        "TU033",
        "Necesito saber cuándo está la fono",
        "Horario profesionales de apoyo",
    ),
    (
        "TU031",
        "¿Qué días funciona el PIE?",
        "Horario profesionales de apoyo",
    ),
]


def main():

    config = load_dialogflow_cx_config()
    client = SessionsClient()

    flow_name = (
        f"projects/{config.project_id}/"
        f"locations/{config.location}/"
        f"agents/{config.agent_id}/"
        f"flows/{FLOW_ID}"
    )

    print("=" * 110)
    print("SCHEDULE INTENTS - CONTROLLED PROBES")
    print("=" * 110)

    for test_id, text, expected in TESTS:

        print()
        print("=" * 110)
        print(test_id, "|", repr(text))
        print("Expected:", expected)
        print("-" * 110)

        correct_count = 0

        for version_id in VERSIONS:

            version_name = (
                f"{flow_name}/versions/{version_id}"
            )

            session_path = client.session_path(
                project=config.project_id,
                location=config.location,
                agent=config.agent_id,
                session=str(uuid.uuid4()),
            )

            result = detect(
                client,
                config,
                session_path,
                text,
                version_name,
            )

            predicted = result["predicted_intent"]

            correct = predicted == expected

            correct_count += int(correct)

            if expected == "DUPLICATE_TRAINING_PHRASE":
                status = "OBSERVE"
            else:
                status = "OK" if correct else "FAIL"

            print(
                f"V{version_id:<3} | "
                f"{predicted:<40} | "
                f"{result['confidence']:.6f} | "
                f"{result['match_type']:<12} | "
                f"{status}"
            )

        if expected != "DUPLICATE_TRAINING_PHRASE":
            print(
                "Correct versions:",
                f"{correct_count}/4"
            )

    print()
    print("=" * 110)
    print("DIAGNOSTIC COMPLETE")
    print("No agent changes were made.")
    print("=" * 110)


if __name__ == "__main__":
    main()

