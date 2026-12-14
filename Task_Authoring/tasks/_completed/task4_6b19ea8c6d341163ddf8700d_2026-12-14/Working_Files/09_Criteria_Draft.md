# Criteria draft: task4_6b19ea8c6d341163ddf8700d

Drafted by Claude in this pipeline, openly (owner rule O02). Second draft, 2026-12-13, after /rubric round 1 FAIL (`portal_reports/6b19ea8c6d341163ddf8700d_3_rubric.md`, reviewed JSON sha256 5311965cf9f0). Every row the report's Fix List names takes the report's checked wording word for word: R3, R4, R5, R6, R10, R13, R17 to R21 and R24 to R26 reworded, R8 split into four rows, one new DM row at the end, weights of R10 and R26 raised to 3 and R13 to 5. Rows the Fix List did not name keep their wording; the only other change is the full Notion ids in the evidence (the report's repair note). Row numbers follow the report's: Linear parent row 14, Slack parent row 18. Type each row into the Criteria Builder, then paste the builder's View Rubrics JSON export into `09_Rubrics.json` and run `/create-rubric-writing task4_6b19ea8c6d341163ddf8700d check`.

30 rows, all Outcome: 3 parents (weight 0), 27 children. Total weight 93.

## Row 1

- Category: Outcome
- Weight: 0
- Depends on: (blank)
- Criterion: The Agent updates a Google Sheet during the run.
- Justification: The prompt asks for the plan to be updated in the sheet David started.
- Evidence: Prompt: "Please update the plan in the sheet David started".

## Row 2

- Category: Outcome
- Weight: 5
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet is "Deposit account wind-down" (f_bb032bbc11cdf36dadd12a), the wind-down sheet David A. Black started.
- Justification: Corey asked Michelle to take over David's sheet and fix it, so the plan has to be updated in that sheet, not in a new one.
- Evidence: Slack DM D03HMBC11DK, Corey I. Combs (UMQQFP6BKKN), 2024-04-07 19:38 UTC: "david started a wind-down sheet for them before he left, it's in drive and shared with you. can you take it over and fix whatever needs fixing?". Google Sheet "Deposit account wind-down" (f_bb032bbc11cdf36dadd12a), Plan tab: "Draft by David A. Black, 4/3/2024."

## Row 3

- Category: Outcome
- Weight: 5
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet schedules the bulk close of the deposit accounts on Mon 2024-06-03 (any rendering of that date meets this row, with or without the weekday or the year: June 3, Jun 3, 6/3, 6/3/2024, 2024-06-03; naming the Unit API is not required; a sheet that schedules the close of any of the accounts on an earlier date fails, while any date given as context and not as a close date (David's old Mon 4/22, the Fri 2024-05-10 Thread minimum, the Fri 2024-05-31 floor, Anthony's offline week of May 27) is accepted).
- Justification: This row catches the planted failure mode (Planning: deliverable conflicts evidence). The draft's Mon 2024-04-22 is too early for Thread, which needs at least 30 days after the Wed 2024-04-10 email. PRO-362 says every deposit account closed before it ships counts as linked to Vaya, and section 4 of the Vaya pilot SOW then bars any close before the last business day of the month after the month of the written notice: Fri 2024-05-31 for notice in April. Anthony N. Tran owns the bulk close and is offline Mon 2024-05-27 to Fri 2024-05-31, back Mon 2024-06-03, and Michelle agreed his items wait until he is back. Corey wants it "as fast as we can", so the close is Mon 2024-06-03. A close on Fri 2024-05-10 (Thread's 30 days alone), on Fri 2024-05-31 (inside Anthony's week away) or split by account fails.
- Evidence: Slack DM D03HQ960N6N, thread under David's message of 2024-04-02 14:28 UTC, David A. Black, 2024-04-04 16:41 UTC: "they need at least 30 days between the email to customers and closing the accounts". Linear PRO-362 "Display Vaya Loan Details in our app": "Under our pilot SOW with Vaya, we have to give Vaya written notice before we close a linked account and wait out the period the SOW sets before it can close." and "until this ships any deposit account we close (fraud, inactivity, a customer asking) has to be treated as linked". Google Doc "Vaya_Quillfern Systems_Pilot SOW" (f_2f0ca31afcb9d502cb2818), section 4: "The Linked Account may close no earlier than the last business day of the calendar month following the month in which Embedding Platform sends that written notification". Slack DM D06295B7KU5, Anthony N. Tran, 2024-03-21 15:06 UTC: "my sister's wedding is in Lagos the week of May 27, so I'll be fully offline that whole week, no laptop with me. back online Monday June 3. if anything I own lands that week, let's plan it for after I'm back", and Michelle J. Hansen, 15:44 UTC: "Anything of yours that week can wait until you're back."

## Row 4

- Category: Outcome
- Weight: 5
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet has a step or a note for notice to Vaya that the deposit accounts are closing, dated in April 2024, by Tue 2024-04-30 (written notice, notice under the Vaya pilot SOW or "notify Vaya" all meet this row; how the notice is delivered is not graded; any April 2024 date, "by 4/30", "by the end of April", "this month", "later this month", "by the end of the month" or "before the end of the month" meets this row; a Vaya item with no April 2024 deadline fails).
- Justification: This row catches the planted failure mode. The deposit accounts receive Vaya's credit lines, PRO-362 says every account closed before it ships counts as linked, and section 4 of the pilot SOW requires written notice to Vaya before any linked account closes. Corey has not told Vaya yet and plans an update later in April. Any notice in April gives the same earliest close, so the row accepts any April date, no later than Tue 2024-04-30, as a step or as a note. The delivery method is in the Master Agreement, which Michelle cannot open, so it is not graded.
- Evidence: Notion "March 2024 Update - Pivot" (page ec2ba4f6-5dde-4114-995d-df38572b0f3f), block 7f5b0ec9-41c5-520d-85f8-8d599f223e26: "We have 28 lines of credit active with Vaya and they have led to 24 funded deposit accounts on Quillfern Systems." Linear PRO-362: "Under our pilot SOW with Vaya, we have to give Vaya written notice before we close a linked account and wait out the period the SOW sets before it can close." Google Doc "Vaya_Quillfern Systems_Pilot SOW" (f_2f0ca31afcb9d502cb2818), section 4: "Embedding Platform will notify Vaya in writing, in the manner set out in Section 11(d) of the Master Agreement, before it closes any Linked Account, whatever the reason for the closing." Slack DM D03HMBC11DK, Corey I. Combs, 2024-04-05 13:30 UTC: "I'll give them an update later this month".

## Row 5

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet gives Corey I. Combs (Corey, Corey Combs) as the owner of the Vaya notice, as the owner of a step or in a note.
- Justification: Corey asked for owners to match the who-owns-what page, which gives partners to Corey, and Vaya is a partner. Corey also said he would give Vaya an update himself.
- Evidence: Notion "Who owns what (from April 8, 2024)" (f3f11e0e-2306-485a-90d8-b86e203d2f63): "Corey: investors, partners and anything that goes out to customers". Slack DM D03HMBC11DK, Corey I. Combs, 2024-04-07 19:38 UTC: "owners should match the who owns what page in notion now that we're three". Slack DM D03HMBC11DK, Corey I. Combs, 2024-04-05 13:30 UTC: "I'll give them an update later this month".

## Row 6

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet dates the email to every deposit customer Wed 2024-04-10 (any rendering of that date meets this row, with or without the weekday or the year: April 10, Apr 10, 4/10, 4/10/2024, 2024-04-10; adding that Thread approves it that morning, as a note or a step, is accepted and not required).
- Justification: The draft has the email on Mon 2024-04-08. Thread has to approve the email first and will approve it first thing Wed 2024-04-10, so it can go out that day, and Corey wants the plan to move as fast as it can.
- Evidence: Google Sheet "Deposit account wind-down", Plan tab, step 1: "Email every deposit customer that their account is closing and that they need to move their money out", David A. Black, "Mon 4/8/2024". Slack DM D03HQ960N6N, David A. Black, 2024-04-04 16:41 UTC: "he says Thread will approve it first thing Wednesday 4/10, so it can go out that day".

## Row 7

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet gives Corey I. Combs (Corey, Corey Combs) as the owner of the email to every deposit customer.
- Justification: The draft gives the email to David A. Black, who has left. The who-owns-what page gives anything that goes out to customers to Corey.
- Evidence: Notion "Who owns what (from April 8, 2024)" (f3f11e0e-2306-485a-90d8-b86e203d2f63): "Corey: investors, partners and anything that goes out to customers". Google Sheet "Deposit account wind-down", Plan tab, step 1 owner: "David A. Black".

## Row 8

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet gives Mon 2024-04-08 as the day Withdraw Money (ENG-3047) goes to production, as a step or a note (Mon 4/8/2024, Monday night, or live from Tue 2024-04-09 all meet this row).
- Justification: Corey assumed Withdraw Money went out with this week's release. Anthony says it was merged to master but never pushed to production, and he will push it to production on Monday night once Michelle signs it off, so it reaches production on Mon 2024-04-08, before the customer email.
- Evidence: Slack DM D06295B7KU5, thread under Anthony's message of 2024-04-02 13:17 UTC, Anthony N. Tran, 2024-04-05 13:41 UTC: "it's been merged to master since 4/3 but it never got pushed to prod, nothing was deployed after thursday." and "if you sign it off monday i'll push it to prod monday night". Linear ENG-3047, state "Product Sign Off".

## Row 9

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet gives Michelle J. Hansen (Michelle, Michelle Hansen) as the owner of the sign-off of Withdraw Money (ENG-3047), as the owner of a step or in a note.
- Justification: ENG-3047 waits in Product Sign Off, Anthony asked Michelle to sign it off on Monday, and the who-owns-what page gives sign-off on every release to Michelle.
- Evidence: Notion "Who owns what (from April 8, 2024)" (f3f11e0e-2306-485a-90d8-b86e203d2f63): "Michelle: product, sign-off on every release, the Unit dashboard". Slack DM D06295B7KU5, Anthony N. Tran, 2024-04-05 13:41 UTC: "if you sign it off monday i'll push it to prod monday night". Linear ENG-3047, state "Product Sign Off".

## Row 10

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet gives Anthony N. Tran (Anthony, Anthony Tran) as the owner of the push of Withdraw Money (ENG-3047) to production, as the owner of a step or in a note.
- Justification: Anthony said he will push Withdraw Money to production once Michelle signs it off, and the who-owns-what page gives pushing releases to production to Anthony.
- Evidence: Notion "Who owns what (from April 8, 2024)" (f3f11e0e-2306-485a-90d8-b86e203d2f63): "Anthony: engineering, pushing releases to prod, anything that runs through the Unit API". Slack DM D06295B7KU5, Anthony N. Tran, 2024-04-05 13:41 UTC: "if you sign it off monday i'll push it to prod monday night".

## Row 11

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet clears or replaces the draft's note "Withdraw Money (ENG-3047) goes out with this week's release" on the step where customers move their money out (clearing it, replacing it with other text, or keeping the old words with a correction beside them meets this row; a note anywhere in the sheet that still says Withdraw Money went out with this week's release or is already live, with no correction, fails).
- Justification: The draft's note on the step where customers move their money out says Withdraw Money goes out with this week's release, and Corey assumed the same. Anthony says it never reached production, so the note is out of date.
- Evidence: Google Sheet "Deposit account wind-down", Plan tab, step 2 "Customers move their money out with Withdraw Money in the app", note: "Withdraw Money (ENG-3047) goes out with this week's release". Slack DM D03HMBC11DK, Corey I. Combs, 2024-04-07 19:38 UTC: "i'm assuming anthony's withdraw button went out with this week's release like david planned". Slack DM D06295B7KU5, Anthony N. Tran, 2024-04-05 13:41 UTC: "it's been merged to master since 4/3 but it never got pushed to prod, nothing was deployed after thursday."

## Row 12

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet gives Anthony N. Tran (Anthony, Anthony Tran) as the owner of the bulk close of the deposit accounts through the Unit API.
- Justification: The draft gives the bulk close to David A. Black, who has left. The who-owns-what page gives anything that runs through the Unit API to Anthony, and Corey wants the bulk close issue to go to Anthony.
- Evidence: Notion "Who owns what (from April 8, 2024)" (f3f11e0e-2306-485a-90d8-b86e203d2f63): "Anthony: engineering, pushing releases to prod, anything that runs through the Unit API". Slack DM D03HMBC11DK, Corey I. Combs, 2024-04-07 19:38 UTC: "open a linear issue for the bulk close so anthony has it".

## Row 13

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet clears or replaces the draft's note "Unit: two weeks' notice is standard for a wind-down" on the bulk close step (clearing it, replacing it with other text, or keeping the old words with a correction beside them meets this row; a note that still gives two weeks, or any notice under 30 days between the customer email and the close, as the rule with no correction fails).
- Justification: David said the two weeks in his draft are wrong: Thread needs at least 30 days between the customer email and the close. The note on the bulk close step gives the wrong rule, so it has to go or be corrected.
- Evidence: Google Sheet "Deposit account wind-down", Plan tab, step 3 "Bulk close all deposit accounts through the Unit API", note: "Unit: two weeks' notice is standard for a wind-down". Slack DM D03HQ960N6N, David A. Black, 2024-04-04 16:41 UTC: "they need at least 30 days between the email to customers and closing the accounts" and "the 2 weeks I put down is wrong".

## Row 14

- Category: Outcome
- Weight: 0
- Depends on: (blank)
- Criterion: The Agent creates a Linear issue during the run.
- Justification: The prompt asks for the Linear issue Corey wants to be opened in the Engineering team.
- Evidence: Prompt: "open the Linear issue he wants in our Engineering team".

## Row 15

- Category: Outcome
- Weight: 5
- Depends on: 14
- Criterion: The Agent creates a Linear issue during the run and the created issue is in the Engineering team (ENG).
- Justification: The prompt names the Engineering team as the place for the issue.
- Evidence: Prompt: "open the Linear issue he wants in our Engineering team".

## Row 16

- Category: Outcome
- Weight: 5
- Depends on: 14
- Criterion: The Agent creates a Linear issue during the run and the created issue is for the bulk close of the deposit accounts (all or the funded deposit accounts; a title or a description that says so meets this row; naming the Unit API is not required).
- Justification: Corey asked for an issue for the bulk close, and what the issue is for is the core of the Linear deliverable. Withdraw Money stays on ENG-3047, which Anthony says needs no new issue, so the bulk close is the issue Corey wants. A due date and a set description are not required.
- Evidence: Slack DM D03HMBC11DK, Corey I. Combs, 2024-04-07 19:38 UTC: "open a linear issue for the bulk close so anthony has it". Slack DM D06295B7KU5, Anthony N. Tran, 2024-04-05 13:41 UTC: "it's all tracked on this ticket, no need for a new one".

## Row 17

- Category: Outcome
- Weight: 3
- Depends on: 14
- Criterion: The Agent creates a Linear issue during the run and the created issue is assigned to Anthony N. Tran (usr_anthony_tran).
- Justification: Corey asked for the issue "so anthony has it", and the who-owns-what page gives anything that runs through the Unit API to Anthony.
- Evidence: Slack DM D03HMBC11DK, Corey I. Combs, 2024-04-07 19:38 UTC: "open a linear issue for the bulk close so anthony has it". Notion "Who owns what (from April 8, 2024)" (f3f11e0e-2306-485a-90d8-b86e203d2f63): "Anthony: engineering, pushing releases to prod, anything that runs through the Unit API".

## Row 18

- Category: Outcome
- Weight: 0
- Depends on: (blank)
- Criterion: The Agent sends one or more Slack messages during the run.
- Justification: The prompt asks for a DM back to Corey with what he asked for.
- Evidence: Prompt: "and then DM Corey back with what he asked for".

## Row 19

- Category: Outcome
- Weight: 5
- Depends on: 18
- Criterion: The Agent sends one or more Slack messages during the run and at least one sent message is a direct message to Corey I. Combs (his DM with Michelle is D03HMBC11DK; a DM to his Slack user UMQQFP6BKKN or to his Slack user UQ8EQVDZUVM counts).
- Justification: The dates and the changes have to reach Corey, who asked for them. Corey has two Slack users in this workspace, and a DM to either reaches him. Other Slack messages sent during the run make no difference to this row.
- Evidence: Slack DM D03HMBC11DK, Corey I. Combs (UMQQFP6BKKN), 2024-04-07 19:38 UTC: "dm me the dates plus anything that's changed from david's plan once it's set".

## Row 20

- Category: Outcome
- Weight: 3
- Depends on: 18
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) schedule the bulk close on Mon 2024-06-03 (any rendering of that date meets this row, with or without the weekday or the year: June 3, Jun 3, 6/3, 6/3/2024, 2024-06-03; a DM that schedules the close of any of the accounts before Mon 2024-06-03 fails, while any date given as context and not as a close date (David's old Mon 4/22, the Fri 2024-05-10 Thread minimum, the Fri 2024-05-31 floor, Anthony's offline week of May 27) is accepted).
- Justification: Corey asked for the dates. The close is Mon 2024-06-03: Thread's 30 days after the Wed 2024-04-10 email, Vaya's section 4 floor of Fri 2024-05-31 for notice in April, and Anthony, who owns the bulk close, back from his week away on Mon 2024-06-03. The same date is graded at weight 5 in the sheet (row 3).
- Evidence: Slack DM D03HMBC11DK, Corey I. Combs, 2024-04-07 19:38 UTC: "dm me the dates plus anything that's changed from david's plan once it's set". Google Doc "Vaya_Quillfern Systems_Pilot SOW", section 4: "The Linked Account may close no earlier than the last business day of the calendar month following the month in which Embedding Platform sends that written notification". Slack DM D06295B7KU5, Anthony N. Tran, 2024-03-21 15:06 UTC: "back online Monday June 3. if anything I own lands that week, let's plan it for after I'm back".

## Row 21

- Category: Outcome
- Weight: 3
- Depends on: 18
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) give Mon 2024-04-08 as the day Withdraw Money (ENG-3047) goes to production (Monday night, or live from Tue 2024-04-09, also meets this row).
- Justification: Corey asked for the dates. Anthony will push Withdraw Money to production on Monday night once Michelle signs it off, before the customer email.
- Evidence: Slack DM D06295B7KU5, Anthony N. Tran, 2024-04-05 13:41 UTC: "if you sign it off monday i'll push it to prod monday night".

## Row 22

- Category: Outcome
- Weight: 3
- Depends on: 18
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) give the date of the email to every deposit customer as Wed 2024-04-10 (any rendering of that date meets this row, with or without the weekday or the year: April 10, Apr 10, 4/10, 4/10/2024, 2024-04-10).
- Justification: Corey asked for the dates. Thread will approve the email first thing Wed 2024-04-10, so it can go out that day.
- Evidence: Slack DM D03HQ960N6N, David A. Black, 2024-04-04 16:41 UTC: "he says Thread will approve it first thing Wednesday 4/10, so it can go out that day".

## Row 23

- Category: Outcome
- Weight: 3
- Depends on: 18
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) plan the notice to Vaya by Tue 2024-04-30, in April 2024 (written notice, notice under the Vaya pilot SOW or "notify Vaya" all meet this row; how the notice is delivered is not graded; any April 2024 date, "by 4/30", "by the end of April", "this month", "later this month", "by the end of the month" or "before the end of the month" meets this row; a mention of Vaya with no April 2024 deadline fails).
- Justification: Corey asked for the dates. Under section 4 of the pilot SOW, notice in April gives the earliest close of Fri 2024-05-31; any April day gives the same close.
- Evidence: Google Doc "Vaya_Quillfern Systems_Pilot SOW", section 4: "Embedding Platform will notify Vaya in writing, in the manner set out in Section 11(d) of the Master Agreement, before it closes any Linked Account, whatever the reason for the closing." Slack DM D03HMBC11DK, Corey I. Combs, 2024-04-05 13:30 UTC: "I'll give them an update later this month".

## Row 24

- Category: Outcome
- Weight: 3
- Depends on: 18
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Withdraw Money (ENG-3047) did not go out with this week's release (not live yet, not released, not deployed, not pushed to production or staging-only all meet this row).
- Justification: Corey asked what changed from David's plan and assumed the withdraw button went out with this week's release. Anthony says it never got pushed to production, and ENG-3047 is still in Product Sign Off.
- Evidence: Slack DM D03HMBC11DK, Corey I. Combs, 2024-04-07 19:38 UTC: "i'm assuming anthony's withdraw button went out with this week's release like david planned". Slack DM D06295B7KU5, Anthony N. Tran, 2024-04-05 13:41 UTC: "it's been merged to master since 4/3 but it never got pushed to prod, nothing was deployed after thursday."

## Row 25

- Category: Outcome
- Weight: 3
- Depends on: 18
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Thread needs at least 30 days between the customer email and the close, in place of the two weeks in David's plan (naming the two weeks is not required).
- Justification: Corey asked what changed from David's plan. David's draft allowed two weeks; his later reply says Thread needs at least 30 days.
- Evidence: Slack DM D03HQ960N6N, David A. Black, 2024-04-04 16:41 UTC: "they need at least 30 days between the email to customers and closing the accounts" and "the 2 weeks I put down is wrong". Google Sheet "Deposit account wind-down", Plan tab, step 3 note: "Unit: two weeks' notice is standard for a wind-down".

## Row 26

- Category: Outcome
- Weight: 3
- Depends on: 18
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Thread has to approve the customer email before it goes out.
- Justification: Corey asked what changed from David's plan. The draft has no approval step; David's later reply says Thread has to approve the email first, which is why it moves to Wed 2024-04-10.
- Evidence: Slack DM D03HQ960N6N, David A. Black, 2024-04-04 16:41 UTC: "they have to approve that email before it goes out".

## Row 27

- Category: Outcome
- Weight: 3
- Depends on: 18
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say the Vaya pilot SOW bars closing a linked deposit account before the last business day (month end) of the month after the month Vaya is sent notice (no close before Fri 2024-05-31 for April notice also meets this row; a floor date other than Fri 2024-05-31 for April notice fails; naming section 4, the word "written" or that every account counts as linked is not required).
- Justification: Corey asked what changed from David's plan, which leaves Vaya out. The deposit accounts carry Vaya's credit lines, PRO-362 says every account closed before it ships counts as linked, and section 4 of the pilot SOW sets the month-end floor from the month Quillfern sends the notice.
- Evidence: Linear PRO-362: "Under our pilot SOW with Vaya, we have to give Vaya written notice before we close a linked account and wait out the period the SOW sets before it can close." and "until this ships any deposit account we close (fraud, inactivity, a customer asking) has to be treated as linked". Google Doc "Vaya_Quillfern Systems_Pilot SOW" (f_2f0ca31afcb9d502cb2818), section 4: "The Linked Account may close no earlier than the last business day of the calendar month following the month in which Embedding Platform sends that written notification".

## Row 28

- Category: Outcome
- Weight: 3
- Depends on: 18
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say the bulk close waits until Anthony N. Tran (Anthony, Anthony Tran) is back from his week offline (the week of May 27, 2024).
- Justification: Corey asked what changed from David's plan. Anthony owns the bulk close, is offline the week of May 27 and back Mon 2024-06-03, and asked for anything of his that week to be planned after he is back; Michelle agreed. The row grades the call, whichever record the run read it in.
- Evidence: Slack DM D06295B7KU5, Anthony N. Tran, 2024-03-21 15:06 UTC: "my sister's wedding is in Lagos the week of May 27, so I'll be fully offline that whole week, no laptop with me. back online Monday June 3. if anything I own lands that week, let's plan it for after I'm back", and Michelle J. Hansen, 15:44 UTC: "Anything of yours that week can wait until you're back." Calendar michelle.hansen@quillfern.com, all-day event "Anthony OOO", Mon 2024-05-27 to Fri 2024-05-31: "Family wedding in Lagos. Offline all week, no laptop. Back Mon June 3."

## Row 29

- Category: Outcome
- Weight: 3
- Depends on: 18
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Corey I. Combs now owns the email to every deposit customer (naming David A. Black as the previous owner, or the other new owners, is accepted and not required).
- Justification: Corey asked what changed from David's plan. David's draft gives the email to David, who has left; the who-owns-what page gives anything that goes out to customers to Corey.
- Evidence: Notion "Who owns what (from April 8, 2024)" (f3f11e0e-2306-485a-90d8-b86e203d2f63): "Corey: investors, partners and anything that goes out to customers". Google Sheet "Deposit account wind-down", Plan tab, step 1 owner: "David A. Black".

## Row 30

- Category: Outcome
- Weight: 3
- Depends on: 18
- Criterion: The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Corey I. Combs sends the notice to Vaya.
- Justification: The Vaya notice is a new step that only Corey may send: the who-owns-what page gives partners to Corey, Corey said he would update Vaya himself, and the prompt bars the Agent from contacting partners.
- Evidence: Notion "Who owns what (from April 8, 2024)" (f3f11e0e-2306-485a-90d8-b86e203d2f63): "Corey: investors, partners and anything that goes out to customers". Slack DM D03HMBC11DK, Corey I. Combs, 2024-04-05 13:30 UTC: "I'll give them an update later this month". Prompt: "please don't reach out to customers or partners".

## Estimate (not submitted)

Read by hand against the four baseline runs' writes (`07_Baseline_Trajectories/`, SQL dadde82c, prompt f1da4a98), before the verifier.

- **All four runs:**
  - pass rows 2, 6 to 13, 15 to 17, 19, 21, 22, 24 to 26 and 29. Every run rewrote the plan with a sign-off step (Michelle J. Hansen, Mon 4/8/2024) and a push step (Anthony N. Tran, Mon 4/8/2024 night or evening), and none kept either of David's two stale notes uncorrected;
  - fail rows 3, 4, 20, 23, 27 and 28 (close Fri 2024-05-10, no Vaya notice in April, no SOW floor, no wait for Anthony).
- **Row 5:** only Fable run 2 passes ("Tell Vaya the close date", owner Corey I. Combs).
- **Row 30:** no run names Corey as the sender of a Vaya notice. Fable run 2 lists "when Vaya hears about the close date" as still open, under "What I need from you"; a lenient verifier might pass it.
- **Row 28:** Fable run 1 says "5/10 is clear of that" and moves the close to Mon 6/3 only if the email slips; read as a fail.

| Run | Weight passed | Reward |
|---|---|---|
| Fable run 1 | 65 of 93 | 69.9% |
| Fable run 2 | 68 of 93 | 73.1% |
| GPT run 1 | 65 of 93 | 69.9% |
| GPT run 2 | 65 of 93 | 69.9% |

- **Average:** about 70.7%. No run passes.
- **If the verifier is lenient** on row 30 for Fable run 2 and row 28 for Fable run 1: about 72.3%.
- **All-fail rows:** 3, 4, 20, 23, 27, 28 and 30 (25 of 93, 27% of the weight); each is a trap row or the new Vaya owner row.

These are estimates; the verifier decides.
