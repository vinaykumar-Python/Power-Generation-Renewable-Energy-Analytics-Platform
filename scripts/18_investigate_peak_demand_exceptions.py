
from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]

SOURCE_FILE = (
    BASE_DIR
    / "data"
    / "converted"
    / "Power_Supply_Position_-_Peak_13019.xlsx"
)

DATASET_FILE = (
    BASE_DIR
    / "data"
    / "processed"
    / "peak_demand_position_2026-10.csv"
)

source = pd.read_excel(
    SOURCE_FILE,
    sheet_name="Table 2",
    header=None
)

dataset = pd.read_csv(DATASET_FILE)

exceptions = [
    ("Keralam", "cumulative"),
    ("Eastern Region", "cumulative"),
    ("Mizoram", "cumulative"),
    ("Andaman- Nicobar", "cumulative")
]

print("=" * 70)
print("PEAK DEMAND - SOURCE EXCEPTION INVESTIGATION")
print("=" * 70)

for entity, period_type in exceptions:

    result = dataset[
        (dataset["entity_name"] == entity)
        & (dataset["period_type"] == period_type)
    ]

    print(f"\nENTITY: {entity}")
    print(f"PERIOD: {period_type}")

    if result.empty:
        print("Entity not found in processed dataset.")
        continue

    record = result.iloc[0]
    excel_row = int(record["source_excel_row"])

    # Excel row number is one-based.
    raw_row = source.iloc[excel_row - 1]

    print(f"Original Excel row: {excel_row}")
    print(f"Original source label: {raw_row.iloc[0]}")

    print("\nOriginal Excel values:")
    print("Peak Demand:", raw_row.iloc[5])
    print("Peak Met:", raw_row.iloc[6])
    print("Demand Not Met:", raw_row.iloc[7])
    print("Shortage Percentage:", raw_row.iloc[8])

    print("\nProcessed dataset values:")
    print("Peak Demand:", record["peak_demand_mw"])
    print("Peak Met:", record["peak_met_mw"])
    print("Demand Not Met:", record["demand_not_met_mw"])
    print("Shortage Percentage:", record["shortage_pct"])

    print("-" * 70)

print("\nInvestigation completed.")
