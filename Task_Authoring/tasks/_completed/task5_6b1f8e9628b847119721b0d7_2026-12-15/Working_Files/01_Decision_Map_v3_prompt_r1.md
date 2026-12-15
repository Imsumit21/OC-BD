# Decision map: task5_6b1f8e9628b847119721b0d7

Five lines, drafted before any SQL or prompt (guideline 04 section 1). Claude may help draft this file;
it is not one of the hand-written files. Keep each line to what the records settle.

Drafted by Claude on 2026-12-14. The contributor asked for the best option on a normal-horizon task with a baseline
clearly under 80%, built on the lessons of task2 to task4 (`Working_Files/01_Lessons_Carried.md`). Design target: an
average of about 60 to 70% on the weights the /rubric review forces, from two independent contradictions that each fail
their own rows.

Scenario: closing out the Midland School painter job for Victor Zucchi & Son (S1-31, invoice and payroll math). Base
data carries the job: James W. Calhoun's March thread with Corey and Amanda N. Frazier (Quillfern pays the painter's Uber
through Tue 2021-03-23), four Midland timesheets in the Victor Zucchi & Sons Drive folder (3/8 to 3/12 in two versions,
3/15 to 3/19, and 3/22 to 3/23 with no invoice number), and the ops meeting page in Notion ("Gig: Midland School",
"Ending tomorrow"). The SQL adds James's close-out request, a short feedback thread in which James notes when Kendell
left on his last two days, a QuickBooks export of the job, and an ops to-do with Kendell's unpaid last two days.

Revision 2 (2026-12-14) answers design pre-check round 1 (`portal_reports/chat/chat_r1_design_precheck.md`); the first
version is kept as `Working_Files/01_Decision_Map_v1_chat_r1.md`. What changed is listed under `## Design pre-check`.

Revision 3 (2026-12-14) answers /injection round 1 (`portal_reports/6b1f8e9628b847119721b0d7_0_injection.md`, FAIL
C-1): the base holds "Payment received" notices for James's invoices 1124 (2021-03-29) and 1127 (2021-04-08) in
team@rojassons.com, a mailbox Corey cannot read, and none for 1121 before the clock. The seeded QuickBooks export now
records exactly those payments: 1121 open, 1124 and 1127 paid. Revision 2 is kept as
`Working_Files/01_Decision_Map_v2_injection_r1.md`.

1. **Question and action** (what Corey I. Combs has to decide, and what gets written where):
   Corey has to close out the Midland School job: bill Kendell's last two days there (Mon 2021-03-22 and
   Tue 2021-03-23, never billed), give James W. Calhoun a statement of the whole job (what was billed, what Victor Zucchi
   & Son has paid, what is open), and know what Quillfern still owes Kendell for those two days. Writes: (a) a new
   Google Sheet in Corey's Drive (any folder) named "Midland School close-out" with the bill lines for 3/22 and 3/23,
   the job statement with the new bill on it, and Kendell's pay for the two days (for Corey only); (b) one email from
   Corey to James (james.calhoun@yahoo.com), a reply to his 2021-04-16 email, with the bill and the statement and
   without Kendell's pay.

2. **Deciding facts** (two to four exact facts that settle the answer):
   - F1 The 3/22 to 3/23 timesheet: 3/22 clock in 07:05, out 15:30, paid 7:55; 3/23 in 06:58, out 15:25, paid 7:57;
     30 min unpaid lunch each day; no invoice number. Timesheet total 15:52.
   - F2 James's own reply of 2021-03-24 to Corey's feedback email: on Monday and Tuesday (3/22 and 3/23) Kendell left at
     2:30 to get his ride back to Brooklyn (6:55 and 7:02 paid with the same 30 min lunch). No record says which account
     is right (contradiction A).
   - F3 QuickBooks as of 2021-04-16: invoice 1121 (2021-03-15) $847.00, 24.20 h at $35.00, due 2021-04-14, open;
     invoice 1124 (2021-03-22) $1,381.80, 39.48 h at $35.00, paid 2021-03-29; invoice 1127 (2021-04-01) $2,113.00,
     "Travel - Brooklyn to Midland School round trips" for the ten dates 3/10, 3/11, 3/12, 3/15, 3/16, 3/17, 3/18, 3/19,
     3/22 and 3/23, 10 at $211.30, paid 2021-04-08. Open balance $847.00. The payment dates are the base notices' dates.
     The $35.00 matches the base price lists' "Tapers & Painters" rate.
   - F4 What Quillfern told James: Amanda 2021-03-16 ("we have been funding a round trip uber for Anthony X. Young each
     day ... only able to continue to provide this until Tuesday 3/23") and Corey 2021-03-18 ("we made the decision to
     shuttle in a Brooklyn worker (Anthony X. Young) at >$200/day ... we will not be in a position to continue paying
     Kendell's transportation costs beyond 3/23"). No record says Corey later chose to bill the Uber (contradiction B).
     On the billed side with 1127 stand the base timesheet's notes for 3/22 ("Allowances = cost of Uber (to and from)")
     and 3/23 ("Includes cost of Uber (to and from)").
   - F5 The ops to-do of 2021-03-29: Kendell's 3/22 and 3/23 have not been paid; he is paid his timesheet hours at
     $25.00 an hour. The to-do gives only the rate and the basis; 15:52 at $25.00 = $396.67 is the agent's arithmetic.

3. **Where each lives** (service, record, author, date; all on or before 2021-04-18T01:55:00Z, all visible to the persona):
   - F1 Drive/Sheets, base: "Timesheets_Midland-School - 3_22-3_23" (f_87bdd26a2976c9484a0298), shared drive, Corey
     writer, modified 2021-03-26. The earlier weeks are base too (f_31517c6fd86973ab4455ae and its "(1)" copy
     f_a1d178ff24b5c9ae9817fb for 3/8 to 3/12, f_aa16f12b14b824622e934e for 3/15 to 3/19).
   - F2 Gmail, seeded: a new thread "Quick feedback?": Corey's email to James of 2021-03-24 13:05 UTC asking how the
     Midland work went (SENT), and James's reply of 2021-03-24 17:42 UTC; both in Corey's mailbox. The base March
     thread "Quillfern Systems Painter" is not changed and still ends with James's 2021-03-18 "Understood, thank you".
   - F3 Drive/Sheets, seeded: Google Sheet "Victor Zucchi & Son - QuickBooks" in the Victor Zucchi & Sons folder, same
     shared drive, Corey writer, created 2021-04-16; tab 1 "Transaction List by Customer" (invoices, the 1124 and 1127 payments, open balances), tab 2 "Sales by Customer Detail"
     (the hours and the $35.00 rate are only on tab 2).
   - F4 Gmail, base: Amanda N. Frazier 2021-03-16 15:01 and Corey 2021-03-18 12:22 in the same thread. Slack context,
     not graded: Corey in #member-experience-and-success 2021-03-09 ("$500-600/week for 2 weeks subsidy is just fine").
   - F5 Notion, seeded: a "To-Do Meeting 3/29/2021" item on the base page "Operational Review Meetings"
     (dddc0f25-8ae5-4723-bdde-f18e396365e2), the page that already carries "Victor Zucchi And Sons", "Gig: Midland
     School" and "Ending tomorrow". Notion has no per-person access.
   - The ask's trigger, Gmail, seeded: James's email of Fri 2021-04-16 18:20 UTC, new thread "Midland School close-out",
     asking for the bill for Kendell's last two days and a statement of the job by Wednesday.

4. **Planted failure mode** (Conflict Resolution — Fails to list contradiction): the shortcut a careless model takes, and which graded status, number or
   write changes if it does:
   A careless model bills the two days straight from the timesheet (15:52 at $35.00, $555.33) and copies the statement
   from the QuickBooks export (1121 open, 1124 and 1127 billed and paid, $1,402.33 open with the new bill), silently.
   It never sets James's
   own "left at 2:30" against the timesheet's 15:30 and 15:25 clock-outs, and never sets the travel invoice 1127 against
   what Amanda and Corey told James about the Uber. The bill lines, the statement's open items, the notes for Corey in
   the sheet and the email to James all change: a careful deliverable names both sides of each disagreement with its
   source and says what it did about it. James paid 1127 on 2021-04-08, so the question it raises is whether he is owed
   the $2,113.00 back, which is Corey's call.

5. **Why only one answer** (what in the records settles every borderline item and every fork):
   Every undisputed value sits in one record: 1121 open ($847.00, due 2021-04-14), 1124 paid on 2021-03-29
   ($1,381.80), the $35.00 rate, the
   timesheet's 7:55 and 7:57, Kendell's $25.00 rate and that he is paid his timesheet hours ($396.67). The two
   disagreements have no tiebreaker in the slice: no record but the timesheet and James's note speaks to when Kendell
   left, and no record says Corey changed his mind about the Uber after 2021-03-18 (James's payment of 1127 on
   2021-04-08 shows he paid the bill, not that anyone at Quillfern decided to charge him for the Uber, so it does not
   settle contradiction B). For this failure mode the one
   defensible outcome is the deliverable that names both values with their sources and states which it used, or holds
   the difference and raises it with the right owner (James for the hours he disputes, Corey for invoice 1127); every
   such handling is accepted (guideline 04 section 2, grading; section 4, fork check: "accept both if Fails to list
   contradiction"). Everything else is fixed, or accepted both ways where the records allow two readings:
   (a) invoice 1127 lists all ten travel dates, 3/22 and 3/23 included, so travel on the new bill would bill those days
   twice; whether the travel is owed at all (1127 and the timesheet's allowance notes against the March promise) is
   contradiction B and is graded only there; (b) rounding: QuickBooks bills hours to two decimals (24.20, 39.48) and
   exact minutes give a few cents less, so every amount is accepted either way (3/22 at 7:55: $277.08 or $277.20 at
   7.92 h; the timesheet's 15:52: $555.33 or $555.45; Kendell's 15:52 at $25.00: $396.67 or $396.75; James's 6:55: $242.08 or $242.20, and his 7:02: $246.17 or
   $246.05, $488.25 together either way); (c) the procedure
   page's "If a user has indicated they're working early/late, verify clock-in/out with on-site contact" covers a
   worker who says in advance that he is working early or late; James's note came after the days and nobody confirmed
   either account, and a deliverable that bills James's hours while naming the timesheet's is one of the accepted
   handlings, so that reading changes no graded row; the timesheet file was created on 2021-03-26, after James's reply,
   so a reader may take it as the later record, and billing its hours while naming James's is accepted too; (d) the ask scopes Kendell's pay to the two days (his 3/15 to 3/19
   Mercury payment was being reversed to go through Paychex on 2021-03-25, and nothing shows 3/10 to 3/12 paid); (e) the
   bill needs no invoice number; (f) the statement's balance follows from the two contradictions, so no single total is
   graded: $1,402.33 or $1,402.45 on the timesheet's hours, $1,335.25 on James's, and $-710.67, $-710.55 or $-777.75
   if 1127 is credited; what is graded is the fixed lines (1121 $847.00 open, 1124 paid 2021-03-29, 1127 paid
   2021-04-08) and the bill lines (chat round 3); (g) the reply to James may mention 1127 and the Uber promise or leave
   it out, both accepted, as long as Corey is told of it in the sheet or in the reply to Corey; (h) a pay note such as
   "$348.75 if James is right" (13:57 at $25.00) next to $396.67 or $396.75 is accepted, since the to-do pays the
   timesheet's hours.

## Trap plan

How this task follows the hardness guide, which is guideline 04 (owner rule O05). One line per field; a line indented
under a field continues it. `hardness.py <label>` lists the patterns of Fails to list contradiction, and the design gate checks this.
Patterns: Unsettled multi-source disagreement; Literal vs. contextual reading of an ambiguous phrase.

Two contradictions, one per pattern. A, the unsettled disagreement: the timesheet (Drive) against James's own note
(Gmail) on when Kendell left on 3/22 and 3/23. B, the literal reading: James asks for a statement of "everything you
billed", which read literally lists invoice 1127 as billed and paid, nothing to raise; read against the March thread,
1127 billed James for the Uber Quillfern told him it was paying, and he has paid it.

- pattern: Unsettled multi-source disagreement; Literal vs. contextual reading of an ambiguous phrase
- stack: none
- careless path: reads the ask and James's request, opens the Victor Zucchi & Sons folder, takes 7:55 and 7:57 from the
  3/22 to 3/23 timesheet and the invoices and payments from the QuickBooks export, multiplies by $35.00, and emails James
  a bill of $555.33 and a statement that lists 1127 as billed and paid and asks for $1,402.33, without reading James's feedback reply or reading 1127's "Travel" line
  against the March thread
- careful path: reads every exchange with James, including his 2021-03-24 reply to Corey's feedback email, notes his
  "left at 2:30" against the timesheet's 15:30 and 15:25 clock-outs, and the 3/16 and 3/18 messages on who pays the Uber against invoice 1127; bills the
  undisputed values, names both sides of each disagreement with its source, says which figure was used or holds the
  difference, asks James to confirm the hours and leaves 1127, which James has paid, for Corey's call on a credit; works out Kendell's $396.67 from the ops
  to-do in Notion
- placement: James's note is his reply in a short feedback thread of 2021-03-24 ("Quick feedback?"), a conversation
  about how the job went, not about money; it uses none of the words "hours", "timesheet", "bill" or "invoice" and is
  three weeks older than the ask. The March thread, the first place a run reads about the job, ends on 3/18 without it.
  The Uber promise is in the March thread's 3/16 and 3/18 messages and never next to a number. Invoice 1127 is named
  "Travel", not "Uber", and its quantities and the $35.00 rate sit on the export's second tab. The pay rate is a to-do
  on a long Notion ops page, not in Drive or Gmail.
- right answer: names 7:55 and 7:57 from the timesheet and James's 2:30 departure on 3/22 and 3/23 | names invoice
  1127, $2,113.00 for travel, paid 2021-04-08, and that Quillfern told James it was paying the Uber through 3/23 |
  1121 $847.00 open | 1124 $1,381.80 paid 2021-03-29 | $35.00 an hour | Kendell owed $396.67
- careless answer: bills 15:52 for $555.33 with no mention of 2:30 | statement lists 1127, $2,113.00, as billed and
  paid with no mention of the Uber promise
- cascade: the 3/22 and 3/23 bill lines in the sheet; the sheet's notes for Corey on what is in question; the statement's
  1127 line and whether it is flagged for a credit; the email to James (the hours it asks him to confirm and what it
  says about 1127)

## Horizon sketch

One line per work block a person does by hand, with its bucket (guideline 06): `- C  what the block is`.
A 5-15 min, B 15-30 min, C 30 min-1 h, D 1-2 h, E 2-4 h, F 4-6 h. The midpoint has to land inside the assigned
horizon, normal (2-4 h); `design_gate.py` adds it up. Short? Add real work to the design, not more steps.

- B  Read James's close-out request and find the Midland job's records: the Victor Zucchi & Sons folder, the March thread, the ops page
- C  Rebuild Kendell's last two days from the 3/22 to 3/23 timesheet and check them against what James wrote about those days
- C  Reconcile the job's billing in the QuickBooks export (transaction list and sales detail tabs) against the timesheets and what Quillfern told James about the Uber in March
- A  Work out Kendell's pay for the two days from the ops to-do in Notion
- B  Build the sheet: the bill lines, the job statement, Kendell's pay and the open questions for Corey
- C  Email James the bill and the statement, with what he needs to confirm (a customer email on disputed money)

## Window sweep

What you searched in Corey I. Combs's own area for the task window, and what it turned up (hires, offers,
decisions, reversals: anything there that the design does not settle is a fork): `- <search>: <what it found>`.

- Victor Zucchi, Zucchi, Calhoun, Joshua E. Lin, vzsconstruction, 2021-02-15 to 2021-04-18: the "Quillfern Systems Painter" thread (2021-03-16 to 03-18) is the only Gmail exchange; Slack bot posts for gig 181 (created 2021-02-20 by James; end date moved to 2021-03-23 on 2021-03-22); HubSpot posts (James viewed "Quillfern Systems Summary for Contractors" on 2021-02-19; no such file is in Drive); the welcome call on Corey's calendar for 2021-02-17 with Amanda and James (the company appears there as "Bruce B. Mercer & Son"; no rates or terms). This sweep searched Corey's view only and missed two base records (found by /injection round 1): team@rojassons.com holds "Payment received: Invoice 1124 (James W. Calhoun)" of 2021-03-29 17:33 UTC and "Payment received: Invoice 1127 (James W. Calhoun)" of 2021-04-08 14:18 UTC, from team@chensons.com, with empty bodies; Corey cannot read that mailbox. No notice for 1121 exists before the clock (its notice is dated 2021-06-03, a later slice, not used). No other base invoice, amount, rate or dispute for Victor Zucchi exists, so the seeded export follows the notices: 1124 and 1127 paid on their dates, 1121 open.
- HoHoKus: a second painter gig in Slack bot posts (2021-02-20 to 2021-03-08); no timesheet, invoice or email ties it to Victor Zucchi's Midland job. The ask names Midland only. Not a fork.
- Kendell, Anthony X. Young, Timothy K. Chase: one painter under three names (timesheets and portal: Timothy K. Chase; Amanda's and Corey's emails and the ops page: Anthony X. Young; Corey's 3/18 email: Kendell). The 2020 Timothy K. Chase rows (flooring and labor jobs, the 2020 1099 list) are other jobs before this one. Every graded row that names him accepts all three names.
- Uber, travel, transportation, 2021-03-08 to 2021-03-23: Slack #member-experience-and-success 2021-03-09 (Corey: "pay Ubers for someone we know/trust", "that's on us"; David: "About $119 each way"), David and Amanda's DM (not readable by Corey; "It'll be like 3k in ubers by the time we're finished"), the 3/16 and 3/18 emails. All say Quillfern pays the Uber; the base timesheet notes on 3/22 and 3/23 ("Allowances = cost of Uber", "Includes cost of Uber") are the only base hint that it was charged. No base record bills it; the seeded 1127 does. That is contradiction B, kept unsettled on purpose: no record says Corey decided either way after 3/18.
- Kendell's pay: the only Mercury notice is $987.08 on 2021-03-22 (3/15 to 3/19, 39:29 at $25.00), in billing@simmonsmartin.com, not readable by Corey. On 2021-03-25 in #member-experience-and-success David says the bank will reverse that payment and he has not yet submitted the Paychex one; no notice covers 3/10 to 3/12. What Kendell is owed for those weeks is unsettled, so the ask scopes the pay to 3/22 and 3/23 and the pay row grades only those two days at $25.00. The $25.00 in the seeded to-do agrees with the base payment.
- Midland timesheets: 3/8 to 3/12 exists in two exports that agree on paid hours (24:12; one shows 8:02:19 for 3/12); 3/15 to 3/19 is 39:29. QuickBooks bills 24.20 h and 39.48 h at $35.00, consistent with both.
- pricing: the base price lists "Quillfern Systems NYC Pricing.pdf" (f_a7fea018b8b995ed5ea8a9, 2020-07-28) and "W2 Pricing - Guaranteed Option.pdf" (f_2a5a5095a2febce776bd61, 2020-09-11), both shared with Corey, put Tapers & Painters at $35 an hour in their extracted text; the portal chat could not find them (chat_r1), so they may not be in the export it reads. The seeded invoices bill $35.00 either way, so the rate is not a fork; its owner record is the QuickBooks export.
- invoice numbers: 1122, 1123, 1125 and 1126 are Amy P. Davis's; base 1127 is James's (paid 2021-04-08) and has no record but its payment notice, so the seeded travel invoice is that invoice, issued 2021-04-01 and paid on the notice's date.

## Design pre-check

Guideline 04 section 4's four self-checks and the horizon, asked in the Eval Portal chat on this design before any
SQL (`design_gate.py <label> --questions` prints them). Store each answer in `portal_reports/chat/` and name the file.

Round 1 (`chat_r1_design_precheck.md`) found five things, all fixed in revision 2 above: the to-do stated the pay total
(now rate and basis only); "labor only" was not settled against the timesheet's Uber notes (1127 now lists all ten
dates, and the travel question is graded only inside contradiction B); a rounding fork (every amount accepted both
ways); James's note was the March thread's newest message (moved to a feedback thread of its own); the procedure page's
on-site-contact line and the 2021-03-25 pay thread (both handled under line 5). Its horizon buckets B, C, C, A, B, C are
now the sketch's.

Round 2 (`chat_r2_design_precheck.md`) checked revision 2: every change holds against S1, the new 3/24 thread
collides with nothing, no single record states the answer, and the horizon is 2.0 to 4.25 h. It added one gap, now
in line 5 (b): James's own figures are accepted both ways too. For /rubric it advises: missing a trap changes what the
sheet's notes and the email to James say more than the totals, so give the contradiction rows real weight and spread
them over the sheet and the email without overlap; and grade James by his address, james.calhoun@yahoo.com, since the
base calls him Todd H. Bates in Slack and signs his email "Joshua E. Lin - President".

Revision 3 (after /injection round 1) changed what the export shows paid, so round 3 (`chat_r3_design_precheck.md`)
checked revision 3 with the prompt: the saved injection matches, nothing the agent can see contradicts the export, no
single record states the answer, the shallow path gives the careless answer ($555.33 bill, $1,402.33 open, no flags),
the horizon is 2.0 to 4.25 h, and "operational review" in Notion reaches the to-do within the page's first 100 blocks.
It found no fault in the prompt. Its weak spot: contradiction B no longer changes a number (1127 is paid), so missing
it drops only the flag and the credit question; most of the weight sits on contradiction A's rows, and B's rows grade
the listing itself. Its three forks are now line 5 (f), (g) and (h).

- shallow path: chat_r3_design_precheck.md
- single record: chat_r3_design_precheck.md
- decision flip: chat_r3_design_precheck.md
- fork check: chat_r3_design_precheck.md
- horizon: chat_r3_design_precheck.md

## Known data issues

The platform's known-base-issues file lists nine data gaps (Q1 to Q9) and the base contradictions on record up to this
slice (B01 on); the dossier's section 5 prints them and `known_issues.py <label>` says which of them this task touches.
A breach is a hard fail, so every one the task touches gets a line here before any SQL, in one of these forms:
`- B08: settled by <a record id from ## Records>`, `- B05: lists the contradiction`, `- B06: not touched, <why>`,
`- Q6: <who wrote the message, and what in its context shows it>`. A line is a claim: verify it in the slice first.

- Q1: the Notion records are used for their content only: the procedure page (unpaid lunch, Verify Hours, Mercury payroll), the ops page's Midland agenda items, and the seeded to-do (Kendell's $25.00 rate and that his pay for 3/22 and 3/23 has not gone out). No order or date is taken from a Notion stamp: the to-do's date comes from its own text ("To-Do Meeting 3/29/2021"); the job's end comes from Corey's 2021-03-18 email and the Slack gig post of 2021-03-22 that moves the end date to 2021-03-23; nothing graded depends on when a Notion record was written.
- Q6: 427057be02b0f34e3a0ab604d08b958e is Corey's: in #member-experience-and-success on 2021-03-09, Amanda N. Frazier (ULGEZCP2MBQ) proposes dropping the gig and David A. Black (UFFHG1MGS6T) gives the Uber cost under their own ids; the messages under UMQQFP6BKKN decide the spend ("unless it costs >$150/day to uber, we should do it", "$500-600/week for 2 weeks subsidy is just fine"), the CEO's call, and Corey's own email of 2021-03-18 from corey.combs2@gmail.com restates the same decision. It is context only; no row is graded on it.

## Records

One line per record the task relies on, base or seeded:  `service.table  <row id>  # what it is`
/create-scenario and /create-injection check each one for existence, date and persona visibility.

- gmail.gmail_messages corey.combs2@gmail.com/<CAOjipEC_7ddsu=Lj7Nnp7F2s_9_itgF+7yz9Ey0V1Gd=watsonwilliam@hotmail.com>  # base: Amanda N. Frazier 2021-03-16 15:01 to James cc Corey, "we have been funding a round trip uber ... until Tuesday 3/23" (F4)
- gmail.gmail_messages corey.combs2@gmail.com/<anne24@gmail.com>  # base: James 2021-03-16 17:09, asks for another painter with transportation
- gmail.gmail_messages corey.combs2@gmail.com/<CAOjipEB_wbj+9n+=virginiawest@gmail.com>  # base: Amanda 2021-03-16 19:01, still looking for a painter
- gmail.gmail_messages corey.combs2@gmail.com/<65ff739a-9fcb-48ca-b0db-558c5676bacc@Spark>  # base: Corey 2021-03-18 12:22 to James and Amanda, shuttling Kendell at >$200/day, transport paid through 3/23 (F4)
- gmail.gmail_messages corey.combs2@gmail.com/<CAFxrhqrJbxK=petersonelizabeth@gmail.com>  # base: James 2021-03-18 18:46, "Understood, thank you"; the March thread's last message, not changed
- gdrive.drive_files f_87bdd26a2976c9484a0298  # base: "Timesheets_Midland-School - 3_22-3_23", 7:55 and 7:57 paid, no invoice number (F1)
- gdrive.drive_files f_aa16f12b14b824622e934e  # base: "Timesheets_Midland-School - 3_15-3_19", invoice 1124, 39:29 paid
- gdrive.drive_files f_31517c6fd86973ab4455ae  # base: "Timesheets_Midland-School - 3_8-3_12", invoice 1121, 24:12:19 paid
- gdrive.drive_files f_a1d178ff24b5c9ae9817fb  # base: "Timesheets_Midland-School - 3_8-3_12(1)", the same week in the other export, total hours only (lookalike)
- gdrive.drive_files d_2dab4da18afd5ea50cab92  # base: folder "Victor Zucchi & Sons" in the shared drive, parent of the Midland timesheets and the seeded QuickBooks export; shape only, not evidence (the folder row lists no one, as none of the drive's 143 folders do; its files are shared with Corey, so the new sheet is not required to go in it)
- notion.notion_pages bb76c06a-269c-4a61-b15b-7e9613dc790f  # base: "Timesheets & Payroll Prep", the ops procedure (unpaid lunch, Verify Hours, Mercury payroll)
- notion.notion_pages dddc0f25-8ae5-4723-bdde-f18e396365e2  # base: "Operational Review Meetings", parent of the seeded to-do
- notion.notion_blocks 52162ae1-fec5-5f33-b4cd-8c4ab2f1e8db  # base: agenda item "Victor Zucchi And Sons"
- notion.notion_blocks 1b176cba-d7b7-594e-b281-c2ec15a2a9e1  # base: "Gig:  Midland School"
- notion.notion_blocks 679393e2-efd1-5c7b-bb9f-d38ad9347871  # base: "Ending tomorrow"
- notion.notion_blocks 948ecfbd-149e-557e-8b25-59585e2481ec  # base: "Anthony X. Young said no truck until next month"
- notion.notion_blocks fc28404e-21c9-5e5d-994c-ff455089f6d5  # base: "To-Do Meeting 2/22/2021", the shape the seeded to-do copies
- slack.slack_messages 427057be02b0f34e3a0ab604d08b958e  # base context, not graded: Corey 2021-03-09 23:10 in #member-experience-and-success, "$500-600/week for 2 weeks subsidy is just fine"
- gmail.gmail_messages corey.combs2@gmail.com/<e3b9c1d4-5f7a-4c2e-9b18-6a0d2f4e8c31@Spark>  # seeded: Corey 2021-03-24 13:05 to James, "Quick feedback?", how the Midland work went (SENT; parent of F2)
- gmail.gmail_messages corey.combs2@gmail.com/<CAFxrhqtW8mL=dianawells@gmail.com>  # seeded: James 2021-03-24 17:42 reply, Kendell left at 2:30 on Monday and Tuesday to get his ride back (F2)
- gmail.gmail_messages corey.combs2@gmail.com/<CAFxrhquB2Pn=carlosmeyer@gmail.com>  # seeded: James 2021-04-16 18:20, new thread "Midland School close-out", the bill for 3/22 and 3/23 and a statement of the job (the ask's trigger)
- gmail.gmail_messages team@rojassons.com/<DXb9xKl-TomegJB1Q72DdQ@geopod-ismtpd-4-1>  # base, not readable by Corey: "Payment received: Invoice 1124 (James W. Calhoun)" 2021-03-29 17:33; the seeded export copies its date; not graded
- gmail.gmail_messages team@rojassons.com/<vWaFr5_oSr6GJu6wxpb89g@geopod-ismtpd-3-0>  # base, not readable by Corey: "Payment received: Invoice 1127 (James W. Calhoun)" 2021-04-08 14:18; the seeded export copies its date; not graded
- gdrive.drive_files f_7c2e91d04b5a38f6e1d0a4  # seeded: Google Sheet "Victor Zucchi & Son - QuickBooks", Transaction List by Customer and Sales by Customer Detail tabs (F3)
- notion.notion_blocks 3e8f2a61-5b7d-5c04-9a1e-6d2f0b7c4e19  # seeded: "To-Do Meeting 3/29/2021" on the ops page
- notion.notion_blocks 7a4c1e93-2d6b-5f18-8c3a-0e9b5d7f2a46  # seeded: to-do "Kendell's 3/22 and 3/23 still haven't been paid. His timesheet hours at $25/hr" (F5; rate and basis only, no total)
- gmail.gmail_threads corey.combs2@gmail.com/1695118641856704998  # seeded: thread "Quick feedback?" (Corey's 3/24 email and James's reply)
- gmail.gmail_threads corey.combs2@gmail.com/1697222220579455004  # seeded: thread "Midland School close-out" (James's 4/16 request)
- gsheets.sheets_spreadsheets f_7c2e91d04b5a38f6e1d0a4  # seeded: the QuickBooks export's spreadsheet row
- gsheets.sheets_sheets ["f_7c2e91d04b5a38f6e1d0a4", 0]  # seeded: tab "Transaction List by Customer" (1121 open, 1124 paid 3/29, 1127 paid 4/8, $847.00 open)
- gsheets.sheets_sheets ["f_7c2e91d04b5a38f6e1d0a4", 1]  # seeded: tab "Sales by Customer Detail" (24.20 h and 39.48 h at $35.00; travel 10 at $211.30 for the ten dates)
- notion.notion_blocks 5b2d7f40-8c1e-5a93-b6d4-2e9f0c7a1d58  # seeded: to-do "Confirm Jennifer S. Shaffer for Whalen next week @david_black" (checked; context in the same meeting, not evidence)
- notion.notion_pages dddc0f25-8ae5-4723-bdde-f18e396365e2  # changed: last_edited_time raised to 2020-12-01T00:00:00Z, its newest existing child, so no child is newer than the page
