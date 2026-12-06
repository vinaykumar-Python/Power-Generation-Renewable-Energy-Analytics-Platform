
from pathlib import Path
import pandas as pd


# ---------------------------------------------------------
# 1. PROJECT PATHS
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    BASE_DIR
    / "data"
    / "processed"
    / "peak_demand_position_2026-10.csv"
)


# ---------------------------------------------------------
# 2. LOAD DATASET
# ---------------------------------------------------------

df = pd.read_csv(INPUT_FILE)

numeric_columns = [
    "peak_demand_mw",
    "peak_met_mw",
    "demand_not_met_mw",
    "shortage_pct"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )


print("=" * 70)
print("GRIDPULSE - PEAK DEMAND DATA QUALITY VALIDATION")
print("=" * 70)


# ---------------------------------------------------------
# 3. STRUCTURAL VALIDATION
# ---------------------------------------------------------

print("\n1. STRUCTURAL CHECKS")

print("Total records:", len(df))
print("Unique entities:", df["entity_name"].nunique())
print("Unique periods:", df["period_type"].nunique())

print("\nEntity classification:")
print(df["entity_type"].value_counts())

print("\nPeriod distribution:")
print(df["period_type"].value_counts())


# ---------------------------------------------------------
# 4. MISSING VALUE CHECK
# ---------------------------------------------------------

print("\n2. MISSING VALUE CHECK")

missing = df.isna().sum()

print(missing)

print(
    "\nTotal missing cells:",
    missing.sum()
)


# ---------------------------------------------------------
# 5. DUPLICATE ENTITY-PERIOD CHECK
# ---------------------------------------------------------

print("\n3. DUPLICATE CHECK")

duplicate_count = df.duplicated(
    subset=["entity_name", "period_type"]
).sum()

print("Duplicate entity-period records:", duplicate_count)

if duplicate_count > 0:
    print(
        df[
            df.duplicated(
                subset=["entity_name", "period_type"],
                keep=False
            )
        ][["entity_name", "period_type"]]
    )


# ---------------------------------------------------------
# 6. PEAK DEMAND BALANCE CHECK
# ---------------------------------------------------------

print("\n4. PEAK DEMAND BALANCE CHECK")

# The source footnote states that Peak Met is matched
# with Peak Demand when Peak Met is greater than demand.
#
# Therefore:
# Expected demand not met = max(demand - peak met, 0)

df["calculated_demand_not_met"] = (
    df["peak_demand_mw"] - df["peak_met_mw"]
).clip(lower=0)

df["balance_difference"] = (
    df["calculated_demand_not_met"]
    - df["demand_not_met_mw"]
)

balance_issues = df[
    df["balance_difference"].abs() > 0.01
]

print(
    "Records with balance differences above 0.01 MW:",
    len(balance_issues)
)

if not balance_issues.empty:
    print(
        balance_issues[
            [
                "entity_name",
                "period_type",
                "peak_demand_mw",
                "peak_met_mw",
                "demand_not_met_mw",
                "calculated_demand_not_met",
                "balance_difference"
            ]
        ].to_string(index=False)
    )
else:
    print("All records pass the balance check.")


# ---------------------------------------------------------
# 7. SHORTAGE PERCENTAGE CHECK
# ---------------------------------------------------------

print("\n5. SHORTAGE PERCENTAGE CHECK")

df["calculated_shortage_pct"] = (
    df["demand_not_met_mw"]
    / df["peak_demand_mw"]
) * 100

# Source percentages are reported to one decimal place.
# Allow a tolerance of 0.11 percentage points.

df["percentage_difference"] = (
    df["calculated_shortage_pct"]
    - df["shortage_pct"]
)

percentage_issues = df[
    df["percentage_difference"].abs() > 0.11
]

print(
    "Records with percentage differences above 0.11 percentage points:",
    len(percentage_issues)
)

if not percentage_issues.empty:
    print(
        percentage_issues[
            [
                "entity_name",
                "period_type",
                "peak_demand_mw",
                "demand_not_met_mw",
                "shortage_pct",
                "calculated_shortage_pct",
                "percentage_difference"
            ]
        ].to_string(index=False)
    )
else:
    print("All records pass the percentage check.")


# ---------------------------------------------------------
# 8. NEGATIVE VALUE CHECK
# ---------------------------------------------------------

print("\n6. NEGATIVE VALUE CHECK")

negative_values = (
    df[numeric_columns] < 0
).sum()

print(negative_values)

print(
    "Total negative numeric values:",
    negative_values.sum()
)


# ---------------------------------------------------------
# 9. ALL INDIA VALIDATION
# ---------------------------------------------------------

print("\n7. ALL INDIA SOURCE FIGURES")

national = df[
    df["entity_type"] == "national_total"
]

print(
    national[
        [
            "period",
            "peak_demand_mw",
            "peak_met_mw",
            "demand_not_met_mw",
            "shortage_pct"
        ]
    ].to_string(index=False)
)


# ---------------------------------------------------------
# 10. FINAL SUMMARY
# ---------------------------------------------------------

print("\n" + "=" * 70)
print("VALIDATION SUMMARY")
print("=" * 70)

print("Missing cells:", missing.sum())
print("Duplicate entity-period records:", duplicate_count)
print("Balance exceptions:", len(balance_issues))
print("Percentage exceptions:", len(percentage_issues))
print("Negative numeric values:", negative_values.sum())

print("\nValidation completed.")
print("=" * 70)
