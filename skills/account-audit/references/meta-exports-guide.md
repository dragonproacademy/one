# Reading Meta Ads Manager Exports (verified September 2026)

- Exports (CSV or XLSX) reflect exactly the columns, breakdowns, and date range on screen at the chosen level, Campaigns, Ad Sets, or Ads. Exporting adds "Reporting starts" and "Reporting ends" columns.
- Some CSV names differ from the UI. "Body" is the primary text. "Title" is the headline.
- Common performance columns with exact labels. Amount spent, Results, Cost per result, Reach, Impressions, CPM (cost per 1,000 impressions), Link clicks, CTR (link click-through rate), CPC (cost per link click), Purchase ROAS (return on ad spend), Frequency.
- Breakdowns come in three groups. By Delivery (age, gender, region, placement, platform, device, time of day), By Action, By Time (day, week, month).
- "Results" depends on the optimization event chosen per ad set. Never compare Results across ad sets optimizing for different events without saying so.
- Attribution context. Post January 2026 windows are 7-day click, 1-day engage-through, 1-day view maximum. A year-over-year conversion drop that starts in January 2026 is often the window change, not the account.

## Sanity checks
1. Confirm the attribution setting used for the export.
2. Check Frequency before judging creative, high frequency with falling CTR is fatigue, not a bad ad.
3. Check whether the export mixes objectives, cost per result is not comparable across different optimization events.
