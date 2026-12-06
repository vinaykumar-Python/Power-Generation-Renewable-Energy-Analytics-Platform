# GridPulse data workflow

1. **Source intake:** collect published Excel and PDF files in `data/raw/`.
2. **Inspection and conversion:** inspect layouts and convert source tables where required; keep converted workbooks in `data/converted/`.
3. **Extraction:** use the numbered Python scripts and Pandas to extract state, source, and CPSU plant records.
4. **Quality checks:** validate row structures, totals, missing values, and state-name consistency.
5. **Storage:** load the validated renewable-generation datasets into SQLite using `scripts/46_build_gridpulse_database.py`.
6. **Analysis:** execute SQL rankings and comparisons using `scripts/47_run_renewable_sql_analysis.py`.
7. **Reporting:** export four Power BI datasets using `scripts/48_prepare_powerbi_datasets.py` and use them in `powerbi/aa.pbix`.

## Current integrated database

- `dim_state`
- `state_name_aliases`
- `fact_state_renewable`
- `fact_source_renewable`
- `fact_cpsu_renewable`

Capacity, energy supply, peak demand, and gas-generation data are present as supporting processed datasets, but are not listed as integrated tables in the current database schema.
