
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

file_path = (
    BASE_DIR
    / "data"
    / "raw"
    / "power_generation"
    / "monthlyGasSupply-2026-Sep.xls"
)

df = pd.read_excel(
    file_path,
    sheet_name="monthly_gas_supply",
    header=None,
    engine="xlrd"
)

print("=" * 85)
print("GRIDPULSE - GAS GENERATION RECORD INSPECTION")
print("=" * 85)

print("\nReport details:")
print("File:", file_path.name)
print("Worksheet shape:", df.shape)
print("Reporting month: September 2026")

print("\nIndividual rows and important columns:")
print("-" * 85)

columns = {
    0: "Serial Number",
    1: "Power Station",
    5: "Installed Capacity (MW)",
    8: "State",
    11: "Supply Type",
    13: "Tentative Generation (MU)"
}

for row_index in range(7, min(75, len(df))):
    row = df.iloc[row_index]

    values = {
        name: row.get(column_index)
        for column_index, name in columns.items()
    }

    if any(pd.notna(value) for value in values.values()):
        print(f"\nExcel row: {row_index + 1}")

        for name, value in values.items():
            if pd.notna(value):
                print(f"  {name}: {value}")

print("\n" + "=" * 85)
print("INSPECTION COMPLETED")
print("=" * 85)
