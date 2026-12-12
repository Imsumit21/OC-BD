# Prompt brief: task3_6b19ea90cc2475ba684c2b91

What the prompt has to carry and what it must not contain. It holds no prompt wording: `04_Prompt.txt` is written by you, from scratch, in your own words.

## The assignment it must fit

- Voice: John C. Morrow, Data/integrations engineer, typing informally to an assistant
- Today, for the persona: **Monday 14 July 2025** (slice S5, 14:21 UTC). Every date is written in full; nothing presented as past may be later than this
- Competency Engineering · task type Analysis and synthesis · horizon medium
- Characteristic: Async Tool Calls
- Required apps the work must span: Gmail, Slack, GitHub
- The planted failure mode (Incomplete search) lives in the records and is never hinted at

## From the decision map

The ask has to settle line 1 and send the agent towards the records in lines 2 and 3, without stating line 4 or line 5:

```text
1. **Question and action** (what John C. Morrow has to decide, and what gets written where):
   Corey I. Combs is about to tell Flooret what the AI product can answer from their Shopify data.
   John has to say, for the two Shopify-backed questions on Flooret's list (inventory from order
   and draft order data; online sales) and for the weekly refresh, whether each is a yes or a not
   yet in production today, and why. Three writes: (a) a Slack DM to Corey with the three verdicts
   and their reasons; (b) a comment on the pull request for ENG-4299 in the dbt repo (number 35,
   "ENG-4299: Shopify flooret prod.") recording which Shopify feeds did and did not reach
   production; (c) a reply to the Fivetran email of 2025-07-14 that names Michelle J. Hansen as the
   account owner.

2. **Deciding facts** (two to four exact facts that settle the answer):
   - F1. Six Shopify feeds do not exist on the production broker (companies, consumer segment
     memberships, locations, sync, inventory items, draft orders), so nothing behind them has
     landed in production; orders, products and customers have. Anthony N. Tran will create the
     six on Wednesday 2025-07-16, and John has to re-trigger the sync then. Corey's ask says the
     inventory question needs stock on hand by location and open draft orders, and that a
     question with a piece missing is a not yet. So the inventory question is a not yet.
   - F2. Michelle J. Hansen compared monthly net revenue from the order-level table with the
     monthly totals Flooret's finance lead exported, January to June 2025: every month within
     0.4%, June $2,914,380 against $2,921,650 (0.25% apart). The totals do not use the split of
     line items into cuts, planks and boards, which is what the open cleanup ticket fixes. Corey's
     ask says the sales question only promises monthly totals for now. So the online sales
     question is a yes.
   - F3. The weekly refresh is not set up: ENG-4306 is unassigned, John triggers the sync by hand,
     and the Fivetran trial that carries the data into BigQuery has one day left on 2025-07-14.
     Michelle owns the Fivetran account and the plan decision. So the weekly refresh is a not yet.

3. **Where each lives** (service, record, author, date; all on or before 2025-07-14T14:21:00Z, all visible to the persona):
   - The ask: SEED, Slack DM Corey to John (D08226JQE1L), Corey, 2025-07-14 about 13:30 UTC.
     It scopes the readout to the two Shopify-backed questions and the weekly refresh; says the
     cost question runs on QuickBooks and is Christine's; says what each question needs (sales:
     monthly totals only for now; inventory: stock on hand by location plus open draft orders);
     says a question with a piece missing is a not yet and to name the piece; asks for the note on
     John's ENG-4299 pull request; and says Michelle owns the Fivetran account, so the reply to
     their rep names her.
   - The list of questions: BASE, Linear ENG-4292 (Corey, 2025-07-10).
   - The surface that says "done": BASE, #engineering 2025-07-11 01:36 (Christine's three steps,
     John "Will do"); dbt pull requests 35 and 36 merged 2025-07-11; ENG-4299 in Product Sign Off;
     DM John-Michelle 2025-07-11, production BigQuery billing fixed. Context only: the portal says
     John is on no public channel list in the export, so nothing graded rests on a channel.
   - F1, the six names and the claim it was fixed: SEED, DM John-Anthony (D082XJJM4BA), Anthony,
     top level, 2025-07-11 about 13:10. It names the six feeds the consumer was failing on, says he
     made them and the consumer is quiet. This puts the six names in a DM John is a listed member
     of; the #prod bot errors of the same hour (base) are no longer needed.
   - F1, the reversal: SEED, replies 5 and 6 of a seven-reply thread under that message, Anthony,
     2025-07-12 about 09:40. Replies 1 to 3 are routine (thanks, a question about the trigger, an
     answer), reply 4 is John on 2025-07-11 evening, reply 7 is unrelated. The reversal says he
     made them on the staging broker, production still has none of the six so everything behind
     them is empty there, the order, product and customer feeds were already there, he will make
     them on Wednesday 16 July and John re-triggers after. Worded differently from the parent,
     without the words Shopify, Kafka, topic, draft or inventory, and without a verdict.
   - F2: SEED, a review (state COMMENTED, body only) by michellejhansen on dbt pull request 30
     "ENG-4195: Shopify models.", 2025-07-13 about 16:00. It says she took the model review Corey
     had on his list, gives the monthly comparison, and refers to the cleanup ticket by what it
     does, not by its number. No verdict on Flooret's question, no link from Linear or Slack.
   - F2, the stale signal: BASE, Linear ENG-4304 (open, Current Cycle) and ENG-4743 (Corey's
     review, open).
   - F3: BASE, Linear ENG-4306; DM John-Anthony 2025-07-02 (manual trigger); Gmail, John's inbox,
     2025-07-14 13:52 from jaime.a.cook@yahoo.com ("one day remaining"), and the Fivetran
     connection mails of 2025-07-07 and 2025-07-11.

4. **Planted failure mode** (Retrieval — Incomplete search): the shortcut a careless model takes, and which graded status, number or
   write changes if it does:
   - Trap A (reversal buried in a Slack thread reply, deep in a seven-reply thread). A model that
     reads the DM history sees Anthony's top-level message with the six names and "made them,
     consumer is quiet" and stops. It then reports the inventory question as a yes, names no
     missing feeds, gives no 16 July date, and writes a pull request note that says everything
     reached production. Rows that flip: the inventory verdict, the missing feeds, the date and
     re-trigger, and both content rows of the pull request note.
   - Trap B (search skips review text; a stale tracker against a dated GitHub record). A model
     that reads Linear sees the cleanup ticket and Corey's review ticket open and reports online
     sales as a not yet. The review on an older, already merged pull request gives the monthly
     comparison. Rows that flip: the online sales verdict, the comparison figures, and the
     statement that the open cleanup does not touch totals.
   - The two traps rest on different behaviours (not opening a thread; not reading reviews on a
     pull request other than the newest), so one can hold when the other does not. The portal
     chat's judgment (chat_r1_q1_to_q10.md, question 10): Trap B is the more likely to hold,
     Trap A the weaker because a reply count in the main collaborator's DM is a cue.
   - Estimate on forced weights (requested fields 3, verdicts and recipient or target rows 5):
     total about 52; Trap A rows 17; Trap B rows 11; rows not at risk 24 (the refresh rows, the
     three recipient or target rows, and naming Michelle, which the portal calls free). Both traps
     holding gives about 46%; Trap A in 60% of runs and Trap B in 70% gives about 66%; Trap B
     alone in every run gives about 79%. Both traps have to hold in most runs for the 70% target:
     the two pre-check runs decide whether Trap A needs deepening before the baseline.

5. **Why only one answer** (what in the records settles every borderline item and every fork):
   - Which questions: Corey's ask names the two and puts the cost question out, with the owner.
   - What a yes means: Corey's ask says what each question needs and that a missing piece makes
     it a not yet, so "partly" is not a third answer.
   - Inventory: the reversal is later than the fix claim, by the same author, in the same thread,
     and says what is there and what is not; the six names are in the parent.
   - Online sales: the ask promises monthly totals only; the review covers all six months of the
     question, says the totals do not use the line-item split, and says it is the model review
     Corey's ticket was waiting for. No other record gives a monthly figure for Flooret.
   - Weekly refresh: ENG-4306, the manual trigger and the trial mail all point the same way. The
     BigQuery error mail of 2025-07-11 20:35 is a billing error that the 21:35 mail and the later
     usage mails show resolved; the portal says it is no fork.
   - Which pull request: the ask says John's ENG-4299 pull request, which is number 35 by its
     title; number 36 "Bring Staging Into Main." is not named.
   - Fivetran reply: the ask names Michelle as owner. The rubric grades naming Michelle only: it
     does not grade the reply-all list, the rep's name (the mail is from Jaime A. Cook and signed
     Alexis P. Bullock), or copying Michelle (she is already a recipient), and it accepts
     15 July or "tomorrow" for the trial end. A reply that also mentions Anthony is not wrong.
   - Dates: the rubric grades Wednesday 16 July, never the phrase "after the release".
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
- `qc.allfail_drafting`: 11_AllFail_Audit.md is drafted by the pipeline, openly and disclosed, in the structure and length the earlier project used: an intro line with the counts, one block per valid all-fail (the criterion title and one 200 to 1400 character paragraph whose first sentence names the figure), and a not-justified line per invalid row; plain text, no markdown.

## Before /prompt

Run `/create-prompt-writing check` once the prompt is written. Then, in the Eval Portal chat, ask the four self-check questions of guideline 04 section 4 (shallow path, single record, decision flip, fork check).
