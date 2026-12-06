
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILE_PATH = (
    PROJECT_ROOT
    / "data"
    / "converted"
    / "Monthly_Renewable_Energy_Generation_13028.xlsx"
)


def clean_text(value):
    if pd.isna(value):
        return ""
    return " ".join(str(value).replace("\n", " ").split())


def main():

    df = pd.read_excel(
        FILE_PATH,
        sheet_name="Table 5",
        header=None
    )

    print("=" * 100)
    print("GRIDPULSE - ORIGINAL SJVN SOURCE ROW INSPECTION")
    print("=" * 100)

    # Inspect both SJVN sections, including headings and subtotal rows.
    for start, end, title in [
        (118, 127, "SJVN GREEN ENERGY LIMITED"),
        (127, 133, "SJVN LIMITED"),
    ]:

        print(f"\n{'=' * 100}")
        print(title)
        print("=" * 100)

        for index in range(start - 1, end):
            row = df.iloc[index]

            print(
                f"Excel row {index + 1}: "
                f"{[clean_text(row.iloc[col]) for col in range(8)]}"
            )

    print("\nInspection completed.")


if __name__ == "__main__":
    main()
