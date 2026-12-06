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

    print("\n" + "=" * 80)
    print(f"{report_type} - HEADINGS AND FOOTNOTES")
    print("=" * 80)

    print("\nCOLUMN HEADINGS:")

    # Inspect Excel rows 2–6.
    for index in range(1, 6):
        print(f"Excel row {index + 1}: {df.iloc[index].tolist()}")

    print("\nFOOTNOTES:")

    # Inspect Excel rows 49–54.
    for index in range(48, min(54, len(df))):
        print(f"Excel row {index + 1}: {df.iloc[index].tolist()}")

print("\nFOOTNOTE INSPECTION COMPLETED")