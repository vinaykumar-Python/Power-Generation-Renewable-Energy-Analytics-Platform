# GridPulse Intelligence — CPSU Renewable Plant-Level Generation Data Dictionary

## 1. Dataset Overview

**Dataset:** CPSU Renewable Plant-Level Generation  
**File:** `cpsu_renewable_plant_generation_2026-10.csv`  
**Source workbook:** `Monthly_Renewable_Energy_Generation_13028.xlsx`  
**Source worksheet:** Table 5  
**Reporting month:** October 2026  
**Record grain:** One row per individual plant record.

The dataset contains renewable energy generation information for individual plants reported under Central Public Sector Undertakings (CPSUs).

## 2. Dataset Structure

- Records: 124
- Companies: 10
- States: 23
- Renewable sources: 3
- Columns: 13

### Renewable source distribution

| Source | Records |
|---|---:|
| Solar | 101 |
| Wind | 19 |
| Small Hydro | 4 |

### Company distribution

| Company | Plant records |
|---|---:|
| NTPC | 71 |
| ONGC | 22 |
| THDC | 7 |
| SJVN Green Energy Limited | 7 |
| SJVN Limited | 4 |
| Oil India Ltd | 4 |
| NHPC | 3 |
| NHDC | 2 |
| NEEPCO | 2 |
| DVC | 2 |

## 3. Column Definitions

| Column | Description |
|---|---|
| company_name | CPSU/company associated with the plant |
| plant_name | Individual plant name |
| state | State in which the plant is reported |
| installed_capacity_mw | Installed capacity in MW |
| renewable_source | Solar, Wind or Small Hydro |
| generation_october_2026_mu | October 2026 generation in MU |
| generation_october_2025_mu | October 2025 generation in MU |
| generation_april_october_2026_mu | April–October 2026 cumulative generation in MU |
| generation_april_october_2025_mu | April–October 2025 cumulative generation in MU |
| report_month | Reporting month |
| source_file | Original converted workbook |
| source_sheet | Original worksheet |
| source_excel_row | Original Excel row reference |

## 4. Extraction Methodology

1. Read the Table 5 worksheet without assuming a single-row header.
2. Identify company headings using the first column and the absence of state, capacity and renewable-source values.
3. Carry the current company name forward to its individual plant records.
4. Extract plant records with a plant name, state, numeric installed capacity and renewable source.
5. Exclude company subtotal rows and the All India Total row.
6. Preserve repeated plant names where they represent separate source records.
7. Preserve reported numeric values without modifying them.
8. Retain original Excel row references for traceability.

## 5. Validation Results

- 124 plant records extracted.
- 10 companies identified.
- 23 states represented.
- No missing values in required fields.
- No exact duplicate rows.
- No duplicate source Excel row references.
- No negative capacity or generation values.
- No missing generation values.

Duplicate plant names were found, but these were retained because identical names do not necessarily identify the same plant.

## 6. Source Reconciliation

| Measure | Extracted plant total | Official All India total | Difference |
|---|---:|---:|---:|
| Installed capacity (MW) | 15,566.15 | 15,641.14 | -74.99 |
| October 2026 generation (MU) | 2,350.92 | 2,362.50 | -11.58 |
| October 2025 generation (MU) | 1,458.82 | 1,458.82 | 0.00 |
| April–October 2026 generation (MU) | 17,593.17 | 17,626.52 | -33.35 |
| April–October 2025 generation (MU) | 10,600.26 | 10,600.25 | +0.01 |

### SJVN Green Energy Limited exception

The original PDF and converted workbook both show seven individual plant records. Their combined values differ from the official company subtotal:

- Individual plant capacity: 1,460 MW
- Official subtotal capacity: 1,535 MW
- Individual October 2026 generation: 229.64 MU
- Official October 2026 subtotal: 241.24 MU
- Individual April–October 2026 generation: 1,710.11 MU
- Official April–October 2026 subtotal: 1,743.46 MU

This discrepancy is present in the original source PDF. It is retained as a source-level reconciliation exception. Individual records have not been altered.

## 7. Data Quality and Limitations

- The dataset represents one reporting month, October 2026, with a cumulative April–October comparison.
- It is not a continuous historical time series.
- Company subtotals are not included as plant records.
- Repeated plant names must not be treated as duplicates without additional identification.
- Official company totals and extracted plant-level totals are kept distinct.
- Source-level discrepancies must be investigated and documented rather than silently corrected.
- Plant-level CPSU generation is an ownership-specific view. It must not be added to state-wise renewable generation because the same generation is already represented in the state-wise aggregate.

## 8. Processing Scripts

- `scripts/34_inspect_renewable_plant_level_tables.py`
- `scripts/35_audit_renewable_plant_records.py`
- `scripts/36_investigate_cpsu_extraction_gaps.py`
- `scripts/37_reconcile_cpsu_group_totals.py`
- `scripts/38_inspect_sjvn_source_rows.py`
- `scripts/39_build_cpsu_plant_dataset.py`
- `scripts/40_inspect_cpsu_company_headings.py`
- `scripts/41_validate_cpsu_plant_dataset.py`

**Final status:** Structurally validated. Source-level reconciliation exception documented.