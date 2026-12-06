
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR
    / "data"
    / "processed"
    / "energy_supply_position_2026-10.csv"
)

df = pd.read_csv(INPUT_FILE)

print("\n" + "=" * 70)
print("ENERGY DATASET - MISSING VALUE INVESTIGATION")
print("=" * 70)

print("\n1. Missing values in the original saved dataset")

missing = df.isna().sum()

print(missing[missing > 0] if missing.sum() else "No missing values.")

print("\n2. Records with zero energy requirement")

zero_requirement = df[
    df["energy_requirement_mu"] == 0
]

if zero_requirement.empty:
    print("No zero-requirement records.")
else:
    print(
        zero_requirement[
            [
                "entity_name",
                "period",
                "energy_requirement_mu",
                "energy_supplied_mu",
                "energy_not_supplied_mu"
            ]
        ].to_string(index=False)
    )

print("\n3. Check numeric columns")

numeric_columns = [
    "energy_requirement_mu",
    "energy_supplied_mu",
    "energy_not_supplied_mu",
    "shortage_pct"
]

for column in numeric_columns:
    print(
        f"{column}: "
        f"{df[column].isna().sum()} missing values"
    )

print("\n4. Source and entity details")

print(
    df[
        [
            "entity_name",
            "entity_type",
            "period",
            "source_excel_row"
        ]
    ].tail(12).to_string(index=False)
)

print("\nINVESTIGATION COMPLETED")
