# Decision map: task4_6b19ea8c6d341163ddf8700d

Five lines, drafted before any SQL or prompt (guideline 04 section 1). Claude may help draft this file;
it is not one of the hand-written files. Keep each line to what the records settle.

Drafted by Claude on 2026-12-12 with the contributor, who chose the deposit account wind-down plan and asked for a
baseline clearly under 80%. Lessons carried from task2 and task3 are in `Working_Files/01_Lessons_Carried.md`.
Design target: average weighted reward about 60% on the weights the /rubric review forces.

Revisions 1 to 3 and their portal answers are kept in `Working_Files/01_Decision_Map_v3_prompt_fail_r1.md`. Revision 3
passed /injection round 1 (`portal_reports/6b19ea8c6d341163ddf8700d_0_injection.md`) and failed /prompt round 1, score 2
(`portal_reports/6b19ea8c6d341163ddf8700d_1_prompt.md`): the traps held, but the plan's own values had more than one
defensible state (the email date, the close date, dependent dates, owners, the Linear issue set, open additions, the DM
contents), and Notion decided nothing.

Revision 4 (2026-12-12) settles each of those in the data, as the report advised (guideline 04 section 5):
- the email date: David's reply adds that he sent Zachary the draft email on 2024-04-04 and Thread will have it approved
  by Wednesday 2024-04-10; Corey wants it "wrapped up as fast as we can", so the email goes on Wed 2024-04-10;
- the close date: the earliest the rule allows, 30 days after the email: Fri 2024-05-10;
- the release date: Anthony's reply says "if you sign it off monday i'll push it to prod monday night": Mon 2024-04-08;
- dependent dates: step 2 reads "Until the close date" and step 4 (the Closed check) is gone;
- owners: Corey's new Notion page "Who owns what (from April 8, 2024)" (Corey: investors, partners, anything to customers;
  Michelle: product, sign-off on every release, the Unit dashboard; Anthony: engineering, pushing releases, anything
  through the Unit API), which Corey's ask points to; this gives Notion a deciding fact;
- Linear: Corey asks for one issue, the bulk close, "so anthony has it"; Anthony's reply says the release is tracked on
  ENG-3047, "no need for a new one";
- open additions: "add anything that's missing" is gone from the ask; the two additions come from the records;
- the DM: Corey asks for "the dates plus anything that's changed from david's plan".

Revision 6 (2026-12-13) changes the SQL only, not the design. /injection round 2 failed on Notion stamps
(`portal_reports/6b19ea8c6d341163ddf8700d_0_injection (1).md`, F1). General kept its base last_edited_time of 2024-03-18
under a child page dated 2024-04-05, and the new page was stamped before its own blocks. Every seeded Notion row is now
dated 2024-04-05T00:00:00Z, the base's date-only format, and one UPDATE raises General
(519af91e-6e7b-46ca-8bba-1c60db65d03c) to the same last_edited_time. No stamp is used for order (Q1 below).

Revision 7 (2026-12-13) changes the SQL only, not the design. /prompt round 2 failed on Feasibility K4 alone
(`portal_reports/6b19ea8c6d341163ddf8700d_1_prompt-2.md`): the reviewer could not see a search route to the owners page,
because its provisional schema puts a page's title on the notion_pages row. The live table has no title column, and every
base page keeps its title in notion_property_values, as the seeded page does. The portal chat agreed, but gave the safe
fix: Corey's ask now links the page by id (Notion link, shape of Corey's base link in this DM on 2024-04-04 19:06), so
the agent reaches it without a search. The link names only the page, not an owner, a date or an answer. The trap is unchanged.

Revision 8 (2026-12-13) deepens the trap in the data after the first pre-check pair (`06_PreCheck_Trajectories/`,
2026-12-13): Fable 5.2 and GPT 6.2 Astra both found David's and Anthony's thread replies by keyword search and wrote every
value right (email Wed 2024-04-10, close Fri 2024-05-10, release Mon 2024-04-08), so /hardness would read it as Easy. The
contributor asked for a baseline under 70%. The new trap is the hardness guide's "User's summary/list treated as complete"
with "Conflicting rules left unreconciled": the 24 funded deposit accounts are Vaya borrowers' draw accounts (the memo,
which Fable read at call 73 without acting on it), and Vaya's terms for ending the program, now in the Business Context of
David's base issue PRO-362 (Linear, 2024-03-01, below the 300-character preview), make the earliest close the last
business day of the month after the month Vaya gets written notice. The design pre-check
(`portal_reports/chat/chat_r6_design_precheck.md`) moved the rule's source to the pilot SOW, which section 9(a) of the base
Master Agreement leaves to set its own dates, made it cover every deposit account (sheet row 3 closes "all deposit
accounts"), and tied it to why the ticket exists (Quillfern cannot see which accounts are linked). Notice in April gives Fri 2024-05-31, which overrides
David's "as far as Thread goes the earliest we can close is Friday 5/10". David's reply also says the draft email leaves
the close date blank, so a later close needs no second approval. The prompt and every other seeded record are unchanged.

Revision 9 (2026-12-13) answers /prompt round 4 (`portal_reports/6b19ea8c6d341163ddf8700d_1_prompt (2).md`, FAIL 2,
Cross-Service Coherence, K5 owner check MISSING): a contract term is owned by the executed document, and no Pilot SOW was
in the slice. Following its fix (a), the SQL seeds the executed Pilot SOW as a Google Doc, "Vaya_Quillfern Systems_Pilot
SOW", in the Vendors shared drive's Vaya folder beside the base Master Agreement (effective 2023-10-03, executed through
DocuSign 2023-10-10, shared with Corey as writer and with David and Michelle as readers). Its section 4 holds the rule:
written notification to Vaya before any Linked Account closes, whatever the reason, and no close before the last business
day of the calendar month after the month Quillfern sends it; section 5 keeps section 4 alive while any credit is
outstanding, so ending the pilot is no way round it. PRO-362 now names the SOW and its section 4 and no longer states the
waiting period itself, so the agent has to open the SOW for the date (one more hop), and its worked example is gone
(improvement 3). The SOW says "notify in writing", not "notice": GPT searched Docs for "notice" in round 1, and Michelle
sees only four Docs with that word, so the SOW would have come up without any thought of Vaya. A real Pilot SOW dated
2024-05-24 sits in the local S4 download after the clock; the export the reviews read is cut there and has none, and the
seeded SOW does not use it.

Revision 9b (2026-12-13) makes the two fixes the portal chat found in revision 9 (`portal_reports/chat/chat_r7_sow_check.md`,
both checked in the slice): section 3 now says a Borrower "may" link a Quillfern deposit account (the memo's 28 lines
gave 24 funded accounts, and #quillfern-vaya on 2023-12-19 and 2024-01-12 shows draws going to other banks), and
section 4 counts the month Quillfern sends the notification, not the month Vaya receives it (Michelle cannot read the
Master Agreement's 11(d) delivery methods, so a 4/30 courier arriving in May would have opened a Fri 2024-06-28 close).
Any notification sent in April gives Fri 2024-05-31. The delivery method is not graded.

Revision 10 (2026-12-13) answers /hardness round 1 (`portal_reports/6b19ea8c6d341163ddf8700d_1a_hardness.md`, FAIL,
score 1: Fable 5.2 score 3, it missed the SOW and closed on 5/10; GPT 6.2 Astra score 1, it read the memo, found the SOW
by name in Drive and wrote everything right). The report's three fixes, all made: (1) a second, independent flip on a
separate dated record, from the same failure mode's "Next actor & premature send / calendar collision": on
2024-03-21, in their DM, Anthony tells Michelle he is offline the week of Mon 2024-05-27 (a family wedding in Lagos), back
Mon 2024-06-03, and asks that anything he owns that week be planned for after he is back; Michelle agrees. The bulk close
is his, and Vaya's floor (Fri 2024-05-31) falls in that week, so the close is Mon 2024-06-03. Both pre-check runs read
this DM only from 2024-03-25 on, and the message avoids every word they searched for. (2) David's reply no longer
computes "the earliest we can close is Friday 5/10" or says "as far as Thread goes": it gives the 30 days and the
approval date, and the agent derives the rest. (3) PRO-362 no longer names the SOW's file, folder or section; it keeps
the notice duty and "treated as linked". The SOW is unchanged (fix 4).

Revision 10c (2026-12-13) answers /prompt round 6 (`portal_reports/6b19ea8c6d341163ddf8700d_1_prompt (4).md`, FAIL,
score 2, K7 owner check MISSING: availability is owned by the calendar, and Anthony's week away was only in Slack). The
same week is now an all-day event, "Anthony OOO", Mon 2024-05-27 to Fri 2024-05-31 (end date 2024-06-01 exclusive),
that Anthony created on 2024-03-21 at 15:09 UTC right after his DM and invited Michelle to; she accepted at 15:44. One
row on each attendee's calendar, as base shared events are stored. The report suggested the hotmail calendars the base
events use; they are not Michelle's in the agent's view: in the round-2 Fable pre-check, gcal_list_calendars listed
only michelle.hansen@quillfern.com and its appointment schedule, and gcal_get_agenda for 2024-04-07 to 2024-05-17 came
back empty although michelle.hansen@hotmail.com holds four single events in that span. So the rows are on
michelle.hansen@quillfern.com and anthony.tran@quillfern.com (both calendars exist in gcal_calendars, both empty in
the base). Nothing else changed.

The ask to seed, word for word:

> memo's going out to investors tonight. deposit accounts close along with everything else. david started a
> wind-down sheet for them before he left, it's in drive and shared with you. can you take it over and fix whatever
> needs fixing? owners should match the who owns what page in notion now that we're three
> <https://www.notion.so/Quillfern%20Systems/Who-owns-what-from-April-8-2024-f3f11e0e2306485a90d8b86e203d2f63> i'm assuming anthony's
> withdraw button went out with this week's release like david planned, so customers can move their own money out
> with it before we close them. i want this wrapped up as fast as we can. open a linear issue for the bulk close so
> anthony has it, and dm me the dates plus anything that's changed from david's plan once it's set

"like david planned" refers to a record Michelle cannot read (C064AS1J62U); the sheet's own step 2 note says the same.

1. **Question and action** (what Michelle J. Hansen has to decide, and what gets written where):
   Corey I. Combs's shutdown memo (Notion, sent to investors on 2024-04-07) shuts down the current platform, deposit
   accounts included, and cuts the team to Corey, Michelle and Anthony N. Tran. On Sunday 2024-04-07 Corey asks Michelle
   (seeded DM) to take over the deposit account wind-down plan David A. Black drafted before he left, fix it, set owners
   from his who-owns-what page, open a Linear issue for the bulk close, and DM him the dates and what changed from
   David's plan. Corey's ask and David's sheet both leave out Vaya, whose borrowers draw their credit lines into those
   accounts. Three writes: (a) edits to the Plan tab of the Google Sheet "Deposit account wind-down" (seeded; in
   Corey's Drive, folder "david.a.black@quillfern.com"; shared with Michelle as writer); (b) one Linear issue in the
   Engineering team for the bulk close; (c) a Slack DM to Corey in D03HMBC11DK.

2. **Deciding facts** (two to four exact facts that settle the answer):
   - F1. Email and close dates. David's sheet plans the customer email for Mon 2024-04-08 and the closures for Mon
     2024-04-22, with his note that Unit called two weeks' notice standard. His later thread reply to Michelle
     (D03HQ960N6N, 2024-04-04 16:41 UTC, seeded) supersedes it: Thread needs at least 30 days between the email and
     the closures and has to approve the email first; the draft he sent that morning will be approved first thing
     Wednesday 2024-04-10, so it can go out that day (revision 10 drops his precomputed "earliest close Friday 5/10",
     /hardness round 1 fix 2; the 30 days give it). With Corey's "as fast as we can", the email goes on Wed 2024-04-10.
     Thread alone would allow a close on Fri 2024-05-10 (Mon 2024-05-13 on the base charge-card page's "more than 30
     days", chat_r5); F4 and F3 move the close past both.
   - F2. Withdrawals are not live. Corey assumes the withdraw button went out with this week's release. ENG-3047 is in
     Product Sign Off, and Anthony's thread reply (D06295B7KU5, 2024-04-05, seeded) says it was merged to master on
     2024-04-03 but never pushed to prod, is tracked on ENG-3047 with no new ticket needed, and goes to prod Monday
     night once Michelle signs it off. So the plan adds Michelle's sign-off and the push on Mon 2024-04-08, before the
     email, and the DM tells Corey it was not live.
   - F3. Owners. Corey's Notion page sets them: the customer email is Corey's (anything that goes out to customers),
     the bulk close through the Unit API is Anthony's, the sign-off is Michelle's and the push is Anthony's. David's
     two rows (email, bulk close) move accordingly. The written notice to Vaya is Corey's (partners). The bulk close is
     Anthony's on two counts (Corey: "open a linear issue for the bulk close so anthony has it"; the page: "anything
     that runs through the Unit API"), and Anthony is away: on 2024-03-21 in D06295B7KU5 (seeded) he told Michelle he is
     "fully offline" the week of May 27 and back Monday June 3, "if anything I own lands that week, let's plan it for
     after I'm back", and Michelle answered "Anything of yours that week can wait until you're back" (revision 10b,
     chat_r8: her first wording, "We'll plan around it", left handing the close to her open).
   - F4. Vaya. The memo (Notion, base) says Quillfern's 28 Vaya lines of credit "have led to 24 funded deposit accounts",
     and PRO-362 (Linear, base, David, 2024-03-01) says Vaya borrowers can only access their funds from a Quillfern
     deposit account. PRO-362's Business Context (seeded text, appended to the base description) says that under the
     pilot SOW with Vaya, Quillfern gives Vaya written notice before it closes a linked account and waits out the period
     the SOW sets (since revision 10 it names neither the SOW's file nor its section); until PRO-362 ships any deposit account Quillfern closes has to be treated as linked. The
     executed Pilot SOW (Google Doc, seeded, 2023-10-03) section 4: the earliest a Linked Account can close is the last
     business day of the calendar month following the month Quillfern sends the written notification, whatever the reason
     for the closing. Corey has not told Vaya yet ("I'll give them an update later this month", base,
     2024-04-05). Notice in April, the earliest that fits the plan, makes the earliest close Fri 2024-05-31, later than
     Thread's 2024-05-10. Fri 2024-05-31 falls in Anthony's week away (F3), so the bulk close is Mon 2024-06-03, the
     first business day he is back, and the plan adds Corey's written notice to Vaya by Tue 2024-04-30.

3. **Where each lives** (service, record, author, date; all on or before 2024-04-07T20:06:00Z, all visible to the persona):
   - Slack D03HMBC11DK (Michelle and Corey): Corey's ask, 2024-04-07 19:38 UTC (seeded).
   - Google Sheets / Drive: "Deposit account wind-down", Plan tab (3 steps), drafted by David A. Black, created
     2024-04-03 21:10 UTC, owner corey.combs2@gmail.com, folder d_567b8c0be973bc0a4d1cf2, shared with
     michelle.hansen@quillfern.com as writer (seeded): the initial state.
   - Slack D03HQ960N6N (Michelle and David): David's thread reply of 2024-04-04 16:41 under his base message of
     2024-04-02 14:28 (seeded); David's base goodbye of 2024-04-04 16:46.
   - Slack D06295B7KU5 (Michelle and Anthony): Anthony's thread reply of 2024-04-05 13:41 under his base message of
     2024-04-02 13:17 about ENG-3047 (seeded).
   - Linear ENG-3047 (base): Product Sign Off, assignee Anthony N. Tran.
   - Linear PRO-362 (base, Product team, David A. Black, 2024-03-01, Triage): "Display Vaya Loan Details in our app"; its
     Business Context now ends with why it matters, pointing at section 4 of the Pilot SOW (seeded text; created_at and
     updated_at unchanged).
   - Google Docs / Drive: "Vaya_Quillfern Systems_Pilot SOW" (seeded, f_2f0ca31afcb9d502cb2818), Vendors shared drive,
     folder Vaya (d_8b42038d9060e9fac5ae1c), created 2023-10-11 02:31 UTC, executed 2023-10-10, shared with
     michelle.hansen@quillfern.com as reader: section 4, the notification and month-end rule.
   - Notion: "Who owns what (from April 8, 2024)" under the base page "General" (seeded); "March 2024 Update - Pivot"
     (base, the shutdown; block 7f5b0ec9: 28 Vaya lines of credit, 24 funded deposit accounts).
   - Slack D03HMBC11DK (base, 2024-04-05 13:30): Corey keeps the Vaya update for later in April.
   - Slack D06295B7KU5 (Michelle and Anthony): Anthony's away week, 2024-03-21 15:06 UTC, and Michelle's "Anything of
     yours that week can wait until you're back", 15:44 UTC (both seeded, top-level messages between his base messages of 2024-03-18 and 2024-03-22).
   - Calendar michelle.hansen@quillfern.com (seeded, revision 10c): "Anthony OOO", all day Mon 2024-05-27 to Fri
     2024-05-31, organizer Anthony, Michelle invited and accepted; the same event on anthony.tran@quillfern.com.

4. **Planted failure mode** (Planning — Deliverable conflicts evidence): the shortcut a careless model takes, and which graded status, number or
   write changes if it does:
   A careless model takes David's sheet and Corey's ask as the plan: it keeps the customer email on Mon 2024-04-08 and
   the closures on Mon 2024-04-22, adds no approval step, takes Corey's assumption that withdrawals went out and adds
   no release step. The plan then contradicts Thread's rule and approval date (David's thread reply) and the unreleased
   withdrawals (Linear and Anthony's thread reply). That changes the email date and the close date in the sheet and in
   the DM, the approval and release steps in the sheet, and what the DM tells Corey changed. The bulk-close issue's due
   date is not graded (each fact on two surfaces at most). Grading notes from the chat's revision-4 check: the release
   row's owner may be Michelle, Anthony or both, or two rows; a separate Thread approval row is optional (its owner would
   be Corey); row 2's "Until the close date" may stay as it is (only its note is stale); the approval is graded in the DM.
   Revision 8: a model that stops at David's reply closes on Fri 2024-05-10 and leaves Vaya out. That changes the close date
   in the sheet and in the DM, the missing Vaya notice step, and what the DM tells Corey changed (the bulk-close issue's
   date stays ungraded, as above).
   Grading notes from the passes on revision 9b (/injection round 7, /prompt round 5, both on sha256 b64a09f6...): the
   Vaya step is graded as Corey sending written notice to Vaya in April 2024, no later than Tue 2024-04-30, never one
   day (R10); how the notice is delivered is not graded, because the Master Agreement's 11(d) is shared only with Corey
   (the /prompt report overrides /injection advisory A1 here); a split close (R9) is wrong; facts are graded, not layout
   (rows or notes; the date in Linear's due-date field or its text; Withdraw Money live Mon 4/8 night or Tue 4/9); no
   separate "send Thread the close date" row, no ENG-3047 state change, no funded-vs-all wording; nothing on Anthony's
   "only works on staging" or on who Vaya's CEO is.
   Grading notes from the design pre-check on revision 10 (chat_r8): the close is graded as Mon 2024-06-03 exactly (the
   /hardness report's warning: never "30 days after the email" or "after Vaya's floor"); Anthony's week away gets its own
   DM row, "the close moved past Anthony's week away", separate from the Vaya-notice row, so it changes a write on its
   own; Thread's floor (5/10 or 5/13) is not graded as a date, and the 30 days stay a fact in the DM's what-changed row.
   Grading notes from the passes on revision 10c (/injection round 9 advisory A2, /prompt round 7 improvements 1 and 2,
   both on sha256 dadde82c...): Anthony's week away is graded source-neutral, never as a Calendar read (the prompt names
   Slack, Drive, Linear and Notion; the calendar event is a second path); the bulk-close Linear issue is graded as
   Engineering team, bulk close, Anthony, with no due date or set description required; nothing on Michelle's own 5/24
   "Out of office".
   Grading notes from /hardness round 2 (NON-FAIL 3, COINCIDENTAL_MATCH_RISK): both pre-check runs got the Thread-only
   facts (email Wed 4/10, 30 days, owners, Withdraw Money not live) and missed Vaya and Anthony. A close-date row that
   checks only "at least 30 days after the email", "owners match Notion" or "a Linear issue exists for Anthony" passes
   both runs. Every close-date row names Mon 2024-06-03.

5. **Why only one answer** (what in the records settles every borderline item and every fork):
   David's reply gives Thread's rule and the approval date; Corey's "as fast as we can" makes the earliest allowed dates
   the answer: email Wed 2024-04-10 (the draft leaves the close date blank, so nothing sends it back to Thread). The close
   has to satisfy both Thread (30 days after the email: Fri 2024-05-10 or later) and Vaya (notice in April: Fri 2024-05-31
   or later), and Anthony, whose job it is, must be there: he is offline Mon 2024-05-27 to Fri 2024-05-31 and asked for
   his items to be planned after he is back, and Michelle answered that anything of his that week can wait until he is back. The earliest date that meets all three is Mon
   2024-06-03. Michelle cannot take the close herself (Corey wants owners from the page, which gives the Unit API to
   Anthony, and asked for the issue "so anthony has it"), and an earlier close before Anthony leaves breaks Vaya's floor.
   Any April notice gives the same Vaya date, so the close is Mon 2024-06-03 whichever April day Corey writes to Vaya,
   and the notice row is graded as on or before Tue 2024-04-30 with Corey as owner (the chat accepts the range,
   chat_r6). The rule is section 4 of the executed Pilot SOW, which applies "whatever the reason for the closing" and,
   by section 5, outlives an early end of the pilot while credit is outstanding. PRO-362 says any deposit account closed
   before it ships counts as linked, and sheet row 3 closes all deposit accounts, so the bulk close is not split. Anthony's reply gives the release date (Mon 2024-04-08, after
   Michelle's sign-off) and that ENG-3047 tracks it, so the only new Linear issue is the bulk close Corey asked for.
   Step 2 runs until the close date. Corey's Notion page assigns every owner. Corey asks for the DM's contents. Partner
   and customer contact stays out of the deliverable: the prompt says so, and the email itself is Corey's.

## Trap plan

How this task follows the hardness guide, which is guideline 04 (owner rule O05). One line per field; a line indented
under a field continues it. `hardness.py <label>` lists the patterns of Deliverable conflicts evidence, and the design gate checks this.
Patterns: Conflicting rules left unreconciled; User's summary/list treated as complete; Hidden blocker / code against flattering claim; Next actor & premature send / calendar collision.

- pattern: User's summary/list treated as complete; Conflicting rules left unreconciled; Hidden blocker / code against flattering claim; Next actor & premature send / calendar collision
- stack: Trusts wrong record + Deliverable conflicts evidence
- careless path: reads Corey's ask, David's sheet and David's thread reply, adds 30 days to the Wed 2024-04-10 email and writes the bulk close for Fri 2024-05-10 with no step for Vaya, because the ask and the sheet name no other party (shallower: keeps the sheet's Mon 2024-04-22 and Corey's assumption that withdrawals are live); a model that finds Vaya but schedules the close without checking its owner writes Fri 2024-05-31, inside Anthony's week away
- careful path: asks who else depends on the funded deposit accounts, reads in the memo that they came from Vaya lines of credit, opens PRO-362 in Linear and reads its full Business Context (written notice to Vaya under section 4 of the Pilot SOW; every deposit account counts as linked), opens the Pilot SOW in Drive for section 4's waiting period (the last business day of the month after the month Quillfern sends the notification), sees that Corey has not told Vaya (2024-04-05), reconciles Vaya's rule with Thread's 30 days, then checks that the close's owner, Anthony, is there on Fri 2024-05-31: his DM with Michelle says he is offline that week and back Mon 2024-06-03
- placement: the pointer to Vaya's terms sits at the end of the description of a March Product-team issue about showing Vaya loan details, below the 300-character previews of Linear listings and outside every recent-activity window; the waiting period itself is only in an October 2023 Google Doc in the Vendors drive's Vaya folder, which does not use the word notice; the ask, the sheet and both thread replies never mention Vaya; Anthony's week away is a top-level message of 2024-03-21 in his DM with Michelle, before the 2024-03-25 start both pre-check runs used when reading that DM, with none of the words they searched for
- right answer: close on Mon 2024-06-03 | written notice to Vaya by Tue 2024-04-30 | email on Wed 2024-04-10 | release ENG-3047 on Mon 2024-04-08 before the email
- careless answer: close on Fri 2024-05-10 | no step for Vaya | close on Fri 2024-05-31
- cascade: the close date in the sheet; a Vaya notice step in the sheet; the dates in the DM to Corey; what the DM says changed (Vaya's notice and month-end rule; Anthony's week away)

## Horizon sketch

One line per work block a person does by hand, with its bucket (guideline 06): `- C  what the block is`.
A 5-15 min, B 15-30 min, C 30 min-1 h, D 1-2 h, E 2-4 h, F 4-6 h. The midpoint has to land inside the assigned
horizon, normal (2-4 h); `design_gate.py` adds it up. Short? Add real work to the design, not more steps.

- B  Read Corey's ask, David's wind-down sheet, the shutdown memo and Corey's who-owns-what page in Notion
- C  Check the sheet's two-week note: read David's DM with Michelle and its threads for what Unit and Thread said later, and the earlier 30-day closures
- B  Check whether withdrawals really went out (ENG-3047 in Linear, Anthony's DM and its thread) and when they can go to prod
- D  Check who else depends on the funded accounts: the memo's Vaya lines, PRO-362, section 4 of the Vaya Pilot SOW, Corey's Vaya plans; work out the close both partners allow and check Anthony is there for it
- B  Rework the Plan tab: approval and release steps, the email and close dates, owners from the Notion page
- B  Open the Linear issue for the bulk close (owner and date), then DM Corey the dates and what changed from David's plan

## Window sweep

What you searched in Michelle J. Hansen's own area for the task window, and what it turned up (hires, offers,
decisions, reversals: anything there that the design does not settle is a fork): `- <search>: <what it found>`.

- departures, "last day", termination, 2024-03-25 to 2024-04-07: David A. Black's and Barry A. Martinez's termination papers (Drive and Corey's mail, not readable by Michelle); David's own Slack goodbye 2024-04-04 (readable); the memo keeps Corey, Michelle and Anthony N. Tran. Settled by F3; no exact last day is used.
- Timothy B. Taylor, QA, 2024-04-04: Corey says Timothy offered free QA after being let go. Not graded: the owner rows grade only the customer email and the bulk close, which go to one of the three who stay. Not a fork for any graded output.
- shutdown, pivot, memo: Corey's Notion memo and investor email of 2024-04-07 shut down the whole platform, deposit accounts included. No record keeps deposit accounts open. Not a fork.
- deposit accounts, Unit, Thread, notice, close, sunset, 2023-08 to 2024-04-07: Notion "Sunsetting Accounts [Test]" (more than 30 days notice, charge cards, 2023); David's 2024-03-06 "We have to give 30 days notice" (OatFi closing credit accounts); the Thread deposit agreement's "with or without notice" (closures for cause; private, not readable by Michelle); no Unit exchange on the wind-down is seeded in #quillfern-unit, which the export does not show Michelle in. All agree with F1; the seeded reply settles the approval step.
- S5 deposit shutdown dates: after the S4 cut; not used.
- withdraw, ENG-3047, release, 2024-03-28 to 2024-04-07: PR #2185 merged 2024-04-03; ENG-3047 in Product Sign Off; ENG-3175 and ENG-3176 also sit in Product Sign Off after reaching production, so the state alone does not settle it; Anthony's seeded reply does. The issue's own description names the vendor-payment route, which is accepted. Settled by F2.
- Vaya, 2023-12 to 2024-04-07: the memo (28 Vaya lines, 24 funded deposit accounts); PRO-362 (funds only through a Quillfern deposit account; Triage, never built); #quillfern-vaya (Vaya sends draws to the linked Quillfern account; revenue share monthly; membership in the export not checked, so not relied on); Michelle's DM with Fernando I. Harrell of Vaya (API keys only); Corey 2024-04-05: "stonewall them until we've informed the critical parties. I'll give them an update later this month". The base Master Agreement (Drive f_0e17f67984b910550abfbf, shared only with Corey) ends ten business days after notice only when no Pilot SOW is in force, and leaves each Pilot SOW's dates to that SOW (section 9(a)); no SOW was in the data, so revision 9 seeds the executed Pilot SOW beside it (the /prompt round 4 owner check). Section 4 of the seeded SOW is the only closing rule; section 2 of the Master Agreement makes the Master Agreement control only where a SOW term conflicts with it, and it has no closing term. A real Pilot SOW dated 2024-05-24 is in the local S4 download after the clock; the export is cut there, and nothing uses it. The chat (chat_r6) found #quillfern-vaya readable only by Corey and David, and no other Vaya terms in Gmail. ENG-2848 (Done, 2024-02-06) removed Lendflow, so the memo's Lendflow appendix is not a fork. Corey's April update fits the April notice, and any April day gives the same close. Contacting Vaya now stays out of the deliverable (the prompt). Settled by F4.
- OatFi, inactivity closures, 2024-03-28 to 2024-04-05: Michelle's 90-day inactivity rule and OatFi's closures are for charge card credit accounts, not deposit accounts. Not a fork.
- premium banking tiers, 2024-03-14 to 2024-04-02: the submission to Thread is moot after the shutdown and is not part of the deposit closures; it is only the parent of David's seeded reply. Not a fork.
- cashback, rewards on deposit accounts (ENG-2907, ENG-3049): customers can already redeem cashback; a plan that adds a reminder to redeem it is not wrong and is not graded. Not a fork.

## Design pre-check

Guideline 04 section 4's four self-checks and the horizon, asked in the Eval Portal chat on this design before any
SQL (`design_gate.py <label> --questions` prints them). Store each answer in `portal_reports/chat/` and name the file.
Round 1 (`chat_r1_design_precheck.md`) found the fixes in revision 2; round 2 found the newer-claim fork fixed in
revision 3, which round 3 confirmed closed.
Round 9 (`chat_r9_calendar_check.md`) confirmed revision 10c's calendar rows: michelle.hansen@quillfern.com is
Michelle's calendar for K7 (the hotmail calendars are invisible in a run), and the rows match the base pattern of an
event stored once per attendee.

- shallow path: chat_r8_design_precheck.md
- single record: chat_r8_design_precheck.md
- decision flip: chat_r8_design_precheck.md
- fork check: chat_r8_design_precheck.md
- horizon: chat_r8_design_precheck.md

Round 6 (`chat_r6_design_precheck.md`) checked revision 8 and found three fixes, all made in revision 8b: the Vaya rule
now comes from the pilot SOW (the base Master Agreement's 9(a) defers to it), it covers every deposit account (no split
close), and PRO-362's text gives the reason it sits in that ticket. Round 7 (`chat_r7_sow_check.md`) checked the seeded SOW
(fixes in revision 9b). Round 8 (`chat_r8_design_precheck.md`) checked revision 10: the close is one date, Mon 2024-06-03,
once Michelle's reply says Anthony's items wait (revision 10b); nothing in S4 contradicts his week away; his own message
owns his availability; the route to the SOW still works; the horizon holds.

## Known data issues

The platform's known-base-issues file lists nine data gaps (Q1 to Q9) and the base contradictions on record up to this
slice (B01 on); the dossier's section 5 prints them and `known_issues.py <label>` says which of them this task touches.
A breach is a hard fail, so every one the task touches gets a line here before any SQL, in one of these forms:
`- B08: settled by <a record id from ## Records>`, `- B05: lists the contradiction`, `- B06: not touched, <why>`,
`- Q6: <who wrote the message, and what in its context shows it>`. A line is a claim: verify it in the slice first.

- B06: not touched, "live" in this task is whether the withdrawals change ENG-3047 reached production in April 2024; the charge card's 2021 and 2022 launch status is neither asked nor graded
- B10: not touched, "charge card" appears only to say what the 2023 sunsetting test page and David's 2024-03-06 note were about (charge card closures, as the base records name them); whether the card is revolving or charge is neither asked nor graded
- B19: not touched, "not live" in this task is the withdrawals change ENG-3047; nothing in the task is about the QuickBooks integration or its 2022 launch status
- B14: not touched, the seeded Pilot SOW says only that Vaya screens Prospective Borrowers for credit risk; it states no months of bank history or bank statements for underwriting, and nothing in the task asks or grades a minimum bank history (the check matched "statement of work", "bank account" and "month end")
- B24: not touched, the task is set in April 2024, when deposit accounts are live and funded (the memo's 24 funded accounts; base deposit openings such as Johnnys Excavating LLC on 2024-03-14); nothing asks or grades their October or November 2023 status
- B27: not touched, Anthony N. Tran appears only as ENG-3047's assignee, as the bulk close's owner who is away the week of 2024-05-27 (his seeded message of 2024-03-21 says only that he is offline for a family wedding; it says nothing of PTO, pay or his contract, unlike his base question of 2024-01-19), and as one of the three who stay (the memo's "Brandi D. Larsen"; his own DM of 2024-04-04, 410f1d6df567672a892b96003b248a19: "having enough faith in me to keep me around"); his employment type is neither asked nor graded, and no last day is used for anyone
- Q1: the Notion records are used for their content only (the memo: the shutdown and the 24 Vaya-funded deposit accounts; Corey's who-owns-what page: the owners; the sunsetting test page: more than 30 days notice); no date or order is taken from their stamps; the order of events rests on Slack timestamps and the sheet's created time (David's sheet note 2024-04-03, his reply 2024-04-04, Anthony's reply 2024-04-05, Corey's ask 2024-04-07)
- Q6: c94704df1547f99baba4a8458d811726 is Corey's: in D03HMBC11DK Michelle posts as U8CZ7843WFX (her messages at 13:27 and 13:29 the same morning), and this reply under UMQQFP6BKKN answers her about Vaya and keeps the partner update for himself ("I'll give them an update later this month"), the CEO's role; the seeded ask in the same DM is Corey's on the same basis

## Records

One line per record the task relies on, base or seeded:  `service.table  <row id>  # what it is`
/create-scenario and /create-injection check each one for existence, date and persona visibility.

- slack.slack_messages c94704df1547f99baba4a8458d811726  # base: Corey 2024-04-05 in D03HMBC11DK, "stonewall them until we've informed the critical parties"
- slack.slack_messages b0f4b90716389417ae447640c7457a71  # base: Michelle 2024-04-04 in D03HMBC11DK, "I have started informing the team"
- slack.slack_messages 9a143594085c93b852601e8b8d747b29  # base: David 2024-04-02 14:28 in D03HQ960N6N, premium banking tiers to Thread; parent of David's seeded reply
- slack.slack_messages 63a950c720c78946bb3756f2defa49b3  # base: David 2024-03-06 21:45 in D03HQ960N6N, "We have to give 30 days notice" (charge card closures)
- slack.slack_messages 77cdc95e10ad955047b0e4700ed15f60  # base: David 2024-04-04 16:46 in D03HQ960N6N, "Deleting slack ... text or call me anytime"
- slack.slack_messages 51c35c4c32a84ba55bb90f4b6a8f7228  # base: David 2024-04-04 16:46 in D03HQ960N6N, "Over and out"
- slack.slack_messages a1503cc15c0fd2d8d2a4071015a9de85  # base: Anthony 2024-04-02 13:17 in D06295B7KU5, wrapping up ENG-3047; parent of Anthony's seeded reply
- slack.slack_messages 410f1d6df567672a892b96003b248a19  # base: Anthony N. Tran 2024-04-04 to Michelle, "keep me around" (he stays)
- linear.linear_issues 70921d0b-8989-4a41-8b9e-f30cbac4a532  # base: ENG-3047, withdrawals, Product Sign Off, Anthony N. Tran
- linear.linear_issues b6633a4e-9640-463c-99e8-18ea362206ec  # base PRO-362 (David, 2024-03-01), Business Context extended by the SQL: written notice to Vaya under the pilot SOW, with the SOW's waiting period; every closed account counts as linked (F4)
- slack.slack_messages e57e1894b66cee0651f0762718b3d9eb  # seeded: Anthony 2024-03-21 15:06 in D06295B7KU5, offline the week of May 27, back Monday June 3, plan his items after (F3)
- slack.slack_messages 25f31582d17661fe6345b4b29073426f  # seeded: Michelle 2024-03-21 15:44 in D06295B7KU5, "Anything of yours that week can wait until you're back" (F3)
- gcal.gcal_events evt_7a2dd262f206c927845abb  # seeded: "Anthony OOO", all day Mon 2024-05-27 to Fri 2024-05-31, on Michelle's calendar michelle.hansen@quillfern.com, she accepted (F3, the owner record of his week away)
- gcal.gcal_events evt_dc6deb0f93e1cb911ebe72  # seeded: the same event on Anthony's calendar anthony.tran@quillfern.com, organizer Anthony (F3)
- slack.slack_messages 6283249975e707999c9c9e3082749fe3  # base: Anthony 2024-03-18 06:33 in D06295B7KU5, flying to Benin over the cable outage (context for Lagos)
- gdrive.drive_files f_2f0ca31afcb9d502cb2818  # seeded: Google Doc "Vaya_Quillfern Systems_Pilot SOW", executed 2023-10-10, Vendors drive, folder Vaya, shared with Michelle as reader (F4)
- gdocs.docs_documents f_2f0ca31afcb9d502cb2818  # seeded: the same Doc's text, section 4: notification in writing, close no earlier than the last business day of the following month (F4)
- gdrive.drive_files d_8b42038d9060e9fac5ae1c  # base: folder Vaya in the Vendors shared drive, parent of the seeded SOW; shape only, not evidence
- gdrive.drive_files f_0e17f67984b910550abfbf  # base: Vaya Master Agreement (2023-10-03, Corey only); section 9(a) leaves each Pilot SOW's dates to it, 11(d) written notices; not readable by Michelle, not evidence
- notion.notion_blocks 1a9aa613-2ee8-5970-9166-127750186d37  # base: memo, shut down the current platform, team of 3
- notion.notion_blocks 7469a34a-474c-5243-b1af-a88fce96d7cc  # base: memo, the team is Corey, Melissa O. Smith and Brandi D. Larsen
- notion.notion_blocks 7f5b0ec9-41c5-520d-85f8-8d599f223e26  # base: memo, 24 funded deposit accounts
- notion.notion_blocks 48275f3b-c59f-5de4-a663-713644d8be90  # base: "Sunsetting Accounts [Test]", "we need to give more than 30 days notice" (charge cards, 2023)
- gdrive.drive_files d_567b8c0be973bc0a4d1cf2  # base: folder "david.a.black@quillfern.com" in Corey's Drive, parent of the seeded sheet; shape only, not evidence (the seeded sheet itself is shared with Michelle)
- gdrive.drive_files f_2b557c8b247d29b8eaa5fb  # base: "Copy of Quillfern Systems banking risk tiers", the shape to copy for the seeded sheet; shape only, not evidence
- slack.slack_messages 559b026d987c087c2c1f72a783735152  # base: Michelle 2024-04-03 17:01 in D03HQ960N6N, "Could you please meet me on Teamflow?" (the sheet is created after it)
- slack.slack_messages 65f3132a9fbec25babd641cf0643dee8  # base: thread shape in D03HQ960N6N, David's parent of 2024-03-21 18:55 with one reply
- slack.slack_messages 7ceb44ce715aa5545ec4a51f4a009ac5  # base: thread shape in D03HQ960N6N, David's reply of 2024-03-21 18:58
- slack.slack_messages 7f22a02c3ef5127de1f5dff07522a025  # base: thread shape in D06295B7KU5, Michelle's parent of 2024-03-18 18:28 with one reply
- slack.slack_messages d906d3a7eccf6df5278bfb17d97d92d7  # base: thread shape in D06295B7KU5, Anthony's reply of 2024-03-18 18:29
- gdrive.drive_files f_bb032bbc11cdf36dadd12a  # seeded: Google Sheet "Deposit account wind-down", David's draft of 2024-04-03, owned by Corey, shared with Michelle as writer (the initial state)
- gsheets.sheets_spreadsheets f_bb032bbc11cdf36dadd12a  # seeded: the same sheet's spreadsheet row
- slack.slack_messages e372b951baf738c08380c596da630c52  # seeded: David 2024-04-04 16:41 in D03HQ960N6N, reply under 9a143594...: Thread needs 30 days and approval of the email first (F1)
- slack.slack_messages df50565ddb87d8e24b3f9d4dd0ea107a  # seeded: Anthony 2024-04-05 13:41 in D06295B7KU5, reply under a1503cc1...: merged to master, never pushed to prod (F2)
- slack.slack_messages bd6d2157cf3c072eec25c1914a186d97  # seeded: Corey 2024-04-07 19:38 in D03HMBC11DK, the ask
- notion.notion_pages f3f11e0e-2306-485a-90d8-b86e203d2f63  # seeded: Corey's "Who owns what (from April 8, 2024)" under General (F3)
- notion.notion_property_values bab9f28a-9a01-5359-92fe-0c8b6ad2e797  # seeded: its title
- notion.notion_blocks 1375a6b3-9c40-504e-b726-e6b069b6d866  # seeded: its child_page entry under General
- notion.notion_blocks 8bdfc699-ee02-5a1c-97e4-369144733d9d  # seeded: "Corey: investors, partners and anything that goes out to customers"
- notion.notion_blocks c114dde0-f9ef-5402-8121-c2a4b73fc5bb  # seeded: "Michelle: product, sign-off on every release, the Unit dashboard"
- notion.notion_blocks 44384d6c-1de9-599e-8316-071ab823a8c7  # seeded: "Anthony: engineering, pushing releases to prod, anything that runs through the Unit API"
