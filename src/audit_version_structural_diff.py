import json

from collections import Counter

from google.cloud.dialogflowcx_v3 import VersionsClient

from src.config import load_dialogflow_cx_config


FLOW_ID = "00000000-0000-0000-0000-000000000000"

BASELINE = [4, 5, 6]

EXPERIMENT = [11, 12, 13, 14]

TARGETS = BASELINE + EXPERIMENT + [0]


def canonical(value):

    return json.dumps(
        value,
        sort_keys=True,
        ensure_ascii=True,
        separators=(",", ":"),
    )


def display(value):

    return json.dumps(
        value,
        ensure_ascii=True,
        sort_keys=True,
    )


def compare_nodes(old, new, path="$"):

    if canonical(old) == canonical(new):
        return []

    differences = []

    if isinstance(old, dict) and isinstance(new, dict):

        for key in sorted(old.keys() - new.keys()):

            differences.append(
                ("REMOVED_KEY", f"{path}.{key}", old[key])
            )

        for key in sorted(new.keys() - old.keys()):

            differences.append(
                ("ADDED_KEY", f"{path}.{key}", new[key])
            )

        for key in sorted(old.keys() & new.keys()):

            differences.extend(
                compare_nodes(
                    old[key],
                    new[key],
                    f"{path}.{key}",
                )
            )

    elif isinstance(old, list) and isinstance(new, list):

        if len(old) == len(new):

            for i, (a, b) in enumerate(zip(old, new)):

                differences.extend(
                    compare_nodes(
                        a,
                        b,
                        f"{path}[{i}]",
                    )
                )

        else:

            old_counts = Counter(
                canonical(item) for item in old
            )

            new_counts = Counter(
                canonical(item) for item in new
            )

            removed = old_counts - new_counts

            added = new_counts - old_counts

            for item, count in removed.items():

                differences.append(
                    (
                        "REMOVED_LIST_ITEM",
                        path,
                        {
                            "count": count,
                            "value": json.loads(item),
                        },
                    )
                )

            for item, count in added.items():

                differences.append(
                    (
                        "ADDED_LIST_ITEM",
                        path,
                        {
                            "count": count,
                            "value": json.loads(item),
                        },
                    )
                )

            differences.append(
                (
                    "LIST_LENGTH",
                    path,
                    {
                        "before": len(old),
                        "after": len(new),
                    },
                )
            )

            # Verify that existing items preserve
            # their original relative order.

            remaining = added.copy()

            retained = []

            for item in reversed(new):

                key = canonical(item)

                if remaining[key] > 0:
                    remaining[key] -= 1
                else:
                    retained.append(item)

            retained.reverse()

            if canonical(retained) != canonical(old):

                differences.append(
                    (
                        "EXISTING_LIST_CONTENT_OR_ORDER_CHANGED",
                        path,
                        True,
                    )
                )

    else:

        differences.append(
            (
                "CHANGED_VALUE",
                path,
                {
                    "before": old,
                    "after": new,
                },
            )
        )

    return differences


def main():

    config = load_dialogflow_cx_config()

    client = VersionsClient()

    flow_name = (
        f"projects/{config.project_id}/"
        f"locations/{config.location}/"
        f"agents/{config.agent_id}/"
        f"flows/{FLOW_ID}"
    )

    base_name = f"{flow_name}/versions/1"

    contents = {}

    print("=" * 100)
    print("STRUCTURAL VERSION AUDIT")
    print("=" * 100)

    for version_id in TARGETS:

        target_name = (
            f"{flow_name}/versions/{version_id}"
        )

        comparison = client.compare_versions(
            request={
                "base_version": base_name,
                "target_version": target_name,
                "language_code": config.language_code,
            }
        )

        base = json.loads(
            comparison.base_version_content_json
        )

        target = json.loads(
            comparison.target_version_content_json
        )

        if 1 in contents:

            if canonical(contents[1]) != canonical(base):

                raise RuntimeError(
                    "V1 reference content changed."
                )

        contents[1] = base
        contents[version_id] = target

        differences = compare_nodes(base, target)

        print()
        print("=" * 100)
        print(f"V1 vs V{version_id}")
        print("=" * 100)

        print(
            "Structurally identical:",
            canonical(base) == canonical(target),
        )

        print(
            "Difference entries:",
            len(differences),
        )

        for kind, path, value in differences:

            print()
            print("TYPE:", kind)
            print("PATH:", path)
            print("VALUE:", display(value))

    print()
    print("=" * 100)
    print("BASELINE GROUP CHECK")
    print("=" * 100)

    for version_id in BASELINE:

        print(
            f"V1 vs V{version_id}:",
            canonical(contents[1])
            == canonical(contents[version_id]),
        )

    print()
    print("=" * 100)
    print("EXPERIMENT GROUP CHECK")
    print("=" * 100)

    for version_id in [12, 13, 14, 0]:

        print(
            f"V11 vs V{version_id}:",
            canonical(contents[11])
            == canonical(contents[version_id]),
        )

    print()
    print("=" * 100)
    print("STRUCTURAL AUDIT COMPLETE")
    print("No agent changes were made.")
    print("=" * 100)


if __name__ == "__main__":
    main()
