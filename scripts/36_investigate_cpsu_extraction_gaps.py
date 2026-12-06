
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

    print("=" * 100)
    print("GRIDPULSE - INVESTIGATE CPSU EXTRACTION GAPS")
    print("=" * 100)

    df = pd.read_excel(
        FILE_PATH,
        sheet_name="Table 5",
        header=None
    )

    numeric_columns = [2, 4, 5, 6, 7]

    extracted_rows = []
    excluded_candidates = []

    for index, row in df.iloc[3:146].iterrows():

        excel_row = index + 1

        plant = clean_text(row.iloc[0])
        state = clean_text(row.iloc[1])
        capacity = pd.to_numeric(row.iloc[2], errors="coerce")
        source = clean_text(row.iloc[3])

        generation_values = [
            pd.to_numeric(row.iloc[col], errors="coerce")
            for col in [4, 5, 6, 7]
        ]

        has_numeric_data = any(
            pd.notna(value)
            for value in [capacity] + generation_values
        )

        is_extracted = (
            bool(plant)
            and bool(state)
            and bool(source)
            and pd.notna(capacity)
        )

        if is_extracted:
            extracted_rows.append(excel_row)

        elif has_numeric_data:
            excluded_candidates.append({
                "excel_row": excel_row,
                "plant": plant,
                "state": state,
                "capacity": capacity,
                "source": source,
                "oct_2026": generation_values[0],
                "oct_2025": generation_values[1],
                "apr_oct_2026": generation_values[2],
                "apr_oct_2025": generation_values[3]
            })

    print("\n1. EXCLUDED ROWS WITH NUMERIC DATA")
    print("-" * 100)

    if excluded_candidates:
        excluded_df = pd.DataFrame(excluded_candidates)
        print(excluded_df.to_string(index=False))
    else:
        print("No excluded rows containing numeric data were found.")

    print("\n2. ALL ROWS CONTAINING NUMERIC DATA")
    print("-" * 100)

    for index, row in df.iloc[3:146].iterrows():

        values = [
            pd.to_numeric(row.iloc[col], errors="coerce")
            for col in numeric_columns
        ]

        if any(pd.notna(value) for value in values):
            print(
                f"Excel row {index + 1}: "
                f"{[clean_text(row.iloc[col]) for col in range(8)]}"
            )

    print("\n3. EXTRACTION SUMMARY")
    print("-" * 100)
    print("Rows extracted:", len(extracted_rows))
    print("Rows excluded with numeric data:", len(excluded_candidates))

    print("\nInvestigation completed.")


if __name__ == "__main__":
    main()
