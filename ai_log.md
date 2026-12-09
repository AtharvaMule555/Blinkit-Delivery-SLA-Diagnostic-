# AI-assisted drafting and validation log

## Exact prompt used (Task / Context / Constraints / Format)

**Task:** Draft the one-page decision report using only the verified figures supplied below.

**Context:** Simulated data, 5 October–1 November 2026. KPI: delivered-only compliance with `delivery_minutes <= 10`. Verified: 6,000 orders; 5,616 delivered; 384 cancelled; overall 79.01%; first 7 days 80.97%; last 7 days 76.14%; Whitefield - Lunch 42.63% (251 delivered); Andheri - Evening 48.49% (332); Koramangala - Evening 59.54% (304); Thane - Morning 93.40% (197); Fruits & Vegetables 62.40%; Household 81.63%; first daily value 76.50%; last 73.91%; lowest 72.86% on 2026-10-31.

**Constraints:** Do not recalculate or invent figures. Do not claim causation. Use “cause unknown” where evidence is absent. Name the benchmark in comparisons. Mention daily noise at roughly 200 delivered orders/day. Keep under 350 words and include all required sections. Use at least three verb-led recommendations tied to cells/categories.

**Format:** Markdown with Headline, Audience and timeline, Data source and period, Decision required, What we found, Evidence, Recommendation, Next steps and Limitations.

## First-draft review and prompt changes
1. An early wording implied insufficient rider capacity caused Whitefield and evening failures. Rider supply/workload fields are absent. Prompt change: prohibit causal claims and require “cause unknown”. Final: recommendations start with validation, not a claim of shortage.
2. “Performance dropped sharply” was vague. Prompt change: require first-seven-day and last-seven-day values and named benchmarks. Final: 80.97% versus 76.14%, a 4.83-point decline.
3. “Improve the worst areas” was not actionable. Prompt change: require verb-led actions naming a cell/cluster/category. Final: recommendations name Whitefield - Lunch, Andheri - Evening, Koramangala - Evening and Fruits & Vegetables.

## Validation note
- **Title:** Blinkit Delivery SLA Diagnostic — AI-assisted report drafting and validation.
- **Sources:** Assignment brief, committed database, Part B SQL/CSV outputs, Part C workbook and assignment checkpoints.
- **AI usage:** AI assistant drafted report structure and prose from verified values; it was not asked to recompute.
- **Manual checks:** Regenerated fixed-seed SQLite data; checked table/status counts; ran overall, segment, daily and category SQL; checked focus-cell counts/statistics; checked export row counts and report values against outputs.
- **Changes made:** Removed unsupported causal language; added comparison baselines; tied recommendations to named cells/categories; added daily-noise and simulation limitations.
- **Analysis limits:** Simulated four-week data; no traffic, distance, weather, picking-time, staffing, rider-supply or promotion-exposure variables. Causes cannot be inferred.
