
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILE_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "state_renewable_generation_2026-10.csv"
)

print("=" * 85)
print("GRIDPULSE - VALIDATE SAVED RENEWABLE GENERATION DATASET")
print("=" * 85)


# Empty source markers mean that no special marker was provided.
# 1. Load the saved dataset
df = pd.read_csv(FILE_PATH, encoding="utf-8-sig")

# Empty source markers mean that no special marker was provided.
df["source_marker"] = df["source_marker"].fillna("")

print("\n1. DATASET OVERVIEW")
print("File:", FILE_PATH.name)
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())

# 2. Check expected structure
expected_regions = {
    "Northern": 10,
    "Western": 6,
    "Southern": 7,
    "Eastern": 6,
    "North Eastern": 7,
}

if len(df) != 36:
    raise ValueError("Expected 36 state/UT records.")

if df["state"].nunique() != 36:
    raise ValueError("State names are not unique.")

if df["region"].value_counts().to_dict() != expected_regions:
    raise ValueError("Regional record counts do not match expectations.")

print("\n2. REGIONAL COVERAGE")
print(df["region"].value_counts().to_string())

# 3. Check missing and duplicate records
print("\n3. DATA QUALITY")

print("Missing values:", df.isna().sum().sum())
print("Duplicate rows:", df.duplicated().sum())
print("Duplicate state names:", df["state"].duplicated().sum())
print("Duplicate source Excel rows:", df["source_excel_row"].duplicated().sum())

if df.isna().sum().sum() != 0:
    raise ValueError("Missing values detected.")

if df.duplicated().sum() != 0:
    raise ValueError("Duplicate records detected.")

if df["source_excel_row"].duplicated().any():
    raise ValueError("Duplicate source Excel row references detected.")

# 4. Check numeric fields
numeric_columns = [
    "generation_october_2026_mu",
    "generation_october_2025_mu",
    "generation_april_october_2026_mu",
    "generation_april_october_2025_mu",
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="raise")

negative_values = (df[numeric_columns] < 0).sum().sum()

print("Negative generation values:", negative_values)

if negative_values:
    raise ValueError("Negative generation values detected.")

# 5. Check reporting flags
print("\n4. SOURCE MARKER VALIDATION")

print("Marker counts:")
print(df["source_marker"].replace("", "No marker").value_counts())

incorrect_provisional = (
    df["is_provisional"] != df["source_marker"].str.contains(
        "*", regex=False
    )
).sum()

incorrect_special_note = (
    df["has_special_reporting_note"] != df["source_marker"].str.contains(
        "#", regex=False
    )
).sum()

print("Incorrect provisional flags:", incorrect_provisional)
print("Incorrect special-note flags:", incorrect_special_note)

if incorrect_provisional or incorrect_special_note:
    raise ValueError("Source marker flags are inconsistent.")

# 6. Check report period and source metadata
print("\n5. REPORT METADATA")

print("Report months:", df["report_month"].unique())
print("Source worksheets:", df["source_sheet"].unique())
print("Source files:", df["source_file"].unique())

if df["report_month"].nunique() != 1 or df["report_month"].iloc[0] != "2026-10":
    raise ValueError("Unexpected report month.")

if df["source_sheet"].nunique() != 1 or df["source_sheet"].iloc[0] != "Table 3":
    raise ValueError("Unexpected source worksheet.")

# 7. Reconcile national totals against source report values
print("\n6. NATIONAL TOTAL VALIDATION")

official_totals = {
    "generation_october_2026_mu": 42576.51,
    "generation_october_2025_mu": 37925.89,
    "generation_april_october_2026_mu": 346818.45,
    "generation_april_october_2025_mu": 311954.42,
}

for column, official_value in official_totals.items():
    calculated = df[column].sum()
    difference = calculated - official_value

    print(
        f"{column}: calculated={calculated:.2f}, "
        f"official={official_value:.2f}, "
        f"difference={difference:.4f}"
    )

    if abs(difference) > 0.05:
        raise ValueError(f"National total check failed: {column}")

    if abs(difference) > 0.02:
        print("WARNING: Small source rounding difference.")

# 8. Show descriptive statistics
print("\n7. GENERATION SUMMARY")

print(df[numeric_columns].describe().round(2).to_string())

print("\n8. TOP 10 STATES BY OCTOBER 2026 GENERATION")

top_states = df.nlargest(
    10,
    "generation_october_2026_mu"
)

print(
    top_states[
        ["state", "region", "generation_october_2026_mu"]
    ].to_string(index=False)
)

# 9. Final validation
print("\n" + "=" * 85)
print("SAVED RENEWABLE GENERATION DATASET VALIDATION PASSED")
print("=" * 85)
