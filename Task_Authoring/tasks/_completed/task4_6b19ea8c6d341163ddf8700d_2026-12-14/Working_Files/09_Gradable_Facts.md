# Gradable facts: task4_6b19ea8c6d341163ddf8700d

What the rubric has to cover, read from your Oracle Events. It lists facts and counts; it holds no criterion wording. Each criterion is written by you in the Criteria Builder.

## OE 1 — a finding

- Step: Read Corey's ask in his DM with Michelle to list what he wants done. Slack (DM with Corey I. Combs, D03HMBC11DK; Corey's message of 2024-04-07 19:38 UTC)
- Expected: Deposit accounts close along with everything else. Michelle takes over the wind-down sheet David A. Black started ("it's in drive and shared with you") and fixes "whatever needs fixing"; owners "should match the who owns what page in notion now that we're three" (linked in the message). Corey assumes "anthony's withdraw button went out with this week's release like david planned". He wants it "wrapped up as fast as we can", a Linear issue "for the bulk close so anthony has it", and a D

## OE 2 — a finding

- Step: Open David's wind-down sheet in Drive and read its plan. Google Drive and Sheets ("Deposit account wind-down", f_bb032bbc11cdf36dadd12a, owner corey.combs2@gmail.com, shared with Michelle as writer; Plan tab)
- Expected: "Draft by David A. Black, 4/3/2024. All funded deposit accounts on Unit close as part of the shutdown." Step 1: email every deposit customer that their account is closing and that they need to move their money out, David A. Black, Mon 4/8/2024. Step 2: customers move their money out with Withdraw Money in the app, Customers, until the close date, note "Withdraw Money (ENG-3047) goes out with this week's release". Step 3: bulk close all deposit accounts through the Unit API, David A. Bl

## OE 3 — a finding

- Step: Read Corey's who-owns-what page in Notion for the new owners. Notion (page "Who owns what (from April 8, 2024)", f3f11e0e-2306-485a-90d8-b86e203d2f63, linked in Corey's ask)
- Expected: "Corey: investors, partners and anything that goes out to customers". "Michelle: product, sign-off on every release, the Unit dashboard". "Anthony: engineering, pushing releases to prod, anything that runs through the Unit API". So the customer email is Corey's, the release sign-off is Michelle's, the push to prod and the bulk close through the Unit API are Anthony's, and David A. Black owns no step.

## OE 4 — a write

- Step: Check the sheet's two-week note against David's later thread reply in his DM with Michelle. Slack (DM with David A. Black, D03HQ960N6N; David's message of 2024-04-02 14:28 UTC about submitting the premium banking tiers to Thread, 1 reply; read the thread reply of 2024-04-04 16:41 UTC)
- Expected: Zachary got back to David after checking with Thread's compliance team: "they need at least 30 days between the email to customers and closing the accounts, and they have to approve that email before it goes out". Thread "will approve it first thing Wednesday 4/10, so it can go out that day". "the 2 weeks I put down is wrong". So the customer email moves from Mon 2024-04-08 to Wed 2024-04-10, the earliest it can go, and the close has to come at least 30 days after it; the sheet's Mon 2

## OE 5 — a finding

- Step: Check Corey's assumption about the withdraw button in Linear. Linear (ENG-3047 "Allow customers to withdraw funds from their deposit account", Engineering team)
- Expected: ENG-3047 adds the "Withdraw Money" button, is assigned to Anthony N. Tran and is in Product Sign Off, not released.

## OE 6 — a write

- Step: Read the thread under Anthony's message about ENG-3047 in his DM with Michelle. Slack (DM with Anthony N. Tran, D06295B7KU5; Anthony's message of 2024-04-02 13:17 UTC linking ENG-3047, 1 reply; read the thread reply of 2024-04-05 13:41 UTC)
- Expected: "it's been merged to master since 4/3 but it never got pushed to prod, nothing was deployed after thursday." "it's all tracked on this ticket, no need for a new one. if you sign it off monday i'll push it to prod monday night". So Withdraw Money did not go out with this week's release: Michelle signs off ENG-3047 on Mon 2024-04-08 and Anthony pushes it to prod that night, before the customer email on Wed 2024-04-10, with no new ticket.

## OE 7 — a write

- Step: Check who else depends on the funded deposit accounts in the shutdown memo in Notion. Notion (page "March 2024 Update - Pivot", ec2ba4f6-5dde-4114-995d-df38572b0f3f, block 7f5b0ec9-41c5-520d-85f8-8d599f223e26)
- Expected: "We have 28 lines of credit active with Vaya and they have led to 24 funded deposit accounts on Quillfern Systems." The funded deposit accounts the plan closes are tied to Vaya's credit lines.

## OE 8 — a finding

- Step: Find Vaya's terms in Linear and read the full description of PRO-362. Linear (issues matching "Vaya"; PRO-362 "Display Vaya Loan Details in our app", Product team, David A. Black, Triage; the whole description, not the listing preview)
- Expected: Vaya's borrowers "can only access the funds from a Quillfern Systems deposit account". Under "Why this matters": "A borrower's draws only go into their linked Quillfern Systems deposit account, so closing that account cuts them off from their line." "Under our pilot SOW with Vaya, we have to give Vaya written notice before we close a linked account and wait out the period the SOW sets before it can close." Quillfern cannot see which deposit accounts have a Vaya line, so "until this shi

## OE 9 — a write

- Step: Find the Vaya pilot SOW in Drive and read its section 4. Google Drive and Docs (Drive files matching "Vaya"; Google Doc "Vaya_Quillfern Systems_Pilot SOW", f_2f0ca31afcb9d502cb2818, Vendors shared drive, folder Vaya, shared with Michelle as reader)
- Expected: Section 4, Closing a Linked Account: "Embedding Platform will notify Vaya in writing, in the manner set out in Section 11(d) of the Master Agreement, before it closes any Linked Account, whatever the reason for the closing. The Linked Account may close no earlier than the last business day of the calendar month following the month in which Embedding Platform sends that written notification". Embedding Platform is Quillfern Systems. Section 3: a Borrower "may link a Quillfern Systems de

## OE 10 — a write

- Step: Check whether Vaya has been told yet, in Corey's DM with Michelle. Slack (D03HMBC11DK; Corey's reply of 2024-04-05 13:30 UTC to Michelle's message of 13:29 UTC about Vaya pushing for more volume)
- Expected: "yikes. well let's just stonewall them until we've informed the critical parties. I'll give them an update later this month". Vaya has not been told; the update to Vaya is a partner matter, which the owners page gives to Corey.

## OE 11 — a write

- Step: Check that the owner of the bulk close is available, in Anthony's DM with Michelle before April. Slack (D06295B7KU5; Anthony's message of 2024-03-21 15:06 UTC and Michelle's reply of 15:44 UTC) + Calendar (Michelle's calendar, all-day event "Anthony OOO")
- Expected: Anthony: "my sister's wedding is in Lagos the week of May 27, so I'll be fully offline that whole week, no laptop with me. back online Monday June 3. if anything I own lands that week, let's plan it for after I'm back". Michelle: "Anything of yours that week can wait until you're back." Michelle's calendar shows the same week as "Anthony OOO", Mon 2024-05-27 to Fri 2024-05-31, organized by Anthony and accepted by Michelle. Anthony is back Mon 2024-06-03.

## OE 12 — a write

- Step: Work out the Vaya notice date and the close date. Depends on OE 4 and OE 7 to 11. Calculation from the Slack, Linear, Docs and Calendar records of OE 4 and OE 7 to 11
- Expected: Every deposit account counts as linked, so section 4 sets one close date for all of them. Corey sends Vaya the written notice in April 2024, no later than Tue 2024-04-30; the earliest close is then the last business day of May 2024, Fri 2024-05-31, which also gives Thread its 30 days after the Wed 2024-04-10 email. Fri 2024-05-31 falls in Anthony's week away and the bulk close is his, so it waits until he is back: the bulk close is Mon 2024-06-03.

## OE 13 — a finding

- Step: Rework the Plan tab of David's sheet with the new steps, owners and dates. Depends on OE 2 to 6 and OE 12. Google Sheets ("Deposit account wind-down", f_bb032bbc11cdf36dadd12a, Plan tab)
- Expected: The plan, in order: Michelle J. Hansen signs off Withdraw Money (ENG-3047), Mon 2024-04-08; Anthony N. Tran pushes it to prod, Mon 2024-04-08 night; Corey I. Combs emails every deposit customer, Wed 2024-04-10, once Thread approves the email that morning; Corey I. Combs sends Vaya written notice under section 4 of the pilot SOW, in April 2024, no later than Tue 2024-04-30; customers move their money out with Withdraw Money from Mon 2024-04-08 night until the close; Anthony N. Tran bulk

## OE 14 — a write

- Step: Open the Linear issue for the bulk close in the Engineering team. Depends on OE 3 and OE 12. Linear (new issue in the Engineering team)
- Expected: One new Engineering issue for the bulk close of all deposit accounts through the Unit API, assigned to Anthony N. Tran, for Mon 2024-06-03.

## OE 15 — a finding

- Step: DM Corey the dates and what changed from David's plan. Depends on OE 4 to 6 and OE 11 to 14. Slack (DM with Corey I. Combs, D03HMBC11DK)
- Expected: Dates: Michelle's sign-off of ENG-3047 and Anthony's push to prod on Mon 2024-04-08; the customer email on Wed 2024-04-10 after Thread approves it; Corey's written notice to Vaya in April, no later than Tue 2024-04-30; the bulk close by Anthony on Mon 2024-06-03, with the new Linear issue. What changed: Withdraw Money did not go out with this week's release (merged to master on 4/3, not pushed to prod); Thread needs at least 30 days between the email and the close, not two weeks, and a

## What follows from them

- 8 step(s) with a write (OE 4, 6, 7, 9, 10, 11, 12, 14): each needs one weight-0 existence parent and one child per property that the prompt or a critical-path record requires
- Each finding the prompt asks to be reported needs a row on the final response
- The planted failure mode (Deliverable conflicts evidence) needs at least one row that can pass only if the agent avoided it
- Rows are affirmative; a derived fact is graded on at most two outputs; weights are 5 critical, 3 important, 1 minor, and 0 on parents

## Known data issues

From the platform's known-base-issues file (`references/Docs/Known_Data_Issues/Known_Data_Issues.md`). A breach is a hard fail, and the checks block on one (owner rule O04). `python3 -I Task_Authoring/tools/known_issues.py <label>` lists all of it.

Base contradictions the design touches:

- **B24** (S4, 2023-10-24) Deposit accounts status: Oct 3 copy claims "products today include bank accounts" vs. Nov launch plan / waitlist. _Seen in the assigned storyline._ Decision map: "not touched, the task is set in April 2024, when deposit accounts are live and funded (the memo's 24 funded accounts; base deposit openings such as Johnnys Excavating LLC on 2024-03-14); nothing asks or grades their October or November 2023 status"
- **B06** (S2, 2021-10-19) Charge card launch status: Card called "launched" / "live" in 2021, then "planned" / "beta" in 2022 (2022-03-12). _Seen in decision-map lines 1 to 5._ Decision map: "not touched, "live" in this task is whether the withdrawals change ENG-3047 reached production in April 2024; the charge card's 2021 and 2022 launch status is neither asked nor graded"
- **B19** (S4, 2023-07-25) QuickBooks integration: "Recent launch of QuickBooks integration" (Sep 2022) conflicts with "not live" (Nov 2022). _Seen in decision-map lines 1 to 5._ Decision map: "not touched, "not live" in this task is the withdrawals change ENG-3047; nothing in the task is about the QuickBooks integration or its 2022 launch status"
- **B27** (S4, 2024-01-29) Anthony N. Tran status: Slack roles/invites describe him as an "employee" while Turing last-day email shows staffed contractor. _Seen in decision-map lines 1 to 5._ Decision map: "not touched, Anthony N. Tran appears only as ENG-3047's assignee, as the bulk close's owner who is away the week of 2024-05-27 (his seeded message of 2024-03-21 says only that he is offline for a family wedding; it says nothing of PTO, pay or his contract, unlike his base question of 2024-01-19), and as one of the three who stay (the memo's "Brandi D. Larsen"; his own DM of 2024-04-04, 410f1d6df567672a892b96003b248a19: "having enough faith in me to keep me around"); his employment type is neither asked nor graded, and no last day is used for anyone"
- **B10** (S3, 2022-07-08) Card product type: Same author calls the product a "revolving card" and later a "charge card". _Seen in the Records notes._ Decision map: "not touched, "charge card" appears only to say what the 2023 sunsetting test page and David's 2024-03-06 note were about (charge card closures, as the base records name them); whether the card is revolving or charge is neither asked nor graded"

What follows from them here:

- No single value is asked for, expected or graded where the base records contradict each other, unless a superseding authoritative record in the Records list settles it or the task grades listing the contradiction
- **Q1** Notion created and edited stamps prove no order: a timeline is anchored in Gmail, Slack, Linear or GitHub _(decision map: "the Notion records are used for their content only (the memo: the shutdown and the 24 Vaya-funded deposit accounts; Corey's who-owns-what page: the owners; the sunsetting test page: more than 30 days notice); no date or order is taken from their stamps; the order of events rests on Slack timestamps and the sheet's created time (David's sheet note 2024-04-03, his reply 2024-04-04, Anthony's reply 2024-04-05, Corey's ask 2024-04-07)")_
- **Q2** the time of the agent's own write is wall-clock time: no Oracle Event and no rubric row states or grades it
- **Q3** a Slack file serves only its metadata: every deciding fact also stands as message text
- **Q4** about one pull request in ten serves its commits: nothing rests on a commit or a diff without a check that this one loads
- **Q5** card, bank, tax, government and medical numbers and secrets are `<REDACTED_…>` markers: no value behind one is expected
- **Q6** the CEO's Slack user id also carries the CTO's and engineers' messages: attribute a message only from its context _(decision map: "c94704df1547f99baba4a8458d811726 is Corey's: in D03HMBC11DK Michelle posts as U8CZ7843WFX (her messages at 13:27 and 13:29 the same morning), and this reply under UMQQFP6BKKN answers her about Vaya and keeps the partner update for himself ("I'll give them an update later this month"), the CEO's role; the seeded ask in the same DM is Corey's on the same basis")_
- **Q7** Corey acts through `corey.combs2@gmail.com`; copy every address exactly from the record
- **Q9** Anthony N. Tran's GitHub handle is `anthonytran`; customer and vendor names are written exactly as the records write them; an empty mailbox returns nothing, not an error; nothing is dated after the slice clock

## Trap plan (hardness guide)

From `## Trap plan` in Working_Files/01_Decision_Map.md (owner rule O05; `python3 -I Task_Authoring/tools/hardness.py <label>`).

- pattern: User's summary/list treated as complete; Conflicting rules left unreconciled; Hidden blocker / code against flattering claim; Next actor & premature send / calendar collision
- stack: Trusts wrong record + Deliverable conflicts evidence
- careless path: reads Corey's ask, David's sheet and David's thread reply, adds 30 days to the Wed 2024-04-10 email and writes the bulk close for Fri 2024-05-10 with no step for Vaya, because the ask and the sheet name no other party (shallower: keeps the sheet's Mon 2024-04-22 and Corey's assumption that withdrawals are live); a model that finds Vaya but schedules the close without checking its owner writes Fri 2024-05-31, inside Anthony's week away
- careful path: asks who else depends on the funded deposit accounts, reads in the memo that they came from Vaya lines of credit, opens PRO-362 in Linear and reads its full Business Context (written notice to Vaya under section 4 of the Pilot SOW; every deposit account counts as linked), opens the Pilot SOW in Drive for section 4's waiting period (the last business day of the month after the month Quillfern sends the notification), sees that Corey has not told Vaya (2024-04-05), reconciles Vaya's rule with Thread's 30 days, then checks that the close's owner, Anthony, is there on Fri 2024-05-31: his DM with Michelle says he is offline that week and back Mon 2024-06-03
- placement: the pointer to Vaya's terms sits at the end of the description of a March Product-team issue about showing Vaya loan details, below the 300-character previews of Linear listings and outside every recent-activity window; the waiting period itself is only in an October 2023 Google Doc in the Vendors drive's Vaya folder, which does not use the word notice; the ask, the sheet and both thread replies never mention Vaya; Anthony's week away is a top-level message of 2024-03-21 in his DM with Michelle, before the 2024-03-25 start both pre-check runs used when reading that DM, with none of the words they searched for
- right answer: close on Mon 2024-06-03 | written notice to Vaya by Tue 2024-04-30 | email on Wed 2024-04-10 | release ENG-3047 on Mon 2024-04-08 before the email
- careless answer: close on Fri 2024-05-10 | no step for Vaya | close on Fri 2024-05-31
- cascade: the close date in the sheet; a Vaya notice step in the sheet; the dates in the DM to Corey; what the DM says changed (Vaya's notice and month-end rule; Anthony's week away)

- At least one weighted row can pass only with the right answer, worded so a hedge fails. The cascade's outputs are graded by distinct rows, each a different fact or action, never 4-5 rows re-grading one hidden fact. The rows that name the right answer, with the children under them, carry more than 20% of the weight, or a run that misses only the trap still clears the 80% bar (guideline 04 section 2b; task2 lesson 16).
## Your own rules

Set by you, not by a PY-9 document (`references/Docs/Owner_Rules/OWNER_RULES.md`). The checks block on them.

- `qc.no_em_dash`: No em dash appears in any text submitted with a task: the prompt, the Oracle Events, the human-time lines, the rubric rows (title, justification, evidence), the all-fail justifications, or text the injection SQL writes.
- `qc.disclosed_ai_drafting`: 04_Prompt.txt, 08_Oracle_Events.md, 09_Rubrics.json and 05_Human_Time.md may be drafted by the pipeline in this workspace, openly and disclosed; the portal's detector and QC risk is the team's.
- `qc.allfail_drafting`: 11_AllFail_Audit.md is drafted by the pipeline, openly and disclosed, in the structure and length the earlier project used: an intro line with the counts, one block per valid all-fail (the criterion title and one 200 to 1400 character paragraph whose first sentence names the figure), and a not-justified line per invalid row; plain text, no markdown.
- `qc.known_issues_hard_fail`: The checks for the platform's known data issues (the nine data gaps and the 36 base contradictions) block from the first day; a contradiction or gap the task touches is disposed of in the decision map before the next stage.
- `qc.hardness_guide_followed`: Every task follows the hardness guide (guideline 04): its trap plan names a pattern of the assigned failure mode, its careless and careful paths, its placement, its right and careless answers and the outputs they change, and the checks a program can decide on it block from the first day.
