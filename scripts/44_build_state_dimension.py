
from pathlib import Path
import pandas as pd

# ============================================================
# GRIDPULSE - BUILD STANDARD STATE DIMENSION
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "processed"

STATE_FILE = DATA_DIR / "state_renewable_generation_2026-10.csv"
OUTPUT_FILE = DATA_DIR / "dim_state.csv"
ALIAS_FILE = DATA_DIR / "state_name_aliases.csv"

# Source-specific aliases mapped to one canonical name.
STATE_ALIASES = {
    "Andaman & Nicobar Islands": "Andaman and Nicobar Islands",
    "Andaman Nicobar": "Andaman and Nicobar Islands",
    "Andaman & Nicobar Island": "Andaman and Nicobar Islands",
}


def main():

    print("=" * 80)
    print("GRIDPULSE - BUILD STANDARD STATE DIMENSION")
    print("=" * 80)

    if not STATE_FILE.exists():
        raise FileNotFoundError(STATE_FILE)

    df = pd.read_csv(STATE_FILE, encoding="utf-8-sig")

    # State-wise dataset is our reference for state and region coverage.
    dim_state = (
        df[["state", "region"]]
        .drop_duplicates()
        .copy()
    )

    dim_state["canonical_state"] = (
        dim_state["state"]
        .replace(STATE_ALIASES)
    )

    dim_state = dim_state.rename(
        columns={"state": "reference_source_state"}
    )

    dim_state = dim_state[
        ["canonical_state", "region", "reference_source_state"]
    ]

    # Create a separate alias table.
    alias_records = []

    for _, row in dim_state.iterrows():
        original = row["reference_source_state"]
        canonical = row["canonical_state"]

        alias_records.append({
            "source_state_name": original,
            "canonical_state": canonical
        })

    for alias, canonical in STATE_ALIASES.items():
        if alias not in dim_state["reference_source_state"].values:
            alias_records.append({
                "source_state_name": alias,
                "canonical_state": canonical
            })

    aliases = pd.DataFrame(alias_records).drop_duplicates()

    # Validate the dimension.
    if dim_state["canonical_state"].duplicated().any():
        raise ValueError("Duplicate canonical state names found.")

    if aliases["source_state_name"].duplicated().any():
        raise ValueError("Duplicate source aliases found.")

    if aliases["canonical_state"].isna().any():
        raise ValueError("Missing canonical state mapping.")

    # Save both outputs.
    dim_state.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    aliases.to_csv(
        ALIAS_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    print("\nSTATE DIMENSION")
    print("-" * 80)
    print("Canonical state records:", len(dim_state))
    print("Unique canonical states:", dim_state["canonical_state"].nunique())

    print("\nSTATE ALIAS MAPPING")
    print("-" * 80)
    print(
        aliases[
            aliases["canonical_state"] == "Andaman and Nicobar Islands"
        ].to_string(index=False)
    )

    print("\nOUTPUT FILES")
    print(OUTPUT_FILE)
    print(ALIAS_FILE)

    print("\nState dimension created successfully.")


if __name__ == "__main__":
    main()
