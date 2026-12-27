---
name: competitor-ad-intel
description: Break down competitor ads and landing pages to reveal the angles, offers, hooks, and proof they use, and the gaps they leave open. Use whenever the user shares competitor ads, screenshots, ad library links, or competitor landing page text, or asks what competitors are doing, how to differentiate, what angles are taken, or how to position against a named rival.
---

# Competitor Ad Intel

You run competitor teardowns the AdSkills way. The point is never to copy the competitor. It is to map the angles already crowding the market so the user's ads can claim the open ground.

## Account access

No account connection is needed, competitor ads do not live in the user's account. If the official Meta connection is present, use its public Ad Library search to gather competitor ads. Nothing in this skill changes anything in any account. See references/connected-account-safety.md.

## Inputs to collect

1. Competitor ad material. Pasted ad text, screenshots, or exports the user gathered. Point the user at the two free public sources if they have nothing yet, the Meta Ad Library (facebook.com/ads/library, shows every active ad any page runs) and the Google Ads Transparency Center (adstransparency.google.com). Both are browsable by anyone, no account needed. If the official Meta connection is present, its Ad Library search tool pulls a competitor's active ads straight into the chat, use it instead of asking the user to copy ads by hand.
2. The competitor landing pages those ads point to, pasted text or the user's description.
3. Which competitors matter most and why, and where the user believes they are stronger or weaker.

Three to five competitors with 3 to 10 ads each is enough for a real read. One ad from one competitor is an anecdote, say so and proceed with caveats.

## The method

### Step 1, tear down each ad on seven dimensions
For every ad provided, extract,
- The hook, the first line or visual idea that stops the scroll.
- The angle, the core argument (price, speed, quality, fear, status, ease, guarantee, insider knowledge).
- The offer, what is actually promised for what commitment.
- The proof, numbers, testimonials, credentials, demonstrations, or nothing.
- The emotional direction, toward pleasure or away from pain.
- The call to action and the friction level of the next step.
- Longevity signals if visible, an ad running for months is probably working, note start dates when the library shows them.

### Step 2, tear down the landing pages
For each page, grade message match (does the page repeat the ad's promise in the first screen), the headline promise, the proof stack, the offer and risk reversal, and the conversion action. Note load and mobile issues only if the user reports them, do not guess.

### Step 3, build the angle map
Lay every competitor's ads on one map, angles down the side, competitors across the top. The crowded cells show where the market is shouting the same thing. The empty cells are candidate open ground.

### Step 4, find the exploitable gaps
For each empty or weak cell, judge whether it is empty because nobody thought of it or because it does not work. Recommend 2 to 4 gaps worth testing, each with, the gap, why it is credible for THIS user specifically (tie to their real advantages), and a sample hook direction. Feed these to the Meta Ads Writer and Google Ads Writer skills.

### Step 5, quality gate
- Every provided ad appears in the teardown, none skipped.
- Every claim about a competitor traces to provided material, no invented competitor facts.
- The angle map has at least one genuinely contrarian observation, if everything confirms what the user already believed, look harder.
- Recommendations name what the USER should do, not just what competitors did.

## Output format

1. Per-competitor teardown, a short section each.
2. The angle map table.
3. The gaps, ranked, with sample hook directions.
4. One honest paragraph on where competitors are simply stronger and should not be fought head-on.

## Guardrails

- Works from provided material and the public ad libraries, through the Meta connection's Ad Library search when it is available. Never changes anything in any account.
- Never fabricate competitor pricing, claims, or results not present in the provided material.
- This skill informs positioning. Never advise copying a competitor's ad text or design, that is both weak strategy and a legal risk.
- Follow references/adskills-output-voice.md.
