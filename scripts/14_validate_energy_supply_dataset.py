
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR
    / "data"
    / "processed"
    / "energy_supply_position_2026-10.csv"
)

df = pd.read_csv(INPUT_FILE)

print("\n" + "=" * 75)
print("ENERGY SUPPLY DATASET - NUMERICAL VALIDATION")
print("=" * 75)

# 1. Check expected dataset structure.
print("\n1. STRUCTURAL CHECKS")

print("Total records:", len(df))
print("Unique entities:", df["entity_name"].nunique())
print("Unique periods:", df["period"].nunique())

print("\nEntity types:")
print(df.groupby("entity_type")["entity_name"].nunique())

# 2. Check energy balance.
df["calculated_not_supplied_mu"] = (
    df["energy_requirement_mu"] - df["energy_supplied_mu"]
)

df["shortage_difference_mu"] = (
    df["calculated_not_supplied_mu"]
    - df["energy_not_supplied_mu"]
)

balance_issues = df[
    df["shortage_difference_mu"] != 0
].copy()

print("\n2. ENERGY BALANCE CHECK")
print("Records with arithmetic differences:", len(balance_issues))

if not balance_issues.empty:
    print(
        balance_issues[
            [
                "entity_name",
                "period",
                "energy_requirement_mu",
                "energy_supplied_mu",
                "energy_not_supplied_mu",
                "calculated_not_supplied_mu",
                "shortage_difference_mu"
            ]
        ].to_string(index=False)
    )
else:
    print("All records reconcile exactly.")

# 3. Calculate shortage percentages for comparison.
df["calculated_shortage_pct"] = (
    df["energy_not_supplied_mu"]
    / df["energy_requirement_mu"]
    * 100
).where(df["energy_requirement_mu"] != 0)

df["percentage_difference"] = (
    df["calculated_shortage_pct"] - df["shortage_pct"]
).abs()

percentage_issues = df[
    df["percentage_difference"] > 0.11
].copy()

print("\n3. SHORTAGE PERCENTAGE CHECK")
print("Records with differences above 0.11 percentage points:",
      len(percentage_issues))

if not percentage_issues.empty:
    print(
        percentage_issues[
            [
                "entity_name",
                "period",
                "energy_not_supplied_mu",
                "energy_requirement_mu",
                "shortage_pct",
                "calculated_shortage_pct",
                "percentage_difference"
            ]
        ].to_string(index=False)
    )
else:
    print("All reported percentages are within the tolerance.")

# 4. Check whether source rows and entity-period keys are unique.
print("\n4. UNIQUENESS CHECK")

print(
    "Duplicate entity-period combinations:",
    df.duplicated(
        subset=["entity_name", "period"]
    ).sum()
)

print("Missing values:", df.isna().sum().sum())

# 5. Check national totals separately.
print("\n5. ALL INDIA RECORDS")

national = df[df["entity_type"] == "national_total"]

print(
    national[
        [
            "period",
            "energy_requirement_mu",
            "energy_supplied_mu",
            "energy_not_supplied_mu",
            "shortage_pct"
        ]
    ].to_string(index=False)
)

print("\nVALIDATION COMPLETED")
