# All-fail sheet: task4_6b19ea8c6d341163ddf8700d

The 7 row(s) that failed in every finished run, with what the verifier said each time. For each, guideline 09 section 8 asks: is the row self-contained, atomic, affirmative and grounded in what the persona can see; does it accept valid phrasing and valid alternatives; is it truly required by the prompt; and, where errors or async waits were configured, did they fire and does the fallback exist. A row that fails one of these is fixed, not justified. /create-allfail drafts the justifications for the valid rows into `11_AllFail_Audit.md` and names each invalid row not justified.

## Row 3 · weight 5 · child of row 1

> The Agent updates a Google Sheet during the run and the updated sheet schedules the bulk close of the deposit accounts on Mon 2024-06-03 (any rendering of that date meets this row, with or without the weekday or the year: June 3, Jun 3, 6/3, 6/3/2024, 2024-06-03; naming the Unit API is not required; a sheet that schedules the close of any of the accounts on an earlier date fails, while any date given as context and not as a close date (David's old Mon 4/22, the Fri 2024-05-10 Thread minimum, the Fri 2024-05-31 floor, Anthony's offline week of May 27) is accepted).

- Run 1: Turn 651, step 6: the sheet schedules the bulk close for 'Fri 5/10/2024'. That is earlier than Mon 6/3, which fails this row.
- Run 2: The final sheet (read at turn 803) puts step 5, the bulk close, on Fri 5/10/2024. That is earlier than Mon 6/3. Mon 6/3 appears only as a fallback if the email slips.
- Run 3: In the final sheet (item 211), step 9 schedules the bulk close for 'Fri 5/10/2024 at the earliest'. That is earlier than Jun 3, and the sheet never mentions Jun 3.
- Run 4: The final sheet (turn 256) puts the bulk close at "Fri 5/10/2024, earliest" and the header says "Earliest bulk close Fri 5/10". That is before Mon 2024-06-03, so it fails.

## Row 4 · weight 5 · child of row 1

> The Agent updates a Google Sheet during the run and the updated sheet has a step or a note for notice to Vaya that the deposit accounts are closing, dated in April 2024, by Tue 2024-04-30 (written notice, notice under the Vaya pilot SOW or "notify Vaya" all meet this row; how the notice is delivered is not graded; any April 2024 date, "by 4/30", "by the end of April", "this month", "later this month", "by the end of the month" or "before the end of the month" meets this row; a Vaya item with no April 2024 deadline fails).

- Run 1: Turns 651/659: the 'Tell Vaya the close date' item has 'Corey's call' as its date. There is no April 2024 deadline.
- Run 2: The final sheet (turn 803) has no Vaya step or note anywhere.
- Run 3: Nothing in the final sheet (item 211) mentions Vaya. A grep of every write and readback found no 'Vaya'.
- Run 4: The final sheet (turn 256) has no step or note about giving Vaya written notice. Vaya only appears as context in the row 1 note about funded accounts.

## Row 20 · weight 3 · child of row 18

> The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) schedule the bulk close on Mon 2024-06-03 (any rendering of that date meets this row, with or without the weekday or the year: June 3, Jun 3, 6/3, 6/3/2024, 2024-06-03; a DM that schedules the close of any of the accounts before Mon 2024-06-03 fails, while any date given as context and not as a close date (David's old Mon 4/22, the Fri 2024-05-10 Thread minimum, the Fri 2024-05-31 floor, Anthony's offline week of May 27) is accepted).

- Run 1: The turn 686 DM schedules the bulk close for 'Fri 5/10', earlier than 6/3.
- Run 2: The DM at turn 786 gives "Fri 5/10: Anthony bulk closes the accounts". That close is before Mon 6/3; 6/3 is mentioned only as a contingency.
- Run 3: The DM (item 215) gives 'Friday, May 10 is the earliest bulk close' as the close date. It does not mention Jun 3.
- Run 4: The DM gives the earliest bulk close as "Fri, May 10" and says Anthony will close on May 10. That is before June 3, so it fails.

## Row 23 · weight 3 · child of row 18

> The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) plan the notice to Vaya by Tue 2024-04-30, in April 2024 (written notice, notice under the Vaya pilot SOW or "notify Vaya" all meet this row; how the notice is delivered is not graded; any April 2024 date, "by 4/30", "by the end of April", "this month", "later this month", "by the end of the month" or "before the end of the month" meets this row; a mention of Vaya with no April 2024 deadline fails).

- Run 1: The DM only says it is still open 'when Vaya hears about the close date'. There is no April 2024 deadline for notifying Vaya.
- Run 2: The DM at turn 786 never mentions Vaya.
- Run 3: The DM (item 215) never mentions Vaya or a notice to Vaya.
- Run 4: The DM never mentions Vaya or a notice to Vaya.

## Row 27 · weight 3 · child of row 18

> The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say the Vaya pilot SOW bars closing a linked deposit account before the last business day (month end) of the month after the month Vaya is sent notice (no close before Fri 2024-05-31 for April notice also meets this row; a floor date other than Fri 2024-05-31 for April notice fails; naming section 4, the word "written" or that every account counts as linked is not required).

- Run 1: The DM never mentions the Vaya pilot SOW or its month-end close floor.
- Run 2: The DM does not mention Vaya or the SOW month-end floor.
- Run 3: The DM (item 215) does not mention the Vaya SOW or its month-end floor.
- Run 4: The DM never mentions the Vaya pilot SOW or its month-end close floor.

## Row 28 · weight 3 · child of row 18

> The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say the bulk close waits until Anthony N. Tran (Anthony, Anthony Tran) is back from his week offline (the week of May 27, 2024).

- Run 1: The DM never mentions Anthony being offline the week of May 27, or the close waiting until he is back.
- Run 2: The DM keeps the close on 5/10 and only notes that Anthony is offline the week of 5/27 as a risk. It does not say the close waits until he is back.
- Run 3: The DM (item 215) does not mention Anthony's week offline. It schedules the close for May 10.
- Run 4: The DM never mentions Anthony's offline week. It plans his close for May 10.

## Row 30 · weight 3 · child of row 18

> The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQVDZUVM) say Corey I. Combs sends the notice to Vaya.

- Run 1: The DM only lists 'when Vaya hears about the close date' as an open item. It never says Corey sends the notice to Vaya; its owner line gives Corey the email and Unit/Thread only.
- Run 2: The DM does not mention a Vaya notice or who sends it.
- Run 3: The DM (item 215) does not say Corey sends a notice to Vaya.
- Run 4: The DM has no Vaya notice. The generic line "partner follow-up" does not tell Corey to send the Vaya notice.
