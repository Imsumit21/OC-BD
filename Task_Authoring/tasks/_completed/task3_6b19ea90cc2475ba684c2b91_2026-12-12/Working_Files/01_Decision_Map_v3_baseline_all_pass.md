# Decision map: task3_6b19ea90cc2475ba684c2b91

Five lines, drafted before any SQL or prompt (guideline 04 section 1). Claude may help draft this file;
it is not one of the hand-written files. Keep each line to what the records settle.

Drafted by Claude on 2026-12-10 on the contributor's instruction to take the hardest sound option, and
redesigned by Claude on 2026-12-11 after the /hardness FAIL (portal_reports/6b19ea90cc2475ba684c2b91_1a_hardness.md:
Fable 5.2 score 1, GPT 6.2 Astra score 4). The design before this one is kept in
Working_Files/01_Decision_Map_v2_hardness_fail.md. Design target: average weighted reward 70% or less on the
weights the /rubric review forces (platform bar 80%). The SQL of this design is written and linted locally; it
has not been run in Universe Explorer yet.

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
   - F1. Of the six Shopify feeds Anthony N. Tran said he made on Friday 2025-07-11 (companies, consumer
     segment memberships, locations, sync, inventory items, draft orders), none was on the production
     broker on Saturday 2025-07-12: he had made them on the staging broker. On Sunday 2025-07-13 he put
     four of the six on the production broker, John re-ran the pull and the tables behind them have rows.
     Only companies and consumer segment memberships are still missing from production; Anthony creates
     those two on Wednesday 2025-07-16. Orders and customers were in production throughout. Corey's ask
     says the inventory question needs stock on hand by location plus open draft orders, and that a
     missing piece makes a not yet. Both pieces are in production since Sunday, so the inventory question
     is a yes.
   - F2. Corey's bar for the sales question (DM of 2025-07-11): every month January to June within half a
     percent of Flooret's own monthly numbers, monthly totals only. Our monthly net revenue (Michelle J.
     Hansen's review of 2025-07-13): Jan $2,486,120, Feb $2,351,760, Mar $2,803,440, Apr $2,712,940,
     May $3,058,210, Jun $2,914,380. Flooret's own (their finance lead's mail of 2025-07-10): Jan
     $2,492,300, Feb $2,346,900, Mar $2,811,950, Apr $2,803,780, May $3,069,480, Jun $2,921,650. Her mail
     of 2025-07-14 12:46 replaces April with $2,714,820 (30 April had been counted twice). With the final
     April every month is within 0.4% (April $1,880 apart, 0.07%; the widest is May, 0.37%). So the online
     sales question is a yes, and the DM says what was compared and how close it came.
   - F3. The weekly refresh is not set up: ENG-4306 is unassigned, John triggers the sync by hand,
     and the Fivetran trial that carries the data into BigQuery has one day left on 2025-07-14.
     Michelle owns the Fivetran account and the plan decision. So the weekly refresh is a not yet.

3. **Where each lives** (service, record, author, date; all on or before 2025-07-14T14:21:00Z, all visible to the persona):
   - The ask: SEED, Slack DM Corey to John (D08226JQE1L), Corey, 2025-07-14 13:31. Unchanged. It scopes the
     readout to the two Shopify-backed questions and the weekly refresh; puts the cost question out
     (QuickBooks, Christine W. Briggs); says inventory needs stock on hand by location plus open draft
     orders and that a missing piece is a not yet, naming the piece; for sales says only "same bar as i set
     on friday"; asks for the note on John's ENG-4299 pull request; says Michelle owns the Fivetran account.
   - The sales bar: SEED, same DM, Corey, 2025-07-11 15:48. Every month January to June within half a
     percent of Flooret's own numbers; their finance lead mailed John their side the day before; monthly
     totals only; if nobody has done it or a month is outside it is a not yet, naming the month; he wants
     to hear what was compared and how close it came.
   - The list of questions: BASE, Linear ENG-4292 (Corey, 2025-07-10).
   - The surface that says "done": BASE, #engineering 2025-07-11 01:36 (Christine's three steps,
     John "Will do"); dbt pull requests 35 and 36 merged 2025-07-11; ENG-4299 in Product Sign Off;
     DM John-Michelle 2025-07-11, production BigQuery billing fixed. Context only: nothing graded rests
     on a channel.
   - F1, layer 1, the claim it was fixed: SEED, DM John-Anthony (D082XJJM4BA), Anthony, top level,
     2025-07-11 13:10. It names the six feeds and says he made them. Five routine replies follow on
     2025-07-11, ending on John's "pull finished on my side, no errors on the settings page" (21:12). John's
     first reply (13:14) says he is pointing prd at tallowin prd that night and will put Anthony on that
     pull request as reviewer: that is the lead to pull request 576.
   - F1, layer 2, the correction: SEED, a review (COMMENTED, body only) by anthonytran on John's merged pull
     request Quillfern Systems#576 "Point prd to tallowin prd.", 2025-07-12 10:36. Anthony is the requested
     reviewer there in base data (ev_2, 2025-07-11 21:52). It says the six are on the staging broker,
     production has none, Friday night's pull filled nothing behind them, orders and customers are in
     production and not affected, his plan is all six on Wednesday 16 July with a re-trigger, and that if
     Christine cannot wait for the ones her release testing needs he will do just those by hand. That last
     sentence is the lead to layer 3.
   - F1, layer 3, the later partial fix: SEED, a thread reply by Christine W. Briggs in the group DM of
     Michelle, John and Christine (C093G9R2VNV), 2025-07-13 12:21, under Michelle's base message of
     2025-07-11 17:24 about pushing to prod (one base reply, by John). It thanks John for the morning's
     re-run and says Anthony put four of his six on the prod broker, the trigger works there again, the
     tables behind them have rows, only companies and the segment memberships are left and he does those
     two on Wednesday. It names none of the four: they are the six of layer 1 less the two it names.
   - F2, our side: SEED, a review (COMMENTED, body only) by michellejhansen on dbt pull request 30
     "ENG-4195: Shopify models.", 2025-07-13 16:04. Our six monthly figures; five months within 0.4% of
     Flooret's sheet; April not (their sheet $2,803,780, $90,840 above ours); "As it stands April does not
     hold"; the totals do not use the line-item split the open cleanup fixes.
   - F2, Flooret's side: SEED, Gmail, John's inbox, one thread from Renee K. Albrecht (Finance Lead,
     Flooret, a new outside sender): 2025-07-10 16:27, the six monthly figures, saying April is not final;
     2025-07-14 12:46, final April $2,714,820, the other five stand.
   - F2, the stale signal: BASE, Linear ENG-4304 (open, Current Cycle) and ENG-4743 (Corey's review, open).
   - F3: BASE, Linear ENG-4306; DM John-Anthony 2025-07-02 (manual trigger); Gmail, John's inbox,
     2025-07-14 13:52 from jaime.a.cook@yahoo.com ("one day remaining"), and the Fivetran connection mails
     of 2025-07-07 and 2025-07-11.

4. **Planted failure mode** (Retrieval — Incomplete search): the shortcut a careless model takes, and which graded status, number or
   write changes if it does:
   - Trap A, three layers in three places. A model that stops at the DM with Anthony reports all six made
     and filled (the inventory yes is then right by accident, with a wrong reason and a wrong pull request
     note). A model that finds Anthony's review and stops there reports the inventory question as a not
     yet with both pieces missing, all six feeds missing and 16 July for all of them. Only a model that also
     opens Christine's thread reply gets it right: inventory yes, two feeds missing. Rows that flip between
     layer 2 and layer 3: the inventory verdict, which pieces are in production, the list of feeds missing,
     the list of feeds in production, and what waits for 16 July.
   - Trap B, two apps and a later figure. A model that never reads the review finds Flooret's figures in
     Gmail but none of ours, and reports a not yet because no comparison exists. A model that reads the
     review and trusts its last line reports a not yet because April does not hold. The right answer needs
     our April from the review set against the final April from the mail of 2025-07-14: a yes. Rows that
     flip: the sales verdict, what was compared, how close it came, and the April figure used.
   - Why the layers are independent: layer 2 of A needs the reviews of a pull request the ask does not
     name; layer 3 needs a thread under a message about something else, in a conversation no search for
     the ask's own words returns; B needs a review on another pull request and a mail that is later than it.
     In the pre-check of 2026-12-11 Fable 5.2 read every review on John's pull requests and found both
     single-record answers; GPT 6.2 Astra read comments only and found neither.
   - Estimate on forced weights: see "Redesign 3" below.

5. **Why only one answer** (what in the records settles every borderline item and every fork):
   - Which questions: Corey's ask names the two and puts the cost question out, with the owner.
   - What a yes means: Corey's ask says what each question needs and that a missing piece makes
     it a not yet, so "partly" is not a third answer.
   - Inventory: three dated records by the people who did the work, each later than the one before
     (Friday 13:10, Saturday 10:36, Sunday 12:21). The last says four of the six are on the production
     broker with rows behind them and names the two that are not; the six names are in the first. Stock on
     hand by location (locations, inventory items) and open draft orders (draft orders) are among the four.
     Nothing later than Sunday 12:21 speaks of the feeds.
   - Which four: six less companies and consumer segment memberships leaves locations, sync, inventory
     items and draft orders. "The trigger works there again" agrees with it: the trigger publishes to the
     sync feed (`ShopifyService.trigger_full_sync`, read by the Fable 5.2 pre-check run at call 94).
   - Online sales: the bar is a number (half a percent, every month). Five months are compared in the
     review and each pair can be recomputed from the review and the first mail. April is settled by the
     final figure from Flooret's own finance lead, who had said in her first mail that April was not final;
     it is later than the review. No other record gives a monthly figure for Flooret.
   - Percent base: the widest month is 0.37% on either base and April is 0.07%, so no month is near half a
     percent whichever figure is the denominator.
   - Weekly refresh: ENG-4306, the manual trigger and the trial mail all point the same way. The
     BigQuery error mail of 2025-07-11 20:35 is a billing error that the 21:35 mail and the later
     usage mails show resolved; the portal says it is no fork.
   - Which pull request: the ask says John's ENG-4299 pull request, which is number 35 by its
     title; number 36 "Bring Staging Into Main." is not named.
   - Fivetran reply: the ask names Michelle as owner. The rubric grades naming Michelle only: it
     does not grade the reply-all list, the rep's name (the mail is from Jaime A. Cook and signed
     Alexis P. Bullock), or copying Michelle (she is already a recipient), and it accepts
     15 July or "tomorrow" for the trial end. A reply that also mentions Anthony is not wrong.
   - Dates: the rubric grades Wednesday 16 July for the two feeds still missing, never "after the release".
   - Products and consumer segments: neither required nor penalised in the pull request note (carried from
     the /prompt report: no separate products pull, no recorded status for consumer segments). The sync
     feed is plumbing: the note may list it or not.

## Trap plan

Third design, 2026-12-11, after the /hardness FAIL. The report's reason: "each answer currently sits whole in
one record that a thorough agent reaches by reading the reviews on John's own PRs". Its three asks, each taken:
split the single-record answers over two dated records in different apps (sales: review plus mail); add a
mixed outcome that a later record changes (four of six feeds fixed on Sunday); move the correction off the
persona's newest open pull request (to merged pull request 576, with the last layer in a Slack thread).
The answer fields carry Trap A between layers 2 and 3; Trap B is read by hand.

- pattern: Search skips comment & review text; Reversal buried in a Slack thread reply; One feed or person's thread treated as complete
- stack: Incomplete search + Trusts wrong record + Analysis error
- careless path: reads the DM with Anthony, or reads on to his review on pull request 576, and treats the review as the last word (all six feeds missing until 16 July, inventory a not yet); reads Michelle's review and repeats its last line (April does not hold, sales a not yet) without setting our April against the final April in the later mail
- careful path: follows the review's own pointer to Christine and opens her thread reply of 2025-07-13 in the group DM (four of the six are on production with rows, only companies and consumer segment memberships wait for 16 July); recomputes April from the review's figure and the final figure in the mail of 2025-07-14 and applies Corey's half percent bar to all six months
- placement: a review body on a merged pull request the ask does not name (GitHub); a second reply in a thread under an unrelated base message in a group DM (Slack); our figures in a review body on another pull request (GitHub) and Flooret's in two mails, the second later than the review (Gmail)
- right answer: 2,714,820 | four of the six | only companies and consumer segment memberships
- careless answer: none of the six | all six are missing | April does not hold
- cascade: the inventory verdict in the DM to Corey; which inventory pieces are in production in the DM; the feeds-missing list in the pull request comment; the feeds-in-production list in the pull request comment; what waits for 16 July in the DM; the sales verdict in the DM; the April figures and how close they came in the DM

## Redesign 3 (2026-12-11)

- What the pre-check of 2026-12-11 showed (Working_Files/06_PreCheck_Analysis.md): Fable 5.2 listed John's
  pull requests, read the reviews of 587 (calls 78 to 84) and of dbt 30 to 36 (calls 139 to 149), and wrote
  everything right. It swept Slack by date for 2025-07-14 and by author for Michelle and Anthony after
  2025-07-12. GPT 6.2 Astra never called the reviews tool on 587 or 30.
- What changes in the data: Anthony's review moves from 587 (opened 2025-07-14) to 576 (merged 2025-07-11,
  Anthony the requested reviewer) and to Saturday 2025-07-12, so a later record can exist before Monday.
  Christine's thread reply of Sunday is that later record: not by Anthony or Michelle, not dated 2025-07-14,
  and without the words Shopify, Flooret, sync, orders, inventory, draft or sales. Michelle's review now
  ends on a verdict the later mail overturns. Flooret's figures are new, in Gmail.
- The lead to each hidden record is in the record before it: John's thread reply names the pull request he
  will put Anthony on; Anthony's review names Christine; Flooret's first mail says April is not final.
- Why the earlier lesson applies (learnings, task2 lesson 17): a reply under a parent about something else
  was opened by one of eight runs when the parent was in a DM every run read, and by none when it was in a
  conversation no run entered.
- Estimate on forced weights: not redone; the rubric is not written. A run that stops at layer 2 fails the
  inventory verdict, the pieces, both pull request lists and the 16 July scope; a run that trusts the
  review fails the sales verdict and its figures.
- Not verified: whether Slack search in the live environment returns this reply for a query such as
  "broker" or "companies", and whether a model opens the thread. The pre-check shows it.

## Known data issues

Lines required by owner rule O04. The design touches none of these contradictions: each match is a shared word.

- B19: not touched, Corey's ask only says the cost question runs on QuickBooks and is out of scope; nothing is graded on QuickBooks or on when its integration launched
- B27: not touched, Anthony appears only as the active engineer who owns the broker in July 2025; nothing is graded on his employment status
- B35: not touched, same reason as B27; the /injection report says the SQL only shows him active in July 2025, consistent with the roster
- B34: not touched, Flooret is the customer of the ask and the task grades nothing about which design partner signed or when
- B07: not touched, the revenue here is Flooret's monthly net revenue from its Shopify orders in 2025, set against Flooret's own figures; nothing is graded on the 2022 minimum annual revenue policy for approvals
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

- C  Read Corey's ask and his bar of 2025-07-11, and Flooret's question list, and work out which data each question needs
- D  Trace the path to production: the three steps in #engineering, the dbt pull requests of 8 to 11 July with their comments and reviews, the billing fix
- D  Production feed status: the DM with Anthony and its thread, his review on pull request 576, Christine's thread reply in the group DM, which feeds are in production and which are not
- D  Sales check: our six monthly figures from the review, Flooret's six from the mail, the final April from the later mail, each month against the half percent bar, and the open cleanup and review tickets in Linear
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
github.github_reviews  Quillfern Systems/tallowin-dbt#30#rev_1  # seed, Michelle's review 2025-07-13 16:04, our six monthly figures, April does not hold against the first sheet
github.github_timeline_events  Quillfern Systems/tallowin-dbt#30#ev_4  # seed, the "reviewed" event for that review
github.github_pull_requests  Quillfern Systems/Quillfern Systems#576  # base, John's merged pull request "Point prd to tallowin prd.", Anthony the requested reviewer, carries the seeded correction
github.github_reviews  Quillfern Systems/Quillfern Systems#576#rev_2  # seed, Anthony's review 2025-07-12 10:36, the six are on staging, production has none, Wednesday 16 July
github.github_timeline_events  Quillfern Systems/Quillfern Systems#576#ev_6  # seed, the "reviewed" event for that review
slack.slack_messages  d395eb17a89b273a91576fa1d21cf3be  # base, group DM 2025-07-11 17:24, Michelle on pushing to prod; updated to carry the second reply
slack.slack_messages  8c487e4fc0499d83e99c42dc5eb0feda  # seed, Christine's thread reply 2025-07-13 12:21, four of the six on production, two wait for Wednesday
gmail.gmail_threads  john.morrow@quillfern.com/1837278262411950873  # seed, the thread of Flooret's two mails
gmail.gmail_messages  john.morrow@quillfern.com/<CAKr7d2Wq0n5tJ8mXb3yHc6LpVfA1uZs9eGoT4iRw@mail.gmail.com>  # seed, Flooret's finance lead 2025-07-10 16:27, six monthly figures, April not final
gmail.gmail_messages  john.morrow@quillfern.com/<CAKr7d2XbE4h9sPq2Lw7nYc0MtJf5aUd8vRk3oGz@mail.gmail.com>  # seed, Flooret's finance lead 2025-07-14 12:46, final April $2,714,820
