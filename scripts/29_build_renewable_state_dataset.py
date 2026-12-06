
from pathlib import Path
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
    / "state_renewable_generation_2026-10.csv"
)

REPORT_MONTH = "2026-10"

print("=" * 85)
print("GRIDPULSE - BUILD STATE-WISE RENEWABLE GENERATION DATASET")
print("=" * 85)

# ---------------------------------------------------------
# 1. Read the source worksheet without assuming header rows
# ---------------------------------------------------------

df = pd.read_excel(
    SOURCE_FILE,
    sheet_name="Table 3",
    header=None
)

print("\n1. SOURCE WORKSHEET")
print("Shape:", df.shape)

# ---------------------------------------------------------
# 2. Identify regions, state rows and summary rows
# ---------------------------------------------------------

region_keywords = {
    "NORTH-EASTERN REGION": "North Eastern",
    "NORTHERN REGION": "Northern",
    "WESTERN REGION": "Western",
    "SOUTHERN REGION": "Southern",
    "EASTERN REGION": "Eastern",
}

current_region = None
records = []
regional_totals = {}
national_total = None

for index in range(2, len(df)):

    raw_label = df.iloc[index, 0]

    if pd.isna(raw_label):
        continue

    source_label = str(raw_label).replace("\n", " ").strip()
    upper_label = source_label.upper()

    # Identify the national total separately.
    if "ALL INDIA" in upper_label:
        national_total = {
            "current_month": pd.to_numeric(df.iloc[index, 1], errors="coerce"),
            "previous_month": pd.to_numeric(df.iloc[index, 2], errors="coerce"),
            "current_ytd": pd.to_numeric(df.iloc[index, 3], errors="coerce"),
            "previous_ytd": pd.to_numeric(df.iloc[index, 4], errors="coerce"),
        }
        continue

    # Identify regional subtotals before region headings.
    if "SUB TOTAL" in upper_label or "उप-कुल" in source_label:
        if current_region is not None:
            regional_totals[current_region] = {
                "current_month": pd.to_numeric(
                    df.iloc[index, 1], errors="coerce"
                ),
                "previous_month": pd.to_numeric(
                    df.iloc[index, 2], errors="coerce"
                ),
                "current_ytd": pd.to_numeric(
                    df.iloc[index, 3], errors="coerce"
                ),
                "previous_ytd": pd.to_numeric(
                    df.iloc[index, 4], errors="coerce"
                ),
            }
        continue

    # Identify region headings.
    matched_region = None

    for keyword, region_name in region_keywords.items():
        if keyword in upper_label:
            matched_region = region_name
            break

    if matched_region is not None:
        current_region = matched_region
        continue

    # State rows must contain all four numeric measures.
    values = [
        pd.to_numeric(df.iloc[index, column], errors="coerce")
        for column in range(1, 5)
    ]

    if current_region is None or any(pd.isna(value) for value in values):
        continue

    # Extract the English state name after the final slash.
    state_name = source_label.rsplit("/", 1)[-1].strip()

    # Preserve source markers separately.
    source_marker = "".join(
        marker for marker in ["*", "#"]
        if marker in state_name
    )

    state_name = (
        state_name
        .replace("*", "")
        .replace("#", "")
        .strip()
    )

    records.append({
        "region": current_region,
        "state": state_name,
        "source_label": source_label,
        "source_marker": source_marker,
        "is_provisional": "*" in source_marker,
        "has_special_reporting_note": "#" in source_marker,
        "report_month": REPORT_MONTH,
        "generation_october_2026_mu": values[0],
        "generation_october_2025_mu": values[1],
        "generation_april_october_2026_mu": values[2],
        "generation_april_october_2025_mu": values[3],
        "current_period_start": "2026-04-01",
        "current_period_end": "2026-10-31",
        "previous_period_start": "2025-04-01",
        "previous_period_end": "2025-10-31",
        "source_file": SOURCE_FILE.name,
        "source_sheet": "Table 3",
        "source_excel_row": index + 1,
    })

# ---------------------------------------------------------
# 3. Create the DataFrame
# ---------------------------------------------------------

result = pd.DataFrame(records)

print("\n2. EXTRACTED DATA")
print("Records:", len(result))
print("Unique states/UTs:", result["state"].nunique())
print("\nRecords by region:")
print(result["region"].value_counts().to_string())

# ---------------------------------------------------------
# 4. Validate the extracted state records
# ---------------------------------------------------------

print("\n3. DATA QUALITY CHECKS")

print("Missing values:", result.isna().sum().sum())
print("Duplicate state names:", result["state"].duplicated().sum())

numeric_columns = [
    "generation_october_2026_mu",
    "generation_october_2025_mu",
    "generation_april_october_2026_mu",
    "generation_april_october_2025_mu",
]

negative_count = (result[numeric_columns] < 0).sum().sum()
print("Negative generation values:", negative_count)

print("\nSource marker counts:")
print(result["source_marker"].replace("", "No marker").value_counts().to_string())

# ---------------------------------------------------------
# 5. Compare state totals with official national totals
# ---------------------------------------------------------

print("\n4. NATIONAL TOTAL RECONCILIATION")

if national_total is None:
    raise ValueError("All India total was not found in Table 3.")

for column, source_key in [
    ("generation_october_2026_mu", "current_month"),
    ("generation_october_2025_mu", "previous_month"),
    ("generation_april_october_2026_mu", "current_ytd"),
    ("generation_april_october_2025_mu", "previous_ytd"),
]:
    calculated = result[column].sum()
    reported = national_total[source_key]
    difference = calculated - reported

    print(
        f"{column}: calculated={calculated:.2f}, "
        f"reported={reported:.2f}, difference={difference:.4f}"
    )

    if abs(difference) > 0.05:
        raise ValueError(
            f"National total reconciliation failed for {column}"
    )
    elif abs(difference) > 0.02:
        print("WARNING: Small rounding difference. Preserve source values.")

# ---------------------------------------------------------
# 6. Compare regional totals with the source subtotals
# ---------------------------------------------------------

print("\n5. REGIONAL TOTAL RECONCILIATION")

for region, source_values in regional_totals.items():

    region_data = result[result["region"] == region]

    print(f"\n{region}: {len(region_data)} state/UT records")

    for column, source_key in [
        ("generation_october_2026_mu", "current_month"),
        ("generation_october_2025_mu", "previous_month"),
        ("generation_april_october_2026_mu", "current_ytd"),
        ("generation_april_october_2025_mu", "previous_ytd"),
    ]:
        calculated = region_data[column].sum()
        reported = source_values[source_key]
        difference = calculated - reported

        print(
            f"  {column}: calculated={calculated:.2f}, "
            f"reported={reported:.2f}, difference={difference:.4f}"
        )

        if abs(difference) > 0.02:
            raise ValueError(
                f"Regional reconciliation failed: {region}, {column}"
            )

# ---------------------------------------------------------
# 7. Final structural checks
# ---------------------------------------------------------

if len(result) != 36:
    raise ValueError(f"Expected 36 state/UT records, found {len(result)}")

if result["state"].nunique() != 36:
    raise ValueError("State/UT names are not unique.")

if result.isna().sum().sum() != 0:
    raise ValueError("Missing values detected in extracted dataset.")

if negative_count != 0:
    raise ValueError("Negative generation values detected.")

# ---------------------------------------------------------
# 8. Save the processed dataset
# ---------------------------------------------------------

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

result.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

print("\n6. DATASET SAVED")
print("File:", OUTPUT_FILE)
print("Rows:", len(result))
print("Columns:", len(result.columns))

print("\nFirst five records:")
print(
    result[
        [
            "region",
            "state",
            "generation_october_2026_mu",
            "generation_april_october_2026_mu",
            "source_marker",
        ]
    ].head().to_string(index=False)
)

print("\n" + "=" * 85)
print("STATE-WISE RENEWABLE DATASET BUILD COMPLETED")
print("=" * 85)
