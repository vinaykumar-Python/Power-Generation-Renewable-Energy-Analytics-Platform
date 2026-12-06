
from pathlib import Path
import re
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SOURCE_FILE = (
    PROJECT_ROOT
    / "data"
    / "converted"
    / "Monthly_Renewable_Energy_Generation_13028.xlsx"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "renewable_generation_by_source_2026-10.csv"
)

# Each table contains the same five regional sections.
REGION_BLOCKS = [
    ("Northern", 4, 13),
    ("Western", 16, 21),
    ("Southern", 24, 30),
    ("Eastern", 33, 38),
    ("North Eastern", 41, 47),
]

# Source worksheet and official national totals from Table 2.
SOURCE_TABLES = {
    "Table 6": {
        "source": "Wind",
        "totals": [5613.18, 6406.49, 85418.67, 79150.35],
    },
    "Table 7": {
        "source": "Solar",
        "totals": [22403.92, 13063.14, 142083.55, 94399.47],
    },
    "Table 8": {
        "source": "Biomass",
        "totals": [314.27, 321.24, 2468.20, 2268.76],
    },
    "Table 9": {
        "source": "Bagasse",
        "totals": [375.73, 204.15, 1593.65, 2201.40],
    },
    "Table 10": {
        "source": "Small Hydro",
        "totals": [928.31, 1251.09, 6836.59, 8628.98],
    },
    "Table 11": {
        "source": "Others (Waste to Energy)",
        "totals": [249.83, 242.38, 1719.79, 1702.57],
    },
    "Table 12": {
        "source": "Large Hydro",
        "totals": [12691.27, 16437.39, 106698.00, 123602.89],
    },
}

METRIC_COLUMNS = [
    "generation_october_2026_mu",
    "generation_october_2025_mu",
    "generation_april_october_2026_mu",
    "generation_april_october_2025_mu",
]

print("=" * 90)
print("GRIDPULSE - BUILD SOURCE-WISE RENEWABLE GENERATION DATASET")
print("=" * 90)

if not SOURCE_FILE.exists():
    raise FileNotFoundError(f"Source workbook not found: {SOURCE_FILE}")

all_records = []

# ---------------------------------------------------------
# 1. Extract state-wise records from Tables 6 to 12
# ---------------------------------------------------------

for sheet_name, details in SOURCE_TABLES.items():

    print("\n" + "-" * 75)
    print(f"PROCESSING {sheet_name}: {details['source']}")
    print("-" * 75)

    df = pd.read_excel(
        SOURCE_FILE,
        sheet_name=sheet_name,
        header=None
    )

    if len(df.columns) != 5:
        raise ValueError(
            f"Unexpected column count in {sheet_name}: {len(df.columns)}"
        )

    table_records = []

    for region, start_row, end_row in REGION_BLOCKS:

        for excel_row in range(start_row, end_row + 1):

            row = df.iloc[excel_row - 1]

            raw_label = str(row.iloc[0]).strip()

            # The source contains Hindi and English names.
            # Extract the English name after the final slash.
            if "/" not in raw_label:
                raise ValueError(
                    f"Could not identify English state name in "
                    f"{sheet_name}, Excel row {excel_row}: {raw_label}"
                )

            state = raw_label.rsplit("/", 1)[-1]

            # Normalize line breaks, tabs and repeated whitespace.
            state = re.sub(r"\s+", " ", state).strip()

            values = pd.to_numeric(
                row.iloc[1:5],
                errors="raise"
            ).tolist()

            record = {
                "region": region,
                "state": state,
                "renewable_source": details["source"],
                "source_label": raw_label,
                "report_month": "2026-10",

                "generation_october_2026_mu": values[0],
                "generation_october_2025_mu": values[1],
                "generation_april_october_2026_mu": values[2],
                "generation_april_october_2025_mu": values[3],

                "current_period_start": "2026-10-01",
                "current_period_end": "2026-10-31",
                "previous_period_start": "2025-10-01",
                "previous_period_end": "2025-10-31",

                "current_cumulative_start": "2026-04-01",
                "current_cumulative_end": "2026-10-31",
                "previous_cumulative_start": "2025-04-01",
                "previous_cumulative_end": "2025-10-31",

                "source_file": SOURCE_FILE.name,
                "source_sheet": sheet_name,
                "source_excel_row": excel_row,
            }

            table_records.append(record)

    table_df = pd.DataFrame(table_records)

    # -----------------------------------------------------
    # 2. Validate each source table
    # -----------------------------------------------------

    if len(table_df) != 36:
        raise ValueError(
            f"{sheet_name}: Expected 36 state records, "
            f"found {len(table_df)}"
        )

    if table_df["state"].nunique() != 36:
        raise ValueError(
            f"{sheet_name}: Duplicate or inconsistent state names."
        )

    if table_df[METRIC_COLUMNS].isna().any().any():
        raise ValueError(
            f"{sheet_name}: Missing generation values detected."
        )

    if (table_df[METRIC_COLUMNS] < 0).any().any():
        raise ValueError(
            f"{sheet_name}: Negative generation values detected."
        )

    # -----------------------------------------------------
    # 3. Reconcile state values with Table 2 national totals
    # -----------------------------------------------------

    print("State records:", len(table_df))
    print("Unique states/UTs:", table_df["state"].nunique())

    for column, official_value in zip(
        METRIC_COLUMNS,
        details["totals"]
    ):

        calculated = table_df[column].sum()
        difference = calculated - official_value

        print(
            f"{column}: calculated={calculated:.2f}, "
            f"official={official_value:.2f}, "
            f"difference={difference:.4f}"
        )

        if abs(difference) > 0.05:
            raise ValueError(
                f"{sheet_name}: National reconciliation failed "
                f"for {column}"
            )

        if abs(difference) > 0.02:
            print("WARNING: Small source rounding difference.")

    all_records.extend(table_records)

# ---------------------------------------------------------
# 4. Combine all seven renewable sources
# ---------------------------------------------------------

final_df = pd.DataFrame(all_records)

print("\n" + "=" * 90)
print("FINAL DATASET QUALITY CHECKS")
print("=" * 90)

print("Total records:", len(final_df))
print("Unique states/UTs:", final_df["state"].nunique())
print(
    "Renewable sources:",
    final_df["renewable_source"].nunique()
)

print("\nRecords by renewable source:")
print(final_df["renewable_source"].value_counts().to_string())

print("\nRecords by region:")
print(final_df.groupby("region")["state"].nunique().to_string())

print("\nMissing values:", final_df.isna().sum().sum())
print("Duplicate rows:", final_df.duplicated().sum())

duplicate_keys = final_df.duplicated(
    subset=["state", "renewable_source"]
).sum()

print("Duplicate state-source combinations:", duplicate_keys)

if len(final_df) != 252:
    raise ValueError("Expected 252 state-source records.")

if final_df["state"].nunique() != 36:
    raise ValueError("Expected 36 unique states/UTs.")

if final_df["renewable_source"].nunique() != 7:
    raise ValueError("Expected 7 renewable sources.")

if final_df.isna().sum().sum() != 0:
    raise ValueError("Missing values detected.")

if final_df.duplicated().any() or duplicate_keys:
    raise ValueError("Duplicate records detected.")

if (final_df[METRIC_COLUMNS] < 0).any().any():
    raise ValueError("Negative generation values detected.")

# ---------------------------------------------------------
# 5. Save processed dataset
# ---------------------------------------------------------

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

final_df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

print("\n" + "=" * 90)
print("DATASET SAVED")
print("=" * 90)

print("File:", OUTPUT_FILE)
print("Rows:", len(final_df))
print("Columns:", len(final_df.columns))

print("\nFirst 10 records:")
print(
    final_df[
        ["state", "region", "renewable_source",
         "generation_october_2026_mu"]
    ].head(10).to_string(index=False)
)

print("\nSOURCE-WISE RENEWABLE DATASET BUILD COMPLETED")
print("=" * 90)
