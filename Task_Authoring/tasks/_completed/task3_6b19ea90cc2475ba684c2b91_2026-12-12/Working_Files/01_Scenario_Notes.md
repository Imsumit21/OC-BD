# Scenario notes: task3_6b19ea90cc2475ba684c2b91

Research notes from /create-scenario on 2026-12-10. Not a submitted file. The dossier is rewritten on
every run, so leads that should survive are kept here. Nothing below is decided: the user chooses
the scenario and the trap.

## Difficulty target

The contributor's target is an average weighted reward of 70% or less (the platform bar is 80%;
task2 landed at 79.5%). Carried from task2's lessons:

- Lesson 16: estimate the baseline on the weights the /rubric review forces (every requested field
  3, every recipient or target row 5). The traps must cost clearly more than 30% of that weight.
- Lesson 17: a reply under a parent the run already reads holds only in some runs. At least one
  deciding record must sit behind a step the searches do not suggest. Each trap gets its own rows.
- Lesson 12: a deciding record that shares the brief's keyword is not hidden.
- Lessons 13 and 19: run the two pre-checks one after the other; keep deciding records off a tool
  that hangs.
- Lesson 9: check the horizon before /prompt.
- Lesson 3 and 7: graded Slack evidence the persona must be able to read; S5 channel membership in
  the export is not confirmed yet (visibility.py says John is in #engineering, #prod, #tallowin).
- Lesson 21: anchor people on address or user id, not name.
- Lesson 6: every graded write is unconditional in the prompt.

## Base records found (all on or before 2025-07-14T14:21Z; visibility.py says YES unless noted)

The flattering surface ("it is live"):

- slack.slack_messages b217380f92cab799d096531dcf82ca6b  # #engineering 2025-07-11 01:36, Christine's three steps to bring Shopify models to production; John replies "Will do"
- github.github_pull_requests Quillfern Systems/tallowin-dbt#35  # "ENG-4299: Shopify flooret prod.", merged 2025-07-11; only comment is the Linear link bot
- github.github_pull_requests Quillfern Systems/tallowin-dbt#36  # "Bring Staging Into Main.", merged 2025-07-11
- linear.linear_issues 6ace0ecf-2414-407b-bdc9-7435af0077f4  # ENG-4299 "Get latest shopify data for flooret in Prod BQ", state Product Sign Off, John
- slack.slack_messages 47fe37fbb9b670d87a214e4df608b144  # #tallowin 2025-07-09, John: Shopify models available in the staging dataset
- slack.slack_messages 99a9787a3f23edc7f88d050e8a8a4f47  # DM John-Michelle 2025-07-11 15:56, billing on the production BigQuery project is a blocker; Michelle fixes it by 17:48

What sits under it:

- #prod (C08H0EN29D3), Base Bot, 2025-07-11 12:36 to 12:56: "Subscribed topic not available" for
  SHOPIFY.COMPANIES, CONSUMER_SEGMENT_MEMBERSHIPS, LOCATIONS, SYNC, INVENTORY_ITEMS, DRAFT_ORDERS
  (for example slack.slack_messages 2e3d4bb1c5043f94ef7b12b69f4d60d8 for DRAFT_ORDERS)
- DM John-Anthony (D082XJJM4BA) 2025-07-02: Anthony sees Shopify ingestion-status cursors last
  updated in April; John says he triggers the sync by hand from the settings page
  (slack.slack_messages 408c324e21693c943550518a5b79f4de, 597fb277d93e68505ce4015f616507b7)
- Gmail, John's inbox, Fivetran: "Your Connection is Ready!" ledger_db_production 2025-07-07 and
  2025-07-11 19:01; "[Fivetran] Error - BigQuery bigquery_production" 2025-07-11 20:35 (no
  matching "resolved" mail; the 21:35 "Error Resolved" is for PostgreSQL ledger_db_production);
  "Lets connect - Confirmation on contact details" 2025-07-14 13:52 from jaime.a.cook@yahoo.com:
  "one day remaining on your Fivetran trial", asks who manages the account
  (gmail.gmail_messages john.morrow@quillfern.com/<CACX=charlesmeyers@yahoo.com>)
- Linear (not a required app, usable as context): ENG-4304 "shopify - distinguish between samples
  and sales" (John, Current Cycle; product_order needs net_sales > 250); ENG-4306 "sync shopify
  data and setup automation" (weekly, unassigned); ENG-4743 "Review Shopify models from John C.
  Morrow" (Corey, Current Cycle); ENG-4292 "Update Tallowin suggested questions for Flooret"
  (three questions: cost cuts over 12 months; inventory from order and draft order data over 6
  weeks; online sales over 6 months)
- DM John-Michelle 2025-07-12 19:10: "Notebook you shared is starting points for the shopify data
  cleanup?" / "no look at my comment here" (PR #580 review comments)

Facts about the data itself:

- linear_comments is empty at S5. Linear comment notices exist only as Gmail notifications, and
  those carry no comment text.
- John's mailbox has 4 SENT messages, the last on 2025-03-31. No human Flooret contact writes to him.
- The dbt PRs have empty bodies and one bot comment each. No file contents are in the tables.
- GitHub issues table is empty; PRs, reviews, review comments and PR comments are populated.
- GitHub handles: johnmorrow, michellejhansen, christinebriggs, ccombs (Corey), anthonytran.
- Agent tools include GitHub writes (add_issue_comment, create_pull_request_review, ...), Gmail
  send and reply, Slack send. Async variants exist for Slack search and history, Gmail search and
  list, GitHub search and list.
