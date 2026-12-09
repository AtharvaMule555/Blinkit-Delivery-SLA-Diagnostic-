# Tableau Public Dashboard Specification

Sources: Part B exports `daily_compliance.csv`, `cluster_band_cells.csv`, `category_compliance.csv`, `kpi_summary.csv`. Values are percentages.

## W1 — Daily Trend
- Source: `daily_compliance.csv`; Columns: `order_date` (continuous date); Rows: `compliance_pct`.
- Marks: Line; neutral colour; labels off except annotation callouts. Sort chronological ascending; no filter.
- Point annotation at 2026-10-31: **“Lowest observed day: 72.86% on 2026-10-31.”**
- Area annotation over 2026-10-26 to 2026-11-01: **“Last 7 days: 76.14% compliance; below the first 7 days (80.97%).”**
- Values: first day 2026-10-05 **76.50%**; last day 2026-11-01 **73.91%**; lowest day 2026-10-31 **72.86%**.

## W2 — Cluster-Band Cells
- Source: `cluster_band_cells.csv`; Columns: `compliance_pct`; Rows: `cell_label`.
- Marks: Bar; labels = `compliance_pct` (2 decimals); three bottlenecks one accent colour, others grey. Colour by Boolean highlight calculation for Whitefield - Lunch, Andheri - Evening, Koramangala - Evening.
- Sort ascending by compliance; dashboard `city` filter applies here only.
- Annotations: **“Priority bottleneck — Whitefield - Lunch: 42.63%”**, **“Priority bottleneck — Andheri - Evening: 48.49%”**, **“Priority bottleneck — Koramangala - Evening: 59.54%”**.
- Highlight values: **42.63%**, **48.49%**, **59.54%** respectively.

## W3 — Worst N
- Source: `cluster_band_cells.csv`; Columns: `compliance_pct`; Rows: `cell_label`.
- Marks: Bar; labels = compliance; colour by compliance. Sort ascending.
- Parameter: `Worst N`, integer, current **3**, minimum **3**, maximum **7**, step **1**.
- Filter: Bottom `Worst N` by AVG(`compliance_pct`); do not apply dashboard city filter.
- N=3: Whitefield - Lunch **42.63%**, Andheri - Evening **48.49%**, Koramangala - Evening **59.54%**.
- N=5 adds Powai - Evening **74.26%** and Powai - Lunch **77.87%**.
- Dashboard Filter Action: source W2, run on Select, target W3, clearing selection = Show all values. Selecting Whitefield - Lunch makes W3 show only Whitefield - Lunch **42.63%**.
- City filter cannot reach W1 (date trend), W3 (preserve cross-city lowest-N ranking), W4 (category data) or W5 (overall KPI summary). W3 is driven by its parameter and W2 selection action.

## W4 — Category
- Source: `category_compliance.csv`; Columns: `compliance_pct`; Rows: `category`.
- Marks: Bar; labels = compliance (2 decimals); highlight Fruits & Vegetables, other four grey. Sort ascending; no city filter.
- Annotation: **“Fruits & Vegetables is the weakest category at 62.40%; category-level cause unknown.”**
- Values: Fruits & Vegetables **62.40%**; Household **81.63%**; Snacks & Beverages **83.56%**; Personal Care **84.57%**; Dairy & Bread **84.74%**.

## W5 — Big Numbers
- Source: `kpi_summary.csv`; no Columns or Rows shelves; three separate enlarged Text marks, one per measure; no filter/sort.
- Values: overall **79.01%**; first 7 days **80.97%**; last 7 days **76.14%**.

## Dashboard assembly and interactivity
- Fixed size **1200 × 768**.
- Title: **“Blinkit Delivery SLA Diagnostic | Mumbai & Bengaluru | 05 Oct–01 Nov 2026”**.
- Layout: top W5; middle left W1 and middle right W2; bottom left W3 and bottom right W4.
- Show dashboard `city` filter and apply to W2 only (Apply to Worksheets > Selected Worksheets). Exclude W3 so the cross-city lowest-N list is not reduced by city selection; W1, W4 and W5 also remain unaffected because their source exports do not contain city-level records.
- Click W2 bar to filter W3 on Select; clearing selection shows all values. Selecting Whitefield - Lunch displays one W3 bar at **42.63%**.

## Five-point story
1. **“79.01% overall compliance is below the 80% target.”** Show W5. Annotation: “Overall: 79.01%; target: 80.00%.”
2. **“The final 7 days fell to 76.14%, versus 80.97% in the first 7 days.”** Show W1. Annotation: “Last 7 days are 4.83 percentage points below the first 7 days.”
3. **“Whitefield - Lunch is weakest at 42.63%.”** Show W2. Annotation: “Rank 1 bottleneck; 251 delivered orders.”
4. **“Andheri - Evening is 48.49% and Koramangala - Evening is 59.54%.”** Show W3 at N=3. Annotation: “All three priority cells are below 60%.”
5. **“Fruits & Vegetables compliance is 62.40%, the lowest category.”** Show W4. Annotation: “Category-level cause unknown.”
