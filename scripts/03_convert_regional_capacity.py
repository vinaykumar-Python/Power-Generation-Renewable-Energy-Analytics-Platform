
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

SOURCE_DIR = BASE_DIR / "data" / "raw" / "power_generation"
OUTPUT_DIR = BASE_DIR / "data" / "converted"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

regional_files = [
    "capacity2-Eastern-2026-10.xls",
    "capacity2-North-Eastern-2026-10.xls",
    "capacity2-Northern-2026-10.xls",
    "capacity2-Southern-2026-10.xls",
    "capacity2-Western-2026-10.xls"
]

print("=" * 65)
print("GRIDPULSE - REGIONAL CAPACITY CONVERSION")
print("=" * 65)

for filename in regional_files:

    source_path = SOURCE_DIR / filename
    output_path = OUTPUT_DIR / f"{source_path.stem}.xlsx"

    if not source_path.exists():
        print(f"\nMISSING: {filename}")
        continue

    try:
        excel_file = pd.ExcelFile(source_path, engine="xlrd")

        with pd.ExcelWriter(output_path, engine="openpyxl") as writer:

            for sheet_name in excel_file.sheet_names:

                df = pd.read_excel(
                    source_path,
                    sheet_name=sheet_name,
                    header=None,
                    engine="xlrd"
                )

                df.to_excel(
                    writer,
                    sheet_name=sheet_name[:31],
                    index=False,
                    header=False
                )

                print(
                    f"{filename} | {sheet_name} | "
                    f"{df.shape[0]} rows x {df.shape[1]} columns"
                )

        print(f"CONVERTED: {output_path.name}")

    except Exception as error:
        print(f"FAILED: {filename}")
        print(f"Reason: {error}")

print("\nREGIONAL CAPACITY CONVERSION COMPLETED")
