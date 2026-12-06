
from pathlib import Path
import pandas as pd

# Project location
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Renewable generation workbook
FILE_PATH = (
    PROJECT_ROOT
    / "data"
    / "converted"
    / "Monthly_Renewable_Energy_Generation_13028.xlsx"
)

print("=" * 85)
print("GRIDPULSE - RENEWABLE GENERATION WORKBOOK STRUCTURE")
print("=" * 85)

# Read workbook sheet names
excel_file = pd.ExcelFile(FILE_PATH)

print("\nWORKSHEETS AVAILABLE:")
for index, sheet in enumerate(excel_file.sheet_names, start=1):
    print(f"{index}. {sheet}")

# Inspect relevant tables
target_sheets = [
    "Table 2",
    "Table 3",
    "Table 4",
    "Table 5",
    "Table 6",
    "Table 7",
    "Table 8",
    "Table 9",
    "Table 10",
    "Table 11",
    "Table 12",
]

for sheet in target_sheets:

    if sheet not in excel_file.sheet_names:
        print(f"\nWorksheet not found: {sheet}")
        continue

    df = pd.read_excel(
        FILE_PATH,
        sheet_name=sheet,
        header=None
    )

    print("\n" + "=" * 85)
    print(f"WORKSHEET: {sheet}")
    print("=" * 85)

    print("Shape:", df.shape)

    print("\nFirst 8 rows:")
    print(df.head(8).to_string(index=True))

    print("\nLast 5 rows:")
    print(df.tail(5).to_string(index=True))

print("\n" + "=" * 85)
print("WORKBOOK STRUCTURE INSPECTION COMPLETED")
print("=" * 85)
