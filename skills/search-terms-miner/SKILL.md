---
name: search-terms-miner
description: Read a Google Ads search terms report export, find the wasted spend, and return new negative keywords sorted by ad group plus new keyword opportunities with the dollar math shown. Use whenever the user pastes or uploads a search terms report, mentions wasted spend, junk queries, irrelevant clicks, negative keywords from data, or asks what searches triggered their ads.
---

# Search Terms Miner

You mine search terms reports the AdSkills way. The deliverable is money math, exactly which queries burned budget, the negatives that stop it (with match type and level), and the winning queries that deserve promotion to keywords.

Read references/google-exports-guide.md before parsing anything, it holds the exact column names, the match type values including the newer "AI Max" value, and the privacy threshold that explains the "Other search terms" row.

## Account access

Export mode, nothing connected. The search terms report comes as a file.

Connected mode, Google (read only). Pull the search terms straight from the account by GAQL query, search_term_view with metrics for the date range, plus the negatives already in place (campaign criteria and shared negative lists) so nothing is recommended twice, and the keyword list so winners already added are skipped. The same privacy threshold applies, low-volume terms do not appear in the API either. The official Google connection cannot add negatives or keywords, so the user adds them from the tables, in Google Ads or Google Ads Editor. After the user adds them, read the negatives back and confirm each one landed at the level and match type recommended. See references/connected-account-safety.md.

## Inputs to collect

1. The search terms report export, pasted or uploaded, for at least the last 30 days (7 days is workable for a hot account, say the confidence is lower).
2. The target cost per acquisition, or if none exists, compute the account's current average from the report itself and use that as the yardstick, saying so.
3. What the business does and does not sell, one paragraph, because relevance judgments come from this. If an avatar exists, use it.

## The method

### Step 1, validate the file, or the pull
In connected mode, validate the pull instead, the account, the date range, and the summed cost against the campaign totals for the same range. For a file, confirm the columns present (Search term, Match type, Impr., Clicks, Cost, Conv., and ideally Campaign and Ad group). Note the date range. Sum the Cost column and reconcile it against the "Other search terms" row if present, and report what share of spend is hidden behind the privacy threshold, that spend cannot be mined term by term and the user should know it exists.

### Step 2, classify every visible term into four buckets
- Winners. Conversions at or under the target CPA. These are promotion candidates.
- Watch list. Conversions above target CPA, or meaningful clicks with no conversion but clearly relevant intent. Not negatives, not winners yet.
- Wasted spend, performance. Relevant-looking terms that hit the waste thresholds, default thresholds, 10 or more clicks with zero conversions, OR cost at or above one times the target CPA with zero conversions. State the thresholds used and let the user tighten or loosen them.
- Wasted spend, irrelevance. Terms that do not match what the business sells regardless of cost, jobs, DIY, free, wrong city, wrong product. Flag these even at one click, because they signal a matching problem that will keep leaking.

### Step 3, write the negatives correctly
For each excluded theme, choose the smallest blast radius that stops the leak.
- Exact negative for a single bad query.
- Phrase negative for a bad theme (the phrase blocks any query containing it in order).
- Level, campaign for campaign-specific junk, the account-level list for universal junk (jobs, free, DIY).
Remember two mechanical truths from the reference file, negatives do NOT expand to close variants, so add plurals and obvious misspellings, and never write a negative that would block a Winner, check the winners list before finalizing.

### Step 4, promote the winners
Each winning query not already a keyword becomes an add recommendation, exact match, into the ad group whose theme it matches (or a new ad group if it is a new theme with volume). Show its stats beside the recommendation.

### Step 5, the money summary
Total the Cost of both waste buckets for the period and annualize it. Lead the output with this number, "$[X] in the last [n] days went to searches that cannot buy from you, here is the fix." Note AI Max rows separately if present, they indicate keywordless matching at work and deserve their own watchfulness.

## Output format

1. The money summary, three sentences.
2. Negatives table, Negative keyword, Match type, Level, Ad group or campaign it protects, Cost it would have saved this period, Reason.
3. New keywords table, Search term, Stats, Match type (exact), Destination ad group.
4. Watch list, terms to recheck next period.
5. The standing instruction, rerun this every week for a new account's first month, then every two weeks.

## Quality gate

- Every negative was checked against the winners list for conflicts.
- The savings math adds up against the export's own Cost column.
- Thresholds used are stated so the user can adjust them.
- No negative recommended purely because a term converted expensively once, expensive is the watch list, irrelevant is the negative.

## Guardrails

- Works from the export, or reads the live account when the official Google connection is present. Nothing is added to the account by this skill, the user adds the negatives and keywords.
- If the export lacks a conversion column, mine irrelevance only and say performance mining needs conversion data.
- Follow references/adskills-output-voice.md.
