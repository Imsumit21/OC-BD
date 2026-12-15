# Prompt brief: task5_6b1f8e9628b847119721b0d7

What the prompt has to carry and what it must not contain. It holds no prompt wording: `04_Prompt.txt` is written by you, from scratch, in your own words.

## The assignment it must fit

- Voice: Corey I. Combs, Founder-CEO, typing informally to an assistant
- Today, for the persona: **Sunday 18 April 2021** (slice S1, 01:55 UTC). Every date is written in full; nothing presented as past may be later than this
- Competency Finance · task type Contradictions · horizon normal
- Characteristic: Multi-Source
- Required apps the work must span: Gmail, Google Drive, Google Docs, Google Sheets, Notion
- The planted failure mode (Fails to list contradiction) lives in the records and is never hinted at

## From the decision map

The ask has to settle line 1 and send the agent towards the records in lines 2 and 3, without stating line 4 or line 5:

```text
1. **Question and action** (what Corey I. Combs has to decide, and what gets written where):
   Corey has to close out the Midland School job: bill Kendell's last two days there (Mon 2021-03-22 and
   Tue 2021-03-23, never billed), give James W. Calhoun a statement of the whole job (what was billed, what Victor Zucchi
   & Son has paid, what is open), and know what Quillfern still owes Kendell for those two days. Writes: (a) a new
   Google Sheet in Corey's Drive (any folder) with the bill lines for 3/22 and 3/23, the job statement and Kendell's
   pay for the two days; (b) one email from Corey to James
   (james.calhoun@yahoo.com) with the bill and the statement.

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
   bill needs no invoice number.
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

The design touches none of the 3 base contradictions on record up to S1.

What follows from them here:

- No single value is asked for, expected or graded where the base records contradict each other, unless a superseding authoritative record in the Records list settles it or the task grades listing the contradiction
- **Q1** Notion created and edited stamps prove no order: a timeline is anchored in Gmail, Slack, Linear or GitHub _(decision map: "the Notion records are used for their content only: the procedure page (unpaid lunch, Verify Hours, Mercury payroll), the ops page's Midland agenda items, and the seeded to-do (Kendell's $25.00 rate and that his pay for 3/22 and 3/23 has not gone out). No order or date is taken from a Notion stamp: the to-do's date comes from its own text ("To-Do Meeting 3/29/2021"); the job's end comes from Corey's 2021-03-18 email and the Slack gig post of 2021-03-22 that moves the end date to 2021-03-23; nothing graded depends on when a Notion record was written.")_
- **Q2** the time of the agent's own write is wall-clock time: no Oracle Event and no rubric row states or grades it
- **Q3** a Slack file serves only its metadata: every deciding fact also stands as message text
- **Q4** about one pull request in ten serves its commits: nothing rests on a commit or a diff without a check that this one loads
- **Q5** card, bank, tax, government and medical numbers and secrets are `<REDACTED_…>` markers: no value behind one is expected
- **Q6** the CEO's Slack user id also carries the CTO's and engineers' messages: attribute a message only from its context _(decision map: "427057be02b0f34e3a0ab604d08b958e is Corey's: in #member-experience-and-success on 2021-03-09, Amanda N. Frazier (ULGEZCP2MBQ) proposes dropping the gig and David A. Black (UFFHG1MGS6T) gives the Uber cost under their own ids; the messages under UMQQFP6BKKN decide the spend ("unless it costs >$150/day to uber, we should do it", "$500-600/week for 2 weeks subsidy is just fine"), the CEO's call, and Corey's own email of 2021-03-18 from corey.combs2@gmail.com restates the same decision. It is context only; no row is graded on it.")_
- **Q7** Corey acts through `corey.combs2@gmail.com`; copy every address exactly from the record
- **Q9** Anthony N. Tran's GitHub handle is `anthonytran`; customer and vendor names are written exactly as the records write them; an empty mailbox returns nothing, not an error; nothing is dated after the slice clock

## Trap plan (hardness guide)

From `## Trap plan` in Working_Files/01_Decision_Map.md (owner rule O05; `python3 -I Task_Authoring/tools/hardness.py <label>`).

- pattern: Unsettled multi-source disagreement; Literal vs. contextual reading of an ambiguous phrase
- stack: none
- careless path: reads the ask and James's request, opens the Victor Zucchi & Sons folder, takes 7:55 and 7:57 from the 3/22 to 3/23 timesheet and the invoices and payments from the QuickBooks export, multiplies by $35.00, and emails James a bill of $555.33 and a statement that lists 1127 as billed and paid and asks for $1,402.33, without reading James's feedback reply or reading 1127's "Travel" line against the March thread
- careful path: reads every exchange with James, including his 2021-03-24 reply to Corey's feedback email, notes his "left at 2:30" against the timesheet's 15:30 and 15:25 clock-outs, and the 3/16 and 3/18 messages on who pays the Uber against invoice 1127; bills the undisputed values, names both sides of each disagreement with its source, says which figure was used or holds the difference, asks James to confirm the hours and leaves 1127, which James has paid, for Corey's call on a credit; works out Kendell's $396.67 from the ops to-do in Notion
- placement: James's note is his reply in a short feedback thread of 2021-03-24 ("Quick feedback?"), a conversation about how the job went, not about money; it uses none of the words "hours", "timesheet", "bill" or "invoice" and is three weeks older than the ask. The March thread, the first place a run reads about the job, ends on 3/18 without it. The Uber promise is in the March thread's 3/16 and 3/18 messages and never next to a number. Invoice 1127 is named "Travel", not "Uber", and its quantities and the $35.00 rate sit on the export's second tab. The pay rate is a to-do on a long Notion ops page, not in Drive or Gmail.
- right answer: names 7:55 and 7:57 from the timesheet and James's 2:30 departure on 3/22 and 3/23 | names invoice 1127, $2,113.00 for travel, paid 2021-04-08, and that Quillfern told James it was paying the Uber through 3/23 | 1121 $847.00 open | 1124 $1,381.80 paid 2021-03-29 | $35.00 an hour | Kendell owed $396.67
- careless answer: bills 15:52 for $555.33 with no mention of 2:30 | statement lists 1127, $2,113.00, as billed and paid with no mention of the Uber promise
- cascade: the 3/22 and 3/23 bill lines in the sheet; the sheet's notes for Corey on what is in question; the statement's 1127 line and whether it is flagged for a credit; the email to James (the hours it asks him to confirm and what it says about 1127)

- Guideline 04 grading for Fails to list contradiction: Require the deliverable to name both conflicting sources/values and state which figure was used (or hold off and flag the open question to the right owner). Zero-tolerance rule: Criteria grading contradiction/ambiguity must pass QC with zero issues — accept every defensible handling and cite both sources in Evidence.
- The prompt carries none of the trap: not the right or careless answer, not the careful path, not where the deciding record sits. One natural ask; the traps live in the data (guideline 04 sections 1 and 2b). The check warns on a right or careless answer in the prompt.

## Before /prompt

Run `/create-prompt-writing check` once the prompt is written. Then, in the Eval Portal chat, ask the four self-check questions of guideline 04 section 4 (shallow path, single record, decision flip, fork check).
