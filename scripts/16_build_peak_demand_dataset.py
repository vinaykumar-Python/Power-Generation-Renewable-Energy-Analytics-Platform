
from pathlib import Path
import re
import pandas as pd


# ---------------------------------------------------------
# 1. PROJECT PATHS
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    BASE_DIR
    / "data"
    / "converted"
    / "Power_Supply_Position_-_Peak_13019.xlsx"
)

OUTPUT_DIR = BASE_DIR / "data" / "processed"

OUTPUT_FILE = OUTPUT_DIR / "peak_demand_position_2026-10.csv"


# ---------------------------------------------------------
# 2. READ THE SOURCE WORKSHEET
# ---------------------------------------------------------

df = pd.read_excel(
    INPUT_FILE,
    sheet_name="Table 2",
    header=None
)

print("=" * 65)
print("GRIDPULSE - PEAK DEMAND DATASET BUILD")
print("=" * 65)

print(f"\nSource file: {INPUT_FILE.name}")
print(f"Worksheet shape: {df.shape}")


# ---------------------------------------------------------
# 3. IDENTIFY THE REPORTING ROWS
# ---------------------------------------------------------

# Excel rows 7 to 48 contain the 42 reporting entities.
# Pandas uses zero-based row indexing.

data = df.iloc[6:48].copy()

print(f"Reporting rows extracted: {len(data)}")


# ---------------------------------------------------------
# 4. CLEAN ENTITY NAMES AND SOURCE MARKERS
# ---------------------------------------------------------


def clean_entity_name(value):
    if pd.isna(value):
        return None

    text = str(value).strip()

    # Keep the English name after the slash.
    if "/" in text:
        text = text.split("/")[-1]

    # Normalize line breaks and repeated spaces.
    text = " ".join(text.split())

    # Remove source markers.
    text = re.sub(r"\s*\(\s*#+\s*\)", "", text)
    text = re.sub(r"\s*\(\s*\*\s*\)", "", text)

    return text.strip()



def extract_source_marker(value):
    if pd.isna(value):
        return "NONE"

    text = str(value)

    markers = re.findall(r"\(\s*(#+|\*)\s*\)", text)

    if not markers:
        return "NONE"

    return "|".join(markers)


data["source_label"] = data.iloc[:, 0].astype(str).str.strip()

data["entity_name"] = data.iloc[:, 0].apply(
    clean_entity_name
)

data["source_marker"] = data.iloc[:, 0].apply(
    extract_source_marker
)


# ---------------------------------------------------------
# 5. CLASSIFY REPORTING ENTITIES
# ---------------------------------------------------------

def classify_entity(name, marker):

    if name == "All India":
        return "national_total"

    if "Region" in str(name):
        return "regional_total"

    if "#" in str(marker):
        return "standalone_system"

    return "reporting_entity"


data["entity_type"] = data.apply(
    lambda row: classify_entity(
        row["entity_name"],
        row["source_marker"]
    ),
    axis=1
)


# ---------------------------------------------------------
# 6. CONVERT SOURCE VALUES INTO NUMBERS
# ---------------------------------------------------------

def clean_numeric(value):

    if pd.isna(value):
        return None

    text = str(value).strip()

    if text in ("", "-", "NA", "N/A"):
        return None

    # Remove Indian-style thousands separators.
    text = text.replace(",", "")

    return float(text)


# Source column positions:
# 1 = October Peak Demand
# 2 = October Peak Met
# 3 = October Demand not Met
# 4 = October shortage percentage
# 5 = April-October Peak Demand
# 6 = April-October Peak Met
# 7 = April-October Demand not Met
# 8 = April-October shortage percentage

column_mapping = {
    "monthly": {
        "peak_demand_mw": 1,
        "peak_met_mw": 2,
        "demand_not_met_mw": 3,
        "shortage_pct": 4
    },
    "cumulative": {
        "peak_demand_mw": 5,
        "peak_met_mw": 6,
        "demand_not_met_mw": 7,
        "shortage_pct": 8
    }
}


# ---------------------------------------------------------
# 7. CREATE MONTHLY AND CUMULATIVE RECORDS
# ---------------------------------------------------------

records = []

for _, row in data.iterrows():

    for period, columns in column_mapping.items():

        record = {
            "entity_name": row["entity_name"],
            "entity_type": row["entity_type"],
            "source_label": row["source_label"],
            "source_marker": row["source_marker"],

            "period": (
                "October 2026"
                if period == "monthly"
                else "April-October 2026"
            ),

            "period_type": period,

            "period_start": (
                "2026-10-01"
                if period == "monthly"
                else "2026-04-01"
            ),

            "period_end": "2026-10-31",

            "peak_demand_mw": clean_numeric(
                row.iloc[columns["peak_demand_mw"]]
            ),

            "peak_met_mw": clean_numeric(
                row.iloc[columns["peak_met_mw"]]
            ),

            "demand_not_met_mw": clean_numeric(
                row.iloc[columns["demand_not_met_mw"]]
            ),

            "shortage_pct": clean_numeric(
                row.iloc[columns["shortage_pct"]]
            ),

            "source_file": INPUT_FILE.name,
            "source_sheet": "Table 2",

            # Excel row number = Pandas index + 1
            "source_excel_row": int(row.name) + 1
        }

        records.append(record)


# ---------------------------------------------------------
# 8. BUILD THE FINAL DATAFRAME
# ---------------------------------------------------------

final_df = pd.DataFrame(records)


# ---------------------------------------------------------
# 9. SAVE THE DATASET
# ---------------------------------------------------------

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

final_df.to_csv(
    OUTPUT_FILE,
    index=False
)


# ---------------------------------------------------------
# 10. BASIC BUILD SUMMARY
# ---------------------------------------------------------

print("\n" + "=" * 65)
print("DATASET BUILD SUMMARY")
print("=" * 65)

print(f"Total records: {len(final_df)}")

print(
    "Unique entities:",
    final_df["entity_name"].nunique()
)

print("\nPeriod distribution:")
print(final_df["period_type"].value_counts())

print("\nEntity classification:")
print(final_df["entity_type"].value_counts())

print("\nMissing values:")
print(final_df.isna().sum())

print("\nFirst 10 records:")
print(final_df.head(10).to_string(index=False))

print("\nOutput saved successfully:")
print(OUTPUT_FILE)

print("\n" + "=" * 65)
print("PEAK DEMAND DATASET BUILD COMPLETED")
print("=" * 65)
