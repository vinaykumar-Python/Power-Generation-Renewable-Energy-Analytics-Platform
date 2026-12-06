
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


def inspect_isgs():

    df = pd.read_excel(
        FILE_PATH,
        sheet_name="Table 4",
        header=None
    )

    print("\n" + "=" * 90)
    print("TABLE 4 - ISGS PLANT RECORD AUDIT")
    print("=" * 90)

    records = []

    for index, row in df.iloc[2:237].iterrows():

        plant = clean_text(row.iloc[0])
        state = clean_text(row.iloc[1])
        sector = clean_text(row.iloc[2])
        source = clean_text(row.iloc[3])
        generation = pd.to_numeric(row.iloc[4], errors="coerce")

        if not plant or not state or not sector or not source:
            continue

        if pd.isna(generation):
            continue

        records.append({
            "plant_name": plant,
            "state": state,
            "sector": sector,
            "renewable_source": source,
            "generation_mu": generation,
            "source_excel_row": index + 1
        })

    result = pd.DataFrame(records)

    print("Plant records:", len(result))
    print("Unique plant names:", result["plant_name"].nunique())
    print("Unique states:", result["state"].nunique())

    print("\nRecords by source:")
    print(result["renewable_source"].value_counts().to_string())

    print("\nRecords by sector:")
    print(result["sector"].value_counts().to_string())

    print("\nRecords by state:")
    print(result["state"].value_counts().to_string())

    print("\nMissing values:")
    print(result.isna().sum().to_string())

    print("\nDuplicate plant names:")
    print(result[result.duplicated("plant_name", keep=False)].to_string(index=False))

    calculated = result["generation_mu"].sum()
    official = 11300.49

    print("\nGeneration reconciliation:")
    print("Calculated:", round(calculated, 2))
    print("Official:", official)
    print("Difference:", round(calculated - official, 4))


def inspect_cpsu():

    df = pd.read_excel(
        FILE_PATH,
        sheet_name="Table 5",
        header=None
    )

    print("\n" + "=" * 90)
    print("TABLE 5 - CPSU PLANT RECORD AUDIT")
    print("=" * 90)

    records = []

    for index, row in df.iloc[3:146].iterrows():

        plant = clean_text(row.iloc[0])
        state = clean_text(row.iloc[1])
        capacity = pd.to_numeric(row.iloc[2], errors="coerce")
        source = clean_text(row.iloc[3])

        if not plant or not state or not source:
            continue

        if pd.isna(capacity):
            continue

        records.append({
            "plant_name": plant,
            "state": state,
            "capacity_mw": capacity,
            "renewable_source": source,
            "generation_october_2026_mu": pd.to_numeric(row.iloc[4], errors="coerce"),
            "generation_october_2025_mu": pd.to_numeric(row.iloc[5], errors="coerce"),
            "generation_april_october_2026_mu": pd.to_numeric(row.iloc[6], errors="coerce"),
            "generation_april_october_2025_mu": pd.to_numeric(row.iloc[7], errors="coerce"),
            "source_excel_row": index + 1
        })

    result = pd.DataFrame(records)

    print("Plant records:", len(result))
    print("Unique plant names:", result["plant_name"].nunique())
    print("Unique states:", result["state"].nunique())

    print("\nRecords by source:")
    print(result["renewable_source"].value_counts().to_string())

    print("\nMissing values:")
    print(result.isna().sum().to_string())

    print("\nDuplicate plant names:")
    print(result[result.duplicated("plant_name", keep=False)].to_string(index=False))

    checks = {
        "capacity_mw": 15641.14,
        "generation_october_2026_mu": 2362.50,
        "generation_october_2025_mu": 1458.82,
        "generation_april_october_2026_mu": 17626.52,
        "generation_april_october_2025_mu": 10600.25,
    }

    print("\nOfficial subtotal reconciliation:")

    for column, official in checks.items():

        calculated = result[column].sum()
        difference = calculated - official

        print(
            f"{column}: calculated={calculated:.2f}, "
            f"official={official:.2f}, "
            f"difference={difference:.4f}"
        )


if __name__ == "__main__":

    inspect_isgs()
    inspect_cpsu()

    print("\n" + "=" * 90)
    print("PLANT RECORD AUDIT COMPLETED")
    print("=" * 90)
