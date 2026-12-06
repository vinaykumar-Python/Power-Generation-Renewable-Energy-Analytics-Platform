
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILE_PATH = (
    PROJECT_ROOT
    / "data"
    / "converted"
    / "Monthly_Renewable_Energy_Generation_13028.xlsx"
)

SHEETS = ["Table 4", "Table 5"]


def print_rows(df, row_numbers, title):
    print("\n" + title)
    print("-" * 100)

    for excel_row in row_numbers:
        if 1 <= excel_row <= len(df):
            values = df.iloc[excel_row - 1].tolist()

            cleaned = [
                "" if pd.isna(value) else str(value).strip()
                for value in values
            ]

            if any(cleaned):
                print(f"Excel row {excel_row}: {cleaned}")


def inspect_sheet(sheet_name):

    df = pd.read_excel(
        FILE_PATH,
        sheet_name=sheet_name,
        header=None,
        engine="openpyxl"
    )

    print("\n" + "=" * 100)
    print(f"GRIDPULSE - INSPECTING {sheet_name}")
    print("=" * 100)

    print("Shape:", df.shape)
    print("Columns:", df.shape[1])

    # Print the beginning of the worksheet.
    first_rows = range(1, min(21, len(df)) + 1)

    print_rows(
        df,
        first_rows,
        "1. FIRST 20 EXCEL ROWS"
    )

    # Find rows containing totals or summary labels.
    summary_rows = []

    for index, row in df.iterrows():

        values = [
            str(value).strip().lower()
            for value in row.tolist()
            if pd.notna(value)
        ]

        combined = " ".join(values)

        if any(
            keyword in combined
            for keyword in [
                "all india total",
                "sub total",
                "subtotal",
                "grand total",
                "total"
            ]
        ):
            summary_rows.append(index + 1)

    print_rows(
        df,
        summary_rows,
        "2. TOTAL AND SUBTOTAL ROWS"
    )

    # Identify section headings and ownership/group labels.
    heading_rows = []

    for index, row in df.iterrows():

        first_value = row.iloc[0]

        if pd.isna(first_value):
            continue

        text = str(first_value).strip().lower()

        if any(
            keyword in text
            for keyword in [
                "ntpc",
                "nhpc",
                "seci",
                "dvc",
                "nuclear",
                "wind",
                "solar",
                "hydro",
                "region"
            ]
        ):
            heading_rows.append(index + 1)

    print_rows(
        df,
        heading_rows,
        "3. POSSIBLE SECTION / GROUP HEADINGS"
    )

    # Print final 15 rows to identify footnotes and report totals.
    last_rows = range(
        max(1, len(df) - 14),
        len(df) + 1
    )

    print_rows(
        df,
        last_rows,
        "4. LAST 15 EXCEL ROWS"
    )


if __name__ == "__main__":

    if not FILE_PATH.exists():
        raise FileNotFoundError(FILE_PATH)

    for sheet in SHEETS:
        inspect_sheet(sheet)

    print("\n" + "=" * 100)
    print("PLANT-LEVEL RENEWABLE TABLE INSPECTION COMPLETED")
    print("=" * 100)
