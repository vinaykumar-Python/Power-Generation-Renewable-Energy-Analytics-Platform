
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "converted"

files = sorted(DATA_DIR.glob("capacity2-*.xlsx"))

print("=" * 80)
print("GRIDPULSE - CAPACITY METADATA VALIDATION")
print("=" * 80)

for file_path in files:
    df = pd.read_excel(
        file_path,
        sheet_name="state_wise_installed_capacity_R",
        header=None
    )

    print(f"\nFILE: {file_path.name}")

    # Display all non-empty cells in the heading area
    print("\nREPORT HEADINGS:")
    for row_index in range(0, min(6, len(df))):
        values = [
            str(value).strip()
            for value in df.iloc[row_index].tolist()
            if pd.notna(value)
        ]
        print(f"Row {row_index}: {values}")

    # Inspect state-total names
    print("\nSTATE-TOTAL LABELS:")
    labels = df.iloc[:, 1].dropna().astype(str).str.strip()
    totals = labels[labels.str.startswith("Total of", na=False)]

    for label in totals:
        print(repr(label))

    # Inspect remarks and other non-empty text near the end
    print("\nFINAL NON-EMPTY ROWS:")
    non_empty = df.dropna(how="all")
    print(non_empty.tail(5).to_string(index=False, header=False))

print("\nMETADATA VALIDATION COMPLETED")
