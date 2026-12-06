
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

FILE_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "cpsu_renewable_plant_generation_2026-10.csv"
)

print("=" * 75)
print("GRIDPULSE - VALIDATE CPSU PLANT-LEVEL DATASET")
print("=" * 75)

df = pd.read_csv(FILE_PATH, encoding="utf-8-sig")

print("\n1. DATASET OVERVIEW")
print("-" * 75)
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())

print("\n2. MISSING VALUES")
print("-" * 75)
print(df.isna().sum().to_string())

print("\n3. DUPLICATE CHECKS")
print("-" * 75)
print("Exact duplicate rows:", df.duplicated().sum())
print("Duplicate source Excel rows:", df["source_excel_row"].duplicated().sum())

print(
    "Duplicate plant names:",
    df["plant_name"].duplicated().sum()
)

print("\n4. RECORD COUNTS")
print("-" * 75)
print("Plant records:", len(df))
print("Companies:", df["company_name"].nunique())
print("States:", df["state"].nunique())

print("\nRecords by company:")
print(df["company_name"].value_counts().to_string())

print("\nRecords by renewable source:")
print(df["renewable_source"].value_counts().to_string())

print("\n5. NUMERIC VALIDATION")
print("-" * 75)

numeric_columns = [
    "installed_capacity_mw",
    "generation_october_2026_mu",
    "generation_october_2025_mu",
    "generation_april_october_2026_mu",
    "generation_april_october_2025_mu"
]

for column in numeric_columns:
    print(f"\n{column}")
    print(df[column].describe().to_string())

    negative_count = (df[column] < 0).sum()
    print("Negative values:", negative_count)

print("\n6. SOURCE RECONCILIATION")
print("-" * 75)

official_totals = {
    "installed_capacity_mw": 15641.14,
    "generation_october_2026_mu": 2362.50,
    "generation_october_2025_mu": 1458.82,
    "generation_april_october_2026_mu": 17626.52,
    "generation_april_october_2025_mu": 10600.25
}

for column, official_value in official_totals.items():
    extracted_value = df[column].sum()
    difference = extracted_value - official_value

    print(f"\n{column}")
    print("Extracted:", round(extracted_value, 2))
    print("Official subtotal:", round(official_value, 2))
    print("Difference:", round(difference, 2))

print("\n7. SJVN GREEN ENERGY INVESTIGATION")
print("-" * 75)

sjvn = df[
    df["company_name"] == "SJVN Green Energy Limited"
]

print(sjvn[
    [
        "plant_name",
        "state",
        "installed_capacity_mw",
        "generation_october_2026_mu",
        "generation_april_october_2026_mu"
    ]
].to_string(index=False))

print("\nSJVN individual plant totals:")
print(
    sjvn[
        [
            "installed_capacity_mw",
            "generation_october_2026_mu",
            "generation_april_october_2026_mu"
        ]
    ].sum().round(2).to_string()
)

print("\n8. FINAL VALIDATION STATUS")
print("-" * 75)

if (
    len(df) == 124
    and df.isna().sum().sum() == 0
    and df.duplicated().sum() == 0
    and df["source_excel_row"].duplicated().sum() == 0
    and not (df[numeric_columns] < 0).any().any()
):
    print("PASS: Structural validation checks succeeded.")
else:
    print("REVIEW REQUIRED: One or more structural checks failed.")

print(
    "\nNote: Differences from official company totals must be "
    "investigated and documented, not automatically corrected."
)
