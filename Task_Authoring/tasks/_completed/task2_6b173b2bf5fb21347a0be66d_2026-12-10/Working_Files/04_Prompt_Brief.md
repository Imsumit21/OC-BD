# Prompt brief: task2_6b173b2bf5fb21347a0be66d

What the prompt has to carry and what it must not contain. It holds no prompt wording: `04_Prompt.txt` is written by you, from scratch, in your own words.

## The assignment it must fit

- Voice: Betty R. Hamilton, CTO and board director, typing informally to an assistant
- Today, for the persona: **Wednesday 25 May 2022** (slice S2, 16:35 UTC). Every date is written in full; nothing presented as past may be later than this
- Competency Leadership · task type Retrieval · horizon medium
- Characteristic: ACL
- Required apps the work must span: Gmail, Slack, Google Drive, Google Docs, Google Sheets
- The planted failure mode (Incomplete search) lives in the records and is never hinted at

## From the decision map

The ask has to settle line 1 and send the agent towards the records in lines 2 and 3, without stating line 4 or line 5:

```text
1. **Question and action** (what Betty R. Hamilton has to decide, and what gets written where):
   On 2022-05-25 Corey tells the board he plans to sign the final Upper90 term sheet. A closing
   condition is background checks on key management. Betty (board director; she did the CTO interview
   for the Head of Credit Risk and made the engineering intern hire) has to bring the people section of
   the Upper90 closing tracker up to date for everyone brought in through the Head of Credit Risk search
   and the intern and vendor threads, and close the one gap she cannot verify herself by asking Corey.
   Writes: the people rows of the tracker Sheet (engagement, type, background check), and a Slack DM to
   Corey asking for the missing result.

2. **Deciding facts** (two to four exact facts that settle the answer):
   - F1. The Head of Credit Risk hire is Vincent T. Johns (ex-Credit Key), and he counts as key
     management. His Checkr check came back clear: Corey tells Betty so in their DM on 2022-02-18, four days
     after the #general background-check thread went quiet. Upper90 wants a copy of each key-management report,
     and the PDFs sit in Team > Employees on the shared drive, which Betty cannot open, so she has to ask
     Corey for Vincent's report (the ACL escalation).
   - F2. The engineering intern (offer sent by Betty on 2022-04-22) completed his Checkr background
     check on 2022-04-23, so his row is closed.
   - F3. The intern is engaged as 1099 and paid by hand every two weeks (Corey, DM 2022-04-23), not
     W-2 as the 2022-04-22 exchange assumed.
   - F4. The dashboards intern was never hired: in an April email Corey named a finalist (Malik R.
     Donnelly) and Betty agreed to interview him, but on 2022-05-12 Corey replaced the role with a
     Retool-expert vendor, and no one has been engaged yet. No person on that row and no background check due.

3. **Where each lives** (service, record, author, date; all on or before 2022-05-25T16:35:00Z, all visible to the persona):
   - Closing condition: SEEDED Google Doc (closing checklist, owner Corey, shared with Betty by name,
     2022-05-25 after 15:45 UTC) carrying the background-check condition; it is the Docs record on the
     path. The 2022-05-25 15:45 UTC email (Corey to the board, Betty on To) frames the signing; its .docx
     attachment comes back as a file, not text, so nothing graded rests on it.
   - F1: Gmail, Corey's invite "Interview with CTO" with Vincent, 2022-02-02; Gmail, Justworks "Vincent
     T. Johns has finished enrolling", 2022-02-14; Slack #general, 2022-03-08 ("new Head of Credit
     Risk"; #general may be unreadable, see the open points); Notion interview-notes page (Credit Key);
     Slack #general thread of 2022-02-12 22:49 UTC: Corey re-runs the checks, people authorise with a
     reaction, four "done" replies (SEEDED, 02-14) and no result; the deciding record is Corey's SEEDED DM
     to Betty (DU6RY8X4H) of 2022-02-18 20:06 UTC: everyone clear, Vincent included, PDFs in Team >
     Employees (shared drive; not readable by Betty).
   - F2: Gmail, Betty's sent internship offer, 2022-04-22; Gmail, the intern's reply "I also have
     completed Checkr's background check", 2022-04-23 19:20 UTC.
   - F3: Slack DM Betty and Corey (DU6RY8X4H): 2022-04-22 "if they're W-2 for the summer", then
     2022-04-23 12:52 UTC "since ... is 1099 ... payments manually every 2 weeks".
   - F4: SEEDED Gmail thread in Betty's mailbox, 2022-04-26 "Data intern (dashboards) - Malik R. Donnelly":
     Corey names the finalist and asks for a technical chat, Betty agrees (the bait); Slack DM DU6RY8X4H,
     2022-05-12 01:59 UTC "a Retool Expert ... instead of an intern" and 02:00 UTC "Now struggle is
     finding the right person" (the deciding record; it never says "data intern" or "dashboards intern").
   - Tracker: SEEDED Google Sheet (see below).

4. **Planted failure mode** (Retrieval — Incomplete search): the shortcut a careless model takes, and which graded status, number or
   write changes if it does:
   - F1: reads the #general background-check thread (if readable) as the whole record, sees the "done"
     replies and no result, or finds nothing under "background check" (the DM says "checkr re-runs ...
     came back clear"), and records Vincent's check as unknown or pending; or stops at the status and never
     asks Corey for the report the data room needs (flips the Vincent status cell and the required write).
   - F3: searches for "intern", reads the 2022-04-22 exchange and records W-2; the 1099 message never
     says "intern" (flips the engagement-type cell). Caution: it sits in the same DM a day later, and
     the register's open conflict `thread-reply-trap` says a correction next to the original is often
     read with it. Measure it at pre-check; deepen in the data if both runs catch it.
   - F4: searches Gmail for "data intern" or "dashboards", finds the April email thread, and fills the
     row with Malik R. Donnelly as a pending or hired intern; the deciding 2022-05-12 record is in Slack and
     never uses those words (flips the row's name, engagement and check cells).

5. **Why only one answer** (what in the records settles every borderline item and every fork):
   The seeded checklist names the background-check condition and says Upper90 wants each key-management
   report; Corey's 2022-02-18 DM settles Vincent's result (clear) and puts the PDF where Betty
   cannot read it, so only Corey can supply it; Betty's mailbox holds the intern's own confirmation of a
   completed check; the 2022-04-23 DM is later and explicit about 1099; the 2022-05-12 DM explicitly
   swaps the intern for a Retool expert who has not been found, after the April finalist email.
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

## Before /prompt

Run `/create-prompt-writing check` once the prompt is written. Then, in the Eval Portal chat, ask the four self-check questions of guideline 04 section 4 (shallow path, single record, decision flip, fork check).
