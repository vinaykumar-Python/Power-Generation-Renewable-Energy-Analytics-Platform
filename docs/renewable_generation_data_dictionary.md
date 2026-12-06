# GridPulse Intelligence — Renewable Generation Data Dictionary

## 1. Dataset Overview

| Property | Description |
|---|---|
| Dataset name | State-wise Renewable Energy Generation |
| File name | `state_renewable_generation_2026-10.csv` |
| Location | `data/processed/` |
| Reporting month | October 2026 |
| Geographic coverage | 36 Indian States and Union Territories |
| Regions | Northern, Western, Southern, Eastern, North Eastern |
| Number of records | 36 |
| Number of columns | 18 |
| Measurement unit | MU (Million Units) |
| Source workbook | `Monthly_Renewable_Energy_Generation_13028.xlsx` |
| Source worksheet | Table 3 |
| Data type | State/UT-level aggregate renewable generation |

## 2. Source Information

The dataset is extracted from the Central Electricity Authority's monthly renewable energy generation report.

Table 3 reports state-wise renewable generation, including generation from stations geographically located within each state or Union Territory.

The report includes generation from Central, State and Private sector stations.

ISGS and CPSU-owned renewable generation is included in the respective state based on the physical location of the generating station.

## 3. Column Definitions

| Column | Description |
|---|---|
| `region` | Regional classification of the state or UT |
| `state` | State or Union Territory name |
| `source_label` | Original state/UT label from the source report |
| `source_marker` | Reporting marker appearing alongside the source label |
| `is_provisional` | Boolean flag indicating a provisional reporting marker (`*`) |
| `has_special_reporting_note` | Boolean flag indicating a special reporting marker (`#`) |
| `report_month` | Reporting month in YYYY-MM format |
| `generation_october_2026_mu` | Renewable generation during October 2026 |
| `generation_october_2025_mu` | Renewable generation during October 2025 |
| `generation_april_october_2026_mu` | Cumulative generation from April to October 2026 |
| `generation_april_october_2025_mu` | Cumulative generation from April to October 2025 |
| `current_period_start` | Start date of the current reporting period |
| `current_period_end` | End date of the current reporting period |
| `previous_period_start` | Start date of the comparison period |
| `previous_period_end` | End date of the comparison period |
| `source_file` | Name of the source workbook |
| `source_sheet` | Source worksheet name |
| `source_excel_row` | Original Excel row number used during extraction |

## 4. Reporting Markers

The original report contains special reporting markers:

- Blank marker: No special reporting marker was provided.
- `*`: State generation data provisionally taken from the September 2026 report, according to the source footnote.
- `#`: Special reporting note applicable to Delhi.

The processed dataset preserves these markers and provides corresponding Boolean flags.

There are 27 records without a marker, 8 records marked `*`, and 1 record marked `#`.

## 5. Data Quality and Validation

The dataset was independently validated using:

`scripts/30_validate_renewable_state_dataset.py`

Validation results:

| Check | Result |
|---|---:|
| Total records | 36 |
| Unique states/UTs | 36 |
| Missing values | 0 |
| Duplicate records | 0 |
| Duplicate state names | 0 |
| Duplicate source Excel rows | 0 |
| Negative generation values | 0 |
| Incorrect provisional flags | 0 |
| Incorrect special-note flags | 0 |

Regional coverage:

| Region | Records |
|---|---:|
| Northern | 10 |
| Western | 6 |
| Southern | 7 |
| Eastern | 6 |
| North Eastern | 7 |
| **Total** | **36** |

## 6. National Total Reconciliation

The sum of the extracted state/UT records was compared with the official national totals.

| Metric | Extracted total (MU) | Official total (MU) | Difference (MU) |
|---|---:|---:|---:|
| October 2026 | 42,576.52 | 42,576.51 | +0.01 |
| October 2025 | 37,925.90 | 37,925.89 | +0.01 |
| April–October 2026 | 346,818.44 | 346,818.45 | -0.01 |
| April–October 2025 | 311,954.46 | 311,954.42 | +0.04 |

Small differences are retained and documented rather than modifying the source values.

These differences are consistent with possible rounding in the published report; the precise cause cannot be established from the rounded figures alone.

## 7. Important Analytical Limitations

1. This dataset represents one monthly report and its year-on-year comparison. It is not a complete historical time series.
2. Eight state/UT records carry a provisional reporting marker.
3. Generation is measured in MU, not MW. MU measures electrical energy; MW measures power or capacity.
4. The dataset includes renewable generation across source categories, including large hydro.
5. Table 3 is a geographic state-wise view. Plant ownership does not determine which state receives the generation record.
6. Standalone systems such as Lakshadweep and Andaman and Nicobar Islands require careful treatment when comparing regional totals.
7. The dataset must not be added to the source-specific Tables 6–12 or plant-level Tables 4–5 because those tables represent alternative views of overlapping generation.
8. Generation totals alone do not measure capacity utilisation, renewable efficiency, or electricity availability.

## 8. Processing and Validation Scripts

| Script | Purpose |
|---|---|
| `scripts/27_inspect_renewable_generation_structure.py` | Inspected renewable workbook worksheets and structure |
| `scripts/28_audit_renewable_state_rows.py` | Examined state, regional subtotal and national total rows |
| `scripts/29_build_renewable_state_dataset.py` | Extracted and processed state-wise renewable generation |
| `scripts/30_validate_renewable_state_dataset.py` | Independently validated the saved CSV |

## 9. Intended Analytical Uses

This dataset can support:

- State-wise renewable generation comparisons.
- Regional renewable generation analysis.
- October year-on-year generation comparisons.
- April–October cumulative growth analysis.
- State-level renewable generation visualisations.
- Later integration with installed capacity and source-specific generation data, after checking compatible definitions and reporting periods.

**Dataset status:** Extracted, processed, independently validated and documented.

**Project:** GridPulse Intelligence — India Electricity Demand, Generation and Renewable Energy Analytics Platform.