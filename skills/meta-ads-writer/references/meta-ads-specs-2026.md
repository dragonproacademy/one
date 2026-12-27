# Meta Ads Platform Facts (verified September 2026)

Marked items CHANGED RECENTLY mean older AI knowledge is likely wrong.

## Objectives and campaign structure
- Six objectives only. Awareness, Traffic, Engagement, Leads, App promotion, Sales. Old names like Conversions or Reach are gone as top-level objectives.
- The objective locks at creation. To change it, duplicate the campaign under the new objective.
- Advantage+ Sales (formerly Advantage+ Shopping) is the DEFAULT when you pick the Sales objective, and the manual and Advantage+ creation paths merged into one flow (CHANGED RECENTLY). AI features for audience, placements, and budget are on by default and individually toggleable.
- Advantage+ campaigns can hold multiple ad sets, up to 50 ads each. An Opportunity Score from 0 to 100 rates setup.

## Targeting after Advantage+
- Advantage+ audience treats your inputs as a signal it can expand beyond. Hard controls that remain, minimum age, gender, locations, languages, exclusions.
- Special Ad Categories. Ads about Housing, Employment, Credit (now framed as Financial products and services, enforcement expanded January 2025), and Social Issues, Elections, or Politics must be declared. Declaring removes age, gender, and ZIP targeting, removes lookalikes, and enforces a minimum radius (15 miles in the US). Meta's automated classifiers now detect undeclared HEC content, and failing to declare is itself a violation.

## Text lengths (recommendations before truncation, not hard caps)
- Primary text, about 125 characters visible before "See more."
- Headline, about 27 characters visible on Feed, 40 character practical cap.
- Description, about 30 characters, often hidden on mobile Feed.
- Reels overlay headline, about 10 characters. Up to 5 options per text field.

## Creative specs
- Feed, 1:1 at 1080 by 1080. Stories and Reels, 9:16 at 1080 by 1920. Design vertical-first, the overwhelming majority of impressions are mobile.
- Video, MP4 or MOV, H.264, AAC audio, 1080p baseline, up to 4 GB. The old 20 percent text rule is not enforced, but heavy text overlays still tend to deliver worse.

## Attribution (CHANGED RECENTLY, January to March 2026)
- Default attribution, 7-day click, 1-day engage-through, 1-day view.
- On January 12, 2026 Meta REMOVED the 7-day view and 28-day view windows. The longest view window is now 1 day.
- Around March 2026, click-through tightened to require an actual link click. Likes, shares, and comments moved into "engage-through." The engaged-view video threshold dropped from 10 seconds to 5.
- Consequence. Reported conversions dropped for many accounts in early 2026. That is reclassification, not performance collapse. Compare attribution settings before judging.

## Pixel, dataset, and Conversions API
- The Pixel still exists. A "dataset" is the container that groups event sources, and the dataset ID equals the pixel ID.
- Recommended setup, Pixel in the browser plus Conversions API from the server, deduplicated on a shared event_id, with hashed customer data to raise Event Match Quality.
- Setup path, Events Manager, Connect data, Web. Test with Test Events, troubleshoot with Diagnostics.
