# Automated Data Cleaning Pipeline

A configurable, 5-layer data pipeline that automates data extraction, profiling, cleaning, and quality reporting — built to reduce the manual effort typically spent before dashboarding and analysis.

## Overview

Data Analysts often spend a significant portion of their time on repetitive extraction and cleaning tasks before they can begin actual analysis. This tool automates that process end-to-end, so analysts can focus their time on insights and dashboarding instead.

Tested on the **IBM HR Analytics Employee Attrition dataset** (1,470 records), the pipeline achieved:
- **99.8% of data cleaned automatically**
- **0.2% flagged for manual review** with exact row/column locations

## Architecture

The pipeline follows a modular, 5-layer design:

| Layer | File | Purpose |
|---|---|---|
| **Ingestion** | `ingestion.py` | Loads data from CSV files (with chunking for large files) or SQL databases |
| **Profiling** | `profiling.py` | Generates a data health report — missing %, duplicates, cardinality |
| **Cleaning** | `cleaning.py` | Removes duplicates, standardizes text/columns, imputes missing values based on configurable rules |
| **Analysis** | `analysis.py` | Produces summary statistics and a correlation matrix |
| **Export** | `export.py` | Outputs the cleaned dataset, a flagged-issues report, and a quality summary — ready for Power BI |

## Key Features

- **Configurable rules** (`config.json`) — adjust missing-value thresholds, outlier sensitivity, and text standardization without touching code
- **Flagging system** — issues the pipeline can't confidently auto-resolve (e.g., statistical outliers) are logged with exact row number, column, and value in `flagged_issues.csv`
- **Accuracy reporting** — every run outputs the % of data cleaned automatically vs. the % requiring manual review
- **Dual data sources** — supports both flat files and SQL database connections via SQLAlchemy
- **Power BI-ready output** — `cleaned_data.csv` is formatted for direct import into Power BI

## Tech Stack

Python · pandas · numpy · SQLAlchemy · matplotlib · seaborn

## Output Files

Running the pipeline generates:
- `cleaned_data.csv` — the cleaned dataset
- `flagged_issues.csv` — issues needing manual review (row, column, issue type, value)
- `accuracy_summary.txt` — % auto-cleaned vs. % needing review
- `quality_report.txt` — before/after row counts and missing-value summary
- `summary_stats.csv` — descriptive statistics
- `correlation_matrix.png` — correlation heatmap of numeric fields

## How to Run

```bash
pip install -r requirements.txt
python main.py
```

Edit `config.json` to adjust cleaning rules, or update the file path / database connection string in `main.py`.

## Why This Project

Built as part of my Data Analyst portfolio to demonstrate not just dashboarding skills, but an understanding of the full data pipeline — from raw, messy data to analysis-ready output. This mirrors real-world workflows where data quality work often precedes any visualization or reporting.

## Author

Ansh Yadav
