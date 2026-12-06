
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILE_PATH = (
    PROJECT_ROOT
    / "data"
    / "converted"
    / "Monthly_Renewable_Energy_Generation_13028.xlsx"
)

print("=" * 85)
print("GRIDPULSE - RENEWABLE STATE ROW CLASSIFICATION AUDIT")
print("=" * 85)

df = pd.read_excel(
    FILE_PATH,
    sheet_name="Table 3",
    header=None
)

print("\nTABLE 3 ROW-BY-ROW INSPECTION")
print("-" * 85)

for index in range(2, 49):
    raw_label = df.iloc[index, 0]

    if pd.isna(raw_label):
        continue

    label = str(raw_label).replace("\n", " ").strip()

    if "REGION" in label.upper() or "क्षेत्र" in label:
        row_type = "REGION HEADING"

    elif "SUB TOTAL" in label.upper() or "उप-कुल" in label:
        row_type = "REGIONAL SUBTOTAL"

    elif "ALL INDIA" in label.upper() or "सम्पूर्ण भारत" in label or "िम्पूणा भारत" in label:
        row_type = "NATIONAL TOTAL"

    else:
        row_type = "POTENTIAL STATE/UT"

    print(
        f"Excel row {index + 1:02d} | "
        f"{row_type:20s} | "
        f"{label}"
    )

print("\n" + "=" * 85)
print("CLASSIFICATION AUDIT COMPLETED")
print("=" * 85)
