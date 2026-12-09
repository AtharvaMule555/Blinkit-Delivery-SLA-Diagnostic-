# Answer Key and Submission Checklist

## Part A — Requirements & KPI Definition (15 marks)
- Stakeholders: seven stakeholders, correct power/interest quadrants, official-number owners stated in `docs/requirements.md`.
- Three open-ended rewrites, reasons, playback, four Ask → Need → Build rows and need statement included.
- KPI has all 12 fields. Fixed formula: `SUM(within_sla)*100.0/COUNT(delivery_minutes)`, where `within_sla=1` for `delivery_minutes <= 10`; delivered orders only.
- Starting point **79.01%**. Boundary comparison: **57.75%** under strict `<10`.
- Three dated decision-log entries and four out-of-scope items included.

## Part B — SQL (35 marks)
- Expected database: 13 stores, 17 hour-band rows, 6,000 orders; 5,616 delivered and 384 cancelled.
- Overall compliance: **79.01%** (`<=10`); strict comparison: **57.75%**.
- City: Mumbai **79.89%**, Bengaluru **78.14%**.
- Cluster range: Whitefield **72.63%** to Thane **85.03%**.
- Hour bands: Evening **69.17%** (lowest), Morning **89.92%** (highest).
- Categories with >1,000 delivered orders: Fruits & Vegetables **62.40%**; Snacks & Beverages **83.56%**; Dairy & Bread **84.74%**. Household and Personal Care are excluded by HAVING.
- LEFT JOIN first row: Powai Annex (not yet live), **0** orders.
- All 24 cells qualify. Bottlenecks: Whitefield - Lunch **42.63%**; Andheri - Evening **48.49%**; Koramangala - Evening **59.54%**. Thane - Morning is the best cell at **93.40%**.
- Daily trend: 28 rows; first day **76.50%**, last day **73.91%**, lowest **72.86%** on 2026-10-31. First 7 days **80.97%**, last 7 days **76.14%**.
- Export targets: cells 24 rows; daily 28; category 5; KPI 1; focus minutes 780 (332 Andheri-Evening, 251 Whitefield-Lunch, 197 Thane-Morning).

## Part C — Spreadsheet (20 marks)
- Import the exact focus and cell CSVs unchanged into Focus Minutes and Cells.
- Cell Stats formulas: COUNT, AVERAGE, MEDIAN, MIN, MAX, STDEV, standard error, 1.96 margin, 95% interval, mean-minus-median, empirical probabilities and XLOOKUP reconciliation.
- Checkpoints:
  - Andheri - Evening: n=332, mean ≈11.95, median 11, SD ≈3.71; P(<=10)≈0.4849; P(<10)≈0.3072.
  - Whitefield - Lunch: n=251, mean ≈11.07, median 11, SD ≈1.82; P(<=10)≈0.4263; P(<10)≈0.1713.
  - Thane - Morning: n=197, mean ≈8.17, median 8, SD ≈1.78; P(<=10)≈0.9340; P(<10)≈0.7766.
- Heat table counts: 3 cells below 60%; 8 cells below 80%. All three reconciliation checks = Yes.

## Part D — Dashboard, Report & AI Log (30 marks)
- Five worksheets, shelves, marks, annotations, values, dashboard layout, filter reach and click action are specified in `docs/dashboard_spec.md`.
- W3 N=3: 42.63%, 48.49%, 59.54%; N=5 adds 74.26% and 77.87%. Selecting Whitefield - Lunch filters W3 to that single 42.63% bar.
- Category values: Fruits & Vegetables 62.40%; Household 81.63%; Snacks & Beverages 83.56%; Personal Care 84.57%; Dairy & Bread 84.74%.
- One-page report is under 350 words and includes required headings, evidence, actions, owners/dates and limitations.
- AI log includes Task/Context/Constraints/Format prompt, first-draft issues/fixes and six validation-note fields.

## Required repository files
`docs/requirements.md`, `generate_data.py`, `blinkit_sla.db`, `verify.sql`, `01_foundations.sql`, `02_aggregation_joins.sql`, `03_segments.sql`, `04_trend.sql`, five named CSV exports, `blinkit_sla_analysis.xlsx`, `docs/dashboard_spec.md`, `docs/one_page_report.md`, `ai_log.md`.
