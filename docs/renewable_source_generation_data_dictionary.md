# GridPulse Intelligence — Renewable Generation by Source Data Dictionary

## 1. Dataset Overview

**Dataset name:** State-wise Renewable Energy Generation by Source  
**File:** `renewable_generation_by_source_2026-10.csv`  
**Location:** `data/processed/`  
**Reporting month:** October 2026  
**Unit:** MU (Million Units)  
**Records:** 252  
**States and Union Territories:** 36  
**Renewable energy sources:** 7  

This dataset contains state-wise renewable electricity generation figures, separated by energy source. It supports comparisons between states, renewable technologies, and reporting periods.

## 2. Source Information

**Original workbook:** `Monthly_Renewable_Energy_Generation_13028.xlsx`

The dataset was extracted from these worksheets:

| Worksheet | Renewable source |
|---|---|
| Table 6 | Wind |
| Table 7 | Solar |
| Table 8 | Biomass |
| Table 9 | Bagasse |
| Table 10 | Small Hydro |
| Table 11 | Others (Waste to Energy) |
| Table 12 | Large Hydro |

The source workbook contains state-level generation figures and official national totals.

## 3. Dataset Structure

Each record represents one state/UT and one renewable energy source.

There are 36 records for each source and 7 sources, giving 252 records.

### Field definitions

| Column | Description |
|---|---|
| region | Electricity reporting region |
| state | State or Union Territory |
| renewable_source | Renewable generation category |
| source_label | Original source worksheet label |
| report_month | Reporting month in YYYY-MM format |
| generation_october_2026_mu | October 2026 generation in MU |
| generation_october_2025_mu | October 2025 generation in MU |
| generation_april_october_2026_mu | April–October 2026 cumulative generation in MU |
| generation_april_october_2025_mu | April–October 2025 cumulative generation in MU |
| current_period_start | Start date of October 2026 period |
| current_period_end | End date of October 2026 period |
| previous_period_start | Start date of October 2025 comparison period |
| previous_period_end | End date of October 2025 comparison period |
| current_cumulative_start | Start of April–October 2026 period |
| current_cumulative_end | End of April–October 2026 period |
| previous_cumulative_start | Start of April–October 2025 period |
| previous_cumulative_end | End of April–October 2025 period |
| source_file | Original workbook name |
| source_sheet | Worksheet from which the record was extracted |
| source_excel_row | Original Excel row number |

## 4. Regional Coverage

| Region | States/UTs |
|---|---:|
| Northern | 10 |
| Western | 6 |
| Southern | 7 |
| Eastern | 6 |
| North Eastern | 7 |
| **Total** | **36** |

## 5. Data Quality and Validation

The dataset passed the following checks:

- Exactly 252 records.
- Exactly 36 unique states/UTs.
- Exactly 7 renewable sources.
- Every state/UT has records for all 7 sources.
- 36 records per renewable source.
- No missing values.
- No duplicate rows.
- No duplicate state-source combinations.
- No negative generation values.
- All seven source worksheets correctly mapped.
- Reporting month verified as October 2026.

### National total reconciliation

State-level totals were compared against the official national totals from Table 2.

A maximum difference of 0.05 MU was accepted to accommodate rounding in the published source data.

The largest observed difference was 0.03 MU for Others (Waste to Energy), April–October 2025.

Original state-level values have been preserved. No values were artificially adjusted to force totals to match.

## 6. Important Interpretation Notes

1. MU means Million Units of electrical energy.
2. Zero generation is retained as a valid reported value. It is not automatically treated as missing data.
3. Small differences between state-level sums and official national totals can occur because published figures are rounded.
4. Large Hydro is kept as a separate source category.
5. Table 3 contains the all-source state-wise generation view. Tables 6–12 provide source-specific views of that generation.
6. Do not add the Table 3 figures to Tables 6–12; they represent alternative views of overlapping generation.
7. Tables 4 and 5 provide ownership- or plant-level views that may already be included in state-level totals. Do not add them again.
8. The dataset covers one reporting snapshot and a cumulative comparison period. It is not, by itself, a complete historical time series.

## 7. Processing Scripts

| Script | Purpose |
|---|---|
| `27_inspect_renewable_generation_structure.py` | Inspected workbook worksheets |
| `28_audit_renewable_state_rows.py` | Identified state and regional row positions |
| `29_build_renewable_state_dataset.py` | Built all-source state-wise dataset |
| `30_validate_renewable_state_dataset.py` | Validated all-source state-wise dataset |
| `31_inspect_source_specific_renewable_tables.py` | Inspected source-specific worksheets |
| `32_build_renewable_source_dataset.py` | Built source-wise generation dataset |
| `33_validate_renewable_source_dataset.py` | Independently validated saved CSV |

## 8. Analytical Uses

This dataset can support:

- Comparing renewable generation across states.
- Identifying leading states by renewable source.
- Comparing solar, wind, hydro, biomass and other generation.
- Comparing October 2026 against October 2025.
- Comparing April–October cumulative generation across years.
- Studying regional renewable generation patterns.
- Combining source-wise generation with installed capacity for carefully defined analysis.

## 9. Limitations

- This is not a complete daily or monthly historical dataset.
- Some published state figures may be provisional or rounded.
- Generation is not the same as installed capacity.
- Generation values alone do not establish plant efficiency or capacity utilisation.
- More historical observations are required before reliable forecasting or long-term trend claims can be made.

**Validation status:** Passed independent validation of the saved CSV.

**Project:** GridPulse Intelligence — India Electricity Demand, Generation & Renewable Energy Analytics Platform.