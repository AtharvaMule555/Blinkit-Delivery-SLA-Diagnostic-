# Blinkit Delivery SLA Diagnostic

A deterministic, simulated four-week SLA diagnostic for Mumbai and Bengaluru. This repository contains the full Part A–D submission: requirements/KPI definition, SQLite database and SQL, CSV exports, Excel statistics workbook, dashboard specification, one-page decision report, and AI validation log.

## Reproduce

Run with Python 3.9+ and `openpyxl` installed:

```bash
python3 generate_data.py
python3 export_data.py
python3 build_workbook.py
```

`generate_data.py` creates the fixed-seed SQLite database. `export_data.py` writes the five Part B CSVs directly from that database, and `build_workbook.py` imports those exact CSVs into the four-sheet Excel workbook. Run the SQL files in order against `blinkit_sla.db` using SQLite 3.25+ (window functions are used in `03_segments.sql`). Do not edit exported CSVs by hand.

## KPI

`SUM(within_sla) * 100.0 / COUNT(delivery_minutes)` where `within_sla=1` for `delivery_minutes <= 10`; cancelled orders are excluded. Overall simulated compliance: **79.01%**.

## Repository map

- `docs/requirements.md` — stakeholders, needs, KPI and decisions
- `generate_data.py`, `export_data.py`, `build_workbook.py`, `blinkit_sla.db`, `verify.sql`, `01_foundations.sql`–`04_trend.sql` — deterministic data generation, exports and SQL
- `cluster_band_cells.csv`, `daily_compliance.csv`, `category_compliance.csv`, `kpi_summary.csv`, `focus_delivery_minutes.csv` — Part B exports
- `blinkit_sla_analysis.xlsx` — Part C workbook
- `docs/dashboard_spec.md`, `docs/one_page_report.md` — Part D outputs
- `ai_log.md` — AI drafting and validation log

All data are simulated for this exercise and do not describe real Blinkit operations.


## Automated artifact build

The `Build and commit assignment artifacts` GitHub Actions workflow regenerates the fixed-seed SQLite database, all five CSV exports and the Excel workbook on pushes to `main`, validates their required row counts, and commits the generated binary files back to this branch.
