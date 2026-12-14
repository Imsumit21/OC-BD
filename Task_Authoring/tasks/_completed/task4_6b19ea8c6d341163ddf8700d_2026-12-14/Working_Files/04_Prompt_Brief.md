# Prompt brief: task4_6b19ea8c6d341163ddf8700d

What the prompt has to carry and what it must not contain. It holds no prompt wording: `04_Prompt.txt` is written by you, from scratch, in your own words.

## The assignment it must fit

- Voice: Michelle J. Hansen, CTO (stays), typing informally to an assistant
- Today, for the persona: **Sunday 07 April 2024** (slice S4, 20:06 UTC). Every date is written in full; nothing presented as past may be later than this
- Competency Product Management · task type Planning and decision support · horizon normal
- Characteristic: Dynamic Environment
- Required apps the work must span: Slack, Google Drive, Google Docs, Google Sheets, Linear, Notion
- The planted failure mode (Deliverable conflicts evidence) lives in the records and is never hinted at

## From the decision map

The ask has to settle line 1 and send the agent towards the records in lines 2 and 3, without stating line 4 or line 5:

```text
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
   - F3. Owners. David's draft names himself as owner of the customer email and of the bulk close through the Unit
     API. David signed off on 2024-04-04 ("Deleting slack ... Over and out"), and the memo keeps only Corey, Michelle
     ("Melissa O. Smith") and Anthony N. Tran ("Brandi D. Larsen"). Those two steps move to one of the three.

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
   step in the sheet, the same two in the DM, the withdrawals step in the sheet and the Linear release issue. The
   bulk-close issue's due date is not graded (each fact on two surfaces at most).

5. **Why only one answer** (what in the records settles every borderline item and every fork):
   David's thread reply is the latest word on notice (2024-04-04, after his own sheet note of 2024-04-03), it is
   specific (30 days, Thread's approval of the email first), and the two base records on charge card closures agree
   on 30 days. The close date has one rule: on or after the email date plus 30 days; the email date has one rule:
   after Thread approves it. Any close date at least 30 days after the email is accepted, never one exact day.
   Anthony's reply and ENG-3047's Product Sign Off state settle that withdrawals are not live; both valid remedies
   (release before the closures, or the vendor-payment route until it ships) are accepted. The memo and David's
   goodbye settle who is left, and any of the three may own the email and the bulk close. Partner and customer
   contact (Vaya, Unit, Thread, customers) stays out of the deliverable: Corey asks for the plan, and his 2024-04-05
   message keeps partners for himself.
```

## Rules the /prompt review applies

From the rule register. *yes* and *partly* are what `/create-prompt-writing check` checks after you write; *no* needs your own reading.

- [yes] `prompt.no_tool_names` — The prompt names no MCP tool or parameter.
- [yes] `prompt.no_meta_terms` — The prompt uses no task-creation or evaluation term such as rubric, oracle event, failure mode, pass@1 or verifier.
- [yes] `prompt.no_server_or_tool_wording` — The prompt does not call an app a server or a tool.
- [yes] `prompt.no_markdown` — The prompt has no Markdown headers, bullets, bold or numbered steps.
- [yes] `prompt.absolute_dates` — Every date in the prompt is absolute; relative phrases such as 'last week' or 'by Friday' are not used.
- [yes] `prompt.required_reads_reachable` — Every read the task requires is reachable by the persona at the slice; this is a hard gate of /prompt. _(PY-9 review skill)_
- [partly] `prompt.no_llm_syntax_cluster` — The prompt shows no cluster of model-writing signals: chains of three or more 'and', stacked possessives, formal run-ons of 45 words or more, clustered passive voice.
- [partly] `prompt.past_events_before_clock` — Nothing the prompt presents as past is dated after the slice clock; future deadlines are allowed.
- [partly] `prompt.no_internal_ids` — The prompt holds no internal id a colleague would not know.
- [partly] `prompt.no_answer_key_clause` — The prompt states the job and leaves conflict rules to the records and the rubric.
- [partly] `prompt.names_destination` — Where the persona would know it, the prompt names the channel, document or recipient the output goes to.
- [partly] `prompt.no_error_or_async_mention` — The prompt never announces an injected error or an async wait.
- [partly] `prompt.async_no_exact_ids` — On an Async Tool Calls task the prompt gives no exact document, ticket or channel id or title that allows a direct fetch.
- [partly] `prompt.no_exact_title_collapse` — Naming an exact document title, channel id or ticket id in the prompt removes the discovery work.
- [partly] `prompt.spans_required_apps` — The prompt's work spans every required app.
- [partly] `prompt.ugt_writes` — For every write, the service, the exact place, the recipients and the required contents are unmistakable.
- [partly] `prompt.premise_visible` — Every record the prompt refers to exists and is visible to the persona at the slice clock.
- [partly] `prompt.facts_true` — The prompt states nothing false about the universe: one major factual error, or two minor ones, fails.
- [partly] `prompt.naturalness_red_flags` — The naturalness screen flagged five things: document formatting, polished connectives, enumerated deliverable specifications or preservation rules, even and symmetric sentence lengths, and staged errors (planted typos, broken spacing, invented emoji). _(earlier project; unconfirmed in PY-9)_
- [partly] `prompt.no_spec_sheet_triggers` — Two spec-sheet triggers fail a prompt: enumerated deliverable contents (one row per claim, every column), count breakdowns (broken out by status and by decision), or format rules that restate a seeded page. Keep the ask and the destination; leave the details in records. _(earlier project; unconfirmed in PY-9)_
- [partly] `prompt.no_method_chain` — Each of these failed as contrived on its own: a hidden destination the persona would know, a trap hint or riddle, a plausibility hedge (if my date or channel is off, use the message that is actually there), audit-catalogue verbs (reconcile, classify, rank), if / but-not / then-also chains, and a first-then-finally method. _(earlier project; unconfirmed in PY-9)_
- [partly] `prompt.no_unsettled_base_conflict` — No single-answer ask stands on a base contradiction that is unsettled at or before the slice clock. _(PY-9 review skill)_
- [no] `prompt.written_by_hand` — The prompt is written from scratch by a person; no model drafts or polishes it.
- [no] `prompt.no_trap_hint` — The prompt does not point at the trap or pose a riddle.
- [no] `prompt.no_spec_voice` — The prompt is a plain colleague request, not spec, audit or compliance language.
- [no] `prompt.no_staged_typos` — Clean spelling is fine; staged typos and invented workspace emoji are not.
- [no] `prompt.every_sentence_needed` — Every sentence of the prompt is needed; no unrelated request is bolted on.
- [no] `prompt.persona_voice` — The prompt reads as the assigned persona typing informally, within what that role would plausibly handle.
- [no] `prompt.clear_ask` — The ask is clear and its instructions do not contradict each other.
- [no] `prompt.unique_ground_truth` — Two reasonable readings never lead to different writes, recipients, counts or filing places when the rubric accepts only one.
- [no] `prompt.ugt_labels` — Every borderline item fits exactly one of the labels the agent has to assign.
- [no] `prompt.ugt_sets` — Any set the prompt names has a clear in-or-out boundary in the data.
- [no] `prompt.ugt_evidence` — What counts as proof (approved, shipped, resolved) is unambiguous in the records.
- [no] `prompt.ugt_time_and_method` — Time zone, inclusive or exclusive cut-offs, formulas and tie-breakers are settled in the records or said plainly.
- [no] `prompt.competing_values_settled` — Competing values are settled in the data unless the assigned failure mode is 'Fails to list contradiction'.
- [no] `prompt.reference_files_attached` — Reference files uploaded in the task builder are also attached in the Eval Portal for /prompt and /oe.
- [no] `prompt.dataset_similarity` — A prompt too similar to an existing task in the dataset is stopped by a similarity gate before it is scored. _(PY-9 review skill)_
- [no] `prompt.forks_settled_by_record` — Every material fork (two fair readings that change a status, category, membership, destination or write) is settled by a dated, persona-visible record added through injection; accepting either reading in the Oracle Events or rubric, or adding a prompt sentence aimed at the fork, does not settle it. _(earlier project; unconfirmed in PY-9)_
- [no] `prompt.no_fork_fix_in_prompt` — A per-case instruction added to the prompt to settle a fork clears Unique Ground Truth but then fails as contrived (an if-chain and a trap hint); removing it without moving the rule into a record brings the fork back. _(earlier project; unconfirmed in PY-9)_
- [no] `prompt.rules_hold_at_edges` — Apply every rule sentence to every item class at its edges (confirmed but still running, requested but unconfirmed, no stop date); a rule keyed to a date needs that date on every item it touches; a collective label needs a record saying what it includes. _(earlier project; unconfirmed in PY-9)_

## Your own rules

Set by you, not by a PY-9 document (`references/Docs/Owner_Rules/OWNER_RULES.md`). The check blocks on them.

- `qc.no_em_dash`: No em dash appears in any text submitted with a task: the prompt, the Oracle Events, the human-time lines, the rubric rows (title, justification, evidence), the all-fail justifications, or text the injection SQL writes.
- `qc.disclosed_ai_drafting`: 04_Prompt.txt, 08_Oracle_Events.md, 09_Rubrics.json and 05_Human_Time.md may be drafted by the pipeline in this workspace, openly and disclosed; the portal's detector and QC risk is the team's.
- `qc.allfail_drafting`: 11_AllFail_Audit.md is drafted by the pipeline, openly and disclosed, in the structure and length the earlier project used: an intro line with the counts, one block per valid all-fail (the criterion title and one 200 to 1400 character paragraph whose first sentence names the figure), and a not-justified line per invalid row; plain text, no markdown.
- `qc.known_issues_hard_fail`: The checks for the platform's known data issues (the nine data gaps and the 36 base contradictions) block from the first day; a contradiction or gap the task touches is disposed of in the decision map before the next stage.
- `qc.hardness_guide_followed`: Every task follows the hardness guide (guideline 04): its trap plan names a pattern of the assigned failure mode, its careless and careful paths, its placement, its right and careless answers and the outputs they change, and the checks a program can decide on it block from the first day.

## Known data issues

From the platform's known-base-issues file (`references/Docs/Known_Data_Issues/Known_Data_Issues.md`). A breach is a hard fail, and the checks block on one (owner rule O04). `python3 -I Task_Authoring/tools/known_issues.py <label>` lists all of it.

Base contradictions the design touches:

- **B24** (S4, 2023-10-24) Deposit accounts status: Oct 3 copy claims "products today include bank accounts" vs. Nov launch plan / waitlist. _Seen in the assigned storyline._ Decision map: "not touched, the task is set in April 2024, when deposit accounts are live and funded (the memo's 24 funded accounts; base deposit openings such as Johnnys Excavating LLC on 2024-03-14); nothing asks or grades their October or November 2023 status"
- **B06** (S2, 2021-10-19) Charge card launch status: Card called "launched" / "live" in 2021, then "planned" / "beta" in 2022 (2022-03-12). _Seen in decision-map lines 1 to 5._ Decision map: "not touched, "live" in this task is whether the withdrawals change ENG-3047 reached production in April 2024; the charge card's 2021 and 2022 launch status is neither asked nor graded"
- **B10** (S3, 2022-07-08) Card product type: Same author calls the product a "revolving card" and later a "charge card". _Seen in decision-map lines 1 to 5._ Decision map: "not touched, "charge card" appears only to say what the 2023 sunsetting test page and David's 2024-03-06 note were about (charge card closures, as the base records name them); whether the card is revolving or charge is neither asked nor graded"
- **B19** (S4, 2023-07-25) QuickBooks integration: "Recent launch of QuickBooks integration" (Sep 2022) conflicts with "not live" (Nov 2022). _Seen in decision-map lines 1 to 5._ Decision map: "not touched, "not live" in this task is the withdrawals change ENG-3047; nothing in the task is about the QuickBooks integration or its 2022 launch status"
- **B27** (S4, 2024-01-29) Anthony N. Tran status: Slack roles/invites describe him as an "employee" while Turing last-day email shows staffed contractor. _Seen in decision-map lines 1 to 5._ Decision map: "not touched, Anthony N. Tran appears only as ENG-3047's assignee and as one of the three who stay (the memo's "Brandi D. Larsen"; his own DM of 2024-04-04, 410f1d6df567672a892b96003b248a19: "having enough faith in me to keep me around"); his employment type is neither asked nor graded, and no last day is used for anyone"

What follows from them here:

- No single value is asked for, expected or graded where the base records contradict each other, unless a superseding authoritative record in the Records list settles it or the task grades listing the contradiction
- **Q1** Notion created and edited stamps prove no order: a timeline is anchored in Gmail, Slack, Linear or GitHub _(decision map: "the Notion records are used for their content only (the memo: the shutdown, the team of three, 24 funded deposit accounts; the sunsetting test page: more than 30 days notice); no date or order is taken from their stamps; the order of events rests on Slack timestamps and the sheet's created time (David's sheet note 2024-04-03, his reply 2024-04-04, Anthony's reply 2024-04-05, Corey's ask 2024-04-07)")_
- **Q2** the time of the agent's own write is wall-clock time: no Oracle Event and no rubric row states or grades it
- **Q3** a Slack file serves only its metadata: every deciding fact also stands as message text
- **Q4** about one pull request in ten serves its commits: nothing rests on a commit or a diff without a check that this one loads
- **Q5** card, bank, tax, government and medical numbers and secrets are `<REDACTED_…>` markers: no value behind one is expected
- **Q6** the CEO's Slack user id also carries the CTO's and engineers' messages: attribute a message only from its context _(decision map: "c94704df1547f99baba4a8458d811726 is Corey's: in D03HMBC11DK Michelle posts as U8CZ7843WFX (her messages at 13:27 and 13:29 the same morning), and this reply under UMQQFP6BKKN answers her about Vaya and keeps the partner update for himself ("I'll give them an update later this month"), the CEO's role; the seeded ask in the same DM is Corey's on the same basis")_
- **Q7** Corey acts through `corey.combs2@gmail.com`; copy every address exactly from the record
- **Q9** Anthony N. Tran's GitHub handle is `anthonytran`; customer and vendor names are written exactly as the records write them; an empty mailbox returns nothing, not an error; nothing is dated after the slice clock

## Trap plan (hardness guide)

From `## Trap plan` in Working_Files/01_Decision_Map.md (owner rule O05; `python3 -I Task_Authoring/tools/hardness.py <label>`).

- pattern: Next actor & premature send / calendar collision; Hidden blocker / code against flattering claim
- stack: Trusts wrong record + Deliverable conflicts evidence
- careless path: reads Corey's ask and David's sheet (email 2024-04-08, close 2024-04-22, "Unit: two weeks' notice is standard", David as owner), takes Corey's assumption that withdrawals went out with this week's release, and writes that plan back with new owners at most
- careful path: questions the sheet's two-week note and finds David's later thread reply in his DM with Michelle (Thread: 30 days, and approval of the email first); checks whether withdrawals really went out and finds ENG-3047 in Product Sign Off and Anthony's reply that it was never released; checks who is left in the memo and David's goodbye
- placement: David's correction is a thread reply under his unrelated 2024-04-02 message about the premium banking tiers; Anthony's release state is a thread reply under his 2024-04-02 message in another DM; neither is restated in the ask or the sheet
- right answer: close at least 30 days after the customer email | email after Thread approves it | release ENG-3047 before the closures | vendor-payment route until withdrawals ship
- careless answer: close on 2024-04-22 | email on 2024-04-08 | customers use the withdraw feature
- cascade: the close date in the sheet's Plan tab; a Thread approval step in the sheet; the close date in the DM to Corey; the approval step in the DM; a withdrawals step in the sheet; a Linear issue or ENG-3047 update for the release

- The prompt carries none of the trap: not the right or careless answer, not the careful path, not where the deciding record sits. One natural ask; the traps live in the data (guideline 04 sections 1 and 2b). The check warns on a right or careless answer in the prompt.

## Before /prompt

Run `/create-prompt-writing check` once the prompt is written. Then, in the Eval Portal chat, ask the four self-check questions of guideline 04 section 4 (shallow path, single record, decision flip, fork check).
