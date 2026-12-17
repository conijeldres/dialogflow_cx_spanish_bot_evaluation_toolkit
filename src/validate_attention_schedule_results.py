import pandas as pd

BASELINE = [1, 4, 5, 6]
EXPERIMENT = [11, 12, 13, 14]

DATA = {}

CHECK_COLUMNS = [
    "text",
    "expected_agent_intent",
    "evaluation_mode",
    "setup_text",
]

for version in BASELINE + EXPERIMENT:

    for run in [1, 2]:

        if version == 1:
            path = (
                f"results/nlu_contextualized_v1_"
                f"run{run}_2026-11-16.csv"
            )

        elif version in BASELINE:
            path = (
                f"results/nlu_baseline_v{version}_"
                f"run{run}_2026-11-16.csv"
            )

        else:
            path = (
                f"results/nlu_attention_schedule_v{version}_"
                f"run{run}_2026-11-30.csv"
            )

        df = pd.read_csv(
            path,
            dtype=str,
            keep_default_na=False,
            encoding="utf-8-sig",
        )

        assert len(df) == 52, path
        assert df["test_id"].is_unique, path

        df = df.set_index("test_id").sort_index()

        assert list(df.index) == [
            f"TU{i:03d}" for i in range(1, 53)
        ], path

        if "tested_flow_version" in df.columns:

            assert df["tested_flow_version"].str.endswith(
                f"/versions/{version}"
            ).all(), path

        else:

            print(
                "VERSION METADATA NOT AVAILABLE:",
                path,
            )

            assert version == 1, path

        if DATA:

            reference = DATA[(1, 1)]

            assert df[CHECK_COLUMNS].equals(
                reference[CHECK_COLUMNS]
            ), path

        flags = (
            df["intent_correct"]
            .str.strip()
            .str.lower()
        )

        assert flags.isin(["true", "false"]).all(), path

        df["correct"] = flags.eq("true")

        assert df["correct"].eq(
            df["expected_agent_intent"]
            == df["predicted_intent"]
        ).all(), path

        DATA[(version, run)] = df


print("=" * 100)
print("FINAL CSV VALIDATION")
print("=" * 100)

for version in BASELINE + EXPERIMENT:

    a = DATA[(version, 1)]
    b = DATA[(version, 2)]

    prediction_changes = int(
        a["predicted_intent"]
        .ne(b["predicted_intent"])
        .sum()
    )

    print(
        f"V{version:<3}",
        "| Run 1:", int(a["correct"].sum()),
        "| Run 2:", int(b["correct"].sum()),
        "| Prediction changes:", prediction_changes,
    )


print()
print("=" * 100)
print("CROSS-VERSION CASE COMPARISON")
print("=" * 100)

rows = []

for test_id in DATA[(1, 1)].index:

    baseline_correct = sum(
        int(DATA[(v, 1)].loc[test_id, "correct"])
        for v in BASELINE
    )

    experiment_correct = sum(
        int(DATA[(v, 1)].loc[test_id, "correct"])
        for v in EXPERIMENT
    )

    rows.append({
        "test_id": test_id,
        "text": DATA[(1, 1)].loc[test_id, "text"],
        "expected_intent": DATA[(1, 1)].loc[
            test_id, "expected_agent_intent"
        ],
        "baseline_correct": baseline_correct,
        "experiment_correct": experiment_correct,
        "delta": experiment_correct - baseline_correct,
    })

result = pd.DataFrame(rows)

changed = result[result["delta"] != 0]

print(
    changed[
        [
            "test_id",
            "expected_intent",
            "baseline_correct",
            "experiment_correct",
            "delta",
        ]
    ].to_string(index=False)
)

print()
print("Baseline total:", result["baseline_correct"].sum())
print("Experiment total:", result["experiment_correct"].sum())
print("Net difference:", result["delta"].sum())

print(
    "Baseline always-correct cases:",
    int(result["baseline_correct"].eq(4).sum()),
)

print(
    "Preserved always-correct cases:",
    int(
        (
            result["baseline_correct"].eq(4)
            & result["experiment_correct"].eq(4)
        ).sum()
    ),
)

output = (
    "results/attention_schedule_cross_version_"
    "comparison_2026-11-30.csv"
)

result.to_csv(
    output,
    index=False,
    encoding="utf-8-sig",
)

print()
print("Output:", output)
print("CSV VALIDATION COMPLETE")
print("No agent changes were made.")
