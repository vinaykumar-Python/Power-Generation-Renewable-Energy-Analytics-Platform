# Gas Power Generation Dataset — Data Dictionary

## 1. Dataset Overview

| Property | Details |
|---|---|
| Dataset name | Gas Power Generation |
| Reporting period | September 2026 |
| Source | Monthly Gas Supply Report |
| Original file | `monthlyGasSupply-2026-Sep.xls` |
| Worksheet | `monthly_gas_supply` |
| Processed file | `gas_power_generation_2026-09.csv` |
| Record count | 44 individual power stations |
| Column count | 15 |
| Generation status | Tentative |

## 2. Dataset Purpose

This dataset contains plant-level installed capacity and tentative electricity generation for gas-based power stations in India.

It supports analysis of:
- Gas-based electricity generation.
- State-wise gas generation.
- Pipeline-connected versus isolated power stations.
- Installed capacity compared with generation.
- Plants reporting zero generation.

## 3. Column Definitions

| Column | Description |
|---|---|
| `serial_number` | Original plant serial number |
| `plant_name` | Name of the gas power station |
| `state` | State where the station is located |
| `supply_type` | P = pipeline-connected; I = isolated |
| `installed_capacity_mw` | Installed generating capacity in MW |
| `tentative_generation_mu` | Tentative electricity generation in Million Units |
| `report_month` | Reporting month in YYYY-MM format |
| `period_start` | Start of reporting period |
| `period_end` | End of reporting period |
| `generation_status` | Source generation status |
| `generation_is_zero` | True when reported generation is zero |
| `capacity_is_zero` | True when reported installed capacity is zero |
| `source_file` | Original source filename |
| `source_sheet` | Original Excel worksheet |
| `source_excel_row` | Original Excel row number |

## 4. Validation Results

| Validation | Result |
|---|---:|
| Individual plant records | 44 |
| Pipeline-connected plants | 29 |
| Isolated plants | 15 |
| Missing values | 0 |
| Duplicate plant names | 0 |
| Duplicate serial numbers | 0 |
| Zero-generation plants | 8 |
| Zero-capacity plants | 1 |
| Subtotal reconciliation | Passed |

## 5. Source Reconciliation

| Supply type | Installed Capacity (MW) | Generation (MU) |
|---|---:|---:|
| Pipeline-connected | 16,947.300 | 3,112.630 |
| Isolated | 2,695.535 | 823.781 |
| Total | 19,642.835 | 3,936.411 |

Individual plant totals match the official report's section subtotals.

## 6. Data Quality Notes

1. Generation values are marked tentative in the source report.
2. Zero-generation records are retained because they are valid source observations.
3. HAZIRA CCPP reports zero installed capacity and zero generation. This record is retained and should be reviewed against future reports.
4. Pipeline-connected and isolated plants are separate source categories.
5. Subtotal and grand-total rows are excluded from the plant-level dataset to prevent double counting.
6. This is a single-month snapshot, not a historical time series.

## 7. Units

- Installed capacity: MW (Megawatt)
- Electricity generation: MU (Million Units)

## 8. Limitations

This dataset alone cannot establish long-term generation trends, seasonal patterns, or reliable generation forecasts. Multiple validated reporting months are needed for time-series analysis.

## 9. Processing Scripts

- `scripts/21_inspect_gas_generation_records.py`
- `scripts/22_validate_gas_generation_records.py`
- `scripts/23_build_gas_generation_dataset.py`
- `scripts/24_validate_gas_generation_csv.py`
