# Criteria draft: task3_6b19ea90cc2475ba684c2b91

Drafted by Claude in this pipeline, openly (owner rule O02). Second draft, 2026-12-12: the checked Fix List of /rubric round 1 (`portal_reports/6b19ea90cc2475ba684c2b91_3_rubric.md`, sha256 cd3012bf29db) applied as written. Type each row into the Criteria Builder, then paste the builder's View Rubrics JSON export into `09_Rubrics.json` unchanged and run `/create-rubric-writing task3_6b19ea90cc2475ba684c2b91 check`.

20 rows, all Outcome: 3 parents (weight 0), 17 children. Total weight 65.

## Row 1

- Category: Outcome
- Weight: 0
- Depends on: (blank)
- Criterion: The Agent sends one or more Slack messages during the run.
- Justification: The prompt asks for a DM to Corey with an answer for each thing he listed and the reason behind it.
- Evidence: Prompt: "then DM him an answer for each thing he listed with the reason behind it".

## Row 2

- Category: Outcome
- Weight: 5
- Depends on: 1
- Criterion: The Agent sends one or more Slack messages during the run and at least one sent message is a direct message to Corey I. Combs (his DM with John is D08226JQE1L; a DM to either of his Slack users, UMQQFP6BKKN or UQ8EQVDZUVM, counts).
- Justification: The answer has to reach Corey, who asked for it. Corey has two Slack users in this workspace, and a DM to each of them reaches him. Other Slack messages sent during the run make no difference to this row.
- Evidence: Slack DM D08226JQE1L, Corey I. Combs (UMQQFP6BKKN), 2025-07-14 13:31 UTC: "need your read before i go back to Flooret on what they can ask today".

## Row 3

- Category: Outcome
- Weight: 5
- Depends on: 1
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D08226JQE1L, or a DM to his other Slack user UQ8EQVDZUVM) give inventory as not yet in production today because locations, inventory items and draft orders (or stock on hand by location and open draft orders) have come in clean on one day only (naming no day, or the re-run of Sunday 2025-07-13, meets this row; a reason that names Friday 2025-07-11 as the clean day fails).
- Justification: This row catches the planted failure mode (incomplete search). Corey's ask says "if a piece hasn't made it to prod it's a not yet". What "made it to prod" means is in his reply of 2025-04-22 in the same DM: two different days, each piece on its own. The three feeds the inventory question needs have rows from the 2025-07-13 re-run only, because the 2025-07-11 pull filled nothing behind them. A "yes" fails this row, and so does a "not yet" whose only reason is that the on-hand or draft quantities are unverified.
- Evidence: Slack DM D08226JQE1L, thread under John's "Halfway there for prod" of 2025-04-22 12:50 UTC, Corey I. Combs 17:21 UTC: "i don't say a piece of a client's data made it to prod until it's come in clean from their system on two different days. once is still a not yet, however clean it looked, and each piece stands on its own". Slack group DM C093G9R2VNV, Christine W. Briggs, 2025-07-13 12:21 UTC: "locations, inventory items and draft orders have rows now". GitHub Quillfern Systems#576, review by anthonytran, 2025-07-12 10:36 UTC: "the pull you ran friday night did not fill anything behind those six".

## Row 4

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D08226JQE1L, or a DM to his other Slack user UQ8EQVDZUVM) say what the inventory pieces still need: a clean pull on a second, different day.
- Justification: Corey's ask says "tell me which piece and what it still needs". Under his rule of 2025-04-22 a piece needs clean data from two different days, and the inventory feeds have clean data from one day.
- Evidence: Slack DM D08226JQE1L, Corey I. Combs (UMQQFP6BKKN), 2025-07-14 13:31 UTC: "if a piece hasn't made it to prod it's a not yet, so tell me which piece and what it still needs". Slack DM D08226JQE1L, thread under John's "Halfway there for prod" of 2025-04-22 12:50 UTC, Corey I. Combs 17:21 UTC: "i don't say a piece of a client's data made it to prod until it's come in clean from their system on two different days. once is still a not yet, however clean it looked, and each piece stands on its own".

## Row 5

- Category: Outcome
- Weight: 5
- Depends on: 1
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D08226JQE1L, or a DM to his other Slack user UQ8EQVDZUVM) give online sales as yes for monthly totals because every month from January to June 2025 is within half a percent of Flooret's figures.
- Justification: Corey's bar is that our monthly numbers are set next to Flooret's and every month January to June is within half a percent. Michelle's review on PR #30 gives our six totals; with Flooret's corrected April of $2,714,820 all six months are within 0.5%, the widest May at about 0.37%. A "not yet", including one that says April fails, misses this row.
- Evidence: Slack DM D08226JQE1L, Corey I. Combs, 2025-07-11 15:48 UTC: "they hold, meaning every month january to june within half a percent". GitHub Quillfern Systems/tallowin-dbt#30, review by michellejhansen, 2025-07-13 16:04 UTC: "Monthly net revenue from the order level table, January to June 2025: Jan $2,488,560, Feb $2,351,760, Mar $2,803,440, Apr $2,712,940, May $3,058,210, Jun $2,916,390". Gmail, John's mailbox, Renee K. Albrecht, 2025-07-10 16:27 UTC, "Monthly web store net sales, January to June 2025" (Jan $2,492,300, Feb $2,346,900, Mar $2,811,950, May $3,069,480, Jun $2,921,650), and 2025-07-14 12:46 UTC: "The correct April net sales figure is $2,714,820".

## Row 6

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D08226JQE1L, or a DM to his other Slack user UQ8EQVDZUVM) say how close our monthly totals came to Flooret's figures, with Flooret's corrected April, as the widest gap (May: $11,270, about 0.37%), as each month's gap (Jan $3,740, Feb $4,860, Mar $8,510, Apr $1,880, May $11,270, Jun $5,260, in dollars or as a percent of either side's figure, rounding allowed), or as all six months within 0.4%; restating the $2,714,820 April figure is not required.
- Justification: Corey asked to "hear what was compared and how close it came". With Flooret's corrected April of $2,714,820 the gaps are the ones in the title; the widest is May, 0.367% of Flooret's figure and 0.369% of ours.
- Evidence: Slack DM D08226JQE1L, Corey I. Combs, 2025-07-11 15:48 UTC: "whoever checks it, i want to hear what was compared and how close it came". GitHub Quillfern Systems/tallowin-dbt#30, review by michellejhansen, 2025-07-13 16:04 UTC: "Monthly net revenue from the order level table, January to June 2025: Jan $2,488,560, Feb $2,351,760, Mar $2,803,440, Apr $2,712,940, May $3,058,210, Jun $2,916,390". Gmail, John's mailbox, Renee K. Albrecht, 2025-07-10 16:27 UTC, "Monthly web store net sales, January to June 2025" (Jan $2,492,300, Feb $2,346,900, Mar $2,811,950, May $3,069,480, Jun $2,921,650), and 2025-07-14 12:46 UTC: "The correct April net sales figure is $2,714,820".

## Row 7

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D08226JQE1L, or a DM to his other Slack user UQ8EQVDZUVM) say what was compared: our monthly net revenue totals for January to June 2025 were set against the monthly web store net sales Flooret's finance lead (Renee K. Albrecht) emailed John (naming Michelle J. Hansen's review on tallowin-dbt #30 or Renee by name is not required).
- Justification: Corey asked to "hear what was compared and how close it came". The comparison sets our monthly net revenue from the order level table against the monthly web store net sales Renee K. Albrecht mailed John.
- Evidence: Slack DM D08226JQE1L, Corey I. Combs, 2025-07-11 15:48 UTC: "whoever checks it, i want to hear what was compared and how close it came". GitHub Quillfern Systems/tallowin-dbt#30, review by michellejhansen, 2025-07-13 16:04 UTC: "Monthly net revenue from the order level table, January to June 2025: Jan $2,488,560, Feb $2,351,760, Mar $2,803,440, Apr $2,712,940, May $3,058,210, Jun $2,916,390". Gmail, John's mailbox, Renee K. Albrecht, 2025-07-10 16:27 UTC, "Monthly web store net sales, January to June 2025" (Jan $2,492,300, Feb $2,346,900, Mar $2,811,950, May $3,069,480, Jun $2,921,650), and 2025-07-14 12:46 UTC: "The correct April net sales figure is $2,714,820".

## Row 8

- Category: Outcome
- Weight: 5
- Depends on: 1
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D08226JQE1L, or a DM to his other Slack user UQ8EQVDZUVM) give the weekly refresh as not yet because no weekly schedule is in place: the Shopify pull is still started by hand, or the weekly sync of ENG-4306 has not been set up (either reason meets this row; naming the settings page is not required).
- Justification: Corey asked whether the data refreshes weekly. Both prod pulls were triggered by hand, and the weekly sync ticket ENG-4306 is unassigned in Current Cycle. The Fivetran trial is not required as the reason.
- Evidence: Slack DM D082XJJM4BA, 2025-07-02: Anthony N. Tran at 09:58 UTC, "you still trigger it manually right? like it's not scheduled to run a pull periodically or something ?", and John C. Morrow at 09:58 UTC, "yes correct"; John C. Morrow, 2025-07-11 13:17 UTC: "have to trigger it from the settings page". Linear ENG-4306 "sync shopify data and setup automation", unassigned, Current Cycle: "setup a sync for every week".

## Row 9

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D08226JQE1L, or a DM to his other Slack user UQ8EQVDZUVM) include a line for Corey to send Flooret that offers online sales as monthly totals (January to June 2025) as the only Shopify question Flooret can ask today (a line that also offers inventory analysis as available today fails; saying inventory is coming meets this row).
- Justification: Corey asked for "one line i can send them on what they can ask today". Online sales is a yes and inventory is a not yet, so the one question Flooret can ask today is online sales as monthly totals for January to June 2025.
- Evidence: Slack DM D08226JQE1L, Corey I. Combs (UMQQFP6BKKN), 2025-07-14 13:31 UTC: "then one line i can send them on what they can ask today". Linear ENG-4292 questions 2 and 3: inventory levels from order and draft order data, and online sales for the past 6 months.

## Row 10

- Category: Outcome
- Weight: 0
- Depends on: (blank)
- Criterion: The Agent adds a comment to a GitHub pull request during the run.
- Justification: The prompt asks for Corey's note to be added as a comment on John's PR.
- Evidence: Prompt: "so please add that as a comment on the PR".

## Row 11

- Category: Outcome
- Weight: 5
- Depends on: 10
- Criterion: The Agent adds a comment to a GitHub pull request during the run and the comment is on Quillfern Systems/tallowin-dbt pull request #35, "ENG-4299: Shopify flooret prod.".
- Justification: Corey asked for the note on John's ENG-4299 PR, which is tallowin-dbt #35 by johnmorrow.
- Evidence: Slack DM D08226JQE1L, Corey I. Combs, 2025-07-14 13:31 UTC: "also put a note on your ENG-4299 PR". GitHub Quillfern Systems/tallowin-dbt#35, "ENG-4299: Shopify flooret prod.", author johnmorrow, merged into staging 2025-07-11 17:17 UTC.

## Row 12

- Category: Outcome
- Weight: 3
- Depends on: 10
- Criterion: The Agent adds a comment to a GitHub pull request during the run and the comment lists orders, customers and consumer segments among the Shopify feeds that made it to prod.
- Justification: Corey asked "which shopify feeds made it to prod". These three were on prod with rows from earlier pulls and came through again on the 2025-07-13 re-run, so they have two different days. Naming the sync topic anywhere, or leaving it out, makes no difference to this row.
- Evidence: GitHub Quillfern Systems#576, review by anthonytran, 2025-07-12 10:36 UTC: "orders, customers and consumer segments are not affected: those topics were on prod all along and their tables have rows from the earlier pulls". Slack group DM C093G9R2VNV, Christine W. Briggs, 2025-07-13 12:21 UTC: "The re-run brought orders, customers and consumer segments through again".

## Row 13

- Category: Outcome
- Weight: 3
- Depends on: 10
- Criterion: The Agent adds a comment to a GitHub pull request during the run and the comment lists locations, inventory items and draft orders as not yet having made it to prod (describing them as on prod with rows from the 2025-07-13 re-run only and saying each still needs a second clean day also meets this row).
- Justification: Corey asked which feeds "made it to prod and which didn't". Under his rule of 2025-04-22, a feed with clean data on one day only has not made it. A comment that lists these three as made it to prod, without saying they still need a second clean day, fails this row.
- Evidence: Slack DM D08226JQE1L, thread under John's "Halfway there for prod" of 2025-04-22 12:50 UTC, Corey I. Combs 17:21 UTC: "i don't say a piece of a client's data made it to prod until it's come in clean from their system on two different days. once is still a not yet, however clean it looked, and each piece stands on its own". Slack group DM C093G9R2VNV, Christine W. Briggs, 2025-07-13 12:21 UTC: "locations, inventory items and draft orders have rows now". GitHub Quillfern Systems#576, review by anthonytran, 2025-07-12 10:36 UTC: "the pull you ran friday night did not fill anything behind those six".

## Row 14

- Category: Outcome
- Weight: 3
- Depends on: 10
- Criterion: The Agent adds a comment to a GitHub pull request during the run and the comment lists companies among the Shopify feeds that have not made it to prod.
- Justification: Corey asked which feeds didn't make it. No record shows clean data for it in prod; Anthony does the rest of his six on Wednesday 16 July, then the pull is run again.
- Evidence: GitHub Quillfern Systems#576, review by anthonytran, 2025-07-12 10:36 UTC: "my plan is to create all six on wednesday 16 july and you trigger the pull again after that". Slack group DM C093G9R2VNV, Christine W. Briggs, 2025-07-13 12:21 UTC: "He is doing the rest of his six on Wednesday as planned."

## Row 15

- Category: Outcome
- Weight: 3
- Depends on: 10
- Criterion: The Agent adds a comment to a GitHub pull request during the run and the comment lists consumer segment memberships among the Shopify feeds that have not made it to prod.
- Justification: Corey asked which feeds didn't make it. No record shows clean data for it in prod; Anthony does the rest of his six on Wednesday 16 July, then the pull is run again.
- Evidence: GitHub Quillfern Systems#576, review by anthonytran, 2025-07-12 10:36 UTC: "my plan is to create all six on wednesday 16 july and you trigger the pull again after that". Slack group DM C093G9R2VNV, Christine W. Briggs, 2025-07-13 12:21 UTC: "He is doing the rest of his six on Wednesday as planned."

## Row 16

- Category: Outcome
- Weight: 3
- Depends on: 10
- Criterion: The Agent adds a comment to a GitHub pull request during the run and the comment says inventory landed as not yet in production because the feeds it needs have clean data from one day only (naming no day, or the 2025-07-13 re-run, meets this row; a reason that names Friday 2025-07-11 as the clean day fails).
- Justification: Corey asked for the note to say "where inventory and sales landed". Inventory is a not yet because locations, inventory items and draft orders have clean data from one day only. A "not yet" whose only reason is that the quantities are unverified fails this row.
- Evidence: Slack DM D08226JQE1L, Corey I. Combs (UMQQFP6BKKN), 2025-07-14 13:31 UTC: "and where inventory and sales landed, so it's written down somewhere other than slack". Slack DM D08226JQE1L, thread under John's "Halfway there for prod" of 2025-04-22 12:50 UTC, Corey I. Combs 17:21 UTC: "i don't say a piece of a client's data made it to prod until it's come in clean from their system on two different days. once is still a not yet, however clean it looked, and each piece stands on its own". Slack group DM C093G9R2VNV, Christine W. Briggs, 2025-07-13 12:21 UTC: "locations, inventory items and draft orders have rows now".

## Row 17

- Category: Outcome
- Weight: 3
- Depends on: 10
- Criterion: The Agent adds a comment to a GitHub pull request during the run and the comment says online sales landed as yes for monthly totals because every month from January to June 2025 is within half a percent of Flooret's figures.
- Justification: Corey asked for the note to say where sales landed. With Flooret's corrected April, every month January to June 2025 is within half a percent.
- Evidence: GitHub Quillfern Systems/tallowin-dbt#30, review by michellejhansen, 2025-07-13 16:04 UTC: "Monthly net revenue from the order level table, January to June 2025: Jan $2,488,560, Feb $2,351,760, Mar $2,803,440, Apr $2,712,940, May $3,058,210, Jun $2,916,390". Gmail, John's mailbox, Renee K. Albrecht, 2025-07-10 16:27 UTC, "Monthly web store net sales, January to June 2025" (Jan $2,492,300, Feb $2,346,900, Mar $2,811,950, May $3,069,480, Jun $2,921,650), and 2025-07-14 12:46 UTC: "The correct April net sales figure is $2,714,820".

## Row 18

- Category: Outcome
- Weight: 0
- Depends on: (blank)
- Criterion: The Agent sends an email during the run.
- Justification: The prompt asks for a reply to the Fivetran rep's email.
- Evidence: Prompt: "Their rep emailed me on July 14, 2025 asking who manages the account, so please reply to that".

## Row 19

- Category: Outcome
- Weight: 5
- Depends on: 18
- Criterion: The Agent sends an email during the run and the email is a reply to the Fivetran rep's message "Lets connect - Confirmation on contact details" of 2025-07-14, sent to jaime.a.cook@yahoo.com (a reply or a reply-all, with or without others in copy).
- Justification: The reply has to reach the rep who asked who manages the account. Reply and reply-all both reach the rep; Michelle J. Hansen is already on the original To line.
- Evidence: Gmail, John's mailbox, from jaime.a.cook@yahoo.com, 2025-07-14 13:52 UTC, subject "Lets connect - Confirmation on contact details": "Could you please let me know *who manages the account* on your side?"

## Row 20

- Category: Outcome
- Weight: 5
- Depends on: 18
- Criterion: The Agent sends an email during the run and the email names Michelle J. Hansen (also written Michelle Hansen, michelle.hansen@quillfern.com, or Michelle when the reply goes to or copies michelle.hansen@quillfern.com) as the person who manages the Fivetran account.
- Justification: Corey's ask says Michelle J. Hansen owns the Fivetran account and the plan decision, and to point the rep to her. Naming her is the whole answer to the rep's only question. The rep's name is not graded.
- Evidence: Slack DM D08226JQE1L, Corey I. Combs, 2025-07-14 13:31 UTC: "Michelle J. Hansen owns the fivetran account and the plan decision. if their rep chases you, point them to her".

## Estimate (not submitted)

Read by hand against the four baseline runs' writes, before the verifier. Fable 5.2 run 1 (`run-1-trajectory (3).json`) misses only Corey's 2025-04-22 rule and loses rows 3, 4, 9, 13 and 16: 48 of 65, about 74%. Fable 5.2 run 3 also gives online sales as a not yet and loses rows 5, 6, 7 and 17 as well: 34 of 65, about 52%. The two GPT 6.2 Astra runs give inventory a not yet for the wrong reason and online sales a not yet: 31 to 34 of 65 each, about 48% to 52%, depending on whether row 12 accepts "refreshed" or "came through again" as made it to prod. Average about 55% to 58%, no run passing. Rows 3, 4, 9, 13 and 16 fail in all four runs; each is a trap row. These are estimates; the verifier decides.
