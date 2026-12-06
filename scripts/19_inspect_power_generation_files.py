
from pathlib import Path
import pandas as pd


# ---------------------------------------------------------
# 1. PROJECT PATHS
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]

SOURCE_DIR = (
    BASE_DIR
    / "data"
    / "raw"
    / "power_generation"
)


# ---------------------------------------------------------
# 2. SOURCE FILES
# ---------------------------------------------------------

source_files = [
    "dailyCoal1-2026-11-24.xls",
    "dailyCummCoal-2026-Oct.xls",
    "monthCoal1-2026-Sep.xls",
    "monthImportCoal1-2026-Sep.xls",
    "monthlyGasSupply-2026-Sep.xls"
]


# ---------------------------------------------------------
# 3. INSPECT EACH WORKBOOK
# ---------------------------------------------------------

print("=" * 75)
print("GRIDPULSE - POWER GENERATION SOURCE INSPECTION")
print("=" * 75)

for file_name in source_files:

    file_path = SOURCE_DIR / file_name

    print("\n" + "=" * 75)
    print("FILE:", file_name)
    print("=" * 75)

    if not file_path.exists():
        print("WARNING: File not found:", file_path)
        continue

    try:

        workbook = pd.ExcelFile(
            file_path,
            engine="xlrd"
        )

        print("\nWorksheets:", workbook.sheet_names)

        for sheet_name in workbook.sheet_names:

            df = pd.read_excel(
                file_path,
                sheet_name=sheet_name,
                header=None,
                engine="xlrd"
            )

            print("\n" + "-" * 65)
            print("WORKSHEET:", sheet_name)
            print("Shape:", df.shape)

            print("\nFIRST 15 ROWS:")
            print(
                df.head(15).to_string(
                    index=True,
                    header=False
                )
            )

            print("\nLAST 5 ROWS:")
            print(
                df.tail(5).to_string(
                    index=True,
                    header=False
                )
            )

    except Exception as error:
        print("ERROR:", error)


print("\n" + "=" * 75)
print("POWER GENERATION SOURCE INSPECTION COMPLETED")
print("=" * 75)
