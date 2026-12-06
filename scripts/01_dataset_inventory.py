
"""
GridPulse Intelligence
Script: 01_dataset_inventory.py

Purpose:
Automatically inspect Excel workbooks and generate
a dataset inventory report.
"""

from pathlib import Path
import pandas as pd


# --------------------------------------------------
# 1. DEFINE PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FOLDER = PROJECT_ROOT / "data" / "converted"
OUTPUT_FOLDER = PROJECT_ROOT / "reports"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_FOLDER / "dataset_inventory.xlsx"


# --------------------------------------------------
# 2. FIND EXCEL FILES
# --------------------------------------------------

excel_files = list(INPUT_FOLDER.glob("*.xlsx"))

if not excel_files:
    print("No Excel files found in:", INPUT_FOLDER)
    raise SystemExit(1)

print(f"\nFound {len(excel_files)} Excel workbooks.")


# --------------------------------------------------
# 3. CREATE INVENTORY COLLECTIONS
# --------------------------------------------------

inventory_records = []
preview_records = []


# --------------------------------------------------
# 4. INSPECT EACH WORKBOOK
# --------------------------------------------------

for file_path in excel_files:

    print(f"\nInspecting: {file_path.name}")

    try:
        excel_file = pd.ExcelFile(file_path)

        for sheet_name in excel_file.sheet_names:

            # Read without assuming a header row
            df = pd.read_excel(
                file_path,
                sheet_name=sheet_name,
                header=None
            )

            # Remove completely empty rows and columns
            df = df.dropna(axis=0, how="all")
            df = df.dropna(axis=1, how="all")

            # Calculate worksheet statistics
            row_count = len(df)
            column_count = len(df.columns)

            missing_cells = int(df.isna().sum().sum())

            duplicate_rows = int(
                df.duplicated().sum()
            )

            total_cells = row_count * column_count

            missing_percentage = (
                (missing_cells / total_cells) * 100
                if total_cells > 0 else 0
            )

            # Add inventory record
            inventory_records.append({
                "File Name": file_path.name,
                "Sheet Name": sheet_name,
                "Rows": row_count,
                "Columns": column_count,
                "Total Cells": total_cells,
                "Missing Cells": missing_cells,
                "Missing Percentage": round(
                    missing_percentage, 2
                ),
                "Duplicate Rows": duplicate_rows
            })

            # Capture first 10 rows for manual inspection
            preview = df.head(10)

            for row_number, row in preview.iterrows():

                preview_records.append({
                    "File Name": file_path.name,
                    "Sheet Name": sheet_name,
                    "Row Number": row_number + 1,
                    "Row Content": " | ".join(
                        str(value) if pd.notna(value) else ""
                        for value in row.tolist()
                    )
                })

            print(
                f"  {sheet_name}: "
                f"{row_count} rows, "
                f"{column_count} columns"
            )

    except Exception as error:

        print(f"Error inspecting {file_path.name}: {error}")


# --------------------------------------------------
# 5. CREATE REPORT DATAFRAMES
# --------------------------------------------------

inventory_df = pd.DataFrame(inventory_records)

preview_df = pd.DataFrame(preview_records)


# --------------------------------------------------
# 6. EXPORT INVENTORY REPORT
# --------------------------------------------------

with pd.ExcelWriter(
    OUTPUT_FILE,
    engine="openpyxl"
) as writer:

    inventory_df.to_excel(
        writer,
        sheet_name="Sheet Inventory",
        index=False
    )

    preview_df.to_excel(
        writer,
        sheet_name="Data Preview",
        index=False
    )


# --------------------------------------------------
# 7. DISPLAY COMPLETION SUMMARY
# --------------------------------------------------

print("\n" + "=" * 55)
print("GRIDPULSE DATASET INVENTORY COMPLETED")
print("=" * 55)

print(inventory_df.to_string(index=False))

print(f"\nReport saved at:\n{OUTPUT_FILE}")
