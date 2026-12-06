
from pathlib import Path
import pandas as pd

# ============================================================
# GRIDPULSE - RENEWABLE DATASET INTEGRATION AUDIT
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "processed"

FILES = {
    "State-wise": DATA_DIR / "state_renewable_generation_2026-10.csv",
    "Source-wise": DATA_DIR / "renewable_generation_by_source_2026-10.csv",
    "CPSU plant-level": DATA_DIR / "cpsu_renewable_plant_generation_2026-10.csv"
}


def load_datasets():
    datasets = {}

    for name, path in FILES.items():
        if not path.exists():
            raise FileNotFoundError(f"{name} file not found: {path}")

        datasets[name] = pd.read_csv(path, encoding="utf-8-sig")

    return datasets


def inspect_dataset(name, df):

    print("\n" + "=" * 85)
    print(f"{name.upper()} DATASET")
    print("=" * 85)

    print("\nShape:", df.shape)

    print("\nColumns:")
    for column in df.columns:
        print(f"  - {column}")

    print("\nData types:")
    print(df.dtypes.to_string())

    print("\nMissing values:")
    print(df.isna().sum().to_string())

    print("\nFirst three records:")
    print(df.head(3).to_string(index=False))


def inspect_relationships(datasets):

    print("\n" + "=" * 85)
    print("DATASET RELATIONSHIP AUDIT")
    print("=" * 85)

    state_df = datasets["State-wise"]
    source_df = datasets["Source-wise"]
    plant_df = datasets["CPSU plant-level"]

    # Identify common column names.
    common_state_source = sorted(
        set(state_df.columns) & set(source_df.columns)
    )

    common_state_plant = sorted(
        set(state_df.columns) & set(plant_df.columns)
    )

    common_source_plant = sorted(
        set(source_df.columns) & set(plant_df.columns)
    )

    print("\nCommon columns:")
    print("State-wise and Source-wise:", common_state_source)
    print("State-wise and CPSU:", common_state_plant)
    print("Source-wise and CPSU:", common_source_plant)

    # Compare state coverage where the state field exists.
    if all(
        "state" in df.columns
        for df in [state_df, source_df, plant_df]
    ):

        state_states = set(state_df["state"].dropna().astype(str))
        source_states = set(source_df["state"].dropna().astype(str))
        plant_states = set(plant_df["state"].dropna().astype(str))

        print("\nSTATE COVERAGE")
        print("-" * 85)

        print("State-wise unique states:", len(state_states))
        print("Source-wise unique states:", len(source_states))
        print("CPSU unique states:", len(plant_states))

        print("\nStates in state-wise but not source-wise:")
        print(sorted(state_states - source_states))

        print("\nStates in source-wise but not state-wise:")
        print(sorted(source_states - state_states))

        print("\nCPSU states not present in state-wise:")
        print(sorted(plant_states - state_states))

        print("\nCPSU states not present in source-wise:")
        print(sorted(plant_states - source_states))

    # Check the natural grain of each dataset.
    print("\nDATASET GRAIN CHECK")
    print("-" * 85)

    if "state" in state_df.columns:
        print(
            "State-wise duplicate states:",
            state_df["state"].duplicated().sum()
        )

    if {"state", "renewable_source"}.issubset(source_df.columns):
        print(
            "Source-wise duplicate state-source combinations:",
            source_df.duplicated(
                subset=["state", "renewable_source"]
            ).sum()
        )

    if {"company_name", "plant_name", "source_excel_row"}.issubset(
        plant_df.columns
    ):
        print(
            "CPSU duplicate source row references:",
            plant_df["source_excel_row"].duplicated().sum()
        )

    print("\nCPSU company count:", plant_df["company_name"].nunique())
    print("CPSU plant record count:", len(plant_df))


def main():

    print("=" * 85)
    print("GRIDPULSE - RENEWABLE DATASET INTEGRATION AUDIT")
    print("=" * 85)

    datasets = load_datasets()

    for name, df in datasets.items():
        inspect_dataset(name, df)

    inspect_relationships(datasets)

    print("\n" + "=" * 85)
    print("AUDIT COMPLETED")
    print("=" * 85)

    print(
        "\nNo datasets have been merged or modified. "
        "This script only investigates their structure and relationships."
    )


if __name__ == "__main__":
    main()
