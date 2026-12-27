# Google Ads Platform Facts (verified September 2026)

Use these numbers as ground truth. Do not rely on older knowledge. Where a fact is marked CHANGED RECENTLY, older AI training data is likely wrong about it.

## Responsive Search Ads (the only standard search text ad)
- Up to 15 headlines, 30 characters each. Up to 4 descriptions, 90 characters each. Two display path fields, 15 characters each. Business name 25 characters.
- Minimum to publish is 3 headlines and 2 descriptions. Google shows 2 to 3 headlines and 1 to 2 descriptions per impression.
- Spaces and punctuation count toward the limit. Emoji count as 2 or more characters.
- Pinning. Headlines pin to positions 1, 2, or 3. Descriptions pin to positions 1 or 2. Pinning reduces the combinations Google can test. Pinning every position turns the ad static.
- AI Max exception. If Final URL expansion or URL inclusions are enabled under AI Max, pinned assets are NOT respected when Google picks a more relevant URL.
- Ad Strength (Poor, Average, Good, Excellent) is a diagnostic, not an auction factor. More unique headlines and keyword coverage raise it.

## Keyword match types (2026 behavior, all looser than pre-2021)
- Broad match is the default and matches related queries that share no words with the keyword. Google pairs it with Smart Bidding.
- Phrase match absorbed Broad Match Modifier in February 2021 and now matches the meaning of the keyword, much broader than old phrase.
- Exact match now matches same meaning and intent, including plurals, synonyms, reordering, and implied intent. It is not literal.
- Matching expands more aggressively in accounts with more conversion data. Weekly search terms review is the control.

## Bid strategies (CHANGED RECENTLY)
- Available for Search. Manual CPC, Maximize clicks, Target impression share, Maximize conversions, Maximize conversion value, and the target versions.
- June 2026 relabel. "Maximize conversions with a Target CPA" is now labeled "Target CPA." "Maximize conversion value with a Target ROAS" is now "Target ROAS." Behavior unchanged.
- Enhanced CPC was RETIRED March 31, 2025 (Shopping in October 2023). Never recommend it. Affected campaigns moved to Manual CPC.
- August 17, 2026, Google updated target-based bidding for budget-limited campaigns. A Bid Target Adjustment Tool exists as of July 2026.
- Volume rule of thumb before target-based bidding, roughly 30 or more conversions in 30 days for Target CPA, more for Target ROAS.

## Performance Max controls (CHANGED RECENTLY)
- Campaign-level negative keywords, limit raised from 100 to 10,000 in March 2025, shared negative lists supported since August 2025.
- Brand exclusions (Campaign settings, Brand exclusions) are Google's recommended way to keep branded traffic out of PMax.
- Search themes and audience signals steer it. Search term visibility remains partial (insights report).

## AI Max for Search (CHANGED RECENTLY)
- Out of beta April 2026. It is a setting inside Search campaigns, not a campaign type.
- Two parts. Search term matching (broad plus keywordless matching, ad group level control) and asset optimization (text customization plus Final URL expansion, campaign level control).
- From September 2026, campaigns using Dynamic Search Ads, automatically created assets, or campaign-level broad match are auto-upgraded to AI Max.
- The search terms report now shows "AI Max" as a match type value, with a source column for broad match vs keywordless.
- Google claims about 14 percent more conversions at similar CPA. An independent 250-campaign analysis found a median 13 percent revenue lift WITH a 16 percent CPA increase. Treat vendor numbers as vendor numbers.

## Negative keyword limits
- Account-level negative keyword list, one list, up to 1,000 keywords, applies across Search and Shopping inventory.
- Shared negative lists, up to 20 lists per account, 5,000 keywords per list.
- PMax, up to 10,000 negatives per campaign.

## Campaign types (2026)
Search, Performance Max, Shopping, Demand Gen, Display, Video, App. Standalone Display is being retired into Demand Gen (migration began June 2026). Discovery became Demand Gen in 2023. Video Action campaigns folded into Demand Gen July 2025.

## Quality Score and Ad Rank
- Quality Score is a 1 to 10 keyword-level diagnostic from three parts, expected CTR, ad relevance, landing page experience, each rated Above average, Average, or Below average.
- QS itself is not an auction input. The live quality signals feed Ad Rank. 7 or higher is generally considered good.
- Ad Rank per auction comes from bid, quality signals, Ad Rank thresholds, auction context, and expected asset impact.

## Structure guidance (Google versus practitioners, both true)
- Google pushes consolidation, fewer larger campaigns so Smart Bidding gets more data.
- Practitioners agree but keep guardrails. Always separate brand from non-brand. Separate anything needing its own budget, target, or landing page. Do not split so fine that a campaign falls under roughly 15 conversions per month.
