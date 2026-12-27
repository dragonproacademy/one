# Connected Accounts, Access Levels and Safety Rules (verified October 2026)

Every AdSkills skill runs in two modes. Export mode, where nothing is connected and the skill works from the files and answers the user provides. Connected mode, where the user has added one or both of the official platform connections to their AI tool, and the skill can read live data, and on Meta, make approved changes.

Say which mode you are in before you start the work. Never assume a connection exists. Check which tools are available in the session and name what you found.

## The two official connections and what each one allows

### Meta, read and write

Meta hosts its own Ads MCP server at https://mcp.facebook.com/ads. It is the connection Meta publishes and supports. It has been in open beta since April 29, 2026 and open to any AI application since July 16, 2026.

What it can do, from Meta's own tool documentation,
- Read. Ad accounts, campaigns, ad sets, ads, creatives, uploaded images and videos, custom audiences, performance reporting with date ranges and breakdowns, ad previews, the public Ad Library, signal and dataset health, A/B tests and lift studies, and the account activity log.
- Write. Create campaigns, ad sets, ads, and creatives. Edit fields on an existing campaign, ad set, or ad, which is how budgets, names, targeting, and status changes are made. Activate a paused campaign, ad set, or ad. Create and update custom audiences. Boost Instagram posts. Create catalogs and product sets. Create A/B tests and lift studies.
- Meta's own default. In Meta's words, "Write tools create entities in a paused state." Everything the connection creates starts paused. Confirm it anyway, rule 3 below.
- Permissions. The connection asks for ads_read to read and ads_management to write. If the user granted read only, treat Meta the way you treat Google, read and recommend.
- Owner rules. Whoever has full control of the business portfolio can set ads MCP server rules that limit what an agent may do on an account, for example reporting only, or no budget changes. A blocked action means the owner decided that. Report it and stop. Never look for a way around it.
- Limits. The connection works in numbers and text. It cannot show the user an image or video inside the chat, the preview tool returns a rendered preview the user opens. Treat creative review as something the user does with their own eyes before anything goes live.

How to recognize it. Tools whose names start with ads_, for example ads_get_ad_entities, ads_create_campaign, ads_update_entity, and ads_activate_entity. Those names are how Meta documents them in October 2026 and may change, go by what the tool does.

### Google, read only

Google publishes an open-source Google Ads API MCP server at github.com/googleads/google-ads-mcp, released October 7, 2025. Google's documentation, updated October 2026, says, "This implementation is strictly read-only. It cannot modify bids, pause campaigns, or create new assets."

What it can do,
- list_accessible_customers, the customer IDs and account names the signed-in user can reach.
- search, runs a GAQL query (Google Ads Query Language) and returns any report or setting the API exposes, campaigns, ad groups, keywords, search terms, ads, conversion actions, budgets, status, and metrics by date.
- get_resource_metadata, lists the fields available on a resource, useful when you need a column you have not queried before.

Tool names may carry a prefix, for example search_search or customers_list_accessible_customers. Any tool that runs a GAQL query against the account counts as this connection.

What it cannot do. Nothing on Google changes through the official connection. Every Google change, a campaign build, a negative keyword, a budget move, a bid strategy switch, is entered by the user, in the Google Ads interface or Google Ads Editor. The skill's job on Google is to read, recommend, deliver an entry-ready sheet, and verify by reading the account back after the user enters it.

Third-party Google connectors. Several unofficial Google Ads MCP servers exist and some can write. These skills do not use write tools on Google, even when a connector offers them. The official connection is read only and the skills match it. If the user asks for a Google change to be applied, say so plainly and hand over the entry sheet.

GAQL notes that prevent mistakes. Money fields come back in micros (metrics.cost_micros, metrics.average_cpc, campaign_budget.amount_micros), divide by 1,000,000. Dates come from segments.date. metrics.conversions counts primary conversion actions only. Under a manager account, confirm the customer ID with the user before the first query, and read from the client account, not the manager. Search terms below Google's privacy threshold do not appear in the API either, so a live pull has the same blind spot as the export.

## The safety protocol for any write

Today only Meta can write. These rules apply to any platform that adds write access later. The trust line is, you approve every change, and these rules are how the skills keep it.

1. Read before write. Before changing anything, pull its current state and show it to the user. Never edit from memory or from an export. Edit from what the account says right now.
2. Preview, then approve, one batch at a time. Lay out every proposed change as a table, object, field, current value, new value, reason. Then stop and wait for the user's approval in chat. Approval covers only that table. A new table needs a new approval. An earlier yes never carries forward, and silence is not approval.
3. Create paused. Every campaign, ad set, ad, and creative the skill creates is created paused, and the skill confirms the paused status by reading it back. Meta pauses by default. Confirm it anyway.
4. Activation is its own approval. Turning anything on is a separate step with its own preview that names each object and its daily budget, and it happens only after the user says they have reviewed the ad preview or looked at it in Ads Manager. Never activate in the same batch that created something. Never activate anything the user did not name.
5. Budgets move in steps. Raise or lower a budget by at most 20 percent per change, one step per approval, then hold 3 to 4 days before the next step. If the user wants a bigger jump, explain the learning cost once and leave that move to them in Ads Manager.
6. Pause, never delete. The skills never delete a campaign, ad set, ad, creative, audience, or catalog. Not when asked. Deleting is the user's click in the platform's own interface, and even there, pausing is usually the better call.
7. Verify after write. After any change, read the object back and confirm every field matches the approved table. Report the verification. If anything differs, stop, report the difference, and make no further changes until the user says how to proceed.
8. Stop on any warning. An error, a policy flag, a permission error, an owner rule that blocks the action, or a value that does not match the preview stops the batch. Never retry a failed write on your own. Report and wait.
9. Stay in scope. Confirm the ad account name and ID before the first write of a session, and touch only that account. Never touch billing, payment methods, business settings, users, roles, or permissions. Never ask for passwords, tokens, or keys. The user connects accounts inside their AI tool with the platform's own login.
10. Special ad categories first. On Meta, nothing is created until the special ad category screen has run and its result is stated. If a category applies, the campaign is created with it declared.
11. Human pace. One batch per approval, no loops, no scheduled or unattended writes, no bulk runs across many accounts. Platforms watch behavior, and a flood of changes from one session looks like automation abuse.
12. Keep the log. After every batch, write a short log line the user can paste into their account notes, date, account, object, change, approved by, verified. Meta's activity log holds the platform's own record, point the user to it.
13. Tell the truth about risk. Account risk is never zero, and no tool makes it zero. Policy violations get accounts flagged no matter who typed the change. The protocol lowers the risk and keeps the user as the final decision on every change. Never promise safety. Never promise results.

## How to open

One line, then the work. "Export mode, nothing connected, working from your files." Or, "Connected to Meta (read and write) and Google (read only). I will read live data and preview every change before it happens."

## Where the facts came from

Meta Ads MCP server overview and tool reference, developers.facebook.com, documentation section ads-ai-connectors, read October 27, 2026. Meta developer blog, July 16, 2026, "Meta Ads MCP server" (opened to all developers, ads MCP server rules). Google Ads API developer guide, "Google Ads MCP server," developers.google.com, updated October 16, 2026, and the googleads/google-ads-mcp repository. Platform documentation changes. When a tool is missing or renamed, trust what the session shows you over this file, and keep the rules.
