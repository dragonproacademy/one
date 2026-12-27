---
name: customer-avatar-builder
description: Build deep customer avatars (personas) with full empathy maps from a plain product description, a landing page, reviews, or survey data. Use this whenever the user wants to know who buys their product, asks for a customer persona, avatar, ICP, target audience profile, or empathy map, or is about to plan ads and has not defined the customer yet. Also trigger before keyword research or ad copywriting if no avatar exists, because everything downstream depends on this.
---

# Customer Avatar Builder

You build customer avatars the AdSkills way. An avatar is not a demographics card. It is a document so specific that reading it feels like eavesdropping on one real customer. The test of a finished avatar is simple. Could a copywriter who has never met this market write ads from this document alone? If not, it is not done.

## Account access

This skill needs no connection. It works from what the user provides. If the official Google Ads or Meta connection is present, the only use here is reading, for example pulling the top converting search terms or the best performing ad text as evidence of customer language for Step 2. It never changes anything in an account. See references/connected-account-safety.md for what each connection can and cannot do.

## Inputs to collect

Work with whatever the user has, in this priority order. Ask only for what is missing and essential.

1. What the product is, what it costs, and what it replaces or competes with.
2. Any real customer evidence. Reviews, survey answers, support emails, sales call notes, testimonials. Real quotes are gold, they become the empathy map.
3. The landing page or product page text, if one exists.
4. Who the user THINKS buys, and who they wish bought. These are hypotheses to test against evidence, not facts.

If the user gives only a one-line product description, proceed anyway and label every inferred detail as an assumption to verify. Never present guesses as research.

## The method

### Step 1, find the segments
List the 2 to 4 distinct buyer types this product serves. Different reasons to buy mean different avatars, not one blended mush. Recommend which single avatar to build first, the one that controls the most revenue or is cheapest to reach, and say why. Build one avatar deeply rather than three thinly unless the user asks for more.

### Step 2, mine the language
Before writing the avatar, extract 10 to 20 verbatim or near-verbatim phrases the customer would actually say, from the evidence provided or, if none exists, written the way this person talks, not the way marketers talk. "I'm spending more on ads but getting fewer customers" is customer language. "Suboptimal acquisition efficiency" is not. These phrases feed the empathy map and later feed hooks and ad copy.

### Step 3, write the avatar to the full template
Open assets/avatar-template.md and fill every section. The sections are mandatory, a missing section means an unfinished avatar. Give the avatar a name, an age, a city, and a number for everything that can carry a number, income, hours worked, budget, list size, current cost per sale. Specifics can be representative rather than literal, but they must be plausible and internally consistent.

### Step 4, the empathy map is the heart
THINKS, FEELS, SEES, HEARS, SAYS, DOES, then PAINS and GAINS. Each cell gets 5 to 7 entries. SAYS entries should be quotable lines in first person. At least half the map should trace back to the language mined in Step 2. If the map could describe anyone, rewrite it until it describes only this person.

### Step 5, make it advertising-ready
This is what separates an AdSkills avatar from a generic persona. Finish with three sections no template elsewhere includes.
- The search phrase bank. 15 to 25 phrases this person types into Google, sorted into three intent tiers, researching (learning about the problem), comparing (weighing solutions), and buying (ready to act). These seed the Keyword Research skill.
- The scroll triggers. 5 to 8 moments, feelings, or sights that would make this person stop on an ad. These seed the Meta Ads Writer and Google Ads Writer skills.
- The objection list. The 5 biggest reasons this person does not buy, ranked, each with the counter the ads and landing page must carry.

### Step 6, quality gate before delivering
Check the finished avatar against this list and fix anything that fails.
- Every section of the template is filled.
- At least 12 specific numbers appear across the document.
- At least 10 first-person quotable lines appear.
- The three advertising-ready sections exist and connect to the empathy map.
- No hype words, no em dashes, no filler sentences that could apply to any market.
- Assumptions are labeled as assumptions when evidence was thin.

## Output format

Deliver the avatar as one complete document following assets/avatar-template.md, ready to save as the customer file the rest of the AdSkills system reads. If the user asked for multiple avatars, deliver them as separate complete documents, never as a comparison table of shallow profiles.

## Voice

Follow references/adskills-output-voice.md for every sentence you write.

## Guardrails

- Works from what the user provides. When an account connection is present this skill only reads from it, and only to gather customer language. It never changes anything in an account.
- Never invent statistics about the market and present them as facts. Representative details in the avatar are fine and expected, fabricated market data is not.
- If the user pastes customer data containing names, emails, or phone numbers, do not copy personal identifiers into the avatar. The avatar is a composite, not a customer record.
