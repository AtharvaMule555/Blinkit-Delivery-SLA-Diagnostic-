# Weekly SLA Diagnostic — decision report

## Headline
Overall compliance is **79.01%**, below the **80% target**; three cluster-hour cells are below 60%.

## Audience and timeline
Regional operations director and Mumbai/Bengaluru operations leads; next weekly review. KPI deadline: 31 March 2027.

## Data source and period
Simulated `orders` in `blinkit_sla.db`, 5 October–1 November 2026: 6,000 orders, comprising 5,616 delivered and 384 cancelled. Cancelled orders are excluded from compliance.

## Decision required
The regional operations director must decide where to review rider/staff allocation and whether to cap promotions in specific weak cluster-hour cells.

## What we found
- Overall compliance is **79.01%** versus the **80% target**. First 7 days: **80.97%**; last 7 days: **76.14%**, down 4.83 percentage points.
- **Whitefield - Lunch: 42.63%** (251 delivered); **Andheri - Evening: 48.49%** (332); **Koramangala - Evening: 59.54%** (304). Each misses the 80% cell target.
- **Thane - Morning: 93.40%** (197), above the 80% target.
- **Fruits & Vegetables: 62.40%**, versus Household at **81.63%**; category-level cause unknown.
- Daily values are noisy (about 200 delivered orders/day). Lowest: **72.86%** on 31 October; 5 October was **76.50%**.

## Evidence
`kpi_summary.csv`; `cluster_band_cells.csv`; `focus_delivery_minutes.csv`; `category_compliance.csv`; `daily_compliance.csv`; `blinkit_sla.db`; `docs/requirements.md`.

## Recommendation
- **Review** capacity and workflow in Whitefield - Lunch first; validate before adding permanent capacity.
- **Assess** evening staffing and dispatch in Andheri and Koramangala before reallocating riders.
- **Cap** new-customer promotions temporarily in Whitefield - Lunch and Andheri - Evening while tests run.
- **Protect** Thane - Morning's current performance as a comparison, not proof of a transferable cause.

## Next steps
- Dark-store managers: validate local conditions by **16 December 2026**.
- Rider-fleet and category/promotion leads: submit targeted capacity and promotion proposals by **18 December 2026**.
- Data/BI team: verify and refresh the weekly scorecard by **21 December 2026**.
- Regional operations director: decide on targeted actions by **23 December 2026**.

## Limitations
All records are simulated. Distance, traffic, weather, picking time, staffing, rider supply and promotion exposure are absent; cause unknown and correlation is not causation. Daily figures are noisy, and four weeks may not represent future demand.
