
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

FILES = {
    "State-wise": DATA_DIR / "state_renewable_generation_2026-10.csv",
    "Source-wise": DATA_DIR / "renewable_generation_by_source_2026-10.csv",
    "CPSU plant-level": DATA_DIR / "cpsu_renewable_plant_generation_2026-10.csv",
    "State dimension": DATA_DIR / "dim_state.csv",
    "State aliases": DATA_DIR / "state_name_aliases.csv",
}

print("=" * 85)
print("GRIDPULSE - FINAL RENEWABLE INTEGRATION VALIDATION")
print("=" * 85)

# 1. Load datasets
datasets = {
    name: pd.read_csv(path, encoding="utf-8-sig")
    for name, path in FILES.items()
}

state_wise = datasets["State-wise"]
source_wise = datasets["Source-wise"]
cpsu = datasets["CPSU plant-level"]
dimension = datasets["State dimension"]
aliases = datasets["State aliases"]

# 2. Validate required columns
required = {
    "State-wise": {"state"},
    "Source-wise": {"state"},
    "CPSU plant-level": {"state"},
    "State dimension": {"canonical_state", "region"},
    "State aliases": {"source_state_name", "canonical_state"},
}

for name, columns in required.items():
    missing = columns - set(datasets[name].columns)
    if missing:
        raise ValueError(f"{name}: missing required columns: {sorted(missing)}")

# 3. Validate dimension and alias uniqueness
if dimension["canonical_state"].duplicated().any():
    raise ValueError("Duplicate canonical states found.")

if aliases["source_state_name"].duplicated().any():
    raise ValueError("Duplicate source state aliases found.")

canonical_states = set(dimension["canonical_state"].dropna())
alias_map = dict(zip(
    aliases["source_state_name"],
    aliases["canonical_state"]
))

if not set(aliases["canonical_state"]).issubset(canonical_states):
    raise ValueError("An alias maps to a state missing from the dimension.")

# 4. Map source names without changing original datasets
def map_states(df, dataset_name):
    original_names = set(df["state"].dropna().astype(str))
    unmapped = sorted(original_names - set(alias_map))

    if unmapped:
        raise ValueError(
            f"{dataset_name}: source names missing from alias mapping: {unmapped}"
        )

    mapped = df["state"].astype(str).map(alias_map)

    if mapped.isna().any():
        raise ValueError(f"{dataset_name}: some state names could not be mapped.")

    return mapped

state_mapped = map_states(state_wise, "State-wise")
source_mapped = map_states(source_wise, "Source-wise")
cpsu_mapped = map_states(cpsu, "CPSU plant-level")

# 5. Compare state coverage
state_set = set(state_mapped)
source_set = set(source_mapped)
cpsu_set = set(cpsu_mapped)

print("\nDATASET RECORD COUNTS")
print("-" * 85)

for name, df in [
    ("State-wise", state_wise),
    ("Source-wise", source_wise),
    ("CPSU plant-level", cpsu),
]:
    print(f"{name}: {len(df)} records")

print("\nCANONICAL STATE COVERAGE")
print("-" * 85)
print(f"Dimension states: {len(canonical_states)}")
print(f"State-wise states: {len(state_set)}")
print(f"Source-wise states: {len(source_set)}")
print(f"CPSU states: {len(cpsu_set)}")

# 6. Check complete state coverage and CPSU subset
if state_set != canonical_states:
    raise ValueError("State-wise dataset does not match the state dimension.")

if source_set != canonical_states:
    raise ValueError("Source-wise dataset does not match the state dimension.")

if not cpsu_set.issubset(canonical_states):
    raise ValueError("CPSU dataset contains states outside the dimension.")

if len(cpsu_set) != 23:
    raise ValueError(
        f"Expected 23 CPSU states based on the earlier audit, found {len(cpsu_set)}."
    )

# 7. Check region assignments
region_counts = dimension["region"].value_counts()

print("\nREGION DISTRIBUTION IN STATE DIMENSION")
print("-" * 85)
print(region_counts.to_string())

# 8. Confirm original data was not modified
print("\nSOURCE DATA CHECK")
print("-" * 85)
print("Original source CSV files were read only.")
print("No source dataset was overwritten or modified.")

print("\n" + "=" * 85)
print("FINAL INTEGRATION VALIDATION: PASS")
print("All three datasets map to the common state dimension.")
print("Ready to proceed to SQLite database construction.")
print("=" * 85)
