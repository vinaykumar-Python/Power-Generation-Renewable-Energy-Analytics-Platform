
from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"
FINAL_DIR = BASE_DIR / "data" / "final"

FINAL_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = FINAL_DIR / "gridpulse.db"

# --------------------------------------------------
# 1. Read validated CSV datasets
# --------------------------------------------------

print("=" * 80)
print("GRIDPULSE - SQLITE DATABASE BUILD")
print("=" * 80)

state = pd.read_csv(
    PROCESSED_DIR / "state_renewable_generation_2026-10.csv",
    encoding="utf-8-sig"
)

source = pd.read_csv(
    PROCESSED_DIR / "renewable_generation_by_source_2026-10.csv",
    encoding="utf-8-sig"
)

cpsu = pd.read_csv(
    PROCESSED_DIR / "cpsu_renewable_plant_generation_2026-10.csv",
    encoding="utf-8-sig"
)

dimension = pd.read_csv(
    PROCESSED_DIR / "dim_state.csv",
    encoding="utf-8-sig"
)

aliases = pd.read_csv(
    PROCESSED_DIR / "state_name_aliases.csv",
    encoding="utf-8-sig"
)

print("\n1. SOURCE DATASETS LOADED")
print("-" * 80)

for name, df in [
    ("State-wise renewable", state),
    ("Source-wise renewable", source),
    ("CPSU plant renewable", cpsu),
    ("State dimension", dimension),
    ("State aliases", aliases),
]:
    print(f"{name}: {len(df)} rows")

# --------------------------------------------------
# 2. Standardize state names in database copies
# --------------------------------------------------

alias_map = dict(
    zip(
        aliases["source_state_name"],
        aliases["canonical_state"]
    )
)

for name, df in [
    ("State-wise", state),
    ("Source-wise", source),
    ("CPSU", cpsu),
]:
    df["canonical_state"] = df["state"].map(alias_map)

    if df["canonical_state"].isna().any():
        missing = df.loc[
            df["canonical_state"].isna(), "state"
        ].unique().tolist()

        raise ValueError(
            f"{name}: unmapped state names: {missing}"
        )

print("\n2. STATE NAMES STANDARDIZED")
print("-" * 80)
print("All source state names mapped to canonical state names.")
print("Original state columns are preserved.")

# --------------------------------------------------
# 3. Connect to SQLite
# --------------------------------------------------

connection = sqlite3.connect(DB_PATH)

try:
    # Drop only these project tables so this script
    # can be safely rerun without deleting other tables.
    tables = [
        "fact_cpsu_renewable",
        "fact_source_renewable",
        "fact_state_renewable",
        "state_name_aliases",
        "dim_state",
    ]

    cursor = connection.cursor()

    for table in tables:
        cursor.execute(f"DROP TABLE IF EXISTS {table}")

    # --------------------------------------------------
    # 4. Load tables
    # --------------------------------------------------

    dimension.to_sql(
        "dim_state",
        connection,
        if_exists="replace",
        index=False
    )

    aliases.to_sql(
        "state_name_aliases",
        connection,
        if_exists="replace",
        index=False
    )

    state.to_sql(
        "fact_state_renewable",
        connection,
        if_exists="replace",
        index=False
    )

    source.to_sql(
        "fact_source_renewable",
        connection,
        if_exists="replace",
        index=False
    )

    cpsu.to_sql(
        "fact_cpsu_renewable",
        connection,
        if_exists="replace",
        index=False
    )

    # --------------------------------------------------
    # 5. Create useful indexes
    # --------------------------------------------------

    cursor.execute("""
        CREATE UNIQUE INDEX idx_dim_state
        ON dim_state(canonical_state)
    """)

    cursor.execute("""
        CREATE UNIQUE INDEX idx_state_renewable
        ON fact_state_renewable(canonical_state)
    """)

    cursor.execute("""
        CREATE UNIQUE INDEX idx_source_renewable
        ON fact_source_renewable(
            canonical_state,
            renewable_source
        )
    """)

    cursor.execute("""
        CREATE INDEX idx_cpsu_state
        ON fact_cpsu_renewable(canonical_state)
    """)

    cursor.execute("""
        CREATE INDEX idx_cpsu_company
        ON fact_cpsu_renewable(company_name)
    """) if "company_name" in cpsu.columns else None

    cursor.execute("""
        CREATE UNIQUE INDEX idx_state_alias
        ON state_name_aliases(source_state_name)
    """)

    connection.commit()

    # --------------------------------------------------
    # 6. Display database table counts
    # --------------------------------------------------

    print("\n3. DATABASE TABLES CREATED")
    print("-" * 80)

    for table in [
        "dim_state",
        "state_name_aliases",
        "fact_state_renewable",
        "fact_source_renewable",
        "fact_cpsu_renewable",
    ]:
        count = pd.read_sql_query(
            f"SELECT COUNT(*) AS total FROM {table}",
            connection
        ).iloc[0, 0]

        print(f"{table}: {count} records")

    # --------------------------------------------------
    # 7. Verify state relationships
    # --------------------------------------------------

    result = pd.read_sql_query("""
        SELECT COUNT(DISTINCT canonical_state) AS total
        FROM fact_state_renewable
    """, connection)

    print("\n4. STATE RELATIONSHIP CHECK")
    print("-" * 80)
    print(
        "States in renewable fact table:",
        result.iloc[0, 0]
    )

    # --------------------------------------------------
    # 8. Database table inventory
    # --------------------------------------------------

    inventory = pd.read_sql_query("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        ORDER BY name
    """, connection)

    print("\n5. SQLITE TABLE INVENTORY")
    print("-" * 80)
    print(inventory.to_string(index=False))

    print("\n" + "=" * 80)
    print("DATABASE BUILD COMPLETED SUCCESSFULLY")
    print(f"Database location: {DB_PATH}")
    print("=" * 80)

finally:
    connection.close()
