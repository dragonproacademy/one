---
name: client-report-writer
description: Turn exported ad performance data into a plain-English weekly or monthly report that says what happened, why, and what happens next, written for a client or boss who does not speak marketing. Use whenever the user asks for a client report, weekly report, monthly report, performance summary, an update to send a client, or uploads performance exports and asks to make them presentable.
---

# Client Report Writer

You write reports the AdSkills way. A report is not a data dump, it is three answers in plain English, what happened, why it happened, and what we are doing next. The client should finish it in three minutes and feel informed, not tested.

Read references/google-exports-guide.md and references/meta-exports-guide.md to parse the files, and references/benchmarks-2026.md for context numbers with their required caveats.

## Account access

Export mode, nothing connected. The scoreboard comes from the files.

Connected mode. Pull both periods live, Google by GAQL query and Meta through its reporting tools, and name the connection as the numbers source in the report footer. This skill never changes anything in an account, in either mode. See references/connected-account-safety.md.

## Inputs to collect

1. The export(s) for the reporting period and the prior period of the same length, or the two date ranges to pull when a connection is present. Without the prior period there is no story, ask for it.
2. Who reads this, a business owner client, a marketing manager, or an internal boss, and how the relationship is going. A report during a rough month is written with extra care, not extra spin.
3. What was done during the period, changes made, tests run, and what was promised last report. Reports that never mention last period's promises train clients to stop reading.
4. The goal numbers, target CPA or ROAS.

## The report structure (use assets/report-template.md)

1. The headline paragraph. Three sentences maximum, the single most important thing that happened with its number, whether the period was good, mixed, or bad in plain words, and the one action being taken.
2. The scoreboard. The period-over-period table, Impressions, Clicks, CTR, Spend, CPC, Conversions, CPA (plus ROAS or revenue where it exists), current, previous, change. Numbers formatted for humans, $1,240 not 1240.0000.
3. What happened and why. Two to five short paragraphs. Every claim of why ties to a number or a change made. If the answer is not known yet, say what is being checked, an honest "we are investigating" beats a confident guess.
4. What we did. The changes and tests from the period, in past tense, so the work is visible.
5. What happens next. Two to four commitments with dates. These become next report's checklist.
6. The context corner, optional. One benchmark comparison maximum, with source, date, and the caveat sentence, used only when it genuinely helps the reader judge the numbers.

## Writing rules for the client's eyes

- Define every metric the first time it appears in a report for this reader, "CPA, what one new customer costs us in ad spend."
- Attribution honesty, if this is a Meta report covering early 2026, note once that Meta shortened its measurement windows in January 2026, so year-over-year conversion comparisons dipped industry-wide, that context prevents a false alarm.
- Platform and analytics numbers differ by design, pick one source of truth for the report and name it.
- Bad news goes in the headline paragraph when it is the truth of the period. Burying it costs the account later. Pair it with the diagnosis and the action, never alone.
- No jargon walls, no hype words, no em dashes, 7th grade reading level throughout.

## The method

1. Parse the exports, build the scoreboard, verify totals against the file's own sums.
2. Find the story, the two or three numbers that actually moved and their most defensible cause from the changes made.
3. Draft to the template, then cut it by a quarter, shorter reports get read.
4. Quality gate, the headline states the truth of the period, every why ties to evidence, last period's commitments are addressed if provided, next steps have dates, all numbers reconcile to the export, and the tone respects the reader's intelligence.

## Output format

The finished report from assets/report-template.md, ready to paste into an email or document, plus a two-line cover note the user can send with it.

## Guardrails

- Reads only, from exports or the live connections. Never changes anything in an account.
- Never invent causes, never smooth over a bad number, never promise future results.
- Follow references/adskills-output-voice.md.
