
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILE_PATH = (
    PROJECT_ROOT
    / "data"
    / "converted"
    / "Monthly_Renewable_Energy_Generation_13028.xlsx"
)

MEASURES = {
    "capacity_mw": 2,
    "generation_october_2026_mu": 4,
    "generation_october_2025_mu": 5,
    "generation_april_october_2026_mu": 6,
    "generation_april_october_2025_mu": 7,
}


def clean_text(value):
    if pd.isna(value):
        return ""
    return " ".join(str(value).replace("\n", " ").split())


def number(value):
    return pd.to_numeric(value, errors="coerce")


def main():

    print("=" * 100)
    print("GRIDPULSE - CPSU GROUP-WISE RECONCILIATION")
    print("=" * 100)

    df = pd.read_excel(
        FILE_PATH,
        sheet_name="Table 5",
        header=None
    )

    current_group = None
    group_records = {}
    reconciliation = []

    for index, row in df.iloc[2:146].iterrows():

        excel_row = index + 1

        first = clean_text(row.iloc[0])
        state = clean_text(row.iloc[1])
        source = clean_text(row.iloc[3])

        values = {
            name: number(row.iloc[column])
            for name, column in MEASURES.items()
        }

        has_numeric_data = any(
            pd.notna(value) for value in values.values()
        )

        # A row containing only an organisation name is a group heading.
        if first and not state and not source and not has_numeric_data:
            current_group = first
            group_records.setdefault(current_group, {
                name: 0.0 for name in MEASURES
            })
            continue

        # A subtotal row contains "Total" and numeric values.
        if first.lower().startswith("total") and has_numeric_data:

            subtotal_name = first

            if current_group is None:
                print(
                    f"WARNING: Subtotal without group at Excel row "
                    f"{excel_row}: {subtotal_name}"
                )
                continue

            detail_totals = group_records.get(
                current_group,
                {name: 0.0 for name in MEASURES}
            )

            record = {
                "group": current_group,
                "subtotal_label": subtotal_name,
                "excel_row": excel_row,
            }

            for name in MEASURES:
                official = values[name]
                calculated = detail_totals[name]

                record[f"{name}_detail"] = calculated
                record[f"{name}_official"] = (
                    official if pd.notna(official) else None
                )
                record[f"{name}_difference"] = (
                    calculated - official
                    if pd.notna(official)
                    else None
                )

            reconciliation.append(record)
            current_group = None
            continue

        # Plant detail row.
        capacity = values["capacity_mw"]

        if first and state and source and pd.notna(capacity):

            if current_group is None:
                print(
                    f"WARNING: Plant without group at Excel row "
                    f"{excel_row}: {first}"
                )
                continue

            for name in MEASURES:
                value = values[name]

                if pd.notna(value):
                    group_records[current_group][name] += float(value)

    result = pd.DataFrame(reconciliation)

    print("\n1. CPSU SUBTOTAL RECONCILIATION")
    print("-" * 100)

    if result.empty:
        print("No subtotal records were identified.")
        return

    for _, row in result.iterrows():

        print(f"\nOrganisation: {row['group']}")
        print(f"Subtotal row: {row['subtotal_label']} "
              f"(Excel row {row['excel_row']})")

        for name in MEASURES:

            detail = row[f"{name}_detail"]
            official = row[f"{name}_official"]
            difference = row[f"{name}_difference"]

            print(
                f"{name}: detail={detail:.2f}, "
                f"official={official:.2f}, "
                f"difference={difference:.2f}"
            )

    print("\n2. OVERALL CHECK")
    print("-" * 100)
    print("Subtotal groups checked:", len(result))

    print("\nInvestigation completed.")


if __name__ == "__main__":
    main()
