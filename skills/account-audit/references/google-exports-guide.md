# Reading Google Ads Exports (verified September 2026)

## The Search Terms report
- Location in the UI. Campaigns, then Insights and reports, then Search terms.
- Core columns. "Search term" (the real user query) and "Match type" with these exact values, Exact match, Exact match (close variant), Phrase match, Phrase match (close variant), Broad match. AI Max traffic shows "AI Max" as a match type value with a source column.
- The "Keyword" column exists but is off by default (Columns, Attributes, Keyword). An Added/Excluded status column marks terms already added as keywords or excluded as negatives.
- Standard metric columns as downloaded. Impr., Clicks, Cost, Conv., Cost / conv., Conv. rate, CTR, Avg. CPC, plus Campaign and Ad group.
- Privacy threshold. Since September 2020 the report only includes terms searched by a significant number of users. Everything else rolls into an "Other search terms" row. You can never see every query. If "Other search terms" carries a large share of cost, note it, that spend cannot be mined term by term.

## General performance exports
- Campaign, ad group, keyword, and ad reports download as CSV from the Download button and reflect the columns and date range on screen.
- Conv. counts the conversion actions set as primary. GA4 key events imported to Google Ads become "conversions" there. Google Ads and GA4 numbers will never match exactly because attribution differs. That is normal, not broken.
- Google Ads Editor moves accounts in and out via CSV if a bulk view is needed.

## Sanity checks before analyzing any export
1. Confirm the date range and whether it compares against a prior period.
2. Confirm whether Cost includes all campaigns or a filtered set.
3. Check for a currency mismatch if numbers look off by 100x.
4. If conversions look inflated, check whether a pageview or secondary action is counted as primary.
