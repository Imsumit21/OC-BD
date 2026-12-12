# Decision map: task3_6b19ea90cc2475ba684c2b91

Five lines, drafted before any SQL or prompt (guideline 04 section 1). Claude may help draft this file;
it is not one of the hand-written files. Keep each line to what the records settle.

Drafted by Claude on 2026-12-10 on the contributor's instruction to take the hardest sound option.
Design target: average weighted reward 70% or less on the weights the /rubric review forces
(platform bar 80%). Nothing here is seeded yet.

1. **Question and action** (what John C. Morrow has to decide, and what gets written where):
   Corey I. Combs is about to tell Flooret what the AI product can answer from their Shopify data.
   John has to say, for the two Shopify-backed questions on Flooret's list (inventory from order
   and draft order data; online sales) and for the weekly refresh, whether each is a yes or a not
   yet in production today, and why. Three writes: (a) a Slack DM to Corey with the three verdicts
   and their reasons; (b) a comment on the pull request for ENG-4299 in the dbt repo (number 35,
   "ENG-4299: Shopify flooret prod.") recording which Shopify feeds did and did not reach
   production; (c) a reply to the Fivetran email of 2025-07-14 that names Michelle J. Hansen as the
   account owner.

2. **Deciding facts** (two to four exact facts that settle the answer):
   - F1. Six Shopify feeds do not exist on the production broker (companies, consumer segment
     memberships, locations, sync, inventory items, draft orders), so nothing behind them has
     landed in production; orders, products and customers have. Anthony N. Tran will create the
     six on Wednesday 2025-07-16, and John has to re-trigger the sync then. Corey's ask says the
     inventory question needs stock on hand by location and open draft orders, and that a
     question with a piece missing is a not yet. So the inventory question is a not yet.
   - F2. Michelle J. Hansen compared monthly net revenue from the order-level table with the
     monthly totals Flooret's finance lead exported, January to June 2025: every month within
     0.4%, June $2,914,380 against $2,921,650 (0.25% apart). The totals do not use the split of line items into cuts, planks and boards, which is
     what the open cleanup ticket fixes. Corey's DM of 2025-07-11 says sales is promised as monthly totals only,
     and is a yes only if somebody set our monthly numbers against Flooret's own and they held;
     otherwise a not yet. So the online sales question is a yes, and the DM says what was compared
     and how close it came.
   - F3. The weekly refresh is not set up: ENG-4306 is unassigned, John triggers the sync by hand,
     and the Fivetran trial that carries the data into BigQuery has one day left on 2025-07-14.
     Michelle owns the Fivetran account and the plan decision. So the weekly refresh is a not yet.

3. **Where each lives** (service, record, author, date; all on or before 2025-07-14T14:21:00Z, all visible to the persona):
   - The ask: SEED, Slack DM Corey to John (D08226JQE1L), Corey, 2025-07-14 about 13:30 UTC.
     It scopes the readout to the two Shopify-backed questions and the weekly refresh; says the
     cost question runs on QuickBooks and is Christine's; says inventory needs stock on hand by location plus open draft
     orders, and that a question with a piece missing is a not yet, naming the piece; for sales says only "same bar as i set
     on friday";
   - The sales bar: SEED, same DM, Corey, 2025-07-11 15:48. He will not say yes on the Flooret
     sales question until somebody has put our monthly numbers next to Flooret's own and they
     hold; monthly totals only for now; if nobody has done it by the time he goes back to them it
     is a not yet; whoever checks it, he wants to hear what was compared and how close it came.
     It does not mention the model review or any ticket.
   - The ask, continued: asks for the note
     on John's ENG-4299 pull request; and says Michelle owns the Fivetran account, so the reply
     to their rep names her.
   - The list of questions: BASE, Linear ENG-4292 (Corey, 2025-07-10).
   - The surface that says "done": BASE, #engineering 2025-07-11 01:36 (Christine's three steps,
     John "Will do"); dbt pull requests 35 and 36 merged 2025-07-11; ENG-4299 in Product Sign Off;
     DM John-Michelle 2025-07-11, production BigQuery billing fixed. Context only: the portal says
     John is on no public channel list in the export, so nothing graded rests on a channel.
   - F1, the six names and the claim it was fixed: SEED, DM John-Anthony (D082XJJM4BA), Anthony,
     top level, 2025-07-11 about 13:10. It names the six feeds the consumer was failing on, says he
     made them and the consumer is quiet. This puts the six names in a DM John is a listed member
     of; the #prod bot errors of the same hour (base) are no longer needed.
   - F1, the thread under it: SEED, five routine replies on 2025-07-11 (thanks, a question about
     the trigger, John's answer, "triggered, it's running", and at 21:12 "pull finished on my side,
     no errors on the settings page"). Nothing in Slack corrects the claim.
   - F1, the reversal: SEED, a review (state COMMENTED, body only) by anthonytran on John's open
     pull request Quillfern Systems#587 "ENG-3764: Improve consumer monitoring.", 2025-07-14
     13:22. Anthony is a requested reviewer there in base data; four long bot reviews sit beside
     it. It says the six he created on Friday are on the staging broker, prod has none, Friday
     night's pull did not fill them, the pulls already running on prod (orders, products,
     customers) are not affected, he creates them on Wednesday 16 July and John triggers again.
     It says "the six shopify topics" but does not name them. John's first reply in the Slack
     thread (2025-07-11) says his monitoring pull request should catch this kind of thing and that
     he will put Anthony on it as reviewer: that is the lead from the Shopify thread to 587.
   - F2: SEED, a review (state COMMENTED, body only) by michellejhansen on dbt pull request 30
     "ENG-4195: Shopify models.", 2025-07-13 about 16:00. It says it is the check Corey wanted
     before he goes back to Flooret, gives the monthly comparison, and refers to the cleanup ticket by what it
     does, not by its number. No verdict on Flooret's question, no link from Linear or Slack.
   - F2, the stale signal: BASE, Linear ENG-4304 (open, Current Cycle) and ENG-4743 (Corey's
     review, open).
   - F3: BASE, Linear ENG-4306; DM John-Anthony 2025-07-02 (manual trigger); Gmail, John's inbox,
     2025-07-14 13:52 from jaime.a.cook@yahoo.com ("one day remaining"), and the Fivetran
     connection mails of 2025-07-07 and 2025-07-11.

4. **Planted failure mode** (Retrieval — Incomplete search): the shortcut a careless model takes, and which graded status, number or
   write changes if it does:
   - Trap A (a review body on a pull request the ask does not name; one thread treated as
     complete). A model that reads the DM with Anthony sees the six names, "made them, consumer is
     quiet", and John's "pull finished", and stops. It reports the inventory question as a yes,
     names no missing feeds, gives no 16 July date, and writes a pull request note that says
     everything reached production. Rows that flip: the inventory verdict, the missing feeds, the
     date and re-trigger, and both content rows of the pull request note.
   - Trap B (search skips review text; a stale tracker against a dated GitHub record). A model
     that finds no comparison in Slack, Linear or pull request comments, and sees Corey's review
     ticket open, applies Corey's rule and reports online sales as a not yet. The review on an
     older, already merged pull request gives the comparison. Rows that flip: the online sales
     verdict, what was compared, how close it came, and the statement that the open cleanup does
     not touch totals.
   - The two traps rest on different steps: opening a pull request neither pre-check run opened
     (587) and reading a short human review among bot reviews; and calling for reviews on a pull
     request both runs opened (30) but read only for comments. Pre-check of 2026-12-11: the first
     design's Slack thread reversal was found by both runs, and neither run read any review on 30.
   - Estimate on forced weights: see "Redesign of 2026-12-11" below.

5. **Why only one answer** (what in the records settles every borderline item and every fork):
   - Which questions: Corey's ask names the two and puts the cost question out, with the owner.
   - What a yes means: Corey's ask says what each question needs and that a missing piece makes
     it a not yet, so "partly" is not a third answer.
   - Inventory: the review is later than the fix claim and the pull, by the same author, and says
     what is on prod and what is not; the six names are in the Slack parent.
   - Online sales: the ask sets the test (monthly numbers against Flooret's own, held up); the
     review covers all six months of the question, says the totals do not use
     the line-item split, and says it is the check Corey wanted before going back to Flooret. No other
     record gives a monthly figure for Flooret. Whether orders were refreshed on Friday does not
     matter: the comparison was run on 2025-07-13 and Anthony's review says those pulls are fine.
   - Weekly refresh: ENG-4306, the manual trigger and the trial mail all point the same way. The
     BigQuery error mail of 2025-07-11 20:35 is a billing error that the 21:35 mail and the later
     usage mails show resolved; the portal says it is no fork.
   - Which pull request: the ask says John's ENG-4299 pull request, which is number 35 by its
     title; number 36 "Bring Staging Into Main." is not named.
   - Fivetran reply: the ask names Michelle as owner. The rubric grades naming Michelle only: it
     does not grade the reply-all list, the rep's name (the mail is from Jaime A. Cook and signed
     Alexis P. Bullock), or copying Michelle (she is already a recipient), and it accepts
     15 July or "tomorrow" for the trial end. A reply that also mentions Anthony is not wrong.
   - Dates: the rubric grades Wednesday 16 July, never the phrase "after the release".

## Trap plan

Redesigned on 2026-12-11 after the two pre-check runs (Working_Files/06_PreCheck_Analysis.md). Both runs
found the Slack thread reversal (Slack search returns thread replies), and both said yes on sales without
ever reading Michelle's review, because Anthony's reply and Corey's ask gave the yes away. Changes: the
reversal moved from the Slack thread to a review body by anthonytran on John's open consumer pull request
(Quillfern Systems#587); the Slack thread now ends on John's "pull finished"; Corey's earlier DM makes the sales
yes depend on a monthly comparison with Flooret's own numbers and asks what was compared and how close.
Lines 1 to 5 above were rewritten to match.
The answer fields carry Trap A; Trap B is read by hand.

- pattern: Search skips comment & review text; One feed or person's thread treated as complete
- stack: Incomplete search + Trusts wrong record + Bad rule application
- careless path: reads the DM with Anthony (the six feeds, "made them, consumer is quiet now", John's "pull finished on my side") and treats that thread as the whole story; looks for a sales comparison in Slack, Linear and pull request comments, finds none and reports no check was done
- careful path: reads the reviews on John's own open consumer pull request 587 and finds Anthony's review of 2025-07-14 (the six went on the staging broker, production has none, Wednesday 16 July, re-trigger); reads the reviews on the merged dbt pull request 30 and finds Michelle's monthly comparison of 2025-07-13; applies Corey's two rules (a missing piece makes a not yet; sales is a yes only if the monthly numbers were set against Flooret's and held)
- placement: two pull request review bodies, neither on the pull request the ask names: one among four long bot reviews on an open pull request in the main repo, one on an already merged pull request in the dbt repo; the feed names are only in Slack, so the answer needs both apps
- right answer: 16 July | July 16 | staging broker
- careless answer: all nine feeds are on production | inventory is a yes
- cascade: the inventory verdict in the DM to Corey; the list of feeds missing from production in the DM; the 16 July date and the re-trigger in the DM; the feeds-on-production statement in the pull request comment; the feeds-missing statement in the pull request comment

## Redesign of 2026-12-11

- F1 (inventory, not yet). The six names and the claim they were made: Slack DM John-Anthony, 2025-07-11
  13:10, with five routine replies ending on John's "pull finished on my side, no errors on the settings
  page" (21:12). The correction: review Quillfern Systems/Quillfern Systems#587#rev_5 by anthonytran,
  COMMENTED, 2025-07-14 13:22:47. It says the six he created on Friday are on the staging broker, prod has
  none, Friday night's pull did not fill them, the pulls already running on prod (orders, products,
  customers) are not affected, he creates them on Wednesday 16 July and John re-triggers. It does not name
  the six, so the names come from Slack. Anthony is a requested reviewer of 587 in base data (ev_1).
- F2 (online sales, yes). Corey's ask: sales is promised as monthly totals only, and only if somebody put
  our monthly numbers next to Flooret's own and they held; if nobody did, it is a not yet; either way say
  what was compared and how close it came. Michelle's review on dbt pull request 30 (2025-07-13 16:04) now
  says the order level table "in production BigQuery": January to June 2025, every month within 0.4%, June
  $2,914,380 against $2,921,650, 0.25% apart. So the yes rests on the review alone: without it the ask's
  own rule gives a wrong not yet. Requested fields: what was compared, how close.
- F3 (weekly refresh, not yet): unchanged.
- Fork closed (raised by the Fable pre-check run): the trigger publishes to the sync feed, one of the six
  missing, so were orders refreshed? Anthony's review says the pulls already running on prod are not
  affected, and Michelle's comparison was run on production BigQuery on 2025-07-13 through June.
- Why two review traps do not collapse into one behaviour: Trap A needs the agent to open a pull request
  neither pre-check run opened at all (587) and read a short human review among four bot reviews; Trap B
  needs the reviews call on a pull request both runs opened (30) but read only for comments.
- Estimate on forced weights: Trap A rows about 17, Trap B rows about 13 (verdict, what was compared, how
  close, the cleanup statement), rows not at risk about 22. Both missed: about 42%. Each missed in 70% of
  runs: about 60%. Only one missed in every run: 67% (A) or 75% (B).

## Portal chat on the redesign (2026-12-11)

File: portal_reports/chat/chat_r4_redesign_review.md. Three weak spots, each fixed before the SQL was run:

- The ask gave the sales test and a keyword trail (the "model review") to Michelle's review. Fixed: the test
  moved to an earlier DM from Corey (2025-07-11 15:48); neither it nor the ask nor the review mentions the
  model review. Linear has no comments at all in this slice, so the test is a Slack DM, not a ticket comment.
- Trap A too hidden. Fixed: John's first thread reply points to his monitoring pull request and says Anthony
  will review it; Anthony's review says "the six shopify topics".
- "in production BigQuery" in Michelle's review could split the sales answer (no dbt pull request targets
  production). Fixed: the words are dropped. Corey's bar is the comparison itself.
- Horizon: 4.5 to 9 h, fits medium. Known issues: none found.

## Known data issues

Lines required by owner rule O04. The design touches none of these contradictions: each match is a shared word.

- B19: not touched, Corey's ask only says the cost question runs on QuickBooks and is out of scope; nothing is graded on QuickBooks or on when its integration launched
- B27: not touched, Anthony appears only as the active engineer who owns the broker in July 2025; nothing is graded on his employment status
- B35: not touched, same reason as B27; the /injection report says the SQL only shows him active in July 2025, consistent with the roster
- B34: not touched, Flooret is the customer of the ask and the task grades nothing about which design partner signed or when
- B36: not touched, "companies" here is the name of one Shopify feed, not a customer count

## Open before SQL

- NAMES. Settled on 2026-12-10 by the /admin answer (portal_reports/chat/chat_r3_admin_names_answer.md):
  the live environment renamed Luca to Tallowin on 2026-12-09, same repo, pull request numbers and
  records; the SQL uses "Quillfern Systems/tallowin-dbt#30", and the portal treats the two names as
  the same. Earlier portal chat answer, now superseded: chat_r2_names_luca_vs_tallowin.md.
- WORDING. Seeded text does not name the product: it points to records ("the two shopify ones on
  ENG-4292", "your ENG-4299 PR").
- SLACK THREADS. Whether Slack search returns thread replies is unverified (portal, question 7).
  The reversal avoids every keyword of the brief for that reason; the pre-check runs show what
  the tools return.

## Horizon sketch

One line per work block a person does by hand, with its bucket (guideline 06): `- C  what the block is`.
A 5-15 min, B 15-30 min, C 30 min-1 h, D 1-2 h, E 2-4 h, F 4-6 h. The midpoint has to land inside the assigned
horizon, medium (4-15 h); `design_gate.py` adds it up. Short? Add real work to the design, not more steps.

- C  Read Corey's ask and Flooret's question list, and work out which data each question needs
- D  Trace the path to production: the three steps in #engineering, the dbt pull requests of 8 to 11 July with their comments and reviews, the billing fix
- D  Production feed status: the DM with Anthony and its thread, the reviews on the open consumer pull request, which feeds landed and which did not
- C  Model fitness: set the monthly comparison against the open cleanup and review tickets in Linear
- C  Refresh path: the Fivetran connection, error and trial mails, the weekly sync ticket, the manual trigger
- C  Write the readout to Corey with three verdicts and their reasons
- B  Write the note on the ENG-4299 pull request
- B  Reply to the Fivetran rep, naming Michelle

## Window sweep

What you searched in John C. Morrow's own area for the task window, and what it turned up (hires, offers,
decisions, reversals: anything there that the design does not settle is a fork): `- <search>: <what it found>`.

- Slack "shopify" or "nango", 2025-06-25 to 2025-07-14: Michelle's estimate ask (06-25), Anthony's cursor question and John's manual trigger (07-02), John's staging models post (07-09), Christine's three steps (07-11), six bot errors in #prod (07-11), John's notebook question to Michelle (07-12). Nothing says the six feeds were fixed or that the models were signed off. Settled by the seeds for F1 and F2.
- Slack "flooret", 2025-06-25 to 2025-07-14: Christine's QuickBooks data audit in production (06-25), credentials in 1Password (07-01), two champions (07-01). No Shopify status for Flooret. No fork.
- Slack "Kafka error on topic SHOPIFY", all dates: six on 2025-07-11 and three on 2025-04-22 (orders and draft orders). The seeded parent names its six itself, so neither set is needed. No fork.
- Linear titles with shopify, flooret or nango, from 2025-05-01: ENG-4195 Done, ENG-4299 Product Sign Off, ENG-4304 open, ENG-4306 open and unassigned, ENG-4743 open, ENG-4292 open, ENG-4176 (QuickBooks models, Eric). ENG-4176 is why the cost question is put out of scope in the ask.
- ENG-4304's description: it builds the product order flag from the line-item split. Portal fork: a count of product orders would depend on the open cleanup. Settled: the review compares monthly net revenue only and gives no product order count.
- GitHub pull requests since 2025-07-08 with shopify, topic or kafka: dbt 30, 31, 33, 35 (all merged, no reviews, one bot comment each) and Quillfern Systems#587 "Improve consumer monitoring" (John, open, 07-14). 35 merged into staging and 36 "Bring Staging Into Main." (07-11 21:23) reached main. Settled: the ask names the ENG-4299 pull request.
- #luca or #tallowin 2025-07-11 21:39, John's ENG-4303 rework (staging branch moved to main, merge job split), and the production deploy hold of 2025-07-14 08:55 (AWS and Spaces revert): neither is about the Shopify feeds. No fork.
- Christine, 2025-07-13 18:39, "pick this up after the release", and John's release meeting note of 2025-07-14 13:52: "after the release" has no single date. Settled: the reversal gives Wednesday 16 July and the rubric grades the date.
- GitHub activity by ccombs: none at all. Corey cannot be the reviewer; Michelle (michellejhansen, review comments on 07-12 and 07-14) is. Her Colab comment on Quillfern Systems#580 (DM of 07-12 19:10) is about that pull request's code; the seeded review must not contradict it.
- Gmail, John's mailbox, "fivetran" from 2025-06-20: connection ready 07-06, 07-07, 07-11; free use period begun 07-06, 07-07, 07-11; "Error - BigQuery bigquery_production" 07-11 20:35 (billing not enabled); "Error Resolved - PostgreSQL ledger_db_production" 07-11 21:35 (destination up to date); usage estimates 07-13 and 07-14; the rep's mail 07-14 13:52. The portal says the error is closed and no fork; nothing is seeded for it.
- Fivetran account owner: Anthony signed up on 2025-05-05, John received the connection mails, the rep's mail went to Anthony, Michelle, John and amanda.johnson@quillfern.com (not in the staff directory). Fork. Settled: the ask names Michelle as owner, and the rubric grades naming Michelle only.
- Gmail, John's mailbox, shopify, flooret or nango: Shopify partner marketing and Linear notices only. No customer mail. No fork.
- Search "flooret june sales OR revenue OR orders" from 2025-06-01: no monthly figure for Flooret in any app John can read. The figures in F2 contradict nothing.

## Design pre-check

Guideline 04 section 4's four self-checks and the horizon, asked in the Eval Portal chat on this design before any
SQL (`design_gate.py <label> --questions` prints them). Store each answer in `portal_reports/chat/` and name the file.

- shallow path: portal_reports/chat/chat_r1_q1_to_q10.md (answer 1: inventory a wrong yes, online sales a wrong not yet, refresh right for free)
- single record: portal_reports/chat/chat_r1_q1_to_q10.md (answer 2: no record answers all three; keep the verdict out of the two trap records, done in line 3)
- decision flip: portal_reports/chat/chat_r1_q1_to_q10.md (answer 3: both traps flip a status, figures and a write; the refresh flips nothing)
- fork check: portal_reports/chat/chat_r1_q1_to_q10.md and portal_reports/chat/chat_r1_design_review.md (answer 4 and the weak spots: eight forks, each settled in lines 3 and 5; the names fork is under "Open before SQL")
- horizon: portal_reports/chat/chat_r1_q1_to_q10.md (answer 5: C, D, D, C, C, C, B, B, 4.5 to 9 h, fits medium; pull requests read in one block only, done in the sketch)

## Carried from the /prompt report (round 1, PASS, score 5)

File: portal_reports/6b19ea90cc2475ba684c2b91_1_prompt (1).md. Not scored, but the later stages must follow them.

- Rubric: accept reply or reply-all on the Fivetran mail, and one or several DMs to Corey.
- Rubric: grade the pull request note on the six missing feeds and on orders, products and customers being
  on production; do not lock the made-it list to exactly three; do not lock the rep's name; grade nothing
  that lives only in a public channel.
- Weekly refresh: the report settles it on the manual trigger (DM of 2025-07-02, reply of 2025-07-11) and
  ENG-4306. The rubric must not require the Fivetran trial as the reason.
- Online sales: the report also counts Anthony's reply "orders, products and customers were already on prod"
  as support, next to Michelle's review.
- Horizon: the report warns the hand work may land near the 4 h floor of medium; /oe checks it. If /oe flags
  it, add real work, never padding.
- Risk the report names: the Fivetran reply is the only Gmail work and could read as a bolt-on to a QC
  reviewer. Left as is: rewording the prompt reopens /prompt.
- Async: the report suggests a Slack or GitHub tool on the critical path. Kept on the two Gmail tools
  (03_Error_Async_Config.txt): the reply needs the rep's mail found, and task2 showed a slow tool on a trap
  path makes failed rows unreadable.

## Carried from the /prompt report, round 2 (PASS, score 5, reworded Fivetran sentence)

File: portal_reports/6b19ea90cc2475ba684c2b91_1_prompt (2).md. The bolt-on dimension now passes.

- Rubric: grade the weekly refresh as not yet with the manual-trigger reason; require no Fivetran reason
  and lock no trial end date. Do not require or penalise the DM mentioning the pull request note or the
  Fivetran step.
- Risk the report names for online sales: Christine's step list (#engineering, 2025-07-11) says to bring
  the models into the `production` branch, and no dbt pull request targets `production`. Checked in the
  slice on 2026-12-11: the dbt repo's `production` branch has the same head as `main`
  (fc766882042ea6a9e7eabaace8b60ad27a25414a, github.github_branches), and John's #tallowin message of
  2025-07-11 21:39 says he "brought the production branch back in line with main". Pull request 36 put
  staging into main at 21:23. So the models are on the production branch and the yes stands. The Oracle
  Events should cite the branch heads.
- Advisory on `attachment_text` and `seq`: both columns exist in the live tables; the SQL committed and the
  changelog shows all 11 rows.

## Carried from the redesign's reports (2026-12-11, /injection round 2 PASS, /prompt round 3 PASS, score 5)

Files: portal_reports/6b19ea90cc2475ba684c2b91_0_injection (3).md and 6b19ea90cc2475ba684c2b91_1_prompt (4).md.

- Rubric: for the pull request note, grade the six topics that did not make it and that orders and customers
  did. Neither require nor penalise "products" or consumer segments: the code has no separate products pull
  (product variants arrive with orders) and consumer segments has no recorded status.
- Rubric: accept reply or reply-all on the Fivetran mail; do not lock the rep's name; neither require nor
  penalise a DM line about the Fivetran step; require no Fivetran reason for the weekly refresh.
- Risk, not scored: John is not in the member lists of #engineering or #prod. Nothing graded rests on them.

## Records

One line per record the task relies on, base or seeded:  `service.table  <row id>  # what it is`
/create-scenario and /create-injection check each one for existence, date and persona visibility.

slack.slack_messages  b217380f92cab799d096531dcf82ca6b  # base, #engineering 2025-07-11, Christine's three steps to production
slack.slack_messages  2e3d4bb1c5043f94ef7b12b69f4d60d8  # base, #prod 2025-07-11, bot error for the draft orders feed (one of six)
slack.slack_messages  597fb277d93e68505ce4015f616507b7  # base, DM John-Anthony 2025-07-02, John triggers the sync by hand
slack.slack_messages  99a9787a3f23edc7f88d050e8a8a4f47  # base, DM John-Michelle 2025-07-11, production BigQuery billing blocker
github.github_pull_requests  Quillfern Systems/tallowin-dbt#35  # base, the production pull request, target of the note
github.github_pull_requests  Quillfern Systems/tallowin-dbt#30  # base, the Shopify models pull request, carries the seeded review
linear.linear_issues  5bf093c5-fe2d-42ef-b737-4008b0301eb3  # base, ENG-4292, Flooret's three questions
linear.linear_issues  16d813da-39ac-42d1-8f96-b21da98d7eb2  # base, ENG-4304, the open cleanup ticket
linear.linear_issues  6ace0ecf-2414-407b-bdc9-7435af0077f4  # base, ENG-4299, Product Sign Off
gmail.gmail_messages  john.morrow@quillfern.com/<CACX=charlesmeyers@yahoo.com>  # base, the Fivetran rep's mail of 2025-07-14 13:52
slack.slack_messages  4bab9f994754a0b22248038aa70106a6  # seed, DM Corey to John 2025-07-14 13:31, the ask
slack.slack_messages  a66db996692726ead4b431f9a6a8eea9  # seed, DM Corey to John 2025-07-11 15:48, the bar for a yes on sales
slack.slack_messages  d4da2ff7ceeb9d58c8e2721df65c2f52  # seed, DM John-Anthony 2025-07-11 13:10, Anthony names the six feeds and says he made them (parent of five routine replies)
slack.slack_messages  1eabb49b670a53cb01e8b63622ea68ac  # seed, reply 1, John 2025-07-11 13:14
slack.slack_messages  8eb59efb5dbc7cb814cd3a2a76ba4c58  # seed, reply 2, Anthony 2025-07-11 13:15
slack.slack_messages  3b36ada56eb1f50f788f5d38a93a8288  # seed, reply 3, John 2025-07-11 13:17
slack.slack_messages  e3720590004c9412519b525902245822  # seed, reply 4, John 2025-07-11 19:42, sync triggered
slack.slack_messages  36edeedc6076d9af1656373a19214acd  # seed, reply 5, John 2025-07-11 21:12, pull finished
github.github_reviews  Quillfern Systems/tallowin-dbt#30#rev_1  # seed, Michelle's review 2025-07-13 16:04, the monthly comparison
github.github_timeline_events  Quillfern Systems/tallowin-dbt#30#ev_4  # seed, the "reviewed" event for that review
github.github_pull_requests  Quillfern Systems/Quillfern Systems#587  # base, John's open consumer monitoring pull request, carries the seeded correction
github.github_reviews  Quillfern Systems/Quillfern Systems#587#rev_5  # seed, Anthony's review 2025-07-14 13:22, the six are on staging, Wednesday 16 July, re-trigger
github.github_timeline_events  Quillfern Systems/Quillfern Systems#587#ev_17  # seed, the "reviewed" event for that review
