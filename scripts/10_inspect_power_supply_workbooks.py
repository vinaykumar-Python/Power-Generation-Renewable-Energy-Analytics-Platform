
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "converted"

FILES = [
    "Power_Supply_Position_-_Energy_13018.xlsx",
    "Power_Supply_Position_-_Peak_13019.xlsx"
]

print("=" * 75)
print("GRIDPULSE - POWER SUPPLY WORKBOOK INSPECTION")
print("=" * 75)

for filename in FILES:

    file_path = DATA_DIR / filename

    print("\n" + "=" * 75)
    print("WORKBOOK:", filename)
    print("=" * 75)

    if not file_path.exists():
        print("FILE NOT FOUND:", file_path)
        continue

    sheets = pd.read_excel(
        file_path,
        sheet_name=None,
        header=None
    )

    print("Number of worksheets:", len(sheets))

    for sheet_name, df in sheets.items():

        print("\n" + "-" * 75)
        print("SHEET:", sheet_name)
        print("ROWS:", df.shape[0])
        print("COLUMNS:", df.shape[1])
        print("-" * 75)

        print("\nFIRST 25 ROWS:")

        print(
            df.head(25).to_string(
                index=True,
                header=True
            )
        )

        print("\nLAST 8 ROWS:")

        print(
            df.tail(8).to_string(
                index=True,
                header=True
            )
        )

print("\nWORKBOOK INSPECTION COMPLETED")
