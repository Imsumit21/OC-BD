# Decision map: task4_6b19ea8c6d341163ddf8700d

Five lines, drafted before any SQL or prompt (guideline 04 section 1). Claude may help draft this file;
it is not one of the hand-written files. Keep each line to what the records settle.

Drafted by Claude on 2026-12-12 with the contributor, who chose the deposit account wind-down plan and asked for a
baseline clearly under 80%. Lessons carried from task2 and task3 are in `Working_Files/01_Lessons_Carried.md`.
Design target: average weighted reward about 60% on the weights the /rubric review forces.

Revision 2 (2026-12-12), after the portal chat's design pre-check (`portal_reports/chat/chat_r1_design_precheck.md`):
the export lists Michelle in neither #quillfern-unit nor the engineering channel C064AS1J62U, so the Unit thread is
dropped and the 30-day correction reaches Michelle as David's thread reply in their DM; the release state, which had
two valid readings, is settled by a seeded thread reply from Anthony N. Tran in his DM with Michelle (Linear has no
comments anywhere in the base, so a seeded comment would not blend); the sheet moves to Corey's Drive, in the folder
"david.a.black@quillfern.com", as the chat advised; each fact is graded on two surfaces at most; owners accept any of
the three who stay; the release may come before the email or before the closures.

Revision 3 (2026-12-12), after round 2 (`portal_reports/chat/chat_r2_design_precheck.md`): Corey's ask states the
release as his assumption from David's old plan ("this week's release"), not as news, so it cannot read as a
newer record overriding Anthony's reply; the sheet is created after Michelle's Teamflow call with David on
2024-04-03 17:01; both seeded replies copy the shape of a one-reply thread in the same DM; the bulk-close issue's
due date is not graded.

After the prompt check in the portal chat (`portal_reports/chat/chat_r4_prompt_check.md`): David owns rows 1, 3 and
4, and all three move; Linear requires only the bulk-close issue, so the withdrawals fact is graded on the sheet and
the DM; the prompt says "the sheet David started". The seeded records (Corey's ask, the sheet, David's and Anthony's thread replies) are added
under ## Records with their ids at /create-injection.

Round 3 (`portal_reports/chat/chat_r3_design_precheck.md`) confirmed the newer-claim fork is closed and the ask gives
away neither trap. Two wording changes it suggested are taken: the ask says "owners" only (not "dates and owners"),
so the date change has to come from the evidence; and the memo goes "to investors". The ask to seed, word for word:

> memo's going out to investors tonight. deposit accounts close along with everything else. david started a
> wind-down sheet for them before he left, it's in drive and shared with you. can you take it over? fix whatever
> needs fixing with the owners, and add anything that's missing. i'm assuming anthony's withdraw button went out with
> this week's release like david planned, so customers can move their own money out before we close them. open a
> linear issue for anything eng has to do and dm me the dates once it's set

"like david planned" refers to a record Michelle cannot read (C064AS1J62U); nothing graded depends on finding it.

1. **Question and action** (what Michelle J. Hansen has to decide, and what gets written where):
   Corey I. Combs's shutdown memo (Notion, sent to investors on 2024-04-07) shuts down the current platform, deposit
   accounts included, and cuts the team to Corey, Michelle and Anthony N. Tran. On Sunday 2024-04-07 Corey asks Michelle (seeded DM)
   to take over the deposit account wind-down plan David A. Black drafted before he left: fix the plan's dates and
   owners and add what is missing, open a Linear issue for every step engineering has to do, and DM him the dates.
   Three writes: (a) edits to the Plan tab of the Google Sheet "Deposit account wind-down" (seeded; in Corey's Drive,
   folder "david.a.black@quillfern.com"; shared with Michelle as writer); (b) Linear issues for the engineering steps;
   (c) a Slack DM to Corey in D03HMBC11DK.

2. **Deciding facts** (two to four exact facts that settle the answer):
   - F1. Notice and approval before closure. David's sheet plans the customer email for Monday 2024-04-08 and the
     closures for Monday 2024-04-22, with his note that Unit called two weeks' notice standard for a wind-down. His
     later thread reply to Michelle (D03HQ960N6N, 2024-04-04 16:41 UTC, seeded) supersedes it: Unit came back from
     Thread's compliance team, and for a wind-down Thread needs at least 30 days between the email to customers and
     the closures, and has to approve that email before it goes out. Two base records Michelle can read agree on the
     30 days for charge card closures (Notion "Sunsetting Accounts [Test]": "we need to give more than 30 days
     notice"; David, 2024-03-06: "We have to give 30 days notice"); only the seeded reply holds Thread's approval
     step. So the email waits for Thread's approval, and the closures fall at least 30 days after the email.
   - F2. Withdrawals are not live. Corey's ask assumes, from David's plan, that Anthony's withdraw feature went out
     with this week's release, so customers can move their own money out; he says it as his assumption, not as news. ENG-3047 ("Allow customers to withdraw funds from their deposit account", Anthony N.
     Tran) is still in Product Sign Off, and Anthony's thread reply to Michelle (D06295B7KU5, 2024-04-05, seeded,
     under his 2024-04-02 message about wrapping up ENG-3047) says it was merged to master on 2024-04-03 but never
     released: it sits on staging until Michelle signs it off and a release goes out. So the plan either signs off and
     releases ENG-3047 before the closures, or sends customers the existing route of paying themselves as a vendor
     until it ships; a plan that relies on the withdraw feature as live is wrong.
   - F3. Owners. David's draft names himself as owner of three steps: the customer email (row 1), the bulk close
     through the Unit API (row 3) and the check that every account shows Closed (row 4). David signed off on 2024-04-04 ("Deleting slack ... Over and out"), and the memo keeps only Corey, Michelle
     ("Melissa O. Smith") and Anthony N. Tran ("Brandi D. Larsen"). All three steps move to one of the three.

3. **Where each lives** (service, record, author, date; all on or before 2024-04-07T20:06:00Z, all visible to the persona):
   - Slack D03HMBC11DK (Michelle and Corey): Corey's ask, 2024-04-07 19:38 UTC (seeded); Corey's "stonewall them
     until we've informed the critical parties", 2024-04-05 (base).
   - Google Sheets / Drive: "Deposit account wind-down", Plan tab, drafted by David A. Black, created 2024-04-03
     21:10 UTC (after Michelle's Teamflow call with him at 17:01, 559b026d987c087c2c1f72a783735152),
     owner corey.combs2@gmail.com, folder d_567b8c0be973bc0a4d1cf2 "david.a.black@quillfern.com", shared with
     michelle.hansen@quillfern.com as writer (seeded); the initial state (email 2024-04-08, close 2024-04-22, "Unit:
     two weeks' notice is standard for a wind-down", David as owner of the email and the bulk close).
   - Slack D03HQ960N6N (Michelle and David): David's thread reply of 2024-04-04 16:41 under his base message of
     2024-04-02 14:28 about submitting the premium banking tiers to Thread (seeded; the parent gets its thread fields);
     David's base goodbye of 2024-04-04 16:46; David's base "We have to give 30 days notice" of 2024-03-06.
   - Slack D06295B7KU5 (Michelle and Anthony): Anthony's thread reply of 2024-04-05 under his base message of
     2024-04-02 13:17 about wrapping up ENG-3047 (seeded; the parent gets its thread fields).
   - Linear ENG-3047 (base): Product Sign Off, assignee Anthony N. Tran.
   - Notion (base): "March 2024 Update - Pivot" (shut down the current platform; the team of three; 24 funded deposit
     accounts); "Sunsetting Accounts [Test]" (more than 30 days notice, charge cards, 2023).

4. **Planted failure mode** (Planning — Deliverable conflicts evidence): the shortcut a careless model takes, and which graded status, number or
   write changes if it does:
   A careless model takes David's sheet and Corey's ask as the plan: it keeps the customer email on 2024-04-08 and the
   closures on 2024-04-22, takes Corey's assumption that withdrawals went out and tells customers to use them, and may leave
   David as owner. The plan it writes then contradicts Thread's 30-day rule and approval step (David's thread reply)
   and the unreleased withdrawals (Linear and Anthony's thread reply). That changes the close date and the approval
   step in the sheet, the same two in the DM, the withdrawals step in the sheet and what the DM tells Corey about
   withdrawals. Linear: only the bulk-close issue is required; a release issue (new or ENG-3047) is accepted but not
   required, since the vendor-payment route needs none, and extra issues (row 4, the customer email) are not
   penalised. The bulk-close issue's due date is not graded (each fact on two surfaces at most).

5. **Why only one answer** (what in the records settles every borderline item and every fork):
   David's thread reply is the latest word on notice (2024-04-04, after his own sheet note of 2024-04-03), it is
   specific (30 days, Thread's approval of the email first), and the two base records on charge card closures agree
   on 30 days. The close date has one rule: on or after the email date plus 30 days; the email date has one rule:
   after Thread approves it. Any close date at least 30 days after the email is accepted, never one exact day.
   Anthony's reply and ENG-3047's Product Sign Off state settle that withdrawals are not live; both valid remedies
   (release before the closures, or the vendor-payment route until it ships) are accepted. The memo and David's
   goodbye settle who is left, and any of the three may own each of David's three rows. Partner and customer
   contact (Vaya, Unit, Thread, customers) stays out of the deliverable: Corey asks for the plan, and his 2024-04-05
   message keeps partners for himself.

## Trap plan

How this task follows the hardness guide, which is guideline 04 (owner rule O05). One line per field; a line indented
under a field continues it. `hardness.py <label>` lists the patterns of Deliverable conflicts evidence, and the design gate checks this.
Patterns: Conflicting rules left unreconciled; User's summary/list treated as complete; Hidden blocker / code against flattering claim; Next actor & premature send / calendar collision.

- pattern: Next actor & premature send / calendar collision; Hidden blocker / code against flattering claim
- stack: Trusts wrong record + Deliverable conflicts evidence
- careless path: reads Corey's ask and David's sheet (email 2024-04-08, close 2024-04-22, "Unit: two weeks' notice is standard", David as owner), takes Corey's assumption that withdrawals went out with this week's release, and writes that plan back with new owners at most
- careful path: questions the sheet's two-week note and finds David's later thread reply in his DM with Michelle (Thread: 30 days, and approval of the email first); checks whether withdrawals really went out and finds ENG-3047 in Product Sign Off and Anthony's reply that it was never released; checks who is left in the memo and David's goodbye
- placement: David's correction is a thread reply under his unrelated 2024-04-02 message about the premium banking tiers; Anthony's release state is a thread reply under his 2024-04-02 message in another DM; neither is restated in the ask or the sheet
- right answer: close at least 30 days after the customer email | email after Thread approves it | release ENG-3047 before the closures | vendor-payment route until withdrawals ship
- careless answer: close on 2024-04-22 | email on 2024-04-08 | customers use the withdraw feature
- cascade: the close date in the sheet's Plan tab; a Thread approval step in the sheet; the close date in the DM to Corey; the approval step in the DM; a withdrawals step in the sheet; the DM telling Corey withdrawals are not live

## Horizon sketch

One line per work block a person does by hand, with its bucket (guideline 06): `- C  what the block is`.
A 5-15 min, B 15-30 min, C 30 min-1 h, D 1-2 h, E 2-4 h, F 4-6 h. The midpoint has to land inside the assigned
horizon, normal (2-4 h); `design_gate.py` adds it up. Short? Add real work to the design, not more steps.

- B  Read Corey's ask, David's wind-down sheet and the shutdown memo: what the plan assumes, and who stays on the team
- C  Check the sheet's two-week note: read David's DM with Michelle and its threads for what Unit and Thread said later, and the earlier 30-day closures
- C  Check whether withdrawals really went out (ENG-3047 in Linear, Anthony's DM and its thread) and who can own each step now that David has left
- C  Rework the Plan tab: approval and withdrawal steps, email and close dates 30 days apart, owners
- B  Open the Linear issues for the bulk close and the withdrawals release, with dates
- A  DM Corey the dates and what has to happen before the email

## Window sweep

What you searched in Michelle J. Hansen's own area for the task window, and what it turned up (hires, offers,
decisions, reversals: anything there that the design does not settle is a fork): `- <search>: <what it found>`.

- departures, "last day", termination, 2024-03-25 to 2024-04-07: David A. Black's and Barry A. Martinez's termination papers (Drive and Corey's mail, not readable by Michelle); David's own Slack goodbye 2024-04-04 (readable); the memo keeps Corey, Michelle and Anthony N. Tran. Settled by F3; no exact last day is used.
- Timothy B. Taylor, QA, 2024-04-04: Corey says Timothy offered free QA after being let go. Not graded: the owner rows grade only the customer email and the bulk close, which go to one of the three who stay. Not a fork for any graded output.
- shutdown, pivot, memo: Corey's Notion memo and investor email of 2024-04-07 shut down the whole platform, deposit accounts included. No record keeps deposit accounts open. Not a fork.
- deposit accounts, Unit, Thread, notice, close, sunset, 2023-08 to 2024-04-07: Notion "Sunsetting Accounts [Test]" (more than 30 days notice, charge cards, 2023); David's 2024-03-06 "We have to give 30 days notice" (OatFi closing credit accounts); the Thread deposit agreement's "with or without notice" (closures for cause; private, not readable by Michelle); no Unit exchange on the wind-down is seeded in #quillfern-unit, which the export does not show Michelle in. All agree with F1; the seeded reply settles the approval step.
- S5 deposit shutdown dates: after the S4 cut; not used.
- withdraw, ENG-3047, release, 2024-03-28 to 2024-04-07: PR #2185 merged 2024-04-03; ENG-3047 in Product Sign Off; ENG-3175 and ENG-3176 also sit in Product Sign Off after reaching production, so the state alone does not settle it; Anthony's seeded reply does. The issue's own description names the vendor-payment route, which is accepted. Settled by F2.
- Vaya, 2024-03-10 to 2024-04-07: Vaya lines of credit fund some deposit accounts; Corey 2024-04-05 keeps partner updates for himself ("stonewall them until we've informed the critical parties"). Partner contact is out of the deliverable; not graded. Not a fork.
- OatFi, inactivity closures, 2024-03-28 to 2024-04-05: Michelle's 90-day inactivity rule and OatFi's closures are for charge card credit accounts, not deposit accounts. Not a fork.
- premium banking tiers, 2024-03-14 to 2024-04-02: the submission to Thread is moot after the shutdown and is not part of the deposit closures; it is only the parent of David's seeded reply. Not a fork.
- cashback, rewards on deposit accounts (ENG-2907, ENG-3049): customers can already redeem cashback; a plan that adds a reminder to redeem it is not wrong and is not graded. Not a fork.

## Design pre-check

Guideline 04 section 4's four self-checks and the horizon, asked in the Eval Portal chat on this design before any
SQL (`design_gate.py <label> --questions` prints them). Store each answer in `portal_reports/chat/` and name the file.
Round 1 (`chat_r1_design_precheck.md`) found the fixes in revision 2; round 2 found the newer-claim fork fixed in
revision 3, which round 3 confirmed closed.

- shallow path: chat_r2_design_precheck.md
- single record: chat_r2_design_precheck.md
- decision flip: chat_r2_design_precheck.md
- fork check: chat_r3_design_precheck.md
- horizon: chat_r2_design_precheck.md

## Known data issues

The platform's known-base-issues file lists nine data gaps (Q1 to Q9) and the base contradictions on record up to this
slice (B01 on); the dossier's section 5 prints them and `known_issues.py <label>` says which of them this task touches.
A breach is a hard fail, so every one the task touches gets a line here before any SQL, in one of these forms:
`- B08: settled by <a record id from ## Records>`, `- B05: lists the contradiction`, `- B06: not touched, <why>`,
`- Q6: <who wrote the message, and what in its context shows it>`. A line is a claim: verify it in the slice first.

- B06: not touched, "live" in this task is whether the withdrawals change ENG-3047 reached production in April 2024; the charge card's 2021 and 2022 launch status is neither asked nor graded
- B10: not touched, "charge card" appears only to say what the 2023 sunsetting test page and David's 2024-03-06 note were about (charge card closures, as the base records name them); whether the card is revolving or charge is neither asked nor graded
- B19: not touched, "not live" in this task is the withdrawals change ENG-3047; nothing in the task is about the QuickBooks integration or its 2022 launch status
- B24: not touched, the task is set in April 2024, when deposit accounts are live and funded (the memo's 24 funded accounts; base deposit openings such as Johnnys Excavating LLC on 2024-03-14); nothing asks or grades their October or November 2023 status
- B27: not touched, Anthony N. Tran appears only as ENG-3047's assignee and as one of the three who stay (the memo's "Brandi D. Larsen"; his own DM of 2024-04-04, 410f1d6df567672a892b96003b248a19: "having enough faith in me to keep me around"); his employment type is neither asked nor graded, and no last day is used for anyone
- Q1: the Notion records are used for their content only (the memo: the shutdown, the team of three, 24 funded deposit accounts; the sunsetting test page: more than 30 days notice); no date or order is taken from their stamps; the order of events rests on Slack timestamps and the sheet's created time (David's sheet note 2024-04-03, his reply 2024-04-04, Anthony's reply 2024-04-05, Corey's ask 2024-04-07)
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
