# GridPulse Intelligence — Peak Demand Data Dictionary

## 1. Dataset Overview

| Attribute | Description |
|---|---|
| Dataset name | State-wise Peak Demand and Supply Position |
| Project | GridPulse Intelligence |
| Source | Central Electricity Authority (CEA) / National Power Portal |
| Report month | October 2026 |
| Unit | MW net |
| Reporting periods | October 2026 and April–October 2026 |
| Source workbook | Power_Supply_Position_-_Peak_13019.xlsx |
| Source worksheet | Table 2 |
| Processed file | `data/processed/peak_demand_position_2026-10.csv` |
| Total records | 84 |
| Unique entities | 42 |

## 2. Dataset Structure

The dataset contains two records for each reporting entity:

- Monthly: October 2026.
- Cumulative: April–October 2026.

Entity classification:

| Entity type | Entities | Records |
|---|---:|---:|
| Reporting entities | 34 | 68 |
| Regional totals | 5 | 10 |
| Standalone systems | 2 | 4 |
| National total | 1 | 2 |
| **Total** | **42** | **84** |

## 3. Column Definitions

| Column | Description |
|---|---|
| `entity_name` | Standardized English name of the reporting entity |
| `entity_type` | Classification of the entity |
| `source_label` | Original bilingual label from the source |
| `source_marker` | Original source marker, such as `#`, `##`, `*`, or `NONE` |
| `period` | Human-readable reporting period |
| `period_type` | Monthly or cumulative |
| `period_start` | Beginning of the reporting period |
| `period_end` | End of the reporting period |
| `peak_demand_mw` | Peak electricity demand in MW |
| `peak_met_mw` | Peak demand met in MW |
| `demand_not_met_mw` | Reported peak demand not met in MW |
| `shortage_pct` | Source-reported shortage percentage |
| `source_file` | Original workbook name |
| `source_sheet` | Source worksheet name |
| `source_excel_row` | Original Excel row number |

## 4. Data Preparation

The following operations were performed:

1. Read the original Excel workbook without assuming a single-row header.
2. Identified the 42 reporting entities from the source worksheet.
3. Extracted the English entity names from bilingual labels.
4. Preserved original source labels and markers.
5. Classified reporting entities, regional totals, standalone systems and the national total.
6. Converted numeric values into numeric data types.
7. Converted Indian-style comma-separated numbers into usable numeric values.
8. Created separate monthly and cumulative records.
9. Retained source workbook, worksheet and Excel row information for traceability.
10. Exported the processed dataset as CSV.

## 5. Source Reporting Notes

- The source reports peak demand and peak met in MW net.
- The monthly period represents October 2026.
- The cumulative period represents April through October 2026.
- Cumulative peak demand is the peak recorded during the reporting period. It must not be calculated by adding monthly peak-demand values.
- Standalone systems are not included in regional requirement and supply totals, according to the source footnote.
- Regional totals include miscellaneous entities drawing power directly from the Inter-State Transmission System (ISTS).
- The source excludes supply to Bangladesh as specified in its footnote.
- The source reports figures rounded to the nearest MW.
- The source states that Peak Met is matched with Peak Demand where Peak Met exceeds Peak Demand.

## 6. Data Quality Validation

| Validation | Result |
|---|---:|
| Total records | 84 |
| Unique entities | 42 |
| Reporting periods | 2 |
| Missing cells | 0 |
| Duplicate entity-period records | 0 |
| Negative numerical values | 0 |
| Balance exceptions | 3 |
| Percentage exceptions | 2 |

### 6.1 Balance exceptions

The calculated balance is:

`Calculated demand not met = max(Peak Demand - Peak Met, 0)`

Three cumulative records differ from the source-reported demand not met:

| Entity | Calculated (MW) | Source (MW) | Difference (MW) |
|---|---:|---:|---:|
| Keralam | 310 | 311 | -1 |
| Eastern Region | 5 | 6 | -1 |
| Mizoram | 1 | 0 | +1 |

### 6.2 Percentage exceptions

The calculated percentage is:

`Calculated shortage % = (Demand Not Met / Peak Demand) × 100`

Two cumulative records exceeded the validation tolerance of 0.11 percentage points:

| Entity | Source % | Calculated % |
|---|---:|---:|
| Andaman-Nicobar | 3.2 | 2.70 |
| Mizoram | 0.2 | 0.00 |

The original Excel rows were checked. All four exceptional records match the processed dataset exactly.

The source reports figures rounded to the nearest MW. Rounding may contribute to differences between calculations based on displayed values and source-reported percentages. The precise cause cannot be established from the rounded report alone.

**Treatment:** Original source values are preserved. No values were manually changed to force arithmetic reconciliation.

## 7. Analytical Considerations

1. Use `shortage_pct` for source-reported shortage comparisons.
2. Keep monthly and cumulative records separate during analysis.
3. Exclude regional totals and the national total when ranking individual states and reporting entities.
4. Analyse standalone systems separately from regional totals.
5. Do not add state, regional and national totals together.
6. Do not interpret cumulative peak demand as the sum of monthly peaks.
7. Do not infer the cause of a shortage from this dataset alone.
8. Preserve the source-reported figures when discrepancies arise from rounded values.

## 8. Final Dataset Status

**Status: Structurally validated; source arithmetic and percentage exceptions documented.**

The dataset is suitable for exploratory analysis with the documented limitations taken into account.