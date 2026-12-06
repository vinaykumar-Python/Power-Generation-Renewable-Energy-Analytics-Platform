
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

SOURCE_FILE = (
    BASE_DIR / "data" / "raw" / "power_generation"
    / "monthlyGasSupply-2026-Sep.xls"
)

OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_FILE = OUTPUT_DIR / "gas_power_generation_2026-09.csv"

SHEET_NAME = "monthly_gas_supply"

print("=" * 75)
print("GRIDPULSE - BUILD GAS POWER GENERATION DATASET")
print("=" * 75)

# 1. Read the original report without assuming a single header row.
df = pd.read_excel(
    SOURCE_FILE,
    sheet_name=SHEET_NAME,
    header=None,
    engine="xlrd"
)

# 2. Identify individual plant records using their serial numbers.
serial_numbers = pd.to_numeric(df.iloc[:, 0], errors="coerce")
plant_rows = df.loc[serial_numbers.notna()].copy()

# 3. Extract and standardise analytical columns.
gas = pd.DataFrame({
    "serial_number": pd.to_numeric(
        plant_rows.iloc[:, 0], errors="coerce"
    ),
    "plant_name": plant_rows.iloc[:, 1].astype("string").str.strip(),
    "state": plant_rows.iloc[:, 8].astype("string").str.strip(),
    "supply_type": plant_rows.iloc[:, 11].astype("string").str.strip(),
    "installed_capacity_mw": pd.to_numeric(
        plant_rows.iloc[:, 5], errors="coerce"
    ),
    "tentative_generation_mu": pd.to_numeric(
        plant_rows.iloc[:, 13], errors="coerce"
    ),
})

# 4. Add reporting-period and source metadata.
gas["report_month"] = "2026-09"
gas["period_start"] = "2026-09-01"
gas["period_end"] = "2026-09-30"
gas["generation_status"] = "Tentative"
gas["generation_is_zero"] = (
    gas["tentative_generation_mu"] == 0
)
gas["capacity_is_zero"] = (
    gas["installed_capacity_mw"] == 0
)
gas["source_file"] = SOURCE_FILE.name
gas["source_sheet"] = SHEET_NAME

# Original Excel row number: DataFrame index + 1.
gas["source_excel_row"] = plant_rows.index + 1

# 5. Validate before saving.
print("\n1. RECORD COUNT")
print("Individual plant records:", len(gas))

print("\n2. MISSING VALUES")
print(gas.isna().sum())

print("\n3. DUPLICATE CHECK")
print("Duplicate serial numbers:", gas["serial_number"].duplicated().sum())
print("Duplicate plant names:", gas["plant_name"].duplicated().sum())

print("\n4. SUPPLY TYPE SUMMARY")
print(gas["supply_type"].value_counts(dropna=False))

print("\n5. ZERO-GENERATION RECORDS")
print("Count:", gas["generation_is_zero"].sum())

print("\n6. ZERO-CAPACITY RECORDS")
print(
    gas.loc[
        gas["capacity_is_zero"],
        ["plant_name", "state", "installed_capacity_mw"]
    ].to_string(index=False)
)

print("\n7. TOTALS")
print("Installed capacity (MW):", gas["installed_capacity_mw"].sum())
print("Tentative generation (MU):", gas["tentative_generation_mu"].sum())

# 8. Compare with official section totals.
source_pipeline_capacity = float(df.iloc[42, 5])
source_pipeline_generation = float(df.iloc[42, 13])

source_isolated_capacity = float(df.iloc[65, 5])
source_isolated_generation = float(df.iloc[65, 13])

pipeline = gas[gas["supply_type"] == "P"]
isolated = gas[gas["supply_type"] == "I"]

checks = {
    "Pipeline capacity": (
        pipeline["installed_capacity_mw"].sum(),
        source_pipeline_capacity
    ),
    "Pipeline generation": (
        pipeline["tentative_generation_mu"].sum(),
        source_pipeline_generation
    ),
    "Isolated capacity": (
        isolated["installed_capacity_mw"].sum(),
        source_isolated_capacity
    ),
    "Isolated generation": (
        isolated["tentative_generation_mu"].sum(),
        source_isolated_generation
    ),
}

print("\n8. SOURCE RECONCILIATION")
all_checks_passed = True

for label, (calculated, reported) in checks.items():
    difference = calculated - reported
    passed = abs(difference) <= 0.001

    print(
        f"{label}: calculated={calculated:.3f}, "
        f"reported={reported:.3f}, "
        f"difference={difference:.6f}, "
        f"passed={passed}"
    )

    if not passed:
        all_checks_passed = False

if len(gas) != 44:
    all_checks_passed = False

if gas.isna().any().any():
    all_checks_passed = False

if gas["serial_number"].duplicated().any():
    all_checks_passed = False

if gas["plant_name"].duplicated().any():
    all_checks_passed = False

if not gas["supply_type"].isin(["P", "I"]).all():
    all_checks_passed = False

# 9. Save only after the checks pass.
if not all_checks_passed:
    raise ValueError(
        "Validation failed. Dataset was not saved."
    )

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
gas.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")

print("\n9. OUTPUT")
print("Saved:", OUTPUT_FILE)
print("Rows:", len(gas))
print("Columns:", len(gas.columns))

print("\n" + "=" * 75)
print("GAS GENERATION DATASET BUILD COMPLETED")
print("=" * 75)
