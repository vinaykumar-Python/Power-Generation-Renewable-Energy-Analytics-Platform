
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "converted"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

REPORT_DATE = "2026-10-31"

REGION_NAMES = {
    "Eastern",
    "North Eastern",
    "Northern",
    "Southern",
    "Western"
}

COLUMN_MAP = {
    5: "coal_capacity",
    7: "lignite_capacity",
    8: "gas_capacity",
    9: "diesel_capacity",
    10: "thermal_total",
    11: "hydro_capacity",
    12: "res_capacity",
    13: "nuclear_capacity",
    14: "grand_total"
}

records = []

print("=" * 75)
print("GRIDPULSE - BUILD STATE-LEVEL CAPACITY DATASET")
print("=" * 75)

files = sorted(DATA_DIR.glob("capacity2-*.xlsx"))

for file_path in files:

    region = (
        file_path.stem
        .replace("capacity2-", "")
        .replace("-2026-10", "")
        .replace("-", " ")
    )

    df = pd.read_excel(
        file_path,
        sheet_name="state_wise_installed_capacity_R",
        header=None
    )

    for _, row in df.iterrows():

        label = row.iloc[1]

        if pd.isna(label):
            continue

        label = str(label).strip()

        if not label.startswith("Total of "):
            continue

        state_name = label.replace("Total of ", "", 1).strip()


        # Correct the source's shortened total-row label.
        if state_name == "Dadra and Nagar Haveli and Daman":
            state_name = "Dadra and Nagar Haveli and Daman and Diu"

        # Exclude the regional summary row.
        if state_name in REGION_NAMES:
            continue

        record = {
            "state": state_name,
            "region": region,
            "report_date": REPORT_DATE,
            "source_file": file_path.name
        }

        for column_index, column_name in COLUMN_MAP.items():
            record[column_name] = pd.to_numeric(
                row.iloc[column_index],
                errors="coerce"
            )

        records.append(record)

# Create the combined DataFrame.
capacity_df = pd.DataFrame(records)

# Check duplicate state/UT names.
duplicate_states = capacity_df[
    capacity_df["state"].duplicated(keep=False)
]

# Check whether components reconcile with the reported grand total.
component_columns = [
    "thermal_total",
    "hydro_capacity",
    "res_capacity",
    "nuclear_capacity"
]

capacity_df["calculated_total"] = (
    capacity_df[component_columns].sum(axis=1, min_count=4)
)

capacity_df["total_difference"] = (
    capacity_df["grand_total"] - capacity_df["calculated_total"]
)

# Differences above 0.02 are flagged for investigation.
mismatch_df = capacity_df[
    capacity_df["total_difference"].abs() > 0.02
]

# Save the dataset.
output_file = (
    OUTPUT_DIR / "state_installed_capacity_2026-10.csv"
)

capacity_df.to_csv(output_file, index=False)

print("\nDATASET SUMMARY")
print("-" * 75)
print(f"Total state/UT records: {len(capacity_df)}")
print(f"Unique state/UT names: {capacity_df['state'].nunique()}")
print(f"Duplicate state names: {len(duplicate_states)}")
print(f"Total reconciliation issues above 0.02: {len(mismatch_df)}")

print("\nRECONCILIATION DIFFERENCES")
print(
    capacity_df[
        ["state", "grand_total", "calculated_total", "total_difference"]
    ].to_string(index=False)
)

print("\nREGION-WISE RECORD COUNTS")
print(capacity_df.groupby("region")["state"].count())

print("\nFIRST 10 RECORDS")
print(capacity_df.head(10).to_string(index=False))

print(f"\nSaved dataset: {output_file}")
print("\nDATASET BUILD COMPLETED")
