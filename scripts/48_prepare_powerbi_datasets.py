
from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "final" / "gridpulse.db"
OUTPUT_DIR = BASE_DIR / "powerbi" / "data"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

queries = {
    "state_generation": """
        SELECT
            d.canonical_state AS state,
            d.region,
            f.report_month,
            f.generation_october_2026_mu,
            f.generation_october_2025_mu,
            f.generation_april_october_2026_mu,
            f.generation_april_october_2025_mu,
            ROUND(
                f.generation_october_2026_mu
                - f.generation_october_2025_mu, 2
            ) AS october_change_mu,
            ROUND(
                (f.generation_october_2026_mu
                - f.generation_october_2025_mu) * 100.0
                / NULLIF(f.generation_october_2025_mu, 0), 2
            ) AS october_growth_pct
        FROM fact_state_renewable f
        JOIN dim_state d
          ON f.canonical_state = d.canonical_state
        ORDER BY f.generation_october_2026_mu DESC;
    """,

    "source_comparison": """
        SELECT
            renewable_source,
            SUM(generation_october_2026_mu)
                AS october_2026_mu,
            SUM(generation_october_2025_mu)
                AS october_2025_mu,
            SUM(generation_april_october_2026_mu)
                AS april_october_2026_mu,
            SUM(generation_april_october_2025_mu)
                AS april_october_2025_mu,
            ROUND(
                SUM(generation_october_2026_mu)
                - SUM(generation_october_2025_mu), 2
            ) AS october_change_mu,
            ROUND(
                (SUM(generation_october_2026_mu)
                - SUM(generation_october_2025_mu)) * 100.0
                / NULLIF(SUM(generation_october_2025_mu), 0), 2
            ) AS october_growth_pct
        FROM fact_source_renewable
        GROUP BY renewable_source
        ORDER BY october_2026_mu DESC;
    """,

    "regional_generation": """
        SELECT
            d.region,
            COUNT(*) AS state_count,
            SUM(f.generation_october_2026_mu)
                AS october_2026_mu,
            SUM(f.generation_october_2025_mu)
                AS october_2025_mu,
            SUM(f.generation_april_october_2026_mu)
                AS april_october_2026_mu,
            SUM(f.generation_april_october_2025_mu)
                AS april_october_2025_mu
        FROM fact_state_renewable f
        JOIN dim_state d
          ON f.canonical_state = d.canonical_state
        GROUP BY d.region
        ORDER BY october_2026_mu DESC;
    """,

    "cpsu_plant_generation": """
        SELECT *
        FROM fact_cpsu_renewable
        ORDER BY generation_october_2026_mu DESC;
    """
}

connection = sqlite3.connect(DB_PATH)

try:
    print("=" * 80)
    print("GRIDPULSE - POWER BI DATASET PREPARATION")
    print("=" * 80)

    for name, query in queries.items():
        df = pd.read_sql_query(query, connection)

        output_file = OUTPUT_DIR / f"{name}.csv"
        df.to_csv(output_file, index=False, encoding="utf-8-sig")

        print(f"\n{name}")
        print("-" * 80)
        print(f"Rows: {len(df)}")
        print(f"Columns: {len(df.columns)}")
        print(f"Saved: {output_file}")

    print("\n" + "=" * 80)
    print("POWER BI DATASETS EXPORTED SUCCESSFULLY")
    print("=" * 80)

finally:
    connection.close()
