# GridPulse Intelligence

**Power Generation & Renewable Energy Analytics | Python · SQL · SQLite · Power BI**

GridPulse turns published Indian power-sector workbooks and reports into structured datasets for analysis. The current Power BI deliverable focuses on renewable generation by state, region, source, and CPSU plant.

## Business problem

Power-sector information is published across multiple files and table layouts. Comparing generation across states, regions, renewable sources, and plant operators requires consistent extraction, cleaning, validation, and analysis.

## What the project does

- Inspects and inventories source files, including Excel workbooks and PDF reports.
- Extracts and standardizes state-wise, source-wise, and CPSU plant-level renewable generation.
- Builds supporting datasets for installed capacity, energy supply, peak demand, and gas generation.
- Validates extracted records and reconciles state names against a shared state dimension.
- Loads validated renewable datasets into SQLite for SQL-based analysis.
- Exports curated CSVs for the Power BI report.

## Data coverage in the current build

The renewable-generation reporting build is for **October 2026**. The packaged database contains:

| Table | Rows | Purpose |
|---|---:|---|
| `dim_state` | 36 | Standardized state/region dimension |
| `state_name_aliases` | 38 | State-name mapping / aliases |
| `fact_state_renewable` | 36 | State-level renewable generation |
| `fact_source_renewable` | 252 | State/source renewable generation |
| `fact_cpsu_renewable` | 124 | CPSU plant-level renewable generation |

Power BI exports currently include 36 state records, 5 regional records, 7 source-comparison records, and 124 plant records. These are row counts, not counts of unique companies or plants.

## Workflow

```mermaid
flowchart LR
    A[Government source files] --> B[Inventory and inspection]
    B --> C[Python / Pandas extraction]
    C --> D[Cleaning and validation]
    D --> E[Processed CSV datasets]
    E --> F[SQLite database]
    F --> G[SQL analysis]
    G --> H[Power BI export CSVs]
    H --> I[Interactive Power BI report]
```


## Power BI Dashboard Preview

### 1. Executive Overview
![Executive Overview](docs/screenshots/01_executive_overview.png)

### 2. State-wise Generation Analysis
![State Analysis](docs/screenshots/02_state_analysis.png)

### 3. Renewable Source Analysis
![Source Analysis](docs/screenshots/03_source_analysis.png)

### 4. Regional Performance
![Regional Analysis](docs/screenshots/04_regional_analysis.png)

### 5. CPSU Plant Analysis
![Plant Analysis](docs/screenshots/05_plant_analysis.png)


## Technology stack

- **Python:** extraction, transformation, validation, and export scripts
- **Pandas:** tabular processing and data-quality checks
- **SQLite:** relational storage and analytical queries
- **SQL:** joins, aggregations, rankings, and year-over-year comparisons
- **Power BI:** interactive reporting and visual analysis
- **Excel / PDF:** source-data formats

## Repository structure

```text
GridPulse-Intelligence/
├── data/
│   ├── raw/          # Original source files
│   ├── converted/    # Converted workbooks
│   ├── staging/      # Intermediate workspace
│   ├── processed/    # Cleaned and validated datasets
│   └── final/        # SQLite database
├── scripts/          # Numbered inspection, build, and validation scripts
├── sql/              # SQL analysis assets
├── powerbi/
│   ├── data/         # Power BI-ready CSV exports
│   └── aa.pbix       # Power BI report
├── docs/             # Dataset data dictionaries
├── reports/          # Dataset inventory output
└── tests/            # Test workspace
```

## Run the core renewable workflow

Run commands from the repository root. The numbered scripts use project-relative paths.

```bash
python -m venv .venv
```

Activate the environment, then install dependencies:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Run the renewable build, validation, database, SQL-analysis, and Power BI export steps:

```bash
python scripts/29_build_renewable_state_dataset.py
python scripts/30_validate_renewable_state_dataset.py
python scripts/32_build_renewable_source_dataset.py
python scripts/33_validate_renewable_source_dataset.py
python scripts/39_build_cpsu_plant_dataset.py
python scripts/41_validate_cpsu_plant_dataset.py
python scripts/44_build_state_dimension.py
python scripts/45_validate_renewable_integration.py
python scripts/46_build_gridpulse_database.py
python scripts/47_run_renewable_sql_analysis.py
python scripts/48_prepare_powerbi_datasets.py
```

The scripts expect the source workbook in `data/converted/` and write processed outputs under `data/processed/`, the database under `data/final/`, and report exports under `powerbi/data/`.

Open `powerbi/aa.pbix` in Power BI Desktop to view the report. If the report file has been renamed locally, use its current filename.

## Example analytical questions

- Which states recorded the highest renewable generation in October 2026?
- How did generation by renewable source change compared with October 2025?
- How does renewable generation vary across regions?
- Which CPSU companies and plants contribute to the reported generation?

## Important scope note

The repository includes additional supporting datasets for capacity, energy supply, peak demand, and gas generation. The current SQLite schema and Power BI exports are centered on renewable-generation analysis. Do not interpret the presence of a source file as proof that it is integrated into the current dashboard model.

## Data and interpretation

The data is based on the source files stored in `data/raw/` and the converted workbooks in `data/converted/`. Check the relevant data dictionary in `docs/` for field definitions and units. Generation values labeled `MU` should be interpreted using the source publication's definitions.

## Next improvements

- Add Power BI page screenshots to this README.
- Add automated tests for key transformations and database constraints.
- Add a single orchestration entry point for the numbered scripts.
- Record source URLs, publication dates, and refresh dates for each input file.
- Extend the integrated model only after the supporting datasets pass validation.
