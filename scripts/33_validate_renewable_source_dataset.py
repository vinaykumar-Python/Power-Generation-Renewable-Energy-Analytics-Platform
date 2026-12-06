
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILE_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "renewable_generation_by_source_2026-10.csv"
)

EXPECTED_TOTALS = {
    "Wind": [5613.18, 6406.49, 85418.67, 79150.35],
    "Solar": [22403.92, 13063.14, 142083.55, 94399.47],
    "Biomass": [314.27, 321.24, 2468.20, 2268.76],
    "Bagasse": [375.73, 204.15, 1593.65, 2201.40],
    "Small Hydro": [928.31, 1251.09, 6836.59, 8628.98],
    "Others (Waste to Energy)": [249.83, 242.38, 1719.79, 1702.57],
    "Large Hydro": [12691.27, 16437.39, 106698.00, 123602.89],
}

METRIC_COLUMNS = [
    "generation_october_2026_mu",
    "generation_october_2025_mu",
    "generation_april_october_2026_mu",
    "generation_april_october_2025_mu",
]

EXPECTED_REGIONS = {
    "Northern": 10,
    "Western": 6,
    "Southern": 7,
    "Eastern": 6,
    "North Eastern": 7,
}

print("=" * 90)
print("GRIDPULSE - VALIDATE SAVED SOURCE-WISE RENEWABLE DATASET")
print("=" * 90)

# 1. Load saved dataset
if not FILE_PATH.exists():
    raise FileNotFoundError(FILE_PATH)

df = pd.read_csv(FILE_PATH, encoding="utf-8-sig")

print("\n1. DATASET OVERVIEW")
print("File:", FILE_PATH.name)
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())

# 2. Validate expected structure
print("\n2. RECORD AND SOURCE COVERAGE")

if len(df) != 252:
    raise ValueError(f"Expected 252 records, found {len(df)}.")

if df["state"].nunique() != 36:
    raise ValueError("Expected 36 unique states/UTs.")

if df["renewable_source"].nunique() != 7:
    raise ValueError("Expected 7 renewable sources.")

print("Total records:", len(df))
print("Unique states/UTs:", df["state"].nunique())
print("Renewable sources:", df["renewable_source"].nunique())

print("\nRecords by renewable source:")
print(df["renewable_source"].value_counts().to_string())

# 3. Validate state-source combinations
print("\n3. STATE-SOURCE COVERAGE")

source_counts = df.groupby("state")["renewable_source"].nunique()

print("Sources per state:")
print(source_counts.value_counts().sort_index().to_string())

if not (source_counts == 7).all():
    raise ValueError("Some states do not have all seven renewable sources.")

duplicate_keys = df.duplicated(
    subset=["state", "renewable_source"]
).sum()

if duplicate_keys:
    raise ValueError("Duplicate state-source combinations detected.")

# 4. Validate regional coverage
print("\n4. REGIONAL COVERAGE")

region_counts = (
    df[["state", "region"]]
    .drop_duplicates()
    ["region"]
    .value_counts()
    .to_dict()
)

print(pd.Series(region_counts).to_string())

if region_counts != EXPECTED_REGIONS:
    raise ValueError("Regional coverage does not match expectations.")

# 5. Validate missing and duplicate values
print("\n5. DATA QUALITY")

missing_values = df.isna().sum().sum()
duplicate_rows = df.duplicated().sum()

print("Missing values:", missing_values)
print("Duplicate rows:", duplicate_rows)

if missing_values:
    raise ValueError("Missing values detected.")

if duplicate_rows:
    raise ValueError("Duplicate rows detected.")

# 6. Validate numeric values
print("\n6. NUMERIC VALIDATION")

for column in METRIC_COLUMNS:
    df[column] = pd.to_numeric(df[column], errors="raise")

negative_values = (df[METRIC_COLUMNS] < 0).sum().sum()

print("Negative generation values:", negative_values)
print("Zero generation values:", (df[METRIC_COLUMNS] == 0).sum().sum())

if negative_values:
    raise ValueError("Negative generation values detected.")

# 7. Validate source metadata
print("\n7. SOURCE METADATA VALIDATION")

expected_sheet_mapping = {
    "Wind": "Table 6",
    "Solar": "Table 7",
    "Biomass": "Table 8",
    "Bagasse": "Table 9",
    "Small Hydro": "Table 10",
    "Others (Waste to Energy)": "Table 11",
    "Large Hydro": "Table 12",
}

for source, expected_sheet in expected_sheet_mapping.items():

    actual_sheets = df.loc[
        df["renewable_source"] == source,
        "source_sheet"
    ].unique().tolist()

    if actual_sheets != [expected_sheet]:
        raise ValueError(
            f"Incorrect worksheet mapping for {source}: {actual_sheets}"
        )

    print(f"{source}: {expected_sheet} - OK")

if df["report_month"].nunique() != 1:
    raise ValueError("Unexpected report month.")

if df["report_month"].iloc[0] != "2026-10":
    raise ValueError("Report month should be 2026-10.")

# 8. Reconcile each source against official national totals
print("\n8. SOURCE-WISE NATIONAL TOTAL RECONCILIATION")

for source, official_values in EXPECTED_TOTALS.items():

    source_df = df[df["renewable_source"] == source]

    print(f"\n{source}")

    if len(source_df) != 36:
        raise ValueError(f"{source}: Expected 36 records.")

    for column, official_value in zip(
        METRIC_COLUMNS,
        official_values
    ):

        calculated = source_df[column].sum()
        difference = calculated - official_value

        print(
            f"{column}: calculated={calculated:.2f}, "
            f"official={official_value:.2f}, "
            f"difference={difference:.4f}"
        )

        if abs(difference) > 0.05:
            raise ValueError(
                f"{source}: National reconciliation failed for {column}"
            )

        if abs(difference) > 0.02:
            print("WARNING: Small source rounding difference.")

# 9. Display source-wise generation summary
print("\n9. OCTOBER 2026 GENERATION BY SOURCE")

source_summary = (
    df.groupby("renewable_source")[
        "generation_october_2026_mu"
    ]
    .sum()
    .sort_values(ascending=False)
)

print(source_summary.round(2).to_string())

# 10. Final result
print("\n" + "=" * 90)
print("SAVED SOURCE-WISE RENEWABLE DATASET VALIDATION PASSED")
print("=" * 90)
