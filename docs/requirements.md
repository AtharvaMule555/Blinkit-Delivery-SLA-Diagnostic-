# Requirements & KPI Definition — Blinkit Delivery SLA Diagnostic

## 1. Stakeholder grid

| Stakeholder | Interest | Influence | Quadrant | Action |
|---|---|---|---|---|
| Regional operations director | Cares a lot | Can approve/block work | Manage Closely | Agree KPI, review weekly exceptions and own decisions. |
| Dark-store cluster managers | Cares a lot | Can change local shift deployment | Manage Closely | Validate context and implement cluster-hour actions. |
| Rider-fleet lead | Cares a lot | Can change rider allocation | Manage Closely | Assess capacity and reallocate only where evidence supports it. |
| Data/BI team | Cares a lot | Can change data definitions and reporting | Manage Closely | Maintain source-of-record timestamps and validate extracts. |
| Finance partner | Cares less day-to-day | Can approve/block incremental spend | Keep Satisfied | Review cost/benefit before additional spend. |
| Category/promotion lead | Cares a lot | Can change promotions | Manage Closely | Coordinate promotion caps in weak cells. |
| Customer support lead | Cares less | Cannot change this diagnostic or staffing decision | Monitor | Share complaint themes as context, not as KPI denominator. |

**Official-number owners:** Data/BI owns source delivery timestamps and the reproducible compliance extract; the regional operations director owns the official operational KPI and target. KPI must reconcile to the `orders` table and delivered-only denominator.

## 2. Questions and playback

| Poor question | Open-ended rewrite | Why original was poor |
|---|---|---|
| Do you want a bar chart or a line chart? | Which operational comparisons do you need at each weekly review, and what makes a pattern actionable? | Asks for chart preference before understanding the decision. |
| Should it be real-time? | How quickly must a change become visible for you to act, and how often can the team act? | Assumes refresh speed is the need; weekly is sufficient. |
| Do you need every late order listed? | Which combinations of cluster, hour and order type explain the largest gaps, and what detail supports a decision? | Jumps to a data dump rather than the useful diagnostic level. |

**Playback:** You initially asked for a real-time dashboard listing every late order. The decision you need is whether to add riders or staff to a particular cluster during particular hours, or hold back new-customer promotions there. Weekly review is sufficient; success means at least 80% of delivered orders meet the 10-minute promise in every cluster and hour band. I will define the KPI, build a reproducible four-week dataset, identify weak cluster-hour cells and category patterns, quantify the focus cells, and specify a weekly dashboard and action report.

## 3. Ask → Need → Build

| Asked | Need | Build |
|---|---|---|
| Real-time dashboard | Know which cluster-hour cells need action at weekly review | Weekly compliance views by cluster and hour band |
| Every late order | Identify repeatable bottlenecks, not an unprioritised list | Ranked cell table with delivered counts and compliance |
| Add riders everywhere | Allocate resources selectively | City/cluster/band/category segmentation and focus-cell statistics |
| One city-wide average | Check whether every cluster and hour band reaches target | 80% benchmark plus trend and exception views |

**Need statement:** The regional operations director needs to identify and prioritise underperforming dark-store cluster-hour cells at each weekly review so that rider/staff capacity and promotions can be adjusted selectively and at least 80% of delivered orders meet the 10-minute promise in every cell.

## 4. KPI definition

| Field | Definition |
|---|---|
| Name | Sub-10-Minute Compliance |
| Definition | Percentage of delivered orders completed in 10 minutes or less. |
| Question answered | What share of delivered orders met the promise, overall and by segment? |
| Formula | `SUM(within_sla) * 100.0 / COUNT(delivery_minutes)`, where `within_sla=1` when `delivery_minutes <= 10`; only delivered orders with non-NULL delivery time are in the denominator. |
| Counted on | Delivered orders only; cancelled orders excluded. |
| Date used | `order_date` |
| Cut by | City, cluster, hour band, category and cluster-hour cell |
| Target | At least 80% in every cluster and every hour band |
| Deadline | End of next quarter: 2027-03-31 |
| Starting point | **79.01%** overall |
| Owner | Regional operations director |
| Source | `orders` in `blinkit_sla.db`; joined to `dark_stores` and `hour_bands` |

**Boundary note:** `delivery_minutes <= 10` counts exactly 10 minutes as on time. Overall compliance is **79.01%** under this rule. Strict `< 10` gives **57.75%**. The 21.26-point difference makes the boundary material; the fixed assignment definition is `<= 10`.

## 5. Decision log

| Date | Decision | Roles agreeing | Why it matters |
|---|---|---|---|
| 2026-12-09 | Fix on-time as `delivery_minutes <= 10`; exclude cancelled orders. | Regional operations director, Data/BI analyst | Makes KPI reproducible and prevents denominator mismatch. |
| 2026-12-09 | Use weekly cluster-hour diagnosis, not real-time alerts. | Director, dark-store managers, rider-fleet lead | Matches review cadence and actionability. |
| 2026-12-09 | Treat data as simulated; make no causal claims. | Data/BI analyst, director | Prevents descriptive patterns being overstated. |

## 6. Out of scope

- Real-time refresh and every-order alerting: weekly action is sufficient.
- Live rider routing or automated workforce optimisation: this is diagnostic decision support.
- Causal attribution: distance, traffic, weather, picking time, rider supply and workload are absent.
- Customer-level profiling: no customer attributes are needed for this KPI.
