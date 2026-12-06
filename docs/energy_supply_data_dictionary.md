# GridPulse Intelligence — Energy Supply Dataset Documentation

## 1. Dataset Overview

- **Dataset:** State-wise Energy Supply Position
- **Source:** Central Electricity Authority (CEA) / National Power Portal
- **Report:** Energy Power Supply Position Report (Revised)
- **Report month:** October 2026
- **Unit:** MU net (Million Units)
- **Output file:** `data/processed/energy_supply_position_2026-10.csv`
- **Source workbook:** `Power_Supply_Position_-_Energy_13018.xlsx`
- **Source worksheet:** Table 2

## 2. Reporting Periods

The dataset contains two reporting periods:

1. October 2026 — monthly figures.
2. April 2026 to October 2026 — cumulative figures.

These periods must be analysed separately. Cumulative figures must not be added to monthly figures.

## 3. Dataset Structure

- 84 records
- 42 unique reporting entities
- 2 reporting periods
- 34 reporting entities
- 5 regional totals
- 2 standalone systems
- 1 national total

Each entity has one record for each reporting period.

## 4. Column Definitions

| Column | Description |
|---|---|
| `entity_name` | English reporting entity name |
| `entity_type` | Reporting entity, standalone system, regional total or national total |
| `source_label` | Original bilingual source label |
| `source_marker` | Source footnote marker, where applicable |
| `period` | Reporting period |
| `period_type` | Monthly or cumulative |
| `period_start` | Beginning of reporting period |
| `period_end` | End of reporting period |
| `energy_requirement_mu` | Energy requirement in MU |
| `energy_supplied_mu` | Energy supplied in MU |
| `energy_not_supplied_mu` | Reported energy not supplied in MU |
| `shortage_pct` | Reported shortage percentage |
| `source_file` | Original workbook filename |
| `source_sheet` | Original worksheet name |
| `source_excel_row` | Original Excel row number |

## 5. Data Preparation

1. Inspected the original workbook and worksheet structure.
2. Identified reporting periods and units.
3. Extracted reporting entity names from bilingual labels.
4. Preserved source markers and original labels.
5. Classified reporting entities, standalone systems, regional totals and national total.
6. Converted Indian comma-formatted numbers into numeric values.
7. Reshaped the two reporting periods into separate records.
8. Preserved original source row information.

## 6. Source Notes and Limitations

- Lakshadweep and Andaman & Nicobar Islands are standalone systems and are excluded from regional requirement and supply totals.
- Regional totals include miscellaneous entities drawing power directly from ISTS.
- Energy exported to Bangladesh is excluded.
- The source reports figures rounded to the nearest MU.
- Energy supplied is matched with energy requirement when supplied exceeds requirement.
- J&K and Ladakh are reported as a combined entity.
- DVC is retained as a separate reporting entity.
- Regional and national totals must not be included when calculating sums of individual reporting entities.
- This is a single report-month snapshot with a cumulative period, not a multi-year monthly time series.

## 7. Quality Validation

| Validation | Result |
|---|---:|
| Total records | 84 |
| Unique entities | 42 |
| Reporting periods | 2 |
| Missing values | 0 |
| Duplicate entity-period combinations | 0 |
| Zero energy requirement records | 0 |
| Shortage percentage differences above 0.11 percentage points | 0 |
| Arithmetic differences | 7 |

Seven cumulative records have a one-MU difference between calculated requirement minus supplied and reported energy not supplied. The original reported values have been preserved because the source rounds MU figures.

## 8. Analytical Considerations

- Compare states and reporting entities using shortage percentage and energy not supplied.
- Analyse monthly and cumulative periods separately.
- Exclude regional and national totals from state-level rankings.
- Treat standalone systems separately from regional comparisons.
- Do not interpret a one-month snapshot as evidence of a long-term trend.
- Do not use reported energy shortage alone to infer installed generation capacity or the cause of a shortage.

## 9. Dataset Status

The dataset has passed structural validation and shortage-percentage checks. Seven one-MU arithmetic differences are documented for transparency.

**Status:** Structurally validated; arithmetic exceptions documented.
