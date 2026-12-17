from pathlib import Path

import pandas as pd


INPUT = Path(
    "data/evaluation/nlu_test_set.csv"
)

OUTPUT = Path(
    "data/evaluation/nlu_test_plan_contextualized.csv"
)


MULTITURN = {
    "TU014": "Quiero solicitar una entrevista",
    "TU015": "Quiero solicitar una entrevista",
    "TU017": "Quiero solicitar una entrevista",
    "TU021": "Quiero solicitar una entrevista",
}


def main():
    df = pd.read_csv(INPUT)

    if "test_id" not in df.columns:
        raise RuntimeError(
            "Column 'test_id' not found."
        )

    if df["test_id"].duplicated().any():
        duplicates = df.loc[
            df["test_id"].duplicated(),
            "test_id",
        ].tolist()

        raise RuntimeError(
            f"Duplicate test IDs: {duplicates}"
        )

    available_ids = set(df["test_id"])

    missing = (
        set(MULTITURN)
        - available_ids
    )

    if missing:
        raise RuntimeError(
            f"Expected test IDs not found: {sorted(missing)}"
        )

    df["evaluation_mode"] = "single_turn"
    df["setup_text"] = ""

    for test_id, setup_text in MULTITURN.items():
        mask = df["test_id"] == test_id

        df.loc[
            mask,
            "evaluation_mode",
        ] = "multiturn"

        df.loc[
            mask,
            "setup_text",
        ] = setup_text

    OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    df.to_csv(
        OUTPUT,
        index=False,
    )

    print("=" * 90)
    print("CONTEXTUALIZED TEST PLAN")
    print("=" * 90)

    print("Input:", INPUT)
    print("Output:", OUTPUT)
    print("Total cases:", len(df))

    print()
    print("Evaluation modes:")

    print(
        df["evaluation_mode"]
        .value_counts()
        .to_string()
    )

    print()
    print("MULTITURN CASES")
    print("-" * 90)

    selected = df[
        df["evaluation_mode"] == "multiturn"
    ]

    for _, row in selected.iterrows():
        print(
            row["test_id"],
            "| setup:",
            repr(row["setup_text"]),
            "| test:",
            repr(row["text"]),
            "| expected:",
            row["expected_agent_intent"],
        )


if __name__ == "__main__":
    main()
