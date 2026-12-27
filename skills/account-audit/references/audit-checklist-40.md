# The AdSkills 40-Point Audit Checklist

Grade each point Pass, Flag, or Fail, with one line of evidence. Five points per category, eight categories. Dollar estimation guides sit at the end of each category.

## A. Conversion tracking (points 1 to 5)
1. One primary conversion exists per real business outcome, and the user can name it.
2. The primary conversion is a real outcome, not a pageview, scroll, or click counted as a conversion.
3. No double counting, the same action is not primary in both a native tag and a GA4 import.
4. Tracking was TESTED, a known test conversion recorded exactly once, within the last 90 days.
5. Enhanced conversions on for lead gen collecting emails, and Consent Mode v2 in place if EEA, UK, or Swiss traffic matters.
Dollar guide, tracking failures rarely get a dollar number, they get the grade cap. If tracking fails, the account grade caps at C and the report says every downstream number is untrustworthy until fixed.

## B. Account and campaign structure (points 6 to 10)
6. Brand and non-brand keywords live in separate campaigns.
7. Search campaigns are not opted into the Display Network, and the Search partners choice was deliberate.
8. Each campaign maps to a distinct budget, goal, or geography, no arbitrary splits.
9. No campaign is starved below the data floor, roughly 15 conversions a month, without a stated reason.
10. Naming is readable, a stranger could tell what each campaign does.
Dollar guide, for mixed brand accounts, estimate the non-brand truth by removing brand rows and recomputing CPA, the difference in decision quality is the cost, describe it, impact level not dollars.

## C. Keywords and match types (points 11 to 15)
11. Match types are a deliberate strategy for 2026 behavior, broad only where Smart Bidding plus data plus weekly review exist.
12. No duplicate keywords compete across ad groups or campaigns at the same match type.
13. Low Quality Score keywords (4 or under) reviewed, kept only with a reason, QS 7 or higher treated as healthy.
14. Ad groups are tight themes, one honest ad could serve every keyword in the group.
15. Zero-impression keyword bloat cleaned in the last quarter.
Dollar guide, sum spend on QS 4-or-under keywords with CPA over target, that spend is the reprice-or-remove pool.

## D. Search terms and negatives (points 16 to 20)
16. The search terms report was reviewed in the last 30 days, evidence, recent negatives exist.
17. An account-level negative list exists and is applied.
18. Universal junk is blocked, jobs, free, DIY where they do not apply.
19. No negative conflicts, nothing blocks a converting query.
20. Where PMax runs, brand exclusions are set and PMax negatives are used.
Dollar guide, run the Search Terms Miner math, waste equals cost of irrelevant terms plus performance-threshold terms (10 or more clicks and zero conversions, or cost at or over 1x target CPA and zero conversions). This is usually the biggest single dollar figure in the audit.

## E. Ads and assets (points 21 to 25)
21. Every active ad group has at least one RSA with at least 8 headlines and 3 descriptions, 15 and 4 is the standard.
22. Ad copy mirrors its ad group's keywords, relevance is visible.
23. Sitelinks, callouts, and structured snippets exist at minimum.
24. Landing pages match the ad promise and the user confirms they load fast on mobile.
25. Pinning is rare and justified, and if AI Max URL expansion is on, the user knows pinning is not respected there.
Dollar guide, thin ads suppress eligibility and CTR, estimate with the CTR gap, ad groups with CTR under half the account median times their impression volume times median CPC, label it an opportunity estimate.

## F. Bidding and budget (points 26 to 30)
26. The bid strategy matches conversion volume, target-based strategies only with roughly 30 or more conversions in 30 days.
27. No stale bidding assumptions, nothing references Enhanced CPC (retired March 2025), labels match the June 2026 names.
28. Budget-limited campaigns are identified, and limited WINNERS (CPA at or under target) are flagged for budget, not ignored.
29. Targets are not strangling delivery, if impressions collapsed after a target change, the target is too aggressive.
30. Spend concentrates where conversions are, the top spending fifth of keywords or ads should hold most conversions, big spenders with zero conversions are flagged.
Dollar guide, budget-limited winners, lost conversions roughly equal current conversions times lost impression share due to budget divided by current impression share, times CPA for cost context, label as growth left on the table. Concentration failures, sum spend of the top spenders with zero conversions.

## G. Meta account health (points 31 to 35), skip with a note if no Meta account
31. Pixel and Conversions API both fire with deduplication on event_id, Event Match Quality is not poor.
32. Attribution is understood post January 2026, 7-day click, 1-day engage, 1-day view maximum, and any early-2026 conversion drop was checked against the window change before blaming the account.
33. Creative fatigue check, using the current window versus the previous same-length window per ad, flag any ad whose CTR fell 20 percent or more OR whose frequency is 3.5 or higher, skip ads with zero impressions in both windows, and if previous CTR is zero report the change as zero rather than dividing by zero. Default lookback 7 days.
34. Advantage+ settings were chosen deliberately, and the objective matches the business outcome.
35. Special ad category exposure screened, housing, employment, credit and financial, politics, declared where required.
Dollar guide, fatigue, sum current-window spend on flagged ads, that is the rotate-or-refresh pool.

## H. Measurement and reporting (points 36 to 40)
36. A period-over-period table exists or is produced by this audit, and someone looks at it on a schedule.
37. Benchmarks are used as context with caveats, not as targets.
38. One source of truth is agreed, the user knows platform conversions and GA4 key events differ by design.
39. Wasted spend is quantified monthly, not just felt.
40. Every review ends with logged next actions, the last review's actions can be produced.
Dollar guide, none, these points protect the other 35.

## Grading and the letter
Letter grade from the pass rate across gradable points, 90 percent and up A, 80 B, 70 C, 60 D, below F. Hard rule, any Fail in category A caps the grade at C and leads the report.
