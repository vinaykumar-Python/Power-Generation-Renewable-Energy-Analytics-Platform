
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "converted"

files = sorted(DATA_DIR.glob("capacity2-*.xlsx"))

print("=" * 70)
print("GRIDPULSE - REGIONAL CAPACITY DATA AUDIT")
print("=" * 70)

for file_path in files:

    print(f"\n\nFILE: {file_path.name}")

    excel = pd.ExcelFile(file_path)

    for sheet_name in excel.sheet_names:

        df = pd.read_excel(
            file_path,
            sheet_name=sheet_name,
            header=None
        )

        print(f"\nSHEET: {sheet_name}")
        print(f"Shape: {df.shape}")

        print("\nFIRST 20 ROWS:")
        print(df.head(20).to_string(index=False, header=False))

        print("\nLAST 8 ROWS:")
        print(df.tail(8).to_string(index=False, header=False))

        print("\n" + "-" * 70)

print("\nREGIONAL CAPACITY AUDIT COMPLETED")
