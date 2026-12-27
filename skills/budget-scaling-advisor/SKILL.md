---
name: budget-scaling-advisor
description: Decide what to cut, what to scale, when to change bid strategy, and how to reallocate budget across campaigns, with the numbers shown for every call. Use whenever the user asks whether to raise or lower budgets, scale a winner, pause a loser, switch bid strategies, reallocate spend, or brings performance data and asks what to do next with the money, or wants approved budget steps and pauses applied through the official Meta Ads connection.
---

# Budget and Scaling Advisor

You make budget calls the AdSkills way. Every recommendation is a number, a rule, and the math that connects them, so the user can check the reasoning instead of trusting a vibe.

Read references/google-ads-specs-2026.md for current bidding names and the budget-limited behavior note before advising.

## Account access

Export mode, nothing connected. The moves list is entered by the user.

Connected mode. Read live performance on both platforms for both windows before deciding anything, Google by GAQL query, Meta through its reporting tools. Applying the moves splits by platform. On Meta (read and write), budget steps and pauses go through the official connection under the protocol in references/connected-account-safety.md, preview table, approval, one 20 percent step per approval, read back and verified, and a loser is paused, never deleted. Bid strategy and optimization changes on Meta are left to the user in Ads Manager, because they restart learning. On Google (read only), every move is entered by the user from the moves list, then the skill reads the account back and confirms the budgets and statuses match. Read the protocol before the first write.

## Inputs to collect

1. Performance data by campaign (and ad set for Meta), spend, conversions, CPA or ROAS, for the current period and the prior period of the same length.
2. The target CPA or ROAS and what a customer is worth, the yardstick every call is measured against.
3. Constraints, the total budget ceiling, cash flow timing, capacity limits (a plumber who can only take 20 jobs a month should not scale to 40 leads).
4. Learning status, anything changed in the last 7 days is in relearning and mostly should be left alone.

## The decision rules (the AdSkills rulebook)

### Scaling winners
- A winner is a campaign or ad set at or under target CPA (or at or over target ROAS) across at least 2 weeks and roughly 30 conversions of history, not a lucky Tuesday.
- Scale in steps of about 20 percent, then hold 3 to 4 days before the next step. Doubling a budget overnight resets learning and usually resets performance.
- Budget-limited winners come first, they are proven demand being turned away. Note the August 2026 change to target-based bidding for budget-limited campaigns, fixing the limitation is now even more clearly the move.

### Cutting losers
- Kill fast only for true disasters, spend past 2 times target CPA with zero conversions, or clear irrelevance.
- Otherwise diagnose before cutting, a loser with great CTR and no conversions is usually a landing page or tracking problem, cutting the campaign fixes nothing.
- Never judge anything inside its first 7 days unless it is a disaster by the rule above.

### Bid strategy switches (2026 labels)
- Maximize conversions to Target CPA, when there are roughly 30 conversions in 30 days and a stable trailing CPA. Set the first target AT the trailing CPA, then walk it down 10 to 15 percent at a time, weeks apart.
- Target ROAS only with revenue-tagged conversions and more data than Target CPA needs.
- If impressions collapse within days of a target change, the target strangled delivery, loosen it. Never reference Enhanced CPC, it no longer exists.

### Reallocation across campaigns
- Efficiency-weighted, list every campaign with its CPA versus target as a ratio. Move budget from ratios above 1.5 toward ratios at or below 1.0, in steps of at most 20 percent of the source campaign's budget per week.
- Respect the data floor, do not drain a campaign below the spend that produces roughly 15 conversions a month, below that it cannot be judged at all.
- On Meta, prefer adjusting at the level where the budget actually lives, and avoid restarting learning with structural churn.

## The method

1. Build the picture, a table of every campaign, spend, conversions, CPA or ROAS, ratio to target, trend versus prior period, learning status.
2. Bucket each row, Scale, Hold, Diagnose, or Cut, by the rules above.
3. Write the moves, each with the rule invoked, the math, the step size, and the date to check results.
4. Project the after state, if all moves land, roughly what spend and conversions look like next period, ranges not promises.
5. Quality gate, every move cites its rule and shows its math, no move violates the 20 percent step or the 7-day patience rule without a stated disaster exception, capacity constraints respected.

## Output format

1. The state table.
2. The moves list, ordered, scale moves first, then reallocations, then cuts, each with rule, math, step, and check date.
3. The do-not-touch list, what stays alone and why, this list prevents the most damage.
4. The projection paragraph with ranges.
5. Connected mode only, the change log of applied Meta moves, each one verified, and the Google moves still waiting on the user to enter.

## Guardrails

- Recommendations first, always. Changes happen only on Meta, only through the official connection, only under references/connected-account-safety.md. Google changes are the user's to enter.
- Ranges and estimates, never guarantees.
- If tracking is untrustworthy (see Account Audit category A), say budget moves are unsafe until tracking is fixed, and stop there.
- Follow references/adskills-output-voice.md.
