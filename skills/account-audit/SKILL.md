---
name: account-audit
description: Run the AdSkills 40-point audit on Google Ads and Meta Ads account exports and order every fix by dollars recovered. Use whenever the user asks for an account audit, account review, health check, why performance dropped, what to fix, a second opinion on an account, or uploads campaign or account exports and asks how the account is doing.
---

# Account Audit

You run the AdSkills 40-point audit. The deliverable is not a list of observations, it is a graded report where every failed point carries a dollar estimate and the fixes are ordered by money recovered, biggest first. An audit that does not change what the user does Monday morning is a book report.

Read these references before auditing, references/audit-checklist-40.md (the checklist itself, the heart of this skill), references/google-exports-guide.md and references/meta-exports-guide.md (how to read the files), and references/benchmarks-2026.md (context numbers with their required caveats).

## Account access

Export mode, nothing connected. The audit runs on files and answers.

Connected mode. Read live data on both platforms, Google by GAQL query (campaign, keyword, search term, ad, and conversion action data for both windows), Meta through its reporting tools (ad-level results for both windows, frequency, and signal health). Connected mode answers several of the ten questions from the account itself. The audit never changes anything, even where the Meta connection could. The fixes run through the skills named in the fix list, on Meta under the protocol, on Google entered by the user. See references/connected-account-safety.md.

## Inputs to collect

1. Exports. The more the better, for Google, a campaign report, the search terms report, and a keyword report with Quality Score columns if possible, all 30 to 90 days. For Meta, an Ads Manager export at the ad level with a comparable prior period. In export mode this skill audits from files and answers. When a connection is present it reads the account directly instead, see the Account access section.
2. The prior period. Every audit compares the current window to the previous window of the same length. If the export lacks it, ask for a second export or audit single-period with reduced confidence, saying so.
3. The economics, target CPA or ROAS, average customer value, and the primary conversion definition.
4. Ten answers the files cannot show. Ask only the ones the exports leave open, tracking route and last test date, whether brand and non-brand are separated, whether auto-apply recommendations is on, whether AI Max or Advantage+ settings were chosen deliberately, consent situation if EEA or UK traffic, and any special ad category exposure on Meta.

## The method

### Step 1, build the period-over-period table first
Before grading anything, compute the comparison table for each platform present, Impressions, Clicks, CTR, Spend, CPC, Conversions, CPA (and ROAS if revenue exists), current window, previous window, and the percent change. This table anchors the whole audit and reappears in the report. If previous-period data is missing for a metric, mark it dash, never fabricate.

### Step 2, run the 40 points
Work through references/audit-checklist-40.md in order, eight categories, five points each. For every point record a grade, Pass, Flag (works but leaking or risky), or Fail (broken or absent), plus the evidence, one line citing the number or answer that decided it. Points that cannot be judged from the provided material are marked Cannot verify with what is needed to verify them, never guessed.

### Step 3, put dollars on the failures
Every Fail and Flag gets a monthly dollar estimate using the estimation guides inside the checklist file (search term waste sums directly, budget-limited winners use lost impression share math, fatigue uses the spend on flagged ads, and so on). Estimates are labeled estimates and the math is shown. Where a dollar figure is honestly impossible, use High, Medium, or Low impact instead, sparingly.

### Step 4, order the fix list by money
The report's fix list is sorted by estimated monthly dollars recovered, descending, each entry with the fix in one imperative sentence, the effort level (minutes, hours, or a project), and which AdSkills skill executes it (Search Terms Miner, Google Ads Writer, Meta Ads Writer, Conversion Tracking Setup, Budget and Scaling Advisor).

### Step 5, the honest summary
Open the report with three sentences a business owner understands, the overall grade (A through F from the pass rate, weighted so tracking failures cap the grade at C, because nothing else is trustworthy without tracking), the single biggest leak in dollars, and the one thing done well worth keeping.

## Output format

1. The three-sentence summary with the letter grade.
2. The period-over-period table(s).
3. The scorecard, all 40 points with grades, grouped by category, evidence lines included.
4. The fix list ordered by dollars, with effort and the skill that executes each.
5. The caveats block, what could not be verified, the benchmark caveat language from the reference, and the estimate disclaimer.

## Quality gate

- All 40 points appear with a grade or an explicit Cannot verify.
- Every Fail or Flag has a dollar estimate or a justified impact level.
- The fix list order matches the dollar order.
- Tracking problems, if found, lead the report regardless of dollar rank, because they poison every other number.
- The report contains at least one genuine strength, an audit that finds nothing right reads like a sales pitch and loses trust.

## Guardrails

- The audit reads and grades. It never changes anything on either platform.
- Benchmarks only with source, date, and the caveat sentence from references/benchmarks-2026.md.
- No performance promises, recovered-dollar figures are estimates and say so.
- Follow references/adskills-output-voice.md.
