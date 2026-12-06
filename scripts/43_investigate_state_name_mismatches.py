
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "processed"

FILES = {
    "State-wise": "state_renewable_generation_2026-10.csv",
    "Source-wise": "renewable_generation_by_source_2026-10.csv",
    "CPSU": "cpsu_renewable_plant_generation_2026-10.csv"
}

print("=" * 85)
print("GRIDPULSE - STATE NAME MISMATCH INVESTIGATION")
print("=" * 85)

datasets = {
    name: pd.read_csv(DATA_DIR / filename, encoding="utf-8-sig")
    for name, filename in FILES.items()
}

search_terms = ["andaman", "nicobar"]

for name, df in datasets.items():

    print(f"\n{name.upper()} DATASET")
    print("-" * 85)

    matching = df[
        df["state"].astype(str).str.lower().apply(
            lambda value: any(term in value for term in search_terms)
        )
    ]

    if matching.empty:
        print("No matching records.")
        continue

    columns = ["state"]

    for column in [
        "region",
        "renewable_source",
        "company_name",
        "plant_name",
        "source_label",
        "source_excel_row"
    ]:
        if column in matching.columns:
            columns.append(column)

    print(matching[columns].to_string(index=False))

    print("\nExact state values:")
    for value in sorted(matching["state"].dropna().unique()):
        print(repr(value))

print("\n" + "=" * 85)
print("ALL STATE NAME COMPARISONS")
print("=" * 85)

for name, df in datasets.items():
    print(f"\n{name}:")
    for state in sorted(df["state"].dropna().unique()):
        print(repr(state))

print("\nInvestigation completed. No data was modified.")
