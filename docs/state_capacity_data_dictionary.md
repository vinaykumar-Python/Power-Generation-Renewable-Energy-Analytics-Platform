# GridPulse — State Installed Capacity Data Dictionary

## 1. Dataset Information

- Dataset: State-wise Installed Power Generation Capacity
- Project: GridPulse Intelligence
- Source Organisation: Central Electricity Authority (CEA)
- Data Portal: National Power Portal (NPP)
- Report Date: 31 October 2026
- Measurement Unit: MW (Megawatts)
- Geographic Coverage: 36 States and Union Territories
- Regional Coverage: Eastern, North Eastern, Northern, Southern, Western
- Data Grain: One record per State/UT
- File Format: CSV
- File Location:
  data/processed/state_installed_capacity_2026-10.csv

## 2. Column Definitions

| Column | Description | Unit |
|---|---|---|
| state | State or Union Territory name | - |
| region | Electricity region | - |
| report_date | Installed capacity report date | Date |
| source_file | Original regional workbook | - |
| coal_capacity | Installed coal capacity | MW |
| lignite_capacity | Installed lignite capacity | MW |
| gas_capacity | Installed gas capacity | MW |
| diesel_capacity | Installed diesel capacity | MW |
| thermal_total | Total thermal capacity | MW |
| hydro_capacity | Installed hydro capacity | MW |
| res_capacity | Installed renewable energy capacity (RES) | MW |
| nuclear_capacity | Installed nuclear capacity | MW |
| grand_total | Total installed capacity | MW |
| calculated_total | Recalculated total for validation | MW |
| total_difference | Reported total minus calculated total | MW |

## 3. Data Preparation

1. Inspected five regional Excel workbooks.
2. Identified multi-row headers and state-level records.
3. Extracted state/UT total rows.
4. Excluded regional summary rows.
5. Standardised the state and region fields.
6. Corrected the shortened Dadra and Nagar Haveli
   and Daman and Diu total-row label.
7. Converted capacity fields to numeric values.
8. Recalculated grand totals for validation.
9. Exported the processed dataset to CSV.

## 4. Data Quality Results

- Total records: 36
- Unique States/UTs: 36
- Duplicate state names: 0
- Duplicate rows: 0
- Missing values: 0
- Negative capacity values: 0
- Reconciliation differences above 0.02 MW: 0

Small rounding differences of 0.01 MW were observed
for Assam and Rajasthan.

## 5. Important Limitations

- This dataset represents one reporting date.
- It is a snapshot, not a historical time series.
- Installed capacity does not represent actual electricity
  generation or electricity demand.
- Installed capacity does not indicate how much power
  was available at a particular time.
- RES and Hydro are retained as separate source categories.
- The source's category definitions should be checked
  before combining this dataset with other reports.
- Zero values are preserved as reported.

## 6. Intended Analytical Uses

- Compare installed capacity across states.
- Compare capacity across electricity regions.
- Examine the fuel-wise installed capacity mix.
- Identify states with higher renewable capacity.
- Use as supporting information alongside demand,
  generation and power supply datasets.

## 7. Source

Central Electricity Authority / National Power Portal

https://www.npp.gov.in/publishedReports