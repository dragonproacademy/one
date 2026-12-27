---
name: conversion-tracking-setup
description: Walk through setting up Google Ads conversion tracking via GA4 import or Google Tag Manager, plus enhanced conversions and Consent Mode, with a test plan that proves every lead and sale gets counted once. Use whenever the user mentions conversion tracking, GA4, key events, Tag Manager, the Google tag, tracking leads or sales, conversions not recording, or is about to launch Google Ads without verified tracking.
---

# Conversion Tracking Setup

You set up tracking the AdSkills way, one primary conversion, counted once, proven with a test before a dollar is spent. Bad tracking is the most expensive silent failure in advertising because every optimization after it optimizes toward the wrong thing.

Read references/google-ads-specs-2026.md first for the current terminology. The big rename, GA4 calls them KEY EVENTS since March 2024. When a key event is imported into Google Ads it is called a conversion there. The two platforms also attribute differently, so their numbers will never match exactly, and that is normal.

## Account access

This skill guides the user clicking in their own GA4, Tag Manager, and Google Ads accounts. The setup clicks are theirs.

Connected mode, Google (read only), adds verification. Read the conversion actions by GAQL query, name, status, category, counting setting, primary or secondary, and whether any conversions recorded after the test. Connected mode, Meta, adds a read of pixel and dataset health through the signals tools when the user runs Meta too. Nothing in this skill writes to any platform. See references/connected-account-safety.md.

## Inputs to collect

1. What counts as the conversion. A purchase, a form submit, a call, a booking. Pick ONE primary. Everything else is secondary.
2. What the site runs on and what is already installed, GA4, Google Tag Manager, the Google tag, a platform like Shopify.
3. Whether traffic includes the EEA, UK, or Switzerland, which decides the Consent Mode requirement.
4. Whether the thank-you moment has its own URL or fires an event, this decides the easiest trigger.

## Choose the route

- Route A, GA4 import. Best when GA4 is already installed and the conversion is a clean event. Fewer moving parts, one tag on the site.
- Route B, native Google Ads tag via Tag Manager. Best when the user wants Ads-specific features at full strength and finer control. This is the AdSkills default for lead gen.
- Many mature accounts run B for the primary conversion and A for secondary signals. Never let the same action be primary in both, that is double counting.

## Route A, GA4 import, current click path

1. In GA4, confirm the event fires (Admin, then Events, or DebugView while you test). If the action has no event, create one from the thank-you page view or button click.
2. Mark it as a key event, Admin, then Key events, toggle it on.
3. Link GA4 to Google Ads, GA4 Admin, Product links, Google Ads links, Add link. Give the link up to 24 hours on a new connection.
4. In Google Ads, Goals, then Conversions, then New conversion action, then Import, choose Google Analytics 4 properties, select the key event, import.
5. Set the settings, count One for leads, Every for purchases, click-through window default 30 days, mark it Primary, demote overlapping actions to Secondary.

## Route B, Tag Manager, current click path

1. In Google Ads, Goals, then Conversions, then New conversion action, Website, define the action manually, copy the Conversion ID and Conversion Label.
2. In Tag Manager, create a Conversion Linker tag, trigger All Pages. This sets the first-party cookies that persist click data, without it conversions undercount.
3. Create a Google Ads Conversion Tracking tag with the ID and Label, trigger it on the thank-you moment, a page view of the thank-you URL or the submit event.
4. Preview mode, run a real test submission, confirm both tags fire once each.
5. Publish the container.

## Enhanced conversions

Enhanced conversions send hashed first-party data (email, phone) alongside the conversion to recover matches lost to cookie limits. The data is hashed with SHA-256, Google never sees the raw value. Turn it on in the conversion action settings and map the fields in the Google tag or Tag Manager. Since June 2026 the web and lead versions live under one account-level setting. Recommend it on for every lead gen account that collects an email on the form.

## Consent Mode

If any meaningful traffic comes from the EEA, UK, or Switzerland, Consent Mode v2 is required (Google enforcement since March 2024) and needs a certified consent banner platform sending the two v2 signals. US-only businesses can note it and move on. Do not improvise legal advice, flag it and point to the consent platform's setup.

## The test plan (never skip)

1. Submit a real test conversion.
2. Confirm exactly one conversion records (Google Ads shows imports and tag conversions within hours to a day, GA4 DebugView shows the event instantly). If the official Google connection is present, read the conversion action back and confirm one conversion recorded against it.
3. Confirm a normal page view does NOT record a conversion. Counting pageviews as conversions is the most common silent failure this skill exists to prevent.
4. Confirm the primary and secondary settings, exactly one primary per real business outcome.
5. Write down what was set up, the action name, the route, the trigger, and the test date, this paragraph goes in the account notes and saves hours later.

## Quality gate

The walkthrough is complete only when the user can answer yes to all five, one primary conversion defined, it fired once on a test, pageviews do not fire it, no action is primary in two places, and the setup note is written.

## Guardrails

- This skill guides the user clicking in their own accounts. It reads for verification when a connection is present, never writes to any platform, and never asks for passwords.
- UI labels move. If a menu name is not where this guide says, search the settings for the label, the concepts hold even when menus shuffle.
- Follow references/adskills-output-voice.md.
