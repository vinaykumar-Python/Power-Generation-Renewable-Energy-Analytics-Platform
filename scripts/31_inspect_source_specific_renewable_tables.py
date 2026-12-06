
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILE_PATH = (
    PROJECT_ROOT
    / "data"
    / "converted"
    / "Monthly_Renewable_Energy_Generation_13028.xlsx"
)

print("=" * 90)
print("GRIDPULSE - INSPECT SOURCE-SPECIFIC RENEWABLE GENERATION TABLES")
print("=" * 90)

# Load workbook information
excel_file = pd.ExcelFile(FILE_PATH)

print("\n1. WORKBOOK SHEETS")
print(excel_file.sheet_names)

# Tables 6 to 12 contain individual renewable sources
tables = [
    "Table 6",
    "Table 7",
    "Table 8",
    "Table 9",
    "Table 10",
    "Table 11",
    "Table 12",
]

for sheet_name in tables:

    print("\n" + "=" * 90)
    print(f"INSPECTING: {sheet_name}")
    print("=" * 90)

    df = pd.read_excel(
        FILE_PATH,
        sheet_name=sheet_name,
        header=None
    )

    # Remove completely empty rows and columns for inspection
    df = df.dropna(how="all").dropna(axis=1, how="all")

    print("\n2. WORKSHEET DIMENSIONS")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))

    print("\n3. FIRST 15 NON-EMPTY ROWS")

    for index, row in df.head(15).iterrows():

        excel_row = index + 1

        values = [
            str(value).strip()
            if pd.notna(value)
            else ""
            for value in row.tolist()
        ]

        print(f"Excel row {excel_row}: {values}")

    print("\n4. POSSIBLE SUBTOTAL AND NATIONAL TOTAL ROWS")

    for index, row in df.iterrows():

        values = [
            str(value).strip()
            if pd.notna(value)
            else ""
            for value in row.tolist()
        ]

        row_text = " ".join(values).upper()

        if (
            "SUB TOTAL" in row_text
            or "SUBTOTAL" in row_text
            or "ALL INDIA" in row_text
            or "TOTAL" in row_text
        ):
            print(f"Excel row {index + 1}: {values}")

    print("\n5. LAST 8 NON-EMPTY ROWS")

    for index, row in df.tail(8).iterrows():

        excel_row = index + 1

        values = [
            str(value).strip()
            if pd.notna(value)
            else ""
            for value in row.tolist()
        ]

        print(f"Excel row {excel_row}: {values}")

print("\n" + "=" * 90)
print("SOURCE-SPECIFIC RENEWABLE TABLE INSPECTION COMPLETED")
print("=" * 90)
