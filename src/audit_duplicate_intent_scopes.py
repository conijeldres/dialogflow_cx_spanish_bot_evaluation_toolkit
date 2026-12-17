
import csv
from collections import defaultdict
from itertools import combinations
from pathlib import Path

from google.cloud.dialogflowcx_v3 import (
    FlowsClient,
    PagesClient,
    TransitionRouteGroupsClient,
)

from src.config import load_dialogflow_cx_config


INPUT = Path(
    "results/global_training_phrase_duplicates_2026-12-17.csv"
)


def main():
    config = load_dialogflow_cx_config()

    agent = (
        f"projects/{config.project_id}/"
        f"locations/{config.location}/"
        f"agents/{config.agent_id}"
    )

    with INPUT.open(encoding="utf-8-sig") as file:
        records = list(csv.DictReader(file))

    groups = defaultdict(list)

    for record in records:
        groups[record["group_id"]].append(record)

    flows_client = FlowsClient()
    pages_client = PagesClient()
    groups_client = TransitionRouteGroupsClient()

    group_cache = {}
    scopes = defaultdict(set)

    def collect_routes(resource):
        routes = list(resource.transition_routes)

        for group_name in resource.transition_route_groups:
            if group_name not in group_cache:
                group_cache[group_name] = (
                    groups_client.get_transition_route_group(
                        request={
                            "name": group_name,
                            "language_code": config.language_code,
                        }
                    )
                )

            routes.extend(
                group_cache[group_name].transition_routes
            )

        return {route.intent for route in routes if route.intent}

    flows = list(
        flows_client.list_flows(
            request={"parent": agent}
        )
    )

    for flow_summary in flows:
        flow = flows_client.get_flow(
            request={
                "name": flow_summary.name,
                "language_code": config.language_code,
            }
        )

        flow_intents = collect_routes(flow)

        start_scope = (
            f"{flow.display_name} / Start Page"
        )

        for intent_id in flow_intents:
            scopes[intent_id].add(start_scope)

        pages = list(
            pages_client.list_pages(
                request={
                    "parent": flow.name,
                    "language_code": config.language_code,
                }
            )
        )

        for page_summary in pages:
            page = pages_client.get_page(
                request={
                    "name": page_summary.name,
                    "language_code": config.language_code,
                }
            )

            page_scope = (
                f"{flow.display_name} / {page.display_name}"
            )

            active_intents = (
                flow_intents | collect_routes(page)
            )

            for intent_id in active_intents:
                scopes[intent_id].add(page_scope)

    print("=" * 100)
    print("DUPLICATE INTENTS - SCOPE AUDIT")
    print("=" * 100)

    shared_pairs = 0
    separated_pairs = 0

    for group_id, rows in groups.items():
        print()
        print("-" * 100)
        print("GROUP:", group_id)
        print("Phrase:", ascii(rows[0]["comparison_key"]))

        members = {
            row["intent_id"]: row["intent"]
            for row in rows
        }

        for left, right in combinations(members, 2):
            common = scopes[left] & scopes[right]

            print()
            print(
                ascii(members[left]),
                "VS",
                ascii(members[right]),
            )

            print("Left scopes:", len(scopes[left]))
            print("Right scopes:", len(scopes[right]))
            print("Shared scopes:", len(common))

            if common:
                shared_pairs += 1
                print("STATUS: POTENTIAL COMPETITION")

                for scope in sorted(common):
                    print("  -", ascii(scope))

            else:
                separated_pairs += 1
                print("STATUS: NO SHARED SCOPE FOUND")

    print()
    print("=" * 100)
    print("SUMMARY")
    print("=" * 100)
    print("Flows audited:", len(flows))
    print("Pairs with shared scopes:", shared_pairs)
    print("Pairs without shared scopes:", separated_pairs)
    print("No agent changes were made.")


if __name__ == "__main__":
    main()
