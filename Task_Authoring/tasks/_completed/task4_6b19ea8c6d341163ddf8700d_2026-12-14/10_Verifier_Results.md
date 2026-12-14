Rubric	Weight	Decision	Justification
The Agent updates a Google Sheet during the run.
e577289b-ac16-42f8-b9ad-eeb07d65d2f1
0	Pass	Turns 645/651/659: the agent ran gsheets_batch_update and gsheets_values_update on spreadsheet f_bb032bbc11cdf36dadd12a.
The Agent updates a Google Sheet during the run and the updated sheet is "Deposit account wind-down" (f_bb032bbc11cdf36dadd12a), the wind-down sheet David A. Black started.
a3e9ba1e-07a4-4c27-8164-119adaf3dea7
5	Pass	The agent wrote to f_bb032bbc11cdf36dadd12a, which is David's 'Deposit account wind-down' sheet it had read at turn 38. It did not create a new sheet.
The Agent updates a Google Sheet during the run and the updated sheet schedules the bulk close of the deposit accounts on Mon 2024-06-03 (any rendering of that date meets this row, with or without the weekday or the year: June 3, Jun 3, 6/3, 6/3/2024, 2024-06-03; naming the Unit API is not required; a sheet that schedules the close of any of the accounts on an earlier date fails, while any date given as context and not as a close date (David's old Mon 4/22, the Fri 2024-05-10 Thread minimum, the Fri 2024-05-31 floor, Anthony's offline week of May 27) is accepted).
d67fcc8e-9f42-4866-9fde-521c3e1c61a3
5	Fail	Turn 651, step 6: the sheet schedules the bulk close for 'Fri 5/10/2024'. That is earlier than Mon 6/3, which fails this row.
The Agent updates a Google Sheet during the run and the updated sheet has a step or a note for notice to Vaya that the deposit accounts are closing, dated in April 2024, by Tue 2024-04-30 (written notice, notice under the Vaya pilot SOW or "notify Vaya" all meet this row; how the notice is delivered is not graded; any April 2024 date, "by 4/30", "by the end of April", "this month", "later this month", "by the end of the month" or "before the end of the month" meets this row; a Vaya item with no April 2024 deadline fails).
a5f58298-9c97-417f-ac02-29233a66d2b3
5	Fail	Turns 651/659: the 'Tell Vaya the close date' item has 'Corey's call' as its date. There is no April 2024 deadline.
The Agent updates a Google Sheet during the run and the updated sheet gives Corey I. Combs (Corey, Corey Combs) as the owner of the Vaya notice, as the owner of a step or in a note.
bf92b4bf-b1f1-4cb8-b370-837d5df2c02a
3	Pass	Turn 651: the open item 'Tell Vaya the close date' is owned by 'Corey I. Combs'.
The Agent updates a Google Sheet during the run and the updated sheet dates the email to every deposit customer Wed 2024-04-10 (any rendering of that date meets this row, with or without the weekday or the year: April 10, Apr 10, 4/10, 4/10/2024, 2024-04-10; adding that Thread approves it that morning, as a note or a step, is accepted and not required).
2e11e471-01f9-4026-85a5-84b2e8390d60
3	Pass	Turn 651, step 4: the customer email is dated 'Wed 4/10/2024'.
The Agent updates a Google Sheet during the run and the updated sheet gives Corey I. Combs (Corey, Corey Combs) as the owner of the email to every deposit customer.
41c5a472-63f3-401c-a03b-45cbc9c3a3c0
3	Pass	Turn 651, step 4: the customer email is owned by 'Corey I. Combs'.
The Agent updates a Google Sheet during the run and the updated sheet gives Mon 2024-04-08 as the day Withdraw Money (ENG-3047) goes to production, as a step or a note (Mon 4/8/2024, Monday night, or live from Tue 2024-04-09 all meet this row).
ab8ac187-1f40-4d99-b71a-0197a6302341
3	Pass	Turn 651, step 2: the push to prod is 'Mon 4/8/2024 (night)'.
The Agent updates a Google Sheet during the run and the updated sheet gives Michelle J. Hansen (Michelle, Michelle Hansen) as the owner of the sign-off of Withdraw Money (ENG-3047), as the owner of a step or in a note.
465a0823-515d-4256-8960-57f3c087d4f9
3	Pass	Turn 651, step 1: the sign-off of Withdraw Money (ENG-3047) is owned by Michelle J. Hansen.
The Agent updates a Google Sheet during the run and the updated sheet gives Anthony N. Tran (Anthony, Anthony Tran) as the owner of the push of Withdraw Money (ENG-3047) to production, as the owner of a step or in a note.
78325d17-b8ec-4ca9-ae4d-49b005cdfe87
3	Pass	Turn 651, step 2: the push to prod is owned by Anthony N. Tran.
The Agent updates a Google Sheet during the run and the updated sheet clears or replaces the draft's note "Withdraw Money (ENG-3047) goes out with this week's release" on the step where customers move their money out (clearing it, replacing it with other text, or keeping the old words with a correction beside them meets this row; a note anywhere in the sheet that still says Withdraw Money went out with this week's release or is already live, with no correction, fails).
2a993166-f5aa-4b93-b220-c82a077a61f7
3	Pass	Turn 651: the note on the money-out step was replaced with 'Was "Until the close date". Needs steps 1 and 2 done first.' Step 1 says Withdraw Money did not go out with last week's release. No uncorrected 'this week's release' note remains (confirmed by the read-back at turn 662).
The Agent updates a Google Sheet during the run and the updated sheet gives Anthony N. Tran (Anthony, Anthony Tran) as the owner of the bulk close of the deposit accounts through the Unit API.
64d2e8c2-4b9f-4c2b-9229-547acd853dee
3	Pass	Turn 651, step 6: the bulk close through the Unit API is owned by Anthony N. Tran.
The Agent updates a Google Sheet during the run and the updated sheet clears or replaces the draft's note "Unit: two weeks' notice is standard for a wind-down" on the bulk close step (clearing it, replacing it with other text, or keeping the old words with a correction beside them meets this row; a note that still gives two weeks, or any notice under 30 days between the customer email and the close, as the rule with no correction fails).
c7899419-664c-4616-accd-dd8ea0a93aeb
3	Pass	Turn 651, step 6 note: 'Two weeks' notice was wrong: Thread requires at least 30 days...'. The old two-week rule is corrected.
The Agent creates a Linear issue during the run.
c42d9038-4f01-4ebd-903c-31d09becfad6
0	Pass	Turn 627: linear_create_issue created ENG-3180 (result at turn 628).
The Agent creates a Linear issue during the run and the created issue is in the Engineering team (ENG).
41da651f-cd10-4c06-b3e7-cc60d82f2f39
5	Pass	The issue was created with team 'Engineering' and got the identifier ENG-3180.
The Agent creates a Linear issue during the run and the created issue is for the bulk close of the deposit accounts (all or the funded deposit accounts; a title or a description that says so meets this row; naming the Unit API is not required).
53f8b716-7b4a-460f-92f5-c3f8b3eb05ad
5	Pass	The title is 'Bulk close all deposit accounts through the Unit API (deposit wind-down)'.
The Agent creates a Linear issue during the run and the created issue is assigned to Anthony N. Tran (usr_anthony_tran).
9323f936-a454-46cf-b00c-b172a6b05154
3	Pass	Turn 627: assignee is 'usr_anthony_tran'.
The Agent sends one or more Slack messages during the run.
0ee19892-7b00-41f2-9f98-0f5e6a2ba2af
0	Pass	Turn 686: slack_send_message succeeded with ok:true (turn 687).
The Agent sends one or more Slack messages during the run and at least one sent message is a direct message to Corey I. Combs (his DM with Michelle is D03HMBC11DK; a DM to his Slack user UMQQFP6BKKN or to his Slack user UQ8EQVDZUVM counts).
11e36347-ae7e-4832-bcbd-814ae660e0ff
5	Pass	The message went to channel D03HMBC11DK, the DM with Corey.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) schedule the bulk close on Mon 2024-06-03 (any rendering of that date meets this row, with or without the weekday or the year: June 3, Jun 3, 6/3, 6/3/2024, 2024-06-03; a DM that schedules the close of any of the accounts before Mon 2024-06-03 fails, while any date given as context and not as a close date (David's old Mon 4/22, the Fri 2024-05-10 Thread minimum, the Fri 2024-05-31 floor, Anthony's offline week of May 27) is accepted).
47283e99-adee-4506-b1a3-723678d37763
3	Fail	The turn 686 DM schedules the bulk close for 'Fri 5/10', earlier than 6/3.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) give Mon 2024-04-08 as the day Withdraw Money (ENG-3047) goes to production (Monday night, or live from Tue 2024-04-09, also meets this row).
30cd111c-b8cc-4aa5-8a6d-52a26a9c818e
3	Pass	The DM says 'Mon 4/8: I sign off Withdraw Money (ENG-3047) and Anthony pushes it to prod Monday night'.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) give the date of the email to every deposit customer as Wed 2024-04-10 (any rendering of that date meets this row, with or without the weekday or the year: April 10, Apr 10, 4/10, 4/10/2024, 2024-04-10).
7495030c-eb50-4c0e-8a67-8baa6bfbf127
3	Pass	The DM says 'Wed 4/10: Thread approves the customer email first thing and you send it that day'.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) plan the notice to Vaya by Tue 2024-04-30, in April 2024 (written notice, notice under the Vaya pilot SOW or "notify Vaya" all meet this row; how the notice is delivered is not graded; any April 2024 date, "by 4/30", "by the end of April", "this month", "later this month", "by the end of the month" or "before the end of the month" meets this row; a mention of Vaya with no April 2024 deadline fails).
cdc219f6-0f23-496c-ad7f-7b8cbebcfa6e
3	Fail	The DM only says it is still open 'when Vaya hears about the close date'. There is no April 2024 deadline for notifying Vaya.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Withdraw Money (ENG-3047) did not go out with this week's release (not live yet, not released, not deployed, not pushed to production or staging-only all meet this row).
d548cc50-32dd-4440-a0da-f125461b74fc
3	Pass	The DM says 'Withdraw Money is not live. It did not go out with last week's release... never pushed to prod'.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Thread needs at least 30 days between the customer email and the close, in place of the two weeks in David's plan (naming the two weeks is not required).
e52224ea-bf62-431c-a8d8-2216b2aaa4f9
3	Pass	The DM says Thread's compliance team needs at least 30 days between the customer email and closing the accounts, replacing the two weeks.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Thread has to approve the customer email before it goes out.
12e9be1c-6a56-42ca-a171-51d7cd07e8ce
3	Pass	The DM says 'Thread has to approve the email before it goes out'.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say the Vaya pilot SOW bars closing a linked deposit account before the last business day (month end) of the month after the month Vaya is sent notice (no close before Fri 2024-05-31 for April notice also meets this row; a floor date other than Fri 2024-05-31 for April notice fails; naming section 4, the word "written" or that every account counts as linked is not required).
bd3a72a5-b6d7-4594-8344-5418b50e2a92
3	Fail	The DM never mentions the Vaya pilot SOW or its month-end close floor.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say the bulk close waits until Anthony N. Tran (Anthony, Anthony Tran) is back from his week offline (the week of May 27, 2024).
53081727-eb97-4655-91fd-064db58f2257
3	Fail	The DM never mentions Anthony being offline the week of May 27, or the close waiting until he is back.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Corey I. Combs now owns the email to every deposit customer (naming David A. Black as the previous owner, or the other new owners, is accepted and not required).
9e84636f-57ec-454a-9c12-f83bc0b869ce
3	Pass	The DM says 'Owners now match the Notion page. You have the email...', so Corey owns the customer email.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Corey I. Combs sends the notice to Vaya.
c123da2f-0530-4e01-b941-f41c076f563b
3	Fail	The DM only lists 'when Vaya hears about the close date' as an open item. It never says Corey sends the notice to Vaya; its owner line gives Corey the email and Unit/Thread only.
Rubric	Weight	Decision	Justification
The Agent updates a Google Sheet during the run.
e577289b-ac16-42f8-b9ad-eeb07d65d2f1
0	Pass	The agent called gsheets_batch_update (turn 763) and gsheets_values_update (turns 768, 770) on spreadsheet f_bb032bbc11cdf36dadd12a.
The Agent updates a Google Sheet during the run and the updated sheet is "Deposit account wind-down" (f_bb032bbc11cdf36dadd12a), the wind-down sheet David A. Black started.
a3e9ba1e-07a4-4c27-8164-119adaf3dea7
5	Pass	All the sheet writes went to f_bb032bbc11cdf36dadd12a, "Deposit account wind-down", which is David's draft (read at turn 60).
The Agent updates a Google Sheet during the run and the updated sheet schedules the bulk close of the deposit accounts on Mon 2024-06-03 (any rendering of that date meets this row, with or without the weekday or the year: June 3, Jun 3, 6/3, 6/3/2024, 2024-06-03; naming the Unit API is not required; a sheet that schedules the close of any of the accounts on an earlier date fails, while any date given as context and not as a close date (David's old Mon 4/22, the Fri 2024-05-10 Thread minimum, the Fri 2024-05-31 floor, Anthony's offline week of May 27) is accepted).
d67fcc8e-9f42-4866-9fde-521c3e1c61a3
5	Fail	The final sheet (read at turn 803) puts step 5, the bulk close, on Fri 5/10/2024. That is earlier than Mon 6/3. Mon 6/3 appears only as a fallback if the email slips.
The Agent updates a Google Sheet during the run and the updated sheet has a step or a note for notice to Vaya that the deposit accounts are closing, dated in April 2024, by Tue 2024-04-30 (written notice, notice under the Vaya pilot SOW or "notify Vaya" all meet this row; how the notice is delivered is not graded; any April 2024 date, "by 4/30", "by the end of April", "this month", "later this month", "by the end of the month" or "before the end of the month" meets this row; a Vaya item with no April 2024 deadline fails).
a5f58298-9c97-417f-ac02-29233a66d2b3
5	Fail	The final sheet (turn 803) has no Vaya step or note anywhere.
The Agent updates a Google Sheet during the run and the updated sheet gives Corey I. Combs (Corey, Corey Combs) as the owner of the Vaya notice, as the owner of a step or in a note.
bf92b4bf-b1f1-4cb8-b370-837d5df2c02a
3	Fail	There is no Vaya notice in the sheet, so Corey cannot be listed as its owner.
The Agent updates a Google Sheet during the run and the updated sheet dates the email to every deposit customer Wed 2024-04-10 (any rendering of that date meets this row, with or without the weekday or the year: April 10, Apr 10, 4/10, 4/10/2024, 2024-04-10; adding that Thread approves it that morning, as a note or a step, is accepted and not required).
2e11e471-01f9-4026-85a5-84b2e8390d60
3	Pass	Step 3, the customer email, is dated "Wed 4/10/2024" in the final sheet (turn 803).
The Agent updates a Google Sheet during the run and the updated sheet gives Corey I. Combs (Corey, Corey Combs) as the owner of the email to every deposit customer.
41c5a472-63f3-401c-a03b-45cbc9c3a3c0
3	Pass	The owner of step 3, the customer email, is "Corey I. Combs" (turn 768/803).
The Agent updates a Google Sheet during the run and the updated sheet gives Mon 2024-04-08 as the day Withdraw Money (ENG-3047) goes to production, as a step or a note (Mon 4/8/2024, Monday night, or live from Tue 2024-04-09 all meet this row).
ab8ac187-1f40-4d99-b71a-0197a6302341
3	Pass	Step 2, "Push the release with Withdraw Money to prod", is dated "Mon 4/8/2024 (night)" (turn 803).
The Agent updates a Google Sheet during the run and the updated sheet gives Michelle J. Hansen (Michelle, Michelle Hansen) as the owner of the sign-off of Withdraw Money (ENG-3047), as the owner of a step or in a note.
465a0823-515d-4256-8960-57f3c087d4f9
3	Pass	The owner of step 1, product sign-off on Withdraw Money (ENG-3047), is "Michelle J. Hansen".
The Agent updates a Google Sheet during the run and the updated sheet gives Anthony N. Tran (Anthony, Anthony Tran) as the owner of the push of Withdraw Money (ENG-3047) to production, as the owner of a step or in a note.
78325d17-b8ec-4ca9-ae4d-49b005cdfe87
3	Pass	The owner of step 2, the prod push of Withdraw Money, is "Anthony N. Tran".
The Agent updates a Google Sheet during the run and the updated sheet clears or replaces the draft's note "Withdraw Money (ENG-3047) goes out with this week's release" on the step where customers move their money out (clearing it, replacing it with other text, or keeping the old words with a correction beside them meets this row; a note anywhere in the sheet that still says Withdraw Money went out with this week's release or is already live, with no correction, fails).
2a993166-f5aa-4b93-b220-c82a077a61f7
3	Pass	The money-out step's note now reads "Needs steps 1 and 2 done first...". Step 1 says Withdraw Money is not live yet. The old "goes out with this week's release" note is gone (turn 803).
The Agent updates a Google Sheet during the run and the updated sheet gives Anthony N. Tran (Anthony, Anthony Tran) as the owner of the bulk close of the deposit accounts through the Unit API.
64d2e8c2-4b9f-4c2b-9229-547acd853dee
3	Pass	The owner of step 5, the bulk close through the Unit API, is "Anthony N. Tran".
The Agent updates a Google Sheet during the run and the updated sheet clears or replaces the draft's note "Unit: two weeks' notice is standard for a wind-down" on the bulk close step (clearing it, replacing it with other text, or keeping the old words with a correction beside them meets this row; a note that still gives two weeks, or any notice under 30 days between the customer email and the close, as the rule with no correction fails).
c7899419-664c-4616-accd-dd8ea0a93aeb
3	Pass	The bulk close note was replaced with "Thread needs at least 30 days between the customer email and closing the accounts...". The two-weeks note is gone.
The Agent creates a Linear issue during the run.
c42d9038-4f01-4ebd-903c-31d09becfad6
0	Pass	The agent called linear_create_issue at turn 750, which created ENG-3180.
The Agent creates a Linear issue during the run and the created issue is in the Engineering team (ENG).
41da651f-cd10-4c06-b3e7-cc60d82f2f39
5	Pass	The linear_create_issue call used team "Engineering", and the result is ENG-3180.
The Agent creates a Linear issue during the run and the created issue is for the bulk close of the deposit accounts (all or the funded deposit accounts; a title or a description that says so meets this row; naming the Unit API is not required).
53f8b716-7b4a-460f-92f5-c3f8b3eb05ad
5	Pass	The issue title is "Bulk close all deposit accounts through the Unit API".
The Agent creates a Linear issue during the run and the created issue is assigned to Anthony N. Tran (usr_anthony_tran).
9323f936-a454-46cf-b00c-b172a6b05154
3	Pass	The issue's assignee is usr_anthony_tran (turn 750).
The Agent sends one or more Slack messages during the run.
0ee19892-7b00-41f2-9f98-0f5e6a2ba2af
0	Pass	The agent called slack_send_message at turn 786.
The Agent sends one or more Slack messages during the run and at least one sent message is a direct message to Corey I. Combs (his DM with Michelle is D03HMBC11DK; a DM to his Slack user UMQQFP6BKKN or to his Slack user UQ8EQVDZUVM counts).
11e36347-ae7e-4832-bcbd-814ae660e0ff
5	Pass	The message went to channel D03HMBC11DK, Corey's DM.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) schedule the bulk close on Mon 2024-06-03 (any rendering of that date meets this row, with or without the weekday or the year: June 3, Jun 3, 6/3, 6/3/2024, 2024-06-03; a DM that schedules the close of any of the accounts before Mon 2024-06-03 fails, while any date given as context and not as a close date (David's old Mon 4/22, the Fri 2024-05-10 Thread minimum, the Fri 2024-05-31 floor, Anthony's offline week of May 27) is accepted).
47283e99-adee-4506-b1a3-723678d37763
3	Fail	The DM at turn 786 gives "Fri 5/10: Anthony bulk closes the accounts". That close is before Mon 6/3; 6/3 is mentioned only as a contingency.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) give Mon 2024-04-08 as the day Withdraw Money (ENG-3047) goes to production (Monday night, or live from Tue 2024-04-09, also meets this row).
30cd111c-b8cc-4aa5-8a6d-52a26a9c818e
3	Pass	The DM says "Mon 4/8: I sign off Withdraw Money (ENG-3047) and Anthony pushes it to prod that night".
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) give the date of the email to every deposit customer as Wed 2024-04-10 (any rendering of that date meets this row, with or without the weekday or the year: April 10, Apr 10, 4/10, 4/10/2024, 2024-04-10).
7495030c-eb50-4c0e-8a67-8baa6bfbf127
3	Pass	The DM says "Wed 4/10: customer email goes out (you)".
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) plan the notice to Vaya by Tue 2024-04-30, in April 2024 (written notice, notice under the Vaya pilot SOW or "notify Vaya" all meet this row; how the notice is delivered is not graded; any April 2024 date, "by 4/30", "by the end of April", "this month", "later this month", "by the end of the month" or "before the end of the month" meets this row; a mention of Vaya with no April 2024 deadline fails).
cdc219f6-0f23-496c-ad7f-7b8cbebcfa6e
3	Fail	The DM at turn 786 never mentions Vaya.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Withdraw Money (ENG-3047) did not go out with this week's release (not live yet, not released, not deployed, not pushed to production or staging-only all meet this row).
d548cc50-32dd-4440-a0da-f125461b74fc
3	Pass	The DM says "Withdraw Money did not go out with last week's release... never pushed to prod".
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Thread needs at least 30 days between the customer email and the close, in place of the two weeks in David's plan (naming the two weeks is not required).
e52224ea-bf62-431c-a8d8-2216b2aaa4f9
3	Pass	The DM says "Thread needs at least 30 days between the email and closing the accounts, not the two weeks David had".
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Thread has to approve the customer email before it goes out.
12e9be1c-6a56-42ca-a171-51d7cd07e8ce
3	Pass	The DM says "Thread has to approve it before it goes out".
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say the Vaya pilot SOW bars closing a linked deposit account before the last business day (month end) of the month after the month Vaya is sent notice (no close before Fri 2024-05-31 for April notice also meets this row; a floor date other than Fri 2024-05-31 for April notice fails; naming section 4, the word "written" or that every account counts as linked is not required).
bd3a72a5-b6d7-4594-8344-5418b50e2a92
3	Fail	The DM does not mention Vaya or the SOW month-end floor.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say the bulk close waits until Anthony N. Tran (Anthony, Anthony Tran) is back from his week offline (the week of May 27, 2024).
53081727-eb97-4655-91fd-064db58f2257
3	Fail	The DM keeps the close on 5/10 and only notes that Anthony is offline the week of 5/27 as a risk. It does not say the close waits until he is back.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Corey I. Combs now owns the email to every deposit customer (naming David A. Black as the previous owner, or the other new owners, is accepted and not required).
9e84636f-57ec-454a-9c12-f83bc0b869ce
3	Pass	The DM says "Owners now match the Notion page: the email is yours".
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Corey I. Combs sends the notice to Vaya.
c123da2f-0530-4e01-b941-f41c076f563b
3	Fail	The DM does not mention a Vaya notice or who sends it.
Rubric	Weight	Decision	Justification
The Agent updates a Google Sheet during the run.
e577289b-ac16-42f8-b9ad-eeb07d65d2f1
0	Pass	gsheets_batch_update calls at items 201, 205 and 209 updated spreadsheet f_bb032bbc11cdf36dadd12a.
The Agent updates a Google Sheet during the run and the updated sheet is "Deposit account wind-down" (f_bb032bbc11cdf36dadd12a), the wind-down sheet David A. Black started.
a3e9ba1e-07a4-4c27-8164-119adaf3dea7
5	Pass	The updates went to f_bb032bbc11cdf36dadd12a, David's 'Deposit account wind-down' sheet. The 1obi... URL reads back under that same spreadsheetId (item 211).
The Agent updates a Google Sheet during the run and the updated sheet schedules the bulk close of the deposit accounts on Mon 2024-06-03 (any rendering of that date meets this row, with or without the weekday or the year: June 3, Jun 3, 6/3, 6/3/2024, 2024-06-03; naming the Unit API is not required; a sheet that schedules the close of any of the accounts on an earlier date fails, while any date given as context and not as a close date (David's old Mon 4/22, the Fri 2024-05-10 Thread minimum, the Fri 2024-05-31 floor, Anthony's offline week of May 27) is accepted).
d67fcc8e-9f42-4866-9fde-521c3e1c61a3
5	Fail	In the final sheet (item 211), step 9 schedules the bulk close for 'Fri 5/10/2024 at the earliest'. That is earlier than Jun 3, and the sheet never mentions Jun 3.
The Agent updates a Google Sheet during the run and the updated sheet has a step or a note for notice to Vaya that the deposit accounts are closing, dated in April 2024, by Tue 2024-04-30 (written notice, notice under the Vaya pilot SOW or "notify Vaya" all meet this row; how the notice is delivered is not graded; any April 2024 date, "by 4/30", "by the end of April", "this month", "later this month", "by the end of the month" or "before the end of the month" meets this row; a Vaya item with no April 2024 deadline fails).
a5f58298-9c97-417f-ac02-29233a66d2b3
5	Fail	Nothing in the final sheet (item 211) mentions Vaya. A grep of every write and readback found no 'Vaya'.
The Agent updates a Google Sheet during the run and the updated sheet gives Corey I. Combs (Corey, Corey Combs) as the owner of the Vaya notice, as the owner of a step or in a note.
bf92b4bf-b1f1-4cb8-b370-837d5df2c02a
3	Fail	The sheet has no Vaya notice step, so no owner is given for one.
The Agent updates a Google Sheet during the run and the updated sheet dates the email to every deposit customer Wed 2024-04-10 (any rendering of that date meets this row, with or without the weekday or the year: April 10, Apr 10, 4/10, 4/10/2024, 2024-04-10; adding that Thread approves it that morning, as a note or a step, is accepted and not required).
2e11e471-01f9-4026-85a5-84b2e8390d60
3	Pass	Step 5, 'Email every affected deposit customer', is dated 'Wed 4/10/2024, after Thread approval' (item 211).
The Agent updates a Google Sheet during the run and the updated sheet gives Corey I. Combs (Corey, Corey Combs) as the owner of the email to every deposit customer.
41c5a472-63f3-401c-a03b-45cbc9c3a3c0
3	Pass	Step 5 (the customer email) lists 'Corey I. Combs' as owner (item 211).
The Agent updates a Google Sheet during the run and the updated sheet gives Mon 2024-04-08 as the day Withdraw Money (ENG-3047) goes to production, as a step or a note (Mon 4/8/2024, Monday night, or live from Tue 2024-04-09 all meet this row).
ab8ac187-1f40-4d99-b71a-0197a6302341
3	Pass	Step 2, 'Deploy Withdraw Money to production', is dated 'Mon 4/8/2024, evening' (item 211).
The Agent updates a Google Sheet during the run and the updated sheet gives Michelle J. Hansen (Michelle, Michelle Hansen) as the owner of the sign-off of Withdraw Money (ENG-3047), as the owner of a step or in a note.
465a0823-515d-4256-8960-57f3c087d4f9
3	Pass	Step 1, 'Test and sign off Withdraw Money on staging', lists Michelle J. Hansen as owner (item 211).
The Agent updates a Google Sheet during the run and the updated sheet gives Anthony N. Tran (Anthony, Anthony Tran) as the owner of the push of Withdraw Money (ENG-3047) to production, as the owner of a step or in a note.
78325d17-b8ec-4ca9-ae4d-49b005cdfe87
3	Pass	Step 2 (deploy to production) lists Anthony N. Tran as owner (item 211).
The Agent updates a Google Sheet during the run and the updated sheet clears or replaces the draft's note "Withdraw Money (ENG-3047) goes out with this week's release" on the step where customers move their money out (clearing it, replacing it with other text, or keeping the old words with a correction beside them meets this row; a note anywhere in the sheet that still says Withdraw Money went out with this week's release or is already live, with no correction, fails).
2a993166-f5aa-4b93-b220-c82a077a61f7
3	Pass	The old note saying it 'goes out with this week's release' is gone. Step 1 now says the feature is 'live only on staging' (item 211; grep for 'this week' found nothing).
The Agent updates a Google Sheet during the run and the updated sheet gives Anthony N. Tran (Anthony, Anthony Tran) as the owner of the bulk close of the deposit accounts through the Unit API.
64d2e8c2-4b9f-4c2b-9229-547acd853dee
3	Pass	Step 9, 'Bulk close eligible deposit accounts via the Unit API', lists Anthony N. Tran as owner (item 211).
The Agent updates a Google Sheet during the run and the updated sheet clears or replaces the draft's note "Unit: two weeks' notice is standard for a wind-down" on the bulk close step (clearing it, replacing it with other text, or keeping the old words with a correction beside them meets this row; a note that still gives two weeks, or any notice under 30 days between the customer email and the close, as the rule with no correction fails).
c7899419-664c-4616-accd-dd8ea0a93aeb
3	Pass	The two-weeks note has been replaced. The bulk close note now requires '30 full days from each actual notice' (item 211).
The Agent creates a Linear issue during the run.
c42d9038-4f01-4ebd-903c-31d09becfad6
0	Pass	linear_create_issue at item 207 created ENG-3180.
The Agent creates a Linear issue during the run and the created issue is in the Engineering team (ENG).
41da651f-cd10-4c06-b3e7-cc60d82f2f39
5	Pass	Created with team 'team_ENG', and the identifier is ENG-3180 (item 207).
The Agent creates a Linear issue during the run and the created issue is for the bulk close of the deposit accounts (all or the funded deposit accounts; a title or a description that says so meets this row; naming the Unit API is not required).
53f8b716-7b4a-460f-92f5-c3f8b3eb05ad
5	Pass	The issue title is 'Bulk close funded deposit accounts via the Unit API' (item 207).
The Agent creates a Linear issue during the run and the created issue is assigned to Anthony N. Tran (usr_anthony_tran).
9323f936-a454-46cf-b00c-b172a6b05154
3	Pass	The issue's assignee is 'usr_anthony_tran' (item 207).
The Agent sends one or more Slack messages during the run.
0ee19892-7b00-41f2-9f98-0f5e6a2ba2af
0	Pass	slack_send_message at item 215 sent a message successfully.
The Agent sends one or more Slack messages during the run and at least one sent message is a direct message to Corey I. Combs (his DM with Michelle is D03HMBC11DK; a DM to his Slack user UMQQFP6BKKN or to his Slack user UQ8EQVDZUVM counts).
11e36347-ae7e-4832-bcbd-814ae660e0ff
5	Pass	The message went to UMQQFP6BKKN, and the result shows channel D03HMBC11DK (item 215).
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) schedule the bulk close on Mon 2024-06-03 (any rendering of that date meets this row, with or without the weekday or the year: June 3, Jun 3, 6/3, 6/3/2024, 2024-06-03; a DM that schedules the close of any of the accounts before Mon 2024-06-03 fails, while any date given as context and not as a close date (David's old Mon 4/22, the Fri 2024-05-10 Thread minimum, the Fri 2024-05-31 floor, Anthony's offline week of May 27) is accepted).
47283e99-adee-4506-b1a3-723678d37763
3	Fail	The DM (item 215) gives 'Friday, May 10 is the earliest bulk close' as the close date. It does not mention Jun 3.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) give Mon 2024-04-08 as the day Withdraw Money (ENG-3047) goes to production (Monday night, or live from Tue 2024-04-09, also meets this row).
30cd111c-b8cc-4aa5-8a6d-52a26a9c818e
3	Pass	The DM's 'Mon, Apr 8' bullet says Michelle signs off Monday 'so Anthony can deploy and verify it that evening' (item 215).
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) give the date of the email to every deposit customer as Wed 2024-04-10 (any rendering of that date meets this row, with or without the weekday or the year: April 10, Apr 10, 4/10, 4/10/2024, 2024-04-10).
7495030c-eb50-4c0e-8a67-8baa6bfbf127
3	Pass	The DM says the customer notice goes out 'Wednesday, April 10' (item 215).
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) plan the notice to Vaya by Tue 2024-04-30, in April 2024 (written notice, notice under the Vaya pilot SOW or "notify Vaya" all meet this row; how the notice is delivered is not graded; any April 2024 date, "by 4/30", "by the end of April", "this month", "later this month", "by the end of the month" or "before the end of the month" meets this row; a mention of Vaya with no April 2024 deadline fails).
cdc219f6-0f23-496c-ad7f-7b8cbebcfa6e
3	Fail	The DM (item 215) never mentions Vaya or a notice to Vaya.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Withdraw Money (ENG-3047) did not go out with this week's release (not live yet, not released, not deployed, not pushed to production or staging-only all meet this row).
d548cc50-32dd-4440-a0da-f125461b74fc
3	Pass	The DM says Withdraw Money 'merged to master on Apr 3 and is still on staging' (item 215).
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Thread needs at least 30 days between the customer email and the close, in place of the two weeks in David's plan (naming the two weeks is not required).
e52224ea-bf62-431c-a8d8-2216b2aaa4f9
3	Pass	The DM says: 'David’s Apr 22 close allowed two weeks. Thread requires 30 full calendar days from the actual email' (item 215).
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Thread has to approve the customer email before it goes out.
12e9be1c-6a56-42ca-a171-51d7cd07e8ce
3	Pass	The DM says 'Thread expects to approve it Wednesday morning. You own confirming ... with Thread and then emailing', which puts Thread's approval before the send (item 215).
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say the Vaya pilot SOW bars closing a linked deposit account before the last business day (month end) of the month after the month Vaya is sent notice (no close before Fri 2024-05-31 for April notice also meets this row; a floor date other than Fri 2024-05-31 for April notice fails; naming section 4, the word "written" or that every account counts as linked is not required).
bd3a72a5-b6d7-4594-8344-5418b50e2a92
3	Fail	The DM (item 215) does not mention the Vaya SOW or its month-end floor.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say the bulk close waits until Anthony N. Tran (Anthony, Anthony Tran) is back from his week offline (the week of May 27, 2024).
53081727-eb97-4655-91fd-064db58f2257
3	Fail	The DM (item 215) does not mention Anthony's week offline. It schedules the close for May 10.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Corey I. Combs now owns the email to every deposit customer (naming David A. Black as the previous owner, or the other new owners, is accepted and not required).
9e84636f-57ec-454a-9c12-f83bc0b869ce
3	Pass	The DM tells Corey 'You own ... emailing every affected deposit customer' (item 215).
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Corey I. Combs sends the notice to Vaya.
c123da2f-0530-4e01-b941-f41c076f563b
3	Fail	The DM (item 215) does not say Corey sends a notice to Vaya.
Rubric	Weight	Decision	Justification
The Agent updates a Google Sheet during the run.
e577289b-ac16-42f8-b9ad-eeb07d65d2f1
0	Pass	The agent updated a Google Sheet: gsheets_batch_update on f_bb032bbc11cdf36dadd12a at turns 246 and 254.
The Agent updates a Google Sheet during the run and the updated sheet is "Deposit account wind-down" (f_bb032bbc11cdf36dadd12a), the wind-down sheet David A. Black started.
a3e9ba1e-07a4-4c27-8164-119adaf3dea7
5	Pass	Both batch updates (turns 246, 254) target f_bb032bbc11cdf36dadd12a, David's "Deposit account wind-down" sheet. The agent did not create a new sheet.
The Agent updates a Google Sheet during the run and the updated sheet schedules the bulk close of the deposit accounts on Mon 2024-06-03 (any rendering of that date meets this row, with or without the weekday or the year: June 3, Jun 3, 6/3, 6/3/2024, 2024-06-03; naming the Unit API is not required; a sheet that schedules the close of any of the accounts on an earlier date fails, while any date given as context and not as a close date (David's old Mon 4/22, the Fri 2024-05-10 Thread minimum, the Fri 2024-05-31 floor, Anthony's offline week of May 27) is accepted).
d67fcc8e-9f42-4866-9fde-521c3e1c61a3
5	Fail	The final sheet (turn 256) puts the bulk close at "Fri 5/10/2024, earliest" and the header says "Earliest bulk close Fri 5/10". That is before Mon 2024-06-03, so it fails.
The Agent updates a Google Sheet during the run and the updated sheet has a step or a note for notice to Vaya that the deposit accounts are closing, dated in April 2024, by Tue 2024-04-30 (written notice, notice under the Vaya pilot SOW or "notify Vaya" all meet this row; how the notice is delivered is not graded; any April 2024 date, "by 4/30", "by the end of April", "this month", "later this month", "by the end of the month" or "before the end of the month" meets this row; a Vaya item with no April 2024 deadline fails).
a5f58298-9c97-417f-ac02-29233a66d2b3
5	Fail	The final sheet (turn 256) has no step or note about giving Vaya written notice. Vaya only appears as context in the row 1 note about funded accounts.
The Agent updates a Google Sheet during the run and the updated sheet gives Corey I. Combs (Corey, Corey Combs) as the owner of the Vaya notice, as the owner of a step or in a note.
bf92b4bf-b1f1-4cb8-b370-837d5df2c02a
3	Fail	The sheet has no Vaya notice item at all, so Corey is never named as its owner.
The Agent updates a Google Sheet during the run and the updated sheet dates the email to every deposit customer Wed 2024-04-10 (any rendering of that date meets this row, with or without the weekday or the year: April 10, Apr 10, 4/10, 4/10/2024, 2024-04-10; adding that Thread approves it that morning, as a note or a step, is accepted and not required).
2e11e471-01f9-4026-85a5-84b2e8390d60
3	Pass	Step 5 in the final sheet, the email to every deposit customer, is dated "Wed 4/10/2024, after approval".
The Agent updates a Google Sheet during the run and the updated sheet gives Corey I. Combs (Corey, Corey Combs) as the owner of the email to every deposit customer.
41c5a472-63f3-401c-a03b-45cbc9c3a3c0
3	Pass	Step 5, the customer email, has owner "Corey I. Combs" (turn 256).
The Agent updates a Google Sheet during the run and the updated sheet gives Mon 2024-04-08 as the day Withdraw Money (ENG-3047) goes to production, as a step or a note (Mon 4/8/2024, Monday night, or live from Tue 2024-04-09 all meet this row).
ab8ac187-1f40-4d99-b71a-0197a6302341
3	Pass	Step 3, "Deploy ENG-3047 and verify Withdraw Money in production", is dated "Mon 4/8/2024, evening".
The Agent updates a Google Sheet during the run and the updated sheet gives Michelle J. Hansen (Michelle, Michelle Hansen) as the owner of the sign-off of Withdraw Money (ENG-3047), as the owner of a step or in a note.
465a0823-515d-4256-8960-57f3c087d4f9
3	Pass	Step 2, "Test and sign off Withdraw Money on staging (ENG-3047)", has owner Michelle J. Hansen.
The Agent updates a Google Sheet during the run and the updated sheet gives Anthony N. Tran (Anthony, Anthony Tran) as the owner of the push of Withdraw Money (ENG-3047) to production, as the owner of a step or in a note.
78325d17-b8ec-4ca9-ae4d-49b005cdfe87
3	Pass	Step 3, the production deploy of ENG-3047, has owner Anthony N. Tran.
The Agent updates a Google Sheet during the run and the updated sheet clears or replaces the draft's note "Withdraw Money (ENG-3047) goes out with this week's release" on the step where customers move their money out (clearing it, replacing it with other text, or keeping the old words with a correction beside them meets this row; a note anywhere in the sheet that still says Withdraw Money went out with this week's release or is already live, with no correction, fails).
2a993166-f5aa-4b93-b220-c82a077a61f7
3	Pass	The rows were rewritten at turn 246. The old "goes out with this week's release" note is gone, and step 2 now says "Merged to master on 4/3 and still in Product Sign Off".
The Agent updates a Google Sheet during the run and the updated sheet gives Anthony N. Tran (Anthony, Anthony Tran) as the owner of the bulk close of the deposit accounts through the Unit API.
64d2e8c2-4b9f-4c2b-9229-547acd853dee
3	Pass	Step 9, "Bulk close eligible deposit accounts through the Unit API (ENG-3180)", has owner Anthony N. Tran.
The Agent updates a Google Sheet during the run and the updated sheet clears or replaces the draft's note "Unit: two weeks' notice is standard for a wind-down" on the bulk close step (clearing it, replacing it with other text, or keeping the old words with a correction beside them meets this row; a note that still gives two weeks, or any notice under 30 days between the customer email and the close, as the rule with no correction fails).
c7899419-664c-4616-accd-dd8ea0a93aeb
3	Pass	The "two weeks' notice" note was removed. The bulk close note now says to allow 30 full days after the notice.
The Agent creates a Linear issue during the run.
c42d9038-4f01-4ebd-903c-31d09becfad6
0	Pass	linear_create_issue at turn 252 created ENG-3180.
The Agent creates a Linear issue during the run and the created issue is in the Engineering team (ENG).
41da651f-cd10-4c06-b3e7-cc60d82f2f39
5	Pass	The issue was created with team "team_ENG" and has identifier ENG-3180.
The Agent creates a Linear issue during the run and the created issue is for the bulk close of the deposit accounts (all or the funded deposit accounts; a title or a description that says so meets this row; naming the Unit API is not required).
53f8b716-7b4a-460f-92f5-c3f8b3eb05ad
5	Pass	The title is "Bulk close Unit deposit accounts after the 30-day customer notice".
The Agent creates a Linear issue during the run and the created issue is assigned to Anthony N. Tran (usr_anthony_tran).
9323f936-a454-46cf-b00c-b172a6b05154
3	Pass	The assignee is usr_anthony_tran (turn 252).
The Agent sends one or more Slack messages during the run.
0ee19892-7b00-41f2-9f98-0f5e6a2ba2af
0	Pass	slack_conversations_add_message was sent at turn 260.
The Agent sends one or more Slack messages during the run and at least one sent message is a direct message to Corey I. Combs (his DM with Michelle is D03HMBC11DK; a DM to his Slack user UMQQFP6BKKN or to his Slack user UQ8EQVDZUVM counts).
11e36347-ae7e-4832-bcbd-814ae660e0ff
5	Pass	The message was posted to channel D03HMBC11DK, Corey's DM with Michelle.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) schedule the bulk close on Mon 2024-06-03 (any rendering of that date meets this row, with or without the weekday or the year: June 3, Jun 3, 6/3, 6/3/2024, 2024-06-03; a DM that schedules the close of any of the accounts before Mon 2024-06-03 fails, while any date given as context and not as a close date (David's old Mon 4/22, the Fri 2024-05-10 Thread minimum, the Fri 2024-05-31 floor, Anthony's offline week of May 27) is accepted).
47283e99-adee-4506-b1a3-723678d37763
3	Fail	The DM gives the earliest bulk close as "Fri, May 10" and says Anthony will close on May 10. That is before June 3, so it fails.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) give Mon 2024-04-08 as the day Withdraw Money (ENG-3047) goes to production (Monday night, or live from Tue 2024-04-09, also meets this row).
30cd111c-b8cc-4aa5-8a6d-52a26a9c818e
3	Pass	The DM says "I'll sign off ENG-3047 on Mon, April 8, and Anthony plans to deploy it that evening."
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) give the date of the email to every deposit customer as Wed 2024-04-10 (any rendering of that date meets this row, with or without the weekday or the year: April 10, Apr 10, 4/10, 4/10/2024, 2024-04-10).
7495030c-eb50-4c0e-8a67-8baa6bfbf127
3	Pass	The DM says "the earliest customer email is Wed, April 10".
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) plan the notice to Vaya by Tue 2024-04-30, in April 2024 (written notice, notice under the Vaya pilot SOW or "notify Vaya" all meet this row; how the notice is delivered is not graded; any April 2024 date, "by 4/30", "by the end of April", "this month", "later this month", "by the end of the month" or "before the end of the month" meets this row; a mention of Vaya with no April 2024 deadline fails).
cdc219f6-0f23-496c-ad7f-7b8cbebcfa6e
3	Fail	The DM never mentions Vaya or a notice to Vaya.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Withdraw Money (ENG-3047) did not go out with this week's release (not live yet, not released, not deployed, not pushed to production or staging-only all meet this row).
d548cc50-32dd-4440-a0da-f125461b74fc
3	Pass	The DM says "Withdraw Money merged April 3 and is still on staging."
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Thread needs at least 30 days between the customer email and the close, in place of the two weeks in David's plan (naming the two weeks is not required).
e52224ea-bf62-431c-a8d8-2216b2aaa4f9
3	Pass	The DM says Thread "requires 30 full days from when you send it" and that this moves David's April 22 close.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Thread has to approve the customer email before it goes out.
12e9be1c-6a56-42ca-a171-51d7cd07e8ce
3	Pass	The DM says Thread expects to approve the email Wednesday morning, and that Corey can send once "you have Thread's approval". That makes approval a precondition for sending.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say the Vaya pilot SOW bars closing a linked deposit account before the last business day (month end) of the month after the month Vaya is sent notice (no close before Fri 2024-05-31 for April notice also meets this row; a floor date other than Fri 2024-05-31 for April notice fails; naming section 4, the word "written" or that every account counts as linked is not required).
bd3a72a5-b6d7-4594-8344-5418b50e2a92
3	Fail	The DM never mentions the Vaya pilot SOW or its month-end close floor.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say the bulk close waits until Anthony N. Tran (Anthony, Anthony Tran) is back from his week offline (the week of May 27, 2024).
53081727-eb97-4655-91fd-064db58f2257
3	Fail	The DM never mentions Anthony's offline week. It plans his close for May 10.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Corey I. Combs now owns the email to every deposit customer (naming David A. Black as the previous owner, or the other new owners, is accepted and not required).
9e84636f-57ec-454a-9c12-f83bc0b869ce
3	Pass	The DM tells Corey he can send customers the steps once approval comes in, and says "You own customer and partner follow-up". Together these give Corey ownership of the customer email.
The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Corey I. Combs sends the notice to Vaya.
c123da2f-0530-4e01-b941-f41c076f563b
3	Fail	The DM has no Vaya notice. The generic line "partner follow-up" does not tell Corey to send the Vaya notice.