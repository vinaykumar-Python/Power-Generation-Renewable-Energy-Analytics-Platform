
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "converted"

files = sorted(DATA_DIR.glob("capacity2-*.xlsx"))

print("=" * 80)
print("GRIDPULSE - STATE-LEVEL INSTALLED CAPACITY")
print("=" * 80)

for file_path in files:
    df = pd.read_excel(
        file_path,
        sheet_name="state_wise_installed_capacity_R",
        header=None
    )

    # State-total rows begin with "Total of"
    state_totals = df[
        df.iloc[:, 1].astype(str).str.strip().str.startswith(
            "Total of",
            na=False
        )
    ]

    print(f"\nREGION FILE: {file_path.name}")
    print(f"Number of state-total rows: {len(state_totals)}")

    print(
        state_totals.iloc[:, [1, 5, 7, 8, 9, 10, 11, 12, 13, 14]]
        .to_string(index=False, header=False)
    )

print("\nSTATE-LEVEL CAPACITY INSPECTION COMPLETED")
