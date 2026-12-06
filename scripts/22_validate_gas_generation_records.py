
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

SOURCE_FILE = (
    BASE_DIR
    / "data"
    / "raw"
    / "power_generation"
    / "monthlyGasSupply-2026-Sep.xls"
)

SHEET_NAME = "monthly_gas_supply"

print("=" * 75)
print("GRIDPULSE - GAS GENERATION RECORD VALIDATION")
print("=" * 75)

df = pd.read_excel(
    SOURCE_FILE,
    sheet_name=SHEET_NAME,
    header=None,
    engine="xlrd"
)

# Extract individual plant records.
# Column 0 contains numeric serial numbers for individual plants.
serial_numbers = pd.to_numeric(df.iloc[:, 0], errors="coerce")

plants = df.loc[serial_numbers.notna()].copy()

plants = plants[
    plants.iloc[:, 1].notna()
].copy()

# Extract the relevant fields.
plants = pd.DataFrame({
    "serial_number": pd.to_numeric(plants.iloc[:, 0]),
    "plant_name": plants.iloc[:, 1].astype(str).str.strip(),
    "installed_capacity_mw": pd.to_numeric(
        plants.iloc[:, 5], errors="coerce"
    ),
    "state": plants.iloc[:, 8].astype("string").str.strip(),
    "supply_type": plants.iloc[:, 11].astype("string").str.strip(),
    "tentative_generation_mu": pd.to_numeric(
        plants.iloc[:, 13], errors="coerce"
    )
})

print("\n1. INDIVIDUAL PLANT RECORD COUNT")
print("Plant records:", len(plants))
print("Unique serial numbers:", plants["serial_number"].nunique())

print("\n2. SUPPLY TYPE DISTRIBUTION")
print(plants["supply_type"].value_counts(dropna=False))

print("\n3. GENERATION SUMMARY")
print(plants["tentative_generation_mu"].describe())

print("\n4. INSTALLED CAPACITY SUMMARY")
print(plants["installed_capacity_mw"].describe())

print("\n5. ZERO GENERATION PLANTS")
zero_generation = plants[
    plants["tentative_generation_mu"] == 0
]
print("Count:", len(zero_generation))
print(
    zero_generation[
        ["plant_name", "state", "installed_capacity_mw"]
    ].to_string(index=False)
)

print("\n6. MISSING VALUES")
print(plants.isna().sum())

print("\n7. DUPLICATE CHECKS")
print(
    "Duplicate serial numbers:",
    plants["serial_number"].duplicated().sum()
)
print(
    "Duplicate plant names:",
    plants["plant_name"].duplicated().sum()
)

print("\n8. INDIVIDUAL PLANT TOTALS")
print(
    plants.groupby("supply_type")[
        ["installed_capacity_mw", "tentative_generation_mu"]
    ].sum()
)

print("\n9. SOURCE SUBTOTAL COMPARISON")

subtotal_rows = {
    "pipeline_central": 15,
    "pipeline_state": 29,
    "pipeline_ipp": 41,
    "pipeline_total": 42,
    "isolated_central": 49,
    "isolated_state": 61,
    "isolated_ipp": 64,
    "isolated_total": 65
}

for label, row_index in subtotal_rows.items():
    row = df.iloc[row_index]

    print(f"\n{label}")
    print("Installed capacity (MW):", row.iloc[5])
    print("Tentative generation (MU):", row.iloc[13])

print("\n10. GRAND TOTAL SOURCE ROW")
print(df.iloc[66].dropna().to_string())

print("\n" + "=" * 75)
print("VALIDATION INSPECTION COMPLETED")
print("=" * 75)
