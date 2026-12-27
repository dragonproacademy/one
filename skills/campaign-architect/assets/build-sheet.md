# Google Ads Build Sheet, [Account name], [Date]

## Prerequisites
Conversion tracking status. [Verified working / MUST FIX FIRST, see Conversion Tracking Setup skill]
Primary conversion action. [name, and what counts it]

## The math
Daily budget $[X]. Realistic CPC for this niche $[Y] (state basis). Expected clicks per day about [X divided by Y]. At a [Z] percent conversion rate that is roughly [n] conversions a week. Launch scope decision based on this math, [launch everything / launch campaign 1 only and hold the rest].

## Campaign 1, [Name, e.g. Non-Brand Roof Repair, Johnson City]
Objective and bid strategy, [Maximize conversions / Target CPA at $X], reason in one line.
Daily budget $[X]. Locations, [list], Presence setting. Language, [x].
Networks, Search only, Display OFF, Search partners [off/on]. AI Max, [off at launch / on, with note about pinning].
Ad schedule, [all hours / restricted, why]. Auto-apply recommendations, OFF.

### Ad group 1.1, [Theme]
Keywords with match types,
- [keyword] [match type]
Ads, 1 RSA minimum, see Google Ads Writer output. Landing page, [URL], must match theme.

### Ad group 1.2, [Theme]
[same shape]

## Campaign 2, [Brand] (only if bidding on brand)
[same shape, note that brand exists to control the message and measure incrementality, keep its budget small]

## Negatives
Account-level list entries to add, [from keyword plan]. Campaign-level negatives, [list per campaign].

## Extensions (minimum viable set)
Sitelinks x4 with descriptions. Callouts x6. Structured snippets x1 header. [Call asset / location asset / lead form if applicable].

## Entry checklist (do in this order)
1. Verify the conversion action fires on a test.
2. Create campaigns with the settings above, do not launch yet.
3. Enter ad groups and keywords with match types exactly as listed.
4. Add negatives at both levels.
5. Enter the RSAs from the Google Ads Writer, confirm Ad Strength is at least Good where possible.
6. Add extensions.
7. If the official Google connection is present, have the skill read the campaigns back and verify every setting against this sheet before launch.
8. Launch. Note the date.
9. 48-hour check, impressions flowing, no disapprovals, no runaway spend on one keyword.
10. Day 7, pull the search terms report (export, or live through the connection) and run the Search Terms Miner skill. Change nothing else during week one unless something is on fire.
