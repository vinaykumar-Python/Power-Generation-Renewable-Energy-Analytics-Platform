
from pathlib import Path
import pandas as pd

# ============================================================
# GRIDPULSE - BUILD CPSU PLANT-LEVEL RENEWABLE DATASET
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    BASE_DIR
    / "data"
    / "converted"
    / "Monthly_Renewable_Energy_Generation_13028.xlsx"
)

OUTPUT_FILE = (
    BASE_DIR
    / "data"
    / "processed"
    / "cpsu_renewable_plant_generation_2026-10.csv"
)

SHEET_NAME = "Table 5"

# These are the company headings found in the source table.
CPSU_COMPANIES = {
    "NTPC",
    "THDC",
    "NHDC",
    "NHPC",
    "ONGC",
    "SJVN Green Energy Limited",
    "SJVN Limited",
    "Oil India Ltd",
    "NEEPCO",
    "DVC",
}


def clean_text(value):
    """Clean text without changing its meaning."""
    if pd.isna(value):
        return ""
    return " ".join(str(value).replace("\n", " ").split())


def main():

    print("=" * 75)
    print("GRIDPULSE - BUILD CPSU PLANT-LEVEL RENEWABLE DATASET")
    print("=" * 75)

    # 1. Check source file
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Source file not found: {INPUT_FILE}")

    # 2. Read the original worksheet without assuming a normal header.
    raw = pd.read_excel(
        INPUT_FILE,
        sheet_name=SHEET_NAME,
        header=None
    )

    print(f"\nSource worksheet shape: {raw.shape}")

    # 3. Extract individual plant records.
    records = []
    current_company = None

    for index in range(2, len(raw)):

        row = raw.iloc[index]

        first_value = clean_text(row.iloc[0])

        state = clean_text(row.iloc[1])
        capacity = pd.to_numeric(row.iloc[2], errors="coerce")
        source = clean_text(row.iloc[3])

        # Carry forward a company heading only when the row
# contains no state, capacity or renewable source.
        is_company_heading = (
            first_value in CPSU_COMPANIES
            and not state
            and pd.isna(capacity)
            and not source
        )

        if is_company_heading:
            current_company = first_value
            continue

        # Ignore empty rows.
        if not first_value:
            continue

        # Ignore company subtotal rows.
        if first_value.lower().startswith("total"):
            continue

        # A plant record must have a company, state,
        # numeric capacity and renewable source.
        if (
            current_company is None
            or not state
            or pd.isna(capacity)
            or not source
        ):
            continue

        # Read generation values without altering source figures.
        generation_oct_2026 = pd.to_numeric(
            row.iloc[4], errors="coerce"
        )
        generation_oct_2025 = pd.to_numeric(
            row.iloc[5], errors="coerce"
        )
        generation_apr_oct_2026 = pd.to_numeric(
            row.iloc[6], errors="coerce"
        )
        generation_apr_oct_2025 = pd.to_numeric(
            row.iloc[7], errors="coerce"
        )

        records.append({
            "company_name": current_company,
            "plant_name": first_value,
            "state": state,
            "installed_capacity_mw": capacity,
            "renewable_source": source,
            "generation_october_2026_mu": generation_oct_2026,
            "generation_october_2025_mu": generation_oct_2025,
            "generation_april_october_2026_mu": generation_apr_oct_2026,
            "generation_april_october_2025_mu": generation_apr_oct_2025,
            "report_month": "2026-10",
            "source_file": INPUT_FILE.name,
            "source_sheet": SHEET_NAME,
            "source_excel_row": index + 1
        })

    # 4. Convert extracted records into a DataFrame.
    df = pd.DataFrame(records)

    if df.empty:
        raise ValueError("No CPSU plant records were extracted.")

    # 5. Check required fields.
    required_columns = [
        "company_name",
        "plant_name",
        "state",
        "installed_capacity_mw",
        "renewable_source",
        "generation_october_2026_mu",
        "generation_october_2025_mu",
        "generation_april_october_2026_mu",
        "generation_april_october_2025_mu"
    ]

    missing = df[required_columns].isna().sum()

    print("\nMissing values:")
    print(missing.to_string())

    if missing.sum() > 0:
        raise ValueError(
            "Missing values found in required plant fields."
        )

    # 6. Check for duplicate source row references.
    if df["source_excel_row"].duplicated().any():
        raise ValueError("Duplicate source Excel rows detected.")

    # 7. Save the processed dataset.
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    # 8. Display extraction summary.
    print("\nDATASET OVERVIEW")
    print("-" * 75)

    print(f"Plant records: {len(df)}")
    print(f"Companies: {df['company_name'].nunique()}")
    print(f"States: {df['state'].nunique()}")
    print(f"Renewable sources: {df['renewable_source'].nunique()}")

    print("\nRecords by company:")
    print(df["company_name"].value_counts().to_string())

    print("\nRecords by renewable source:")
    print(df["renewable_source"].value_counts().to_string())

    print("\nTOTALS FROM INDIVIDUAL PLANT RECORDS")
    print("-" * 75)

    print(
        "Installed capacity:",
        round(df["installed_capacity_mw"].sum(), 2),
        "MW"
    )

    print(
        "October 2026 generation:",
        round(df["generation_october_2026_mu"].sum(), 2),
        "MU"
    )

    print(
        "October 2025 generation:",
        round(df["generation_october_2025_mu"].sum(), 2),
        "MU"
    )

    print(
        "April-October 2026 generation:",
        round(df["generation_april_october_2026_mu"].sum(), 2),
        "MU"
    )

    print(
        "April-October 2025 generation:",
        round(df["generation_april_october_2025_mu"].sum(), 2),
        "MU"
    )

    print("\nOUTPUT FILE")
    print(OUTPUT_FILE)

    print("\nDataset created successfully.")


if __name__ == "__main__":
    main()
