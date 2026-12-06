from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

FILE_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "state_installed_capacity_2026-10.csv"
)

df = pd.read_csv(FILE_PATH)

print("=" * 70)
print("GRIDPULSE - FINAL STRUCTURAL QUALITY CHECK")
print("=" * 70)

# 1. Dataset dimensions
print("\n1. DATASET DIMENSIONS")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. Missing values
print("\n2. MISSING VALUES")
print(df.isnull().sum().to_string())

# 3. Duplicate records
print("\n3. DUPLICATE CHECK")
print("Duplicate rows:", df.duplicated().sum())
print("Duplicate states:", df["state"].duplicated().sum())

# 4. State and region coverage
print("\n4. REGIONAL COVERAGE")
print(df.groupby("region")["state"].count())

# 5. Numeric column checks
numeric_columns = [
    "coal_capacity",
    "lignite_capacity",
    "gas_capacity",
    "diesel_capacity",
    "thermal_total",
    "hydro_capacity",
    "res_capacity",
    "nuclear_capacity",
    "grand_total"
]

print("\n5. NUMERIC COLUMN SUMMARY")
print(df[numeric_columns].describe().round(2).to_string())

# 6. Negative values
print("\n6. NEGATIVE VALUE CHECK")
print((df[numeric_columns] < 0).sum())

# 7. State name verification
print("\n7. STATE NAME CHECK")
print(
    df[
        df["state"].str.contains("Dadra", case=False, na=False)
    ]["state"].to_string(index=False)
)

print("\nQUALITY CHECK COMPLETED")