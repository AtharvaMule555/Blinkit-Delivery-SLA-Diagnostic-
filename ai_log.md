# AI-assisted drafting and validation log

## Exact prompt used (Task / Context / Constraints / Format)

**Task:** Draft the one-page decision report for a Blinkit delivery SLA diagnostic using only the verified figures supplied below.

**Context:** The assignment dataset is simulated and covers 5 October–1 November 2026. The fixed KPI is delivered-only compliance with `delivery_minutes <= 10`. Verified values: 6,000 orders; 5,616 delivered; 384 cancelled; overall 79.01%; first seven days 80.97%; last seven days 76.14%; Whitefield - Lunch 42.63% (251 delivered); Andheri - Evening 48.49% (332); Koramangala - Evening 59.54% (304); Thane - Morning 93.40% (197); Fruits & Vegetables 62.40%; Household 81.63%; first daily value 76.50%; last daily value 73.91%; lowest daily value 72.86% on 2026-10-31.

**Constraints:** Do not recalculate or invent figures. Do not claim causation. Use the phrase “cause unknown” where the dataset cannot explain a result. Compare values with an explicitly named benchmark. Mention that daily values are noisy at roughly 200 delivered orders per day. Keep the report under 350 words, include every required labelled section, and tie at least three verb-led recommendations to specific cells or categories.

**Format:** Markdown report with the headings Headline, Audience and timeline, Data source and period, Decision required, What we found, Evidence, Recommendation, Next steps, and Limitations.

## First-draft review and prompt changes

1. **Problem:** An early wording implied that insufficient rider capacity caused the Whitefield and evening failures. The dataset has no rider-supply or workload fields, so that was unsupported. **Prompt change:** explicitly prohibit causal claims and require “cause unknown” where evidence is absent. **Final change:** recommendations now begin with validation/review and state that cause is unknown rather than presenting rider shortage as fact.
2. **Problem:** “Performance dropped sharply” was vague and did not identify the comparison baseline. **Prompt change:** require the first-seven-day and last-seven-day values and name the benchmark in every comparison. **Final change:** report states 80.97% in the first 7 days versus 76.14% in the last 7 days, a 4.83 percentage-point decline.
3. **Problem:** A draft recommendation to “improve the worst areas” was not operationally specific. **Prompt change:** require each action to start with a verb and name a cell, cluster or category. **Final change:** actions name Whitefield - Lunch, Andheri - Evening, Koramangala - Evening and Fruits & Vegetables.

## Validation note

- **Title:** Blinkit Delivery SLA Diagnostic — AI-assisted report drafting and validation.
- **Sources:** Assignment brief; fixed-seed `blinkit_sla.db`; Part B SQL outputs and five CSV exports; Part C workbook; assignment acceptance checkpoints.
- **AI usage:** Used an AI chat assistant to structure and draft the report from verified figures; AI was not asked to recompute the dataset.
- **Manual checks actually performed:** Re-ran the exact fixed-seed generator and confirmed 13 stores, 17 hour bands, 6,000 orders (5,616 delivered; 384 cancelled), 79.01% overall compliance and 57.75% under the strict `< 10` alternative. Checked city, cluster, hour-band and category SQL; confirmed 24 cluster-hour cells, 28 daily rows, 5 category rows, 1 KPI row and 780 focus-order rows. Confirmed first/last/lowest daily values (76.50%, 73.91%, 72.86% on 2026-10-31), focus-cell sample sizes (332, 251, 197), medians (11, 11, 8), standard deviations (3.71, 1.82, 1.78), and empirical probabilities against the Part B cell values. Rebuilt the four-sheet workbook from the committed CSVs; checked formula ranges, XLOOKUP reconciliation formula and heat-table counts (3 cells below 60%; 8 below 80%).
- **Changes made:** Removed unsupported causal language; added explicit comparison baselines; tied recommendations to named cells/categories; added daily-noise and simulation limitations.
- **Analysis limits:** Simulated four-week data only; no traffic, distance, weather, picking-time, staffing, rider-supply or promotion-exposure variables. Causes cannot be inferred.
