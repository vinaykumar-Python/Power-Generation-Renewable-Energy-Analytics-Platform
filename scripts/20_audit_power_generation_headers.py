
from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
SOURCE_DIR = BASE_DIR / "data" / "raw" / "power_generation"


FILES = {
    "daily_coal": {
        "file": "dailyCoal1-2026-11-24.xls",
        "sheet": "dailyCoalReport",
        "header_rows": [3, 4, 5],
        "sample_rows": [8, 11, 14, 314, 316, 317]
    },
    "monthly_coal": {
        "file": "monthCoal1-2026-Sep.xls",
        "sheet": "coal_report_monthly",
        "header_rows": [4, 5, 6],
        "sample_rows": [8, 20, 100, 200, 210, 213, 214]
    },
    "coal_import": {
        "file": "monthImportCoal1-2026-Sep.xls",
        "sheet": "monthlyCoalImport",
        "header_rows": [2, 3, 4, 5],
        "sample_rows": [8, 14, 20, 30, 40, 50, 51, 52, 53]
    },
    "monthly_gas": {
        "file": "monthlyGasSupply-2026-Sep.xls",
        "sheet": "monthly_gas_supply",
        "header_rows": [3, 4, 5],
        "sample_rows": [6, 7, 8, 20, 40, 60, 70, 75, 76, 77, 78, 81]
    }
}


def print_nonempty_cells(row):
    for column_index, value in row.items():
        if pd.notna(value) and str(value).strip():
            print(f"  Column {column_index}: {value}")


print("=" * 75)
print("GRIDPULSE - POWER GENERATION COLUMN AND UNIT AUDIT")
print("=" * 75)


for dataset_name, config in FILES.items():

    file_path = SOURCE_DIR / config["file"]

    print("\n" + "=" * 75)
    print("DATASET:", dataset_name)
    print("FILE:", config["file"])
    print("=" * 75)

    if not file_path.exists():
        print("FILE NOT FOUND")
        continue

    print("File size:", file_path.stat().st_size, "bytes")

    df = pd.read_excel(
        file_path,
        sheet_name=config["sheet"],
        header=None,
        engine="xlrd"
    )

    print("Worksheet shape:", df.shape)

    print("\n--- HEADER ROW DETAILS ---")

    for row_number in config["header_rows"]:

        if row_number >= len(df):
            continue

        print(f"\nExcel row {row_number + 1}:")

        print_nonempty_cells(df.iloc[row_number])

    print("\n--- SELECTED DATA AND SUMMARY ROWS ---")

    for row_number in config["sample_rows"]:

        if row_number >= len(df):
            continue

        print(f"\nExcel row {row_number + 1}:")

        print_nonempty_cells(df.iloc[row_number])


print("\n" + "=" * 75)
print("COLUMN AND UNIT AUDIT COMPLETED")
print("=" * 75)
