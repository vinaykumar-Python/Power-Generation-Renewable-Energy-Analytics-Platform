from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "converted"

file_path = (
    DATA_DIR / "capacity2-Western-2026-10.xlsx"
)

df = pd.read_excel(
    file_path,
    sheet_name="state_wise_installed_capacity_R",
    header=None
)

print("=" * 70)
print("SOURCE DETAIL CHECK")
print("=" * 70)

print("\n1. CHECK THE DADRA AND DAMAN STATE ROW")

for index, row in df.iterrows():

    label = row.iloc[1]

    if pd.notna(label):
        text = str(label).strip()

        if "Dadra" in text:
            print(f"Excel row: {index + 1}")
            print(f"Source label: {repr(text)}")

print("\n2. CHECK THE ORIGINAL COLUMN HEADINGS")

for index in range(1, 5):
    print(f"\nExcel row {index + 1}")

    for column_index, value in enumerate(df.iloc[index]):
        if pd.notna(value):
            print(f"Column {column_index}: {value}")

print("\n3. CHECK SOURCE FOOTNOTES")

for index, row in df.iterrows():

    values = [
        str(value)
        for value in row
        if pd.notna(value)
    ]

    combined = " ".join(values)

    if any(
        word in combined.lower()
        for word in ["unit", "mw", "megawatt", "capacity"]
    ):
        print(f"Excel row {index + 1}: {combined}")

print("\nSOURCE DETAIL CHECK COMPLETED")