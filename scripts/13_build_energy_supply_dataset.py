
from pathlib import Path
import re
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

SOURCE_FILE = (
    BASE_DIR
    / "data"
    / "converted"
    / "Power_Supply_Position_-_Energy_13018.xlsx"
)

OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_FILE = OUTPUT_DIR / "energy_supply_position_2026-10.csv"

SOURCE_SHEET = "Table 2"

# Convert source labels into readable English labels.
def clean_entity_name(raw_label):
    parts = str(raw_label).split("/", 1)

    if len(parts) == 2:
        name = parts[1]
    else:
        name = parts[0]

    # Remove source markers such as (#), (*) and (##).
    name = re.sub(r"\s*\((?:##|#|\*)\)\s*$", "", name)

    # Normalize repeated spaces.
    name = re.sub(r"\s+", " ", name).strip()

    return name


def classify_entity(name, markers):
    if name.lower() == "all india":
        return "national_total"

    if "region" in name.lower():
        return "regional_total"

    if "#" in markers:
        return "standalone_system"

    return "reporting_entity"


def convert_to_number(value):
    if pd.isna(value):
        return None

    # Indian number formatting: 1,14,466 -> 114466
    value = str(value).replace(",", "").strip()

    if value == "":
        return None

    return pd.to_numeric(value, errors="coerce")


# Read the original converted workbook.
df = pd.read_excel(
    SOURCE_FILE,
    sheet_name=SOURCE_SHEET,
    header=None
)

records = []

# Excel rows 7 to 48 contain the reporting entities,
# regional totals and All India total.
for index in range(6, 48):

    row = df.iloc[index]

    raw_label = row.iloc[0]

    if pd.isna(raw_label):
        continue

    source_label = str(raw_label).strip()

    entity_name = clean_entity_name(source_label)

    markers = ";".join(
        re.findall(r"\((##|#|\*)\)", source_label)
    )

    entity_type = classify_entity(entity_name, markers)

    # October 2026 values: columns 1 to 4.
    # April–October 2026 values: columns 5 to 8.
    periods = [
        {
            "period": "October 2026",
            "period_type": "monthly",
            "period_start": "2026-10-01",
            "period_end": "2026-10-31",
            "values": row.iloc[1:5].tolist()
        },
        {
            "period": "April 2026 to October 2026",
            "period_type": "cumulative",
            "period_start": "2026-04-01",
            "period_end": "2026-10-31",
            "values": row.iloc[5:9].tolist()
        }
    ]

    for period_info in periods:

        values = period_info["values"]

        records.append({
            "entity_name": entity_name,
            "entity_type": entity_type,
            "source_label": source_label,
            "source_marker": markers if markers else "none",
            "period": period_info["period"],
            "period_type": period_info["period_type"],
            "period_start": period_info["period_start"],
            "period_end": period_info["period_end"],
            "energy_requirement_mu": convert_to_number(values[0]),
            "energy_supplied_mu": convert_to_number(values[1]),
            "energy_not_supplied_mu": convert_to_number(values[2]),
            "shortage_pct": convert_to_number(values[3]),
            "source_file": SOURCE_FILE.name,
            "source_sheet": SOURCE_SHEET,
            "source_excel_row": index + 1
        })


# Create the final DataFrame.
result = pd.DataFrame(records)

# Save the dataset.
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

result.to_csv(
    OUTPUT_FILE,
    index=False
)

# Basic validation report.
print("\n" + "=" * 70)
print("ENERGY SUPPLY DATASET BUILD REPORT")
print("=" * 70)

print(f"\nOutput file: {OUTPUT_FILE}")
print(f"Total records: {len(result)}")
print(f"Unique entities: {result['entity_name'].nunique()}")
print(f"Unique periods: {result['period'].nunique()}")

print("\nEntity type counts:")
print(result.groupby("entity_type")["entity_name"].nunique())

print("\nRecords by period:")
print(result.groupby("period").size())

print("\nMissing values:")
print(result.isna().sum())

print("\nDuplicate entity-period combinations:")
print(
    result.duplicated(
        subset=["entity_name", "period"]
    ).sum()
)

print("\nFirst 10 records:")
print(
    result[
        [
            "entity_name",
            "entity_type",
            "period",
            "energy_requirement_mu",
            "energy_supplied_mu",
            "energy_not_supplied_mu",
            "shortage_pct"
        ]
    ].head(10).to_string(index=False)
)

print("\nENERGY DATASET BUILD COMPLETED")
