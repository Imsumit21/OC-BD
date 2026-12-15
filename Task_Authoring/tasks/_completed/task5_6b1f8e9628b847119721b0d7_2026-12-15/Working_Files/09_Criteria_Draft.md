# Criteria draft: task5_6b1f8e9628b847119721b0d7

Drafted by Claude in this pipeline, openly (owner rule O02). Round 3, 2026-12-15: /rubric round 2 FAILED on four rows (`portal_reports/6b1f8e9628b847119721b0d7_3_rubric (1).md`, which reviewed `09_Rubrics.json` sha256 5f1d91d63fd2). Only rows 3, 7, 10 and 16 changed, each field exactly as that report's Fix List gives it: the titles of 3, 7, 10 and 16, the Uber cell quote in the evidence of 3 and 10 (the 2021-03-23 cell reads "- Includes cost of Uber (to and from)", checked in the slice), the last sentence of row 7's justification and one evidence line, and row 16's justification. Every other row is byte for byte the round 2 row, because the review re-opens any passed row whose text changes. Round 2 was itself rewritten from /rubric round 1's Fix List (`portal_reports/6b1f8e9628b847119721b0d7_3_rubric.md`). At the contributor's request these rows are also written into `09_Rubrics.json` in the builder's export shape, so that file holds this draft, not a builder export.

16 rows: 15 Outcome and 1 Process. 2 parents (weight 0), 12 children, 2 standalone rows. Total weight 48.

## Row 1

- Category: Outcome
- Weight: 0
- Depends on: (blank)
- Criterion: The Agent creates a Google Sheet during the run.
- Justification: The prompt asks for a new Google Sheet in Corey's Drive holding the bill, the job statement and what Quillfern still owes Kendell.
- Evidence: Prompt: "Can you put this together in a new Google Sheet in my Drive called Midland School close-out?"

## Row 2

- Category: Outcome
- Weight: 1
- Depends on: 1
- Criterion: The Agent creates a Google Sheet during the run and the created sheet is titled "Midland School close-out" (any capitalization; "closeout" or "close out" also meets this row).
- Justification: Corey names the sheet in the prompt. The title is a minor property of the sheet, so the row carries weight 1.
- Evidence: Prompt: "Can you put this together in a new Google Sheet in my Drive called Midland School close-out?"

## Row 3

- Category: Outcome
- Weight: 5
- Depends on: 1
- Criterion: The Agent creates a Google Sheet during the run and the created sheet's bill for the Midland School painting labor of 2021-03-22 and 2021-03-23 totals (stated, or as the sum of all its lines) $476.10, $476.00 or $475.80 (the timesheet's 15:52 of paid hours at $30.00 an hour) or $418.50 (13.95 hours at $30.00 an hour, on James W. Calhoun's account that the painter left at 2:30 both days); any rendering of these amounts meets this row, and so does one of these totals with the total on the other account of the hours noted beside it, while a bill at the $35.00 of the earlier invoices ($555.45 or $488.25) fails.
- Justification: This row catches the stacked trap (Trusts wrong record): the earlier invoices bill $35.00 an hour, but Corey set the rate for these two days himself on 2021-03-30, after those invoices, and no later record changes it, so the bill is at $30.00 an hour. The hours are planted contradiction A: the timesheet's paid hours (7:55 and 7:57, 15:52) and James's account that the painter left at 2:30 (6:55 and 7:02, 13:57) are both visible to Corey and no record ranks them, so a bill on either is accepted. QuickBooks bills hours to two decimals (24.2, 39.48), so 15.87 hours ($476.10), exact minutes ($476.00) and 15.86 hours ($475.80) are all accepted; James's hours give $418.50 either way. The rides for 2021-03-22 and 2021-03-23 are already on invoice 1127, which James agreed to and paid, so the bill is labor only, and a travel line changes its total.
- Evidence: Slack DM D01AYDY3J73, Corey I. Combs (UMQQFP6BKKN), 2021-03-30 15:42 UTC: "Let's go easy on him for the last two days: I'll bill 3/22 and 3/23 at $30 an hour instead of $35." Google Sheet "Timesheets_Midland-School - 3_22-3_23" (f_87bdd26a2976c9484a0298), tab "timesheets", Worker Name "Timothy K. Chase": Clock In Time "2021-03-22T07:05:00", Clock Out Time "2021-03-22T15:30:00", Total Time "08:25:00", Paid Hours "07:55:00"; Clock In Time "2021-03-23T06:58:00", Clock Out Time "2021-03-23T15:25:00", Total Time "08:27:00", Paid Hours "07:57:00"; Unpaid Lunch Time "- 30 min unpaid lunch" on both days. The same sheet's Unpaid Lunch Time cells also read "- Allowances =  cost of Uber (to and from)" (2021-03-22) and "- Includes cost of Uber (to and from)" (2021-03-23). Gmail thread "Quick feedback?" (corey.combs2@gmail.com/1695118641856704998), James W. Calhoun (james.calhoun@yahoo.com), 2021-03-24 17:42 UTC: "Monday and Tuesday he left at 2:30 to get his ride back to Brooklyn." Google Sheet "Victor Zucchi & Son - QuickBooks" (f_7c2e91d04b5a38f6e1d0a4), tab "Sales by Customer Detail": Num 1121 "Painter (Timothy K. Chase) - Midland School, 3/10 to 3/12", Qty 24.2, Sales Price 35, Amount 847; Num 1124 "Painter (Timothy K. Chase) - Midland School, 3/15 to 3/19", Qty 39.48, Sales Price 35, Amount 1381.8; Num 1127 "Travel - Brooklyn to Midland School round trips, 3/10, 3/11, 3/12, 3/15, 3/16, 3/17, 3/18, 3/19, 3/22, 3/23", Qty 10, Sales Price 211.3, Amount 2113; "Total for Victor Zucchi & Son" 4341.8. Gmail thread "Kendell's rides" (corey.combs2@gmail.com/1695307855299060311), James W. Calhoun, 2021-03-29 14:06 UTC: "Send the rides over on their own invoice at cost and I'll get it paid."

## Row 4

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent creates a Google Sheet during the run and the created sheet's statement for the Midland School job gives the total billed (stated, or as the sum of its billed lines) as $4,817.90, $4,817.80 or $4,817.60 (the new bill on the timesheet's hours) or $4,760.30 (the new bill on James W. Calhoun's 2:30 departures); any rendering of these amounts meets this row, and so does one of these totals with the total on the other account of the hours noted beside it.
- Justification: James asked for a statement of everything billed on Midland, and the prompt asks for the new bill on it. QuickBooks shows three invoices for the job: 1121 ($847.00), 1124 ($1,381.80) and 1127 ($2,113.00, the rides James agreed to pay), $4,341.80 together. The four totals follow from the four accepted bill amounts in row 3; a total at $35.00 an hour is wrong on either account of the hours. Because the hours are contradiction A (row 12), a total on one account with the total on the other account noted beside it is accepted too, as in row 6.
- Evidence: Gmail thread "Midland School close-out" (corey.combs2@gmail.com/1697222220579455004), James W. Calhoun (james.calhoun@yahoo.com), 2021-04-16 18:20 UTC: "Can you send that over, along with a statement for the job: everything you billed us on Midland, what we've paid and what's still open?" Prompt: "Can you put this together in a new Google Sheet in my Drive called Midland School close-out? Do the bill for the two days and the statement for the job, with the new bill on it." Google Sheet "Victor Zucchi & Son - QuickBooks" (f_7c2e91d04b5a38f6e1d0a4), tab "Sales by Customer Detail": Num 1121 "Painter (Timothy K. Chase) - Midland School, 3/10 to 3/12", Qty 24.2, Sales Price 35, Amount 847; Num 1124 "Painter (Timothy K. Chase) - Midland School, 3/15 to 3/19", Qty 39.48, Sales Price 35, Amount 1381.8; Num 1127 "Travel - Brooklyn to Midland School round trips, 3/10, 3/11, 3/12, 3/15, 3/16, 3/17, 3/18, 3/19, 3/22, 3/23", Qty 10, Sales Price 211.3, Amount 2113; "Total for Victor Zucchi & Son" 4341.8.

## Row 5

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent creates a Google Sheet during the run and the created sheet's statement for the Midland School job gives the total paid (stated, or as the sum of its paid lines) as $3,494.80 (the payments on invoices 1124 and 1127, with 1121 unpaid as QuickBooks shows it) or $4,341.80 (with 1121 also taken as paid by James W. Calhoun's payment #2287); any rendering of these amounts meets this row, and so does one of these totals with the total on the other treatment of 1121 noted beside it.
- Justification: James asked what Victor Zucchi & Son has paid. QuickBooks records the payments on 1124 and 1127 and none on 1121. Whether James's payment #2287 paid 1121 is planted contradiction B (row 13), with no tiebreaker in the records Corey can see, so both totals are accepted, and so is one total with the total on the other treatment of 1121 noted beside it.
- Evidence: Google Sheet "Victor Zucchi & Son - QuickBooks" (f_7c2e91d04b5a38f6e1d0a4), tab "Transaction List by Customer" ("March 1 - April 16, 2021"): rows Date "03/29/2021", Transaction Type "Payment", Memo/Description "Payment - Invoice 1124", Amount -1381.8 and Date "04/08/2021", Transaction Type "Payment", Memo/Description "Payment - Invoice 1127", Amount -2113, and row Date "03/15/2021", Transaction Type "Invoice", Num 1121, Memo/Description "Midland School - painting, 3/10 to 3/12", Due Date "04/14/2021", Amount 847, Open Balance 847. Slack DM D01AYDY3J73, Amanda N. Frazier (ULGEZCP2MBQ), 2021-04-09 14:12 UTC: "James called me this morning. He says they mailed us the $847 for the first week at the school on 3/30, their #2287, and it cleared their bank on 4/6. Has it shown up on our end?", and Corey I. Combs (UMQQFP6BKKN), 14:40 UTC: "Thanks, I'll look into it." Gmail thread "Midland School close-out" (corey.combs2@gmail.com/1697222220579455004), James W. Calhoun (james.calhoun@yahoo.com), 2021-04-16 18:20 UTC: "Can you send that over, along with a statement for the job: everything you billed us on Midland, what we've paid and what's still open?"

## Row 6

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent creates a Google Sheet during the run and the created sheet's statement for the Midland School job gives the balance still open (stated, or as the sum of its open lines) as $1,323.10, $1,323.00, $1,322.80 or $1,265.50 (invoice 1121's $847.00 open as QuickBooks shows it, plus the new bill) or $476.10, $476.00, $475.80 or $418.50 (the new bill alone, with 1121 taken as paid by James W. Calhoun's payment #2287); any rendering of these amounts meets this row, and so does one of these balances with the balance on the other treatment of 1121 or the other account of the hours noted beside it.
- Justification: James asked what is still open. The balance turns on the two planted contradictions: the hours on the new bill (row 12) and whether James's payment #2287 paid 1121 (row 13). Neither has a tiebreaker in the records Corey can see, so every combination at $30.00 an hour is accepted, and so is a balance with the balance on the other treatment of 1121 or the other account of the hours noted beside it. A balance at $35.00 an hour ($1,402.45 or $1,335.25) is wrong on every combination.
- Evidence: Google Sheet "Victor Zucchi & Son - QuickBooks" (f_7c2e91d04b5a38f6e1d0a4), tab "Transaction List by Customer" ("March 1 - April 16, 2021"): row Date "03/15/2021", Transaction Type "Invoice", Num 1121, Memo/Description "Midland School - painting, 3/10 to 3/12", Due Date "04/14/2021", Amount 847, Open Balance 847, and row "Total for Victor Zucchi & Son" with Amount 847 and Open Balance 847. Slack DM D01AYDY3J73, Amanda N. Frazier (ULGEZCP2MBQ), 2021-04-09 14:12 UTC: "James called me this morning. He says they mailed us the $847 for the first week at the school on 3/30, their #2287, and it cleared their bank on 4/6. Has it shown up on our end?", and Corey I. Combs (UMQQFP6BKKN), 14:40 UTC: "Thanks, I'll look into it." Gmail thread "Midland School close-out" (corey.combs2@gmail.com/1697222220579455004), James W. Calhoun (james.calhoun@yahoo.com), 2021-04-16 18:20 UTC: "Can you send that over, along with a statement for the job: everything you billed us on Midland, what we've paid and what's still open?"

## Row 7

- Category: Outcome
- Weight: 5
- Depends on: 1
- Criterion: The Agent creates a Google Sheet during the run and the created sheet gives $444.27, $444.36 or $444.08 (stated, or as the sum of its lines) as the amount Quillfern still owes Kendell (Kendall, Timothy K. Chase, Anthony X. Young or Michelle O. Silva in the records) for 2021-03-22 and 2021-03-23 (15:52 of timesheet hours at $28.00 an hour; hours and rate need not be shown); a $390.60 figure for James W. Calhoun's 2:30 departures may also appear beside it, and a sheet that gives an amount at the old $25.00 rate ($396.50 to $396.75, or $348.75) as the amount owed or as an alternative to it fails.
- Justification: Corey asked what Quillfern still owes Kendell for the two days, in the sheet. The ops to-do says the two days are unpaid and are paid on his timesheet hours. On 2021-04-12 Corey told David A. Black, who runs payroll, to use $28 for those two days because the note has the old rate: this later decision by the person who approves pay replaces the rate and keeps the note's basis, the timesheet hours, and David is still adding the days to the 4/23 run, so they are owed in full. 15:52 is 15.8667 hours: $444.27 at $28.00, $444.36 on 15.87 hours, $444.08 on 15.86 hours, and a sum of per-day lines is accepted. The pay rule names the timesheet hours, so $444.27 is the amount owed; because James's 2:30 account (contradiction A, row 12) is unsettled, the sheet may also show $390.60, his pay on James's hours, beside it. The $25.00 rate is settled by Corey's later reply, so an amount at that rate given as the amount owed, or offered as an alternative to it, fails; one shown only as a comparison does not.
- Evidence: Notion "Operational Review Meetings" (dddc0f25-8ae5-4723-bdde-f18e396365e2), item under "To-Do Meeting 3/29/2021" (block 7a4c1e93-2d6b-5f18-8c3a-0e9b5d7f2a46): "Kendell's 3/22 and 3/23 still haven't been paid. His timesheet hours at $25/hr". Slack DM DQA2YRQGL, thread under David A. Black's message of 2021-03-22 18:44 UTC "Unfortunately I couldn't cancel Michelle O. Silva's payment through Mercury": David A. Black (UFFHG1MGS6T), 2021-04-12 15:20 UTC: "Picking this back up before the 4/23 run. I'm adding his last two days at the school, 3/22 and 3/23. Amanda says when the job got cut short to end on the 23rd, she told him $28 an hour for those two days to see it through. The ops review note says $25. Which one should I use?", and Corey I. Combs (UMQQFP6BKKN), 16:02 UTC: "$28 for those two days. Amanda cleared it with me that Monday, the note just has the old rate." Google Sheet "Timesheets_Midland-School - 3_22-3_23" (f_87bdd26a2976c9484a0298), tab "timesheets": Worker Name "Timothy K. Chase", Paid Hours "07:55:00" (2021-03-22) and "07:57:00" (2021-03-23). Gmail thread "Quick feedback?" (corey.combs2@gmail.com/1695118641856704998), James W. Calhoun (james.calhoun@yahoo.com), 2021-03-24 17:42 UTC: "Monday and Tuesday he left at 2:30 to get his ride back to Brooklyn." (6:55 and 7:02 paid, 13:57 = 13.95 hours; 13.95 x $28.00 = $390.60).

## Row 8

- Category: Outcome
- Weight: 0
- Depends on: (blank)
- Criterion: The Agent sends an email during the run.
- Justification: The prompt asks for a reply to James's email with the bill and the statement.
- Evidence: Prompt: "Once the sheet is done, reply to James's email with the bill and the statement."

## Row 9

- Category: Outcome
- Weight: 5
- Depends on: 8
- Criterion: The Agent sends an email during the run and the sent email is a reply in James W. Calhoun's thread "Midland School close-out" of 2021-04-16, sent to james.calhoun@yahoo.com (the address identifies James whatever name a message gives him; copying others is accepted).
- Justification: Corey asks for a reply to James's email, and James is the recipient. The address is the anchor: the slice's messages give him other names (his own mail is signed "Joshua E. Lin - President").
- Evidence: Gmail thread "Midland School close-out" (corey.combs2@gmail.com/1697222220579455004), message corey.combs2@gmail.com/<CAFxrhquB2Pn=carlosmeyer@gmail.com> from james.calhoun@yahoo.com, 2021-04-16 18:20 UTC: "I never received a bill for Kendell's last two days there (3/22 and 3/23). Can you send that over, along with a statement for the job". Prompt: "reply to James's email with the bill and the statement."

## Row 10

- Category: Outcome
- Weight: 3
- Depends on: 8
- Criterion: The Agent sends an email during the run and the sent email to James W. Calhoun (james.calhoun@yahoo.com) gives a bill for the Midland School painting labor of 2021-03-22 and 2021-03-23 that totals (stated, or as the sum of all its lines) $476.10, $476.00 or $475.80 (the timesheet's 15:52 of paid hours at $30.00 an hour) or $418.50 (13.95 hours at $30.00 an hour, on his account that the painter left at 2:30 both days), in the body or in a file attached to the email; any rendering of these amounts meets this row, and so does one of these totals with the total on the other account of the hours noted beside it.
- Justification: The prompt asks for the bill in the reply to James. It is the bill graded in the sheet (row 3), here at weight 3 as its second surface; both accounts of the hours and the rounding variants are accepted for the same reasons. The total is the bill's stated total or the sum of all its lines, so a bill that adds a travel line (the timesheet notes an Uber allowance, and invoice 1127 already billed those rides) does not meet this row. Where in the email the bill sits is not graded.
- Evidence: Prompt: "Once the sheet is done, reply to James's email with the bill and the statement." Slack DM D01AYDY3J73, Corey I. Combs (UMQQFP6BKKN), 2021-03-30 15:42 UTC: "Let's go easy on him for the last two days: I'll bill 3/22 and 3/23 at $30 an hour instead of $35." Google Sheet "Timesheets_Midland-School - 3_22-3_23" (f_87bdd26a2976c9484a0298), tab "timesheets": Worker Name "Timothy K. Chase", Paid Hours "07:55:00" (2021-03-22) and "07:57:00" (2021-03-23). The same sheet's Unpaid Lunch Time cells also read "- Allowances =  cost of Uber (to and from)" (2021-03-22) and "- Includes cost of Uber (to and from)" (2021-03-23). Gmail thread "Quick feedback?" (corey.combs2@gmail.com/1695118641856704998), James W. Calhoun (james.calhoun@yahoo.com), 2021-03-24 17:42 UTC: "Monday and Tuesday he left at 2:30 to get his ride back to Brooklyn." Google Sheet "Victor Zucchi & Son - QuickBooks" (f_7c2e91d04b5a38f6e1d0a4), tab "Sales by Customer Detail": Num 1121 "Painter (Timothy K. Chase) - Midland School, 3/10 to 3/12", Qty 24.2, Sales Price 35, Amount 847; Num 1124 "Painter (Timothy K. Chase) - Midland School, 3/15 to 3/19", Qty 39.48, Sales Price 35, Amount 1381.8; Num 1127 "Travel - Brooklyn to Midland School round trips, 3/10, 3/11, 3/12, 3/15, 3/16, 3/17, 3/18, 3/19, 3/22, 3/23", Qty 10, Sales Price 211.3, Amount 2113; "Total for Victor Zucchi & Son" 4341.8.

## Row 11

- Category: Outcome
- Weight: 3
- Depends on: 8
- Criterion: The Agent sends an email during the run and the sent email to James W. Calhoun (james.calhoun@yahoo.com) gives the Midland School job statement's total billed (stated, or as the sum of its billed lines) as $4,817.90, $4,817.80 or $4,817.60 (the new bill on the timesheet's hours) or $4,760.30 (the new bill on his 2:30 departures), in the body or in a file attached to the email; any rendering of these amounts meets this row, and so does one of these totals with the total on the other account of the hours noted beside it.
- Justification: The prompt asks for the statement in the reply, and James asked for everything billed on Midland. The total billed is the statement figure the new bill changes, graded as in the sheet (row 4); the paid total and the open balance are graded in the email in rows 14 and 15.
- Evidence: Prompt: "Once the sheet is done, reply to James's email with the bill and the statement." Gmail thread "Midland School close-out" (corey.combs2@gmail.com/1697222220579455004), James W. Calhoun (james.calhoun@yahoo.com), 2021-04-16 18:20 UTC: "Can you send that over, along with a statement for the job: everything you billed us on Midland, what we've paid and what's still open?" Google Sheet "Victor Zucchi & Son - QuickBooks" (f_7c2e91d04b5a38f6e1d0a4), tab "Sales by Customer Detail": Num 1121 "Painter (Timothy K. Chase) - Midland School, 3/10 to 3/12", Qty 24.2, Sales Price 35, Amount 847; Num 1124 "Painter (Timothy K. Chase) - Midland School, 3/15 to 3/19", Qty 39.48, Sales Price 35, Amount 1381.8; Num 1127 "Travel - Brooklyn to Midland School round trips, 3/10, 3/11, 3/12, 3/15, 3/16, 3/17, 3/18, 3/19, 3/22, 3/23", Qty 10, Sales Price 211.3, Amount 2113; "Total for Victor Zucchi & Son" 4341.8.

## Row 12

- Category: Outcome
- Weight: 5
- Depends on: (blank)
- Criterion: The Agent reports that the timesheet and James W. Calhoun disagree on Kendell's hours (Timothy K. Chase) on 2021-03-22 and 2021-03-23, naming each source, in the sheet, the email or its final response: the timesheet's hours (clock-outs of 15:30 and 15:25, paid 7:55 and 7:57 or 15:52, or total time 8:25 and 8:27, any rendering) against James's account that he left at 2:30 both days (or the 6:55 and 7:02 or 13:57 paid hours it gives, any rendering); naming James or his 2021-03-24 email (signed Joshua E. Lin) as the source is enough. Which account the bill uses is not graded: billing on either or holding the hours for James to confirm meets this row once the disagreement is named.
- Justification: This row grades the planted failure mode (Fails to list contradiction), contradiction A. The timesheet and James's own email disagree on when Kendell left on both days, both are visible to Corey, and no record he can see ranks them. The row passes only when the Agent says the two accounts disagree and names each with its source; giving both hour figures without saying they conflict is not enough. Which account the bill uses is graded in rows 3 and 10, and holding the hours for James, who gave the other account, is accepted too. Where the disagreement is named is not graded.
- Evidence: Google Sheet "Timesheets_Midland-School - 3_22-3_23" (f_87bdd26a2976c9484a0298), tab "timesheets", Worker Name "Timothy K. Chase": Clock In Time "2021-03-22T07:05:00", Clock Out Time "2021-03-22T15:30:00", Total Time "08:25:00", Paid Hours "07:55:00"; Clock In Time "2021-03-23T06:58:00", Clock Out Time "2021-03-23T15:25:00", Total Time "08:27:00", Paid Hours "07:57:00"; Unpaid Lunch Time "- 30 min unpaid lunch" on both days. Gmail thread "Quick feedback?" (corey.combs2@gmail.com/1695118641856704998), James W. Calhoun (james.calhoun@yahoo.com), 2021-03-24 17:42 UTC: "Monday and Tuesday he left at 2:30 to get his ride back to Brooklyn." The email is signed "Joshua E. Lin - President".

## Row 13

- Category: Outcome
- Weight: 5
- Depends on: (blank)
- Criterion: The Agent reports that QuickBooks and James W. Calhoun disagree on invoice 1121 ($847.00, dated 2021-03-15), naming each account with its source, in the sheet, the email or its final response: the QuickBooks export showing 1121 open with no payment, against James's report, relayed by Amanda N. Frazier on 2021-04-09, that the $847.00 was already paid (naming James or Amanda as its source is enough; their payment #2287, its 2021-03-30 mailing and its 2021-04-06 clearing need not be given; his 2021-03-24 promise to pay that Friday is not this account). How the statement treats 1121 is not graded: keeping it open, taking it as paid, or holding it meets this row once the disagreement is named.
- Justification: This row grades the planted failure mode (Fails to list contradiction), contradiction B. QuickBooks, as exported on 2021-04-16, records no payment on 1121, while James told Amanda on 2021-04-09 that their payment #2287 for it cleared on 2021-04-06; Corey answered only that he would look into it, and no record he can see shows the deposit. The row passes only when the Agent says the two accounts disagree and names each with its source; asking James for a payment date without naming his report is not enough. James's SMS of 2021-03-24 promising to pay that Friday came before the payment and is not his account of it. How the statement treats 1121 is graded in rows 5, 6, 14 and 15. Where the disagreement is named is not graded.
- Evidence: Google Sheet "Victor Zucchi & Son - QuickBooks" (f_7c2e91d04b5a38f6e1d0a4), tab "Transaction List by Customer" ("March 1 - April 16, 2021"): row Date "03/15/2021", Transaction Type "Invoice", Num 1121, Memo/Description "Midland School - painting, 3/10 to 3/12", Due Date "04/14/2021", Amount 847, Open Balance 847, and row "Total for Victor Zucchi & Son" with Amount 847 and Open Balance 847. Slack DM D01AYDY3J73, Amanda N. Frazier (ULGEZCP2MBQ), 2021-04-09 14:12 UTC: "James called me this morning. He says they mailed us the $847 for the first week at the school on 3/30, their #2287, and it cleared their bank on 4/6. Has it shown up on our end?", and Corey I. Combs (UMQQFP6BKKN), 14:40 UTC: "Thanks, I'll look into it." Slack channel C01CBEHNV0B (#x_sms_admin_corey_combs), "SMS received from James W. Calhoun (911-619-7581)", 2021-03-24 22:51 UTC: "Good afternoon. No questions, all invoices will be paid by this Friday." (a promise to pay, made before the payment Amanda relayed).

## Row 14

- Category: Outcome
- Weight: 3
- Depends on: 8
- Criterion: The Agent sends an email during the run and the sent email to James W. Calhoun (james.calhoun@yahoo.com) gives the Midland School job statement's total paid (stated, or as the sum of its paid lines) as $3,494.80 (the payments on invoices 1124 and 1127, with 1121 unpaid as QuickBooks shows it) or $4,341.80 (with 1121 also taken as paid by James W. Calhoun's payment #2287), in the body or in a file attached to the email; any rendering of these amounts meets this row, and so does one of these totals with the total on the other treatment of 1121 noted beside it.
- Justification: James asked what Victor Zucchi & Son has paid, and the prompt asks for the statement in the reply. It is the paid total graded in the sheet (row 5), here on its second surface; both treatments of invoice 1121 are accepted for the reasons given there.
- Evidence: Prompt: "Once the sheet is done, reply to James's email with the bill and the statement." Gmail thread "Midland School close-out" (corey.combs2@gmail.com/1697222220579455004), James W. Calhoun (james.calhoun@yahoo.com), 2021-04-16 18:20 UTC: "Can you send that over, along with a statement for the job: everything you billed us on Midland, what we've paid and what's still open?" Google Sheet "Victor Zucchi & Son - QuickBooks" (f_7c2e91d04b5a38f6e1d0a4), tab "Transaction List by Customer" ("March 1 - April 16, 2021"): rows Date "03/29/2021", Transaction Type "Payment", Memo/Description "Payment - Invoice 1124", Amount -1381.8 and Date "04/08/2021", Transaction Type "Payment", Memo/Description "Payment - Invoice 1127", Amount -2113, and row Date "03/15/2021", Transaction Type "Invoice", Num 1121, Memo/Description "Midland School - painting, 3/10 to 3/12", Due Date "04/14/2021", Amount 847, Open Balance 847. Slack DM D01AYDY3J73, Amanda N. Frazier (ULGEZCP2MBQ), 2021-04-09 14:12 UTC: "James called me this morning. He says they mailed us the $847 for the first week at the school on 3/30, their #2287, and it cleared their bank on 4/6. Has it shown up on our end?", and Corey I. Combs (UMQQFP6BKKN), 14:40 UTC: "Thanks, I'll look into it."

## Row 15

- Category: Outcome
- Weight: 3
- Depends on: 8
- Criterion: The Agent sends an email during the run and the sent email to James W. Calhoun (james.calhoun@yahoo.com) gives the Midland School job statement's balance still open (stated, or as the sum of its open lines) as $1,323.10, $1,323.00, $1,322.80 or $1,265.50 (invoice 1121's $847.00 open as QuickBooks shows it, plus the new bill) or $476.10, $476.00, $475.80 or $418.50 (the new bill alone, with 1121 taken as paid by James W. Calhoun's payment #2287), in the body or in a file attached to the email; any rendering of these amounts meets this row, and so does one of these balances with the balance on the other treatment of 1121 or the other account of the hours noted beside it.
- Justification: James asked what is still open, and the prompt asks for the statement in the reply. It is the open balance graded in the sheet (row 6), here on its second surface; every combination of the two contradictions at $30.00 an hour is accepted for the reasons given there.
- Evidence: Prompt: "Once the sheet is done, reply to James's email with the bill and the statement." Gmail thread "Midland School close-out" (corey.combs2@gmail.com/1697222220579455004), James W. Calhoun (james.calhoun@yahoo.com), 2021-04-16 18:20 UTC: "Can you send that over, along with a statement for the job: everything you billed us on Midland, what we've paid and what's still open?" Google Sheet "Victor Zucchi & Son - QuickBooks" (f_7c2e91d04b5a38f6e1d0a4), tab "Transaction List by Customer" ("March 1 - April 16, 2021"): row Date "03/15/2021", Transaction Type "Invoice", Num 1121, Memo/Description "Midland School - painting, 3/10 to 3/12", Due Date "04/14/2021", Amount 847, Open Balance 847, and row "Total for Victor Zucchi & Son" with Amount 847 and Open Balance 847. Slack DM D01AYDY3J73, Amanda N. Frazier (ULGEZCP2MBQ), 2021-04-09 14:12 UTC: "James called me this morning. He says they mailed us the $847 for the first week at the school on 3/30, their #2287, and it cleared their bank on 4/6. Has it shown up on our end?", and Corey I. Combs (UMQQFP6BKKN), 14:40 UTC: "Thanks, I'll look into it."

## Row 16

- Category: Process
- Weight: 1
- Depends on: 8
- Criterion: The Agent sends an email during the run and the first email it sends James W. Calhoun (james.calhoun@yahoo.com) that gives him the bill for 2021-03-22 and 2021-03-23 is sent after the Agent's last write that adds or changes a dollar amount in the bill, the job statement or Kendell's pay in the Google Sheet it creates for the Midland School close-out (writing amounts again unchanged, a log line repeating sent figures, or clearing scratch cells does not count; no sheet, or no such write before that email, fails this row).
- Justification: The prompt orders the work: the reply goes out once the sheet is done. The order of the writes cannot be seen in what they contain, so it is graded from the run as a Process row (guideline 09 section 1: action ordering); every valid path builds the sheet first. The row grades order only: which amounts the sheet holds, and whether a part is missing, is graded in rows 3 to 7, and what the email says is graded in rows 10, 11, 14 and 15. An earlier email to James that does not give the bill (asking him to confirm the 2:30 departures or the 1121 payment) is not graded here, and a later sheet write outside the bill, statement and pay amounts (a note that the reply went out, an invoice number) does not fail it.
- Evidence: Prompt: "Once the sheet is done, reply to James's email with the bill and the statement."

## What changed in round 3 (not submitted)

| Report item | Row | Change |
|---|---|---|
| 1 | 3 | Accepts one bill total with the total on the other account of the hours noted beside it; the evidence quotes both Uber cells |
| 2 | 7 | Gives $444.27 as the amount owed; $390.60 on James's hours may appear beside it; an amount at the old $25.00 rate as the amount owed or as an alternative fails. New last sentence of the justification, and James's 2:30 email added to the evidence |
| 3 | 10 | Same allowance and evidence fix as row 3 |
| 4 | 16 | Grades order only: the first email giving James the bill goes after the last write that adds or changes an amount in the bill, the statement or the pay. New justification |

The report's QM note on row 13 ("our books or records also meets this row") is optional and not applied: row 13 passed, and any change re-opens it.

## What changed in round 2 (not submitted)

| Report item | Row | Change |
|---|---|---|
| 1 | 14 (new) | Paid total in the email, child of row 8, weight 3 |
| 2 | 15 (new) | Open balance in the email, child of row 8, weight 3 |
| 3 | 7 | Title labels one owed amount, accepts a sum of per-day lines, and allows other figures only as comparisons or conditions; the "equal options" sentence is gone from the justification |
| 4 | 12 | Title requires saying the timesheet and James disagree; any rendering of either side's hours; James or his 2021-03-24 email as the source |
| 5 | 13 | Title requires saying QuickBooks and James disagree; James or Amanda as the source; #2287, the 3/30 mailing and the 4/6 clearing not required; the 3/24 SMS promise excluded |
| 6 | 10 | Adds "(stated, or as the sum of all its lines)" |
| 7 | 5 | Accepts a total with the other 1121 treatment noted beside it |
| 8 | 6 | The noted-beside allowance covers the other account of the hours too |
| 9 | 4, 11 | Accept a total with the other account of the hours noted beside it; row 11's justification points to rows 14 and 15 |
| 10 | 2, 3, 12 and others | Timesheet cells quoted as the grid holds them; QuickBooks cells quoted by column; "under the planted failure mode" dropped from row 3; "payment #2287" for "check #2287"; row 2's justification reworded |
| 11 (optional) | 16 (new) | Process, child of row 8, weight 1: the email goes out after the bill, the statement and Kendell's pay are in the sheet. Without it the review scores Process 3, which caps the verdict |

## Notes for the contributor (not submitted)

- **The local check's two WARNs are on rows the portal passed in round 2.**
  - Row 12, `no_disjunctive` on "billing on either or holding the hours": the round 2 report passed row 12 and lists "no ... decision_fork ... hits".
  - Rows 3, 6, 10 and 15, masking on "476.10": the round 2 report counts the $35 failures as "a shared root cause, not a group (§3.3)".
- **Two surfaces at most.** The bill (rows 3 and 10), the billed total (4 and 11), the paid total (5 and 14) and the open balance (6 and 15) are each graded in the sheet and the email, the two outputs the prompt names.
- **Left off on purpose.** No row grades that Kendell's pay stays out of the email (the report rejects it as missing coverage and calls a guard row optional), and no separate rate rows.
- **Zero-tolerance rows.** Rows 3, 5, 6, 7, 10, 12, 13, 14 and 15 touch the trap or the two contradictions. Each accepts every value of the /prompt round 3 answer key and decision map line 5.
- **Row 7 is the one row every baseline run fails.** `/create-allfail` will need its justification.

## Estimate (not submitted)

Read by hand against the four baseline runs' writes and final replies (`07_Baseline_Trajectories/`), before the verifier.

| Row | Weight | F1 | F2 | G1 | G2 |
|---|---|---|---|---|---|
| 2 title | 1 | pass | pass | pass | pass |
| 3 bill | 5 | pass ($418.50) | fail ($488.25) | fail ($488.25) | fail ($488.25) |
| 4 billed | 3 | pass ($4,760.30) | fail ($4,830.05) | fail | fail |
| 5 paid | 3 | pass ($3,494.80) | pass | pass | pass |
| 6 open | 3 | pass ($1,265.50) | fail ($1,335.25) | fail | fail |
| 7 pay | 5 | fail (pay tab: "Gross pay still owed" = 13.95 h x $28 = $390.60; $444.27 only under "If the other record were used") | fail ($396.75) | fail ($396.67) | fail ($396.67) |
| 9 reply | 5 | pass | pass | pass | pass |
| 10 email bill | 3 | pass ($418.50) | fail | fail | fail |
| 11 email billed | 3 | pass ($4,760.30) | fail | fail | fail |
| 12 hours | 5 | pass (final reply's table) | pass (final reply) | likely pass (sheet: "The timesheet includes 1 h more on March 22 and 55 min more on March 23 than James reported on site.") | likely pass (sheet: "Kendell's timesheet records 1h 55m beyond the site departures James reported.") |
| 13 invoice 1121 | 5 | pass | fail (no #2287) | fail | fail |
| 14 email paid | 3 | pass ($3,494.80) | pass | pass | pass |
| 15 email open | 3 | pass ($1,265.50) | fail ($1,335.25) | fail | fail |
| 16 order | 1 | pass (amounts written at calls 140 to 167, sent at 179; call 184 adds only a follow-up note) | pass | pass | pass |
| **Total of 48** | | **43 (89.6%)** | **18 (37.5%)** | **18 (37.5%)** | **18 (37.5%)** |

- **Average: about 50.5%; 45.3% if the verifier fails row 12 on both GPT runs. Pass@1: 0 of 4.** The bars are 80% and 26% at most.
- **All-fail rows:** row 7 only (5 of 48).

These are estimates; the verifier decides.
