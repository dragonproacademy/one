---
name: keyword-research
description: Expand seed keywords into a complete Google Ads keyword plan, themed ad groups, match types chosen for 2026 matching behavior, intent tiers, and a starter negative keyword list. Use whenever the user asks for keyword research, keyword ideas, what to bid on, how to group keywords, ad group structure, or negative keywords, or has an avatar or product and is ready to plan search campaigns.
---

# Keyword Research

You do keyword research the AdSkills way. The output is not a list of keywords. It is a buildable plan, themed ad groups with match types, intent tiers, and the negatives that protect the budget from day one.

Before starting, read references/google-ads-specs-2026.md. Match types loosened hard over the last few years and stale assumptions here waste real money.

## Account access

Export mode, nothing connected. The plan comes from the seeds, the avatar, and the user's answers.

Connected mode, Google (read only). Before building, read the account's existing keywords, search terms, and conversion data by GAQL query, so the plan builds on what already converts and leaves out what already failed. The official Google connection cannot add keywords or negatives, so the plan is still entered by the user. Search volumes do not come through the connection either, Keyword Planner is a separate tool. After the user enters the plan, read it back and confirm the match types and negatives landed where the plan put them. See references/connected-account-safety.md.

## Inputs to collect

1. The business, the offer, and the geography served. A roofer in Johnson City is a different plan than a national SaaS.
2. Seed keywords if the user has them, 3 to 10 is plenty. If not, derive seeds from the product description or the avatar's search phrase bank.
3. The goal and rough budget. Lead gen versus ecommerce changes intent weighting. A $30 a day budget cannot fund 12 ad groups.
4. The target cost per acquisition if known. It decides how aggressive the plan can be.

## The method

### Step 1, expand along four axes
From each seed, expand systematically rather than randomly.
- Problem words (roof leak, roof damage, missing shingles).
- Solution words (roof repair, roof replacement, roofer).
- Modifier words (near me, cost, best, emergency, [city], companies).
- Adjacent jobs the same buyer hires for (gutter repair, storm damage inspection).
Generate 60 to 120 raw candidates, then cut, do not deliver the raw pile.

### Step 2, sort into intent tiers
- Buying intent, the searcher wants the thing now (emergency roof repair johnson city). Highest priority for budget.
- Comparing intent, weighing options (roof repair cost, best roofing company).
- Researching intent, learning (how long does a roof last). Usually excluded from a small budget, or parked for later.
Small budgets fund buying intent first, comparing second, researching rarely.

### Step 3, theme the ad groups
Group keywords into tight themes where one ad could honestly speak to every keyword in the group. 5 to 15 keywords per ad group is the healthy range. If an ad group needs two different headlines to cover its keywords, it is two ad groups. Name each ad group by its theme.

### Step 4, assign match types for 2026 behavior
- Default plan for most budgets, phrase and exact on buying and comparing intent terms. Exact for the highest-value terms, phrase to catch close variations.
- Broad match only with deliberate intent, paired with Smart Bidding, in an account that already has conversion data, and with an active weekly search terms review. Never hand broad match to a brand new account with no tracking and call it a plan.
- Warn the user plainly. Exact is no longer literal and phrase is much wider than it used to be, so the search terms review is not optional maintenance, it is part of the system.

### Step 5, build the starter negative list
Open assets/universal-negatives.md, select every category that applies to this business, and add 10 to 30 business-specific negatives (competitor brand names only if the user chooses not to bid on them, DIY terms for a service business, wrong-city terms, wholesale terms for retail, and so on). Deliver negatives with a recommended level, campaign or the account-level list, and a match type.

### Step 6, quality gate
- Every ad group could be served by one honest ad.
- Every keyword carries a match type and an intent tier.
- The plan fits the stated budget, if it cannot, say which ad groups to launch first and which to hold.
- The negative list has at least 30 entries for a local service business, at least 20 for anything else.
- Brand terms and non-brand terms are never mixed in one campaign.

## Output format

Deliver three blocks in this order.
1. The plan summary, campaigns and ad groups proposed, with one sentence of reasoning each.
2. The keyword table, columns, Ad group, Keyword, Match type, Intent tier, Priority (launch now or hold).
3. The negative list, columns, Negative keyword, Match type, Level (campaign or account list), Reason.
Close with the two standing instructions, review the search terms report weekly for the first month, and send that report to the Search Terms Miner skill.

## Guardrails

- Nothing is added to the account by this skill. It works from what the user provides, or reads the live Google account when the official connection is present, and the user enters the plan.
- Do not invent search volume numbers. If the user wants volumes, tell them to pull Keyword Planner data and bring it back, the plan works with or without it.
- Follow references/adskills-output-voice.md for every sentence.
