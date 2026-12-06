
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    BASE_DIR
    / "data"
    / "converted"
    / "Monthly_Renewable_Energy_Generation_13028.xlsx"
)

df = pd.read_excel(
    INPUT_FILE,
    sheet_name="Table 5",
    header=None
)

print("=" * 80)
print("GRIDPULSE - CPSU COMPANY HEADING INVESTIGATION")
print("=" * 80)

print("\nRows containing a first-column value but no state:")
print("-" * 80)

for index in range(2, len(df)):
    row = df.iloc[index]

    first = row.iloc[0]
    state = row.iloc[1]
    capacity = row.iloc[2]
    source = row.iloc[3]

    if pd.notna(first) and (
        pd.isna(state) or str(state).strip() == ""
    ):
        print(
            f"Excel row {index + 1}: "
            f"{row.iloc[:8].tolist()}"
        )

print("\nAll rows containing numeric capacity and a state:")
print("-" * 80)

for index in range(2, len(df)):
    row = df.iloc[index]

    if pd.notna(row.iloc[1]) and pd.notna(row.iloc[2]):
        print(
            f"Excel row {index + 1}: "
            f"Plant={row.iloc[0]!r} | "
            f"State={row.iloc[1]!r} | "
            f"Capacity={row.iloc[2]!r} | "
            f"Source={row.iloc[3]!r}"
        )
