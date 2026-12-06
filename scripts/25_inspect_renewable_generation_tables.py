
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent

FILE_PATH = (
    PROJECT_ROOT
    / "data"
    / "converted"
    / "Monthly_Renewable_Energy_Generation_13028.xlsx"
)

print("=" * 80)
print("GRIDPULSE - RENEWABLE GENERATION WORKBOOK INSPECTION")
print("=" * 80)

if not FILE_PATH.exists():
    raise FileNotFoundError(f"Workbook not found: {FILE_PATH}")

excel = pd.ExcelFile(FILE_PATH, engine="openpyxl")

print(f"\nWorkbook: {FILE_PATH.name}")
print(f"Number of worksheets: {len(excel.sheet_names)}")

for sheet_name in excel.sheet_names:

    print("\n" + "=" * 80)
    print(f"WORKSHEET: {sheet_name}")
    print("=" * 80)

    df = pd.read_excel(
        FILE_PATH,
        sheet_name=sheet_name,
        header=None,
        engine="openpyxl"
    )

    print(f"Original shape: {df.shape}")

    # Remove completely empty rows and columns for inspection only.
    cleaned = df.dropna(how="all").dropna(axis=1, how="all")

    print(f"Non-empty shape: {cleaned.shape}")

    print("\nFirst 20 non-empty rows:")

    for index, row in cleaned.head(20).iterrows():

        values = []

        for value in row.tolist():
            if pd.isna(value):
                values.append("")
            else:
                values.append(str(value).strip())

        print(f"Excel row {index + 1}: {values}")

print("\n" + "=" * 80)
print("WORKBOOK INSPECTION COMPLETED")
print("=" * 80)
