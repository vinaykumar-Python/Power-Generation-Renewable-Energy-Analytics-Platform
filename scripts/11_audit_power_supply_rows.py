
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "converted"

FILES = {
    "ENERGY": "Power_Supply_Position_-_Energy_13018.xlsx",
    "PEAK": "Power_Supply_Position_-_Peak_13019.xlsx"
}

for report_type, filename in FILES.items():

    file_path = DATA_DIR / filename

    df = pd.read_excel(
        file_path,
        sheet_name="Table 2",
        header=None
    )

    print("\n" + "=" * 85)
    print(report_type, "- COMPLETE STATE AND REGION ROW AUDIT")
    print("=" * 85)

    # Excel rows 7 to 48 correspond to pandas indexes 6 to 47.
    for index in range(6, 48):

        row = df.iloc[index]

        label = row.iloc[0]

        if pd.isna(label):
            continue

        values = row.iloc[1:9].tolist()

        print(
            f"Excel row {index + 1:02d} | "
            f"{str(label).replace(chr(10), ' ').strip()} | "
            f"{values}"
        )

print("\nROW AUDIT COMPLETED")

