
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

FILE = (
    BASE_DIR / "data" / "processed"
    / "gas_power_generation_2026-09.csv"
)

print("=" * 75)
print("GRIDPULSE - SAVED GAS GENERATION CSV VALIDATION")
print("=" * 75)

gas = pd.read_csv(FILE)

print("\n1. FILE INFORMATION")
print("File:", FILE.name)
print("Rows:", len(gas))
print("Columns:", len(gas.columns))

print("\n2. DATA TYPES")
print(gas.dtypes)

print("\n3. FIRST FIVE RECORDS")
print(gas.head().to_string(index=False))

print("\n4. LAST FIVE RECORDS")
print(gas.tail().to_string(index=False))

print("\n5. REPORTING PERIOD")
print(gas["report_month"].value_counts())

print("\n6. GENERATION BY SUPPLY TYPE")
print(
    gas.groupby("supply_type")[
        ["installed_capacity_mw", "tentative_generation_mu"]
    ].sum()
)

print("\n7. FINAL DATA QUALITY CHECK")
print("Missing values:", gas.isna().sum().sum())
print("Duplicate rows:", gas.duplicated().sum())
print("Unique plants:", gas["plant_name"].nunique())
print("Zero-generation plants:", gas["generation_is_zero"].sum())

print("\n" + "=" * 75)
print("SAVED CSV VALIDATION COMPLETED")
print("=" * 75)
