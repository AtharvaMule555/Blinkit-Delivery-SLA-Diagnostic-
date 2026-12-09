# Blinkit Delivery SLA Diagnostic

Full Part A–D working repository for the simulated four-week Mumbai/Bengaluru SLA exercise. See [requirements](docs/requirements.md), [dashboard specification](docs/dashboard_spec.md), [one-page report](docs/one_page_report.md), and [AI log](ai_log.md).

## Verified KPI checkpoints
- 6,000 orders: 5,616 delivered and 384 cancelled.
- Delivered-only compliance using `delivery_minutes <= 10`: **79.01%**.
- Strict `< 10` comparison: **57.75%**.
- First 7 days: **80.97%**; last 7 days: **76.14%**.
- Three weakest cells: Whitefield - Lunch **42.63%**; Andheri - Evening **48.49%**; Koramangala - Evening **59.54%**.

## Reproduce
Use Python 3.9+ and SQLite 3.25+. Run `python3 generate_data.py`, then execute the SQL scripts in order against `blinkit_sla.db`. The assignment's data are simulated and do not describe real Blinkit operations.

## Submission status
The Markdown requirements, dashboard specification, report, AI log and SQL query files are committed on `main`. The generated database, five CSV exports and Excel workbook must also be present in the final graded repository; see `answer_key.md` for the exact required files and checkpoints.
