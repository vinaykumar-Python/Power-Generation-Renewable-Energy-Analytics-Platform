
from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "final" / "gridpulse.db"

connection = sqlite3.connect(DB_PATH)

queries = {
    "TOP 10 STATES BY RENEWABLE GENERATION": """
        SELECT
            d.canonical_state AS state,
            d.region,
            ROUND(f.generation_october_2026_mu, 2)
                AS generation_october_2026_mu
        FROM fact_state_renewable f
        JOIN dim_state d
            ON f.canonical_state = d.canonical_state
        ORDER BY f.generation_october_2026_mu DESC
        LIMIT 10;
    """,

    "RENEWABLE GENERATION BY SOURCE": """
        SELECT
            renewable_source,
            ROUND(SUM(generation_october_2026_mu), 2)
                AS october_2026_mu,
            ROUND(SUM(generation_october_2025_mu), 2)
                AS october_2025_mu,
            ROUND(
                SUM(generation_october_2026_mu)
                - SUM(generation_october_2025_mu), 2
            ) AS change_mu,
            ROUND(
                (
                    SUM(generation_october_2026_mu)
                    - SUM(generation_october_2025_mu)
                ) * 100.0
                / NULLIF(SUM(generation_october_2025_mu), 0),
                2
            ) AS growth_pct
        FROM fact_source_renewable
        GROUP BY renewable_source
        ORDER BY october_2026_mu DESC;
    """,

    "RENEWABLE GENERATION BY REGION": """
        SELECT
            d.region,
            COUNT(*) AS state_count,
            ROUND(SUM(f.generation_october_2026_mu), 2)
                AS generation_october_2026_mu,
            ROUND(SUM(f.generation_october_2025_mu), 2)
                AS generation_october_2025_mu
        FROM fact_state_renewable f
        JOIN dim_state d
            ON f.canonical_state = d.canonical_state
        GROUP BY d.region
        ORDER BY generation_october_2026_mu DESC;
    """,

    "TOP 10 STATES BY YEAR-ON-YEAR CHANGE": """
        SELECT
            d.canonical_state AS state,
            ROUND(f.generation_october_2026_mu, 2)
                AS october_2026_mu,
            ROUND(f.generation_october_2025_mu, 2)
                AS october_2025_mu,
            ROUND(
                f.generation_october_2026_mu
                - f.generation_october_2025_mu, 2
            ) AS change_mu,
            ROUND(
                (
                    f.generation_october_2026_mu
                    - f.generation_october_2025_mu
                ) * 100.0
                / NULLIF(f.generation_october_2025_mu, 0),
                2
            ) AS growth_pct
        FROM fact_state_renewable f
        JOIN dim_state d
            ON f.canonical_state = d.canonical_state
        ORDER BY change_mu DESC
        LIMIT 10;
    """
}

try:
    print("=" * 90)
    print("GRIDPULSE - FIRST RENEWABLE ENERGY SQL ANALYSIS")
    print("=" * 90)

    for title, query in queries.items():
        print(f"\n{title}")
        print("-" * 90)

        result = pd.read_sql_query(query, connection)
        print(result.to_string(index=False))

    print("\n" + "=" * 90)
    print("SQL ANALYSIS COMPLETED")
    print("=" * 90)

finally:
    connection.close()
