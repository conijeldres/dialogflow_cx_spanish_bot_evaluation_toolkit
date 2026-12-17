from google.cloud.dialogflowcx_v3 import FlowsClient, VersionsClient

from src.config import load_dialogflow_cx_config


FLOW_ID = "00000000-0000-0000-0000-000000000000"

V1_ID = "1"
V2_ID = "2"
V3_ID = "3"


def enum_name(value):
    try:
        return value.name
    except AttributeError:
        return str(value)


def show_nlu(label, settings):
    print()
    print("=" * 90)
    print(label)
    print("=" * 90)

    print(
        "model_type:",
        enum_name(settings.model_type),
        "| raw:",
        int(settings.model_type),
    )

    print(
        "classification_threshold:",
        settings.classification_threshold,
    )

    print(
        "model_training_mode:",
        enum_name(settings.model_training_mode),
        "| raw:",
        int(settings.model_training_mode),
    )


def main():
    config = load_dialogflow_cx_config()

    flows = FlowsClient()
    versions = VersionsClient()

    flow_name = (
        f"projects/{config.project_id}/"
        f"locations/{config.location}/"
        f"agents/{config.agent_id}/"
        f"flows/{FLOW_ID}"
    )

    draft = flows.get_flow(
        request={
            "name": flow_name,
            "language_code": config.language_code,
        }
    )

    print("=" * 90)
    print("NLU SETTINGS AUDIT")
    print("=" * 90)

    print("Flow:", draft.name)
    print("Display name:", draft.display_name)

    show_nlu(
        "CURRENT DRAFT",
        draft.nlu_settings,
    )

    for version_id in [V1_ID, V2_ID, V3_ID]:

        version_name = (
            f"{flow_name}/versions/{version_id}"
        )

        version = versions.get_version(
            request={"name": version_name}
        )

        show_nlu(
            f"VERSION {version_id}",
            version.nlu_settings,
        )

        print(
            "state:",
            enum_name(version.state),
            "| raw:",
            int(version.state),
        )

        print(
            "create_time:",
            version.create_time,
        )

        print(
            "display_name:",
            version.display_name,
        )


if __name__ == "__main__":
    main()
