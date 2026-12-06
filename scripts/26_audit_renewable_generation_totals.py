
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent

FILE_PATH = (
    PROJECT_ROOT
    / "data"
    / "converted"
    / "Monthly_Renewable_Energy_Generation_13028.xlsx"
)

excel = pd.ExcelFile(FILE_PATH, engine="openpyxl")

print("=" * 85)
print("GRIDPULSE - RENEWABLE GENERATION SUBTOTAL AUDIT")
print("=" * 85)

# First, inspect the all-India summary.
df = pd.read_excel(
    FILE_PATH,
    sheet_name="Table 2",
    header=None,
    engine="openpyxl"
)

print("\n1. ALL-INDIA SUMMARY - TABLE 2")

for index, row in df.iterrows():
    label = str(row.iloc[0]).strip()

    if index <= 12 and label != "nan":
        print(f"Excel row {index + 1}: {row.tolist()}")

# Next, inspect every row in the state-wise tables.
tables = {
    "Table 3": "Overall renewable generation",
    "Table 6": "Wind generation",
    "Table 7": "Solar generation",
    "Table 8": "Biomass generation",
    "Table 9": "Bagasse generation",
    "Table 10": "Small hydro generation",
    "Table 11": "Other renewable generation",
    "Table 12": "Large hydro generation",
}

for sheet_name, description in tables.items():

    df = pd.read_excel(
        FILE_PATH,
        sheet_name=sheet_name,
        header=None,
        engine="openpyxl"
    )

    print("\n" + "=" * 85)
    print(f"{sheet_name} - {description}")
    print("=" * 85)

    for index, row in df.iterrows():

        values = []

        for value in row.tolist():
            if pd.isna(value):
                values.append("")
            else:
                values.append(str(value).strip())

        # Print the state/region label and its associated values.
        print(f"Excel row {index + 1}: {values}")

# Finally, inspect the ending rows of the plant-level tables.
for sheet_name in ["Table 4", "Table 5"]:

    df = pd.read_excel(
        FILE_PATH,
        sheet_name=sheet_name,
        header=None,
        engine="openpyxl"
    )

    print("\n" + "=" * 85)
    print(f"{sheet_name} - PLANT-LEVEL TABLE ENDING ROWS")
    print("=" * 85)

    start = max(0, len(df) - 20)

    for index in range(start, len(df)):
        print(f"Excel row {index + 1}: {df.iloc[index].tolist()}")

print("\n" + "=" * 85)
print("RENEWABLE GENERATION SUBTOTAL AUDIT COMPLETED")
print("=" * 85)
