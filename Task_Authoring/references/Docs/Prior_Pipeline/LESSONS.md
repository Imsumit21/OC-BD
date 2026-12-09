# Lessons carried over from the earlier pipeline

The earlier pipeline (`~/Source/Outlier/OC/Task_Authoring`) was built for the HarmonyGames project on the same
platform. Over 20 tasks and about 330 stored Eval Portal reports it recorded what the reviews actually failed.
This file keeps the lessons that still apply to PY-9, read on 2026-12-09.

**PY-9 wins every disagreement.** Each lesson says how it stands against the PY-9 guidelines, the Changes
notes and the PY-9 review skills in `claude/skills/`:

- *carries over*: nothing in PY-9 contradicts it.
- *adapted*: the idea holds, the detail was changed to fit PY-9.
- *unconfirmed*: it may hold; nothing in PY-9 confirms or contradicts it yet.

None of these is a PY-9 rule until a PY-9 report shows it. In `rule_register.json` they carry
`origin: prior-project` and `confirmed_in_py9: false`; severities are what the earlier portal gave.
The source paths point into the earlier project's folder, which is not part of this repository.
The numbers are the ones the lessons had when they were collected; gaps are lessons not carried over.

The earlier project's numbers behind these lessons: /prompt passed outright in about 4 of 10 rounds and /rubric
in about 2 of 10; the commonest causes of a FAIL were unresolved forks in seeded records, a deciding record on
a path every run sweeps, rubric rows that were not atomic or missed a write, a fix that caused the next
failure, and seeded records that contradicted the base data.

## Lessons

### L01 · prompt · Settle every fork with a record

Every material fork (two fair readings that change a status, category, membership, destination or write) is settled by a dated, persona-visible record added through injection; accepting either reading in the Oracle Events or rubric, or adding a prompt sentence aimed at the fork, does not settle it.

- Seen: 20 of 30 archived /prompt FAILs were unresolved forks; the fork rules were cited in 27 reports.
- PY-9: carries over. PY-9 scores Unique Ground Truth 1–2 or 5 with no middle band; the both-fair exception covers figures only (rounding, PT or UTC day).
- Source: `~/Source/Outlier/OC/Task_Authoring/playbooks/04_Prompt_Writing.md:231-237`

### L02 · prompt · Do not settle a fork inside the prompt

A per-case instruction added to the prompt to settle a fork clears Unique Ground Truth but then fails as contrived (an if-chain and a trap hint); removing it without moving the rule into a record brings the fork back.

- Seen: One task went UGT 2, then Contrived 2, then UGT 2 again, and passed only when the rules were seeded in a DM, a thread and a comment.
- PY-9: carries over. Guideline 04 section 5 says the same: settle the item in the data, do not add a rule.
- Source: `~/Source/Outlier/OC/Task_Authoring/Audit_2026-10-28_Portal_Forensics/PROMPT.md:58-63`

### L03 · portal · Fix the whole family in one round

After a FAIL, change only what the report marks FAIL or Major, and fix every sibling of the same family (same template, author, thread or kind of write) in the same round.

- Seen: Fixing one finding per family per round produced 10 to 14 rounds on several tasks.
- PY-9: carries over. In PY-9 the report's fix text is never pasted into the prompt, Oracle Events or rubrics: those are reworded by hand, or fixed in the matching writing skill's `draft` form (owner rule O02).
- Source: `~/Source/Outlier/OC/Task_Authoring/setup/GEN_EXECUTION.md:285`

### L04 · injection · Search the whole universe before seeding a fact

Before seeding any fact about a vendor, person or account, search for it across the whole slice (every mailbox, channel, sheet, file and attachment), not only the persona's view or the records the task cites.

- Seen: One /injection FAIL listed 8 seeded facts that contradicted records outside the persona's mailbox, after every local check had passed.
- PY-9: carries over. The local search ignores persona access on purpose, which is what this needs.
- Source: `~/Source/Outlier/OC/learnings:111-121`

### L05 · design · Close every open set before writing SQL

Every open set in a rule (what still has to land, which accounts count) needs a closed membership rule, a date cut-off and a full population list before any SQL; after a second /prompt failure in one family, change the rule instead of patching items.

- Seen: One task had about 90 candidates, 14 revisions and three /prompt FAILs before it was abandoned; one clause with no answer behind it produced six forks.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/learnings:707-713`

### L06 · hardness · Keep the deciding record off every swept path

A deciding record must sit off every path a run sweeps anyway: no task keyword in it, not in a container the prompt names, not a root post, not a comment on the item itself, not pointed at, and not the only hit of an obvious search.

- Seen: Every /hardness FAIL in 14 tasks had its deciding record on a swept path; moving four records took one baseline from 81.8% to 40.5%.
- PY-9: adapted. The evidence is from Opus runs; the search habits of Fable 5.2 and GPT 6.2 Astra have to be measured from the first PY-9 trajectories.
- Source: `~/Source/Outlier/OC/Task_Authoring/playbooks/01_Universe_Injection.md:109-112`

### L07 · hardness · A correction in the same thread is read on the way

A correction in the same container or thread as the original is read together with it and settled; place it out of the way (under another parent, in a review comment, in another service) while keeping it tied to the same item.

- Seen: One run solved 495 of 495 lines because the amendment came back in the same read as the original.
- PY-9: unconfirmed. Guideline 04 lists a reversal in a later thread reply as a trap; the earlier project saw whole threads returned in one call. Check what the PY-9 thread tools return before relying on either.
- Source: `~/Source/Outlier/OC/learnings:464-477`

### L08 · rubric · One row per separate write target

Each separate write target gets its own rows, and each target whose content differs gets its own content rows; only template-identical writes may be sampled (one volume row and at most five spot-checks).

- Seen: Three tasks failed /rubric with 17 to 27 Major rows and up to 78 missing outcomes until the rubric was rebuilt per target.
- PY-9: adapted. In PY-9 each target is a weight-0 existence parent with its own property children; the spot-check rule matches guideline 09 section 6.
- Source: `~/Source/Outlier/OC/Task_Authoring/references/platform_rule_delta.json (one-row-per-write, template-only-sampling)`

### L09 · rubric · A count over separate writes is not atomic

A count over separate writes or items is scored not atomic even beside per-item rows; the only count allowed is the single volume row of a spot-check group.

- Seen: Cited in 18 reports as bundled writes; the fix shown was to delete the count row.
- PY-9: unconfirmed. Consistent with guideline 09 section 6 (one criterion for the total of a repetitive batch); whether PY-9 /rubric scores other counts as Major is not yet seen.
- Source: `~/Source/Outlier/OC/Task_Authoring/references/platform_rule_delta.json (count-bundle-v1, bundled_writes)`

### L10 · rubric · No restriction on other targets inside a write row

A write row may not carry a restriction on other targets (no other issue, only, its only post).

- Seen: Flagged in 21 reports; a fix list's own 'only email about the handoff' became the next round's finding.
- PY-9: adapted. The earlier advice to add a separate guard row no longer applies: PY-9 /rubric fails every negative row. Grade the exclusion affirmatively inside a required artifact.
- Source: `~/Source/Outlier/OC/Task_Authoring/references/platform_rule_delta.json (scope_tail, no-guard-without-trap)`

### L11 · rubric · Parts of one write from different sources get separate rows

Parts of one write that come from different sources get separate rows: the state change and the comment text, what happens and by when.

- Seen: One rubric had 34 rows holding a move and a comment in one title: 42 Major rows of 126.
- PY-9: carries over. In PY-9 these are sibling children under one existence parent.
- Source: `~/Source/Outlier/OC/learnings:1006-1008`

### L12 · portal · An /injection pass does not clear /prompt

/injection is a static check; its PASS does not clear /prompt, which re-reads the same records for forks and cross-service coherence. Hold the Oracle Events, rubric and baseline until both pass on the same SQL.

- Seen: Two tasks passed /injection and then failed /prompt at score 2 on the same SQL.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/learnings:209-212`

### L13 · portal · A pass does not carry into a new attempt or evaluator release

A PASS does not carry into a new attempt or a new evaluator release, and unchanged bytes can fail on a fork no earlier round raised; check the report's version lines before treating a changed verdict as something to repair.

- Seen: One prompt passed twice in attempt 1 and failed in attempt 2; ten evaluator releases were seen in two months.
- PY-9: carries over. /task-report stores the review version and policy lines of every report so a change can be seen.
- Source: `~/Source/Outlier/OC/learnings:787-792`

### L14 · prompt · What the naturalness screen flagged

The naturalness screen flagged five things: document formatting, polished connectives, enumerated deliverable specifications or preservation rules, even and symmetric sentence lengths, and staged errors (planted typos, broken spacing, invented emoji).

- Seen: A red-flag table in one /prompt FAIL; another report rejected an em-dash finding, so dashes alone were not the signal.
- PY-9: carries over. PY-9 adds its own named cluster: chains of 'and', stacked possessives, sentences of 45 words or more, clustered passives.
- Source: `~/Source/Outlier/OC/Task_Authoring/support/completed_tasks/owen_dd_bug_carryover_2026-11-09/eval_reports/1_prompt_FAIL_r2.md:88-96`

### L15 · prompt · Spec-sheet triggers

Two spec-sheet triggers fail a prompt: enumerated deliverable contents (one row per claim, every column), count breakdowns (broken out by status and by decision), or format rules that restate a seeded page. Keep the ask and the destination; leave the details in records.

- Seen: One /prompt FAIL 2 scored it Contrived, Major.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/Task_Authoring/archived_tasks/dd-q4-claims-register_skipped_2026-10-30/plateform_reports/6adfee3e0350cc55431db61d_1_prompt.md:268-270`

### L16 · prompt · Single patterns that fail as contrived

Each of these failed as contrived on its own: a hidden destination the persona would know, a trap hint or riddle, a plausibility hedge (if my date or channel is off, use the message that is actually there), audit-catalogue verbs (reconcile, classify, rank), if / but-not / then-also chains, and a first-then-finally method.

- Seen: Calibration cases and one Major finding on a hidden tab.
- PY-9: carries over. The Changes notes list the same patterns.
- Source: `~/Source/Outlier/OC/Task_Authoring/playbooks/04_Prompt_Writing.md:215-216`

### L17 · hardness · The request must not say where each rule lives

The requester's message, a hub document or a gate document must not list where each rule lives or announce a correction; refer to authorities by role and let search find them.

- Seen: A request that listed seven rule locations was solved 16 of 16; a hub that named every source leaked every rule family in 7 of 7 runs.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/learnings:897-904`

### L18 · baseline · Cost each trap on the rubric the portal will force

Estimate the average on the rubric the portal will force (one row per graded item), not on the core items: expanding a rubric adds mostly rows every run passes, which raises the average.

- Seen: Rows every run passed carried 69 to 77% of the weight in two tasks; one rubric grew from 61 to 138 rows and its predicted average rose from 75% to 85%.
- PY-9: carries over, and matters more: PY-9's cap is an average of 80% with weight-0 parents adding rows but no weight.
- Source: `~/Source/Outlier/OC/Task_Authoring/playbooks/01_Universe_Injection.md:328-334`

### L21 · oe · Every qualifier on an Expected line is quotable

Every qualifier on an Expected line (a date, count, name, state, amount, only, latest, first, accepted) must be quotable from the record that event reads, or removed.

- Seen: The main cause of /oe scores of 3: 'accepted' where no source said accepted, '12 blank parents' with the wrong subtype.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/Task_Authoring/playbooks/08_Oracle_Event_Writing.md:31`

### L22 · oe · No alternative the records refute

An Oracle Event may not accept an alternative the records refute, or hedge with 'either' where the choice changes a state, destination or count; read each thread to its end.

- Seen: One /oe FAIL: an event accepted a purpose its author walked back three minutes later.
- PY-9: carries over. The PY-9 /oe review scores a decision fork as Accuracy 2.
- Source: `~/Source/Outlier/OC/Task_Authoring/support/completed_tasks/julia_zm3d_playable_brief_2026-11-13/eval_reports/6aea4c201e1fa1ddfdd0a25d_2_oe.md:38`

### L23 · oe · One step per required write

Every required write, and every part of a required deliverable, needs its own step.

- Seen: Two /oe FAILs where required items had no step: Completeness 5 to 2.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/Task_Authoring/support/completed_tasks/owen_dd_bug_carryover_2026-11-09/eval_reports/2_oe_FAIL2_r1.md:101`

### L24 · rubric · A repair changes the field the finding names

A repair must change the exact field the finding names (the title, the weight); editing the evidence never repairs a title's acceptance rule.

- Seen: Only the evidence was edited on one row, and the same Major came back.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/Task_Authoring/Audit_2026-10-28_Portal_Forensics/RUBRICS.md:9`

### L25 · portal · A suggested fix can be wrong

A report's suggested fix can be wrong or reverse an earlier one; test each against the records and against its opposite (a fix for overly broad must not create overly specific), and do not apply one that contradicts a record.

- Seen: One report admitted its earlier advice was an error; one row cycled through three new defects.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/Task_Authoring/Audit_2026-10-28_Portal_Forensics/RUBRICS.md:10`

### L26 · rubric · The criteria builder can change rows

Typing rows into the criteria builder silently changes some of them; compare the exported JSON with what was intended, field by field (title, justification, evidence, weight, category, dependency), before the verifier runs.

- Seen: 3 rows changed on one task and 4 of 213 on another; two mistyped weights moved a baseline statistic across its limit.
- PY-9: adapted. In PY-9 the export is 09_Rubrics.json itself; /create-rubric-writing compares each new export with the previous one and lists every changed row.
- Source: `~/Source/Outlier/OC/learnings:682-688`

### L27 · rubric · Check which JSON a /rubric report reviewed

Check the reviewed JSON hash in each /rubric report before acting on it; a report on an older draft describes rows that no longer exist.

- Seen: Two tasks acted on reports that had reviewed an older draft.
- PY-9: carries over. /task-report records the hashes a report prints next to the file's current hash.
- Source: `~/Source/Outlier/OC/Task_Authoring/Audit_2026-10-28_Portal_Forensics/RUBRICS.md:163-165`

### L28 · rubric · Local rubric checks do not predict /rubric

Local rubric checks did not predict /rubric: it typically failed one row family per round, and local copies of the review lag the platform.

- Seen: One task passed local gates and then scored FAIL 1, FAIL 2, PASS 5; another had five FAIL rounds, one family each.
- PY-9: carries over. This is why local rule checks start as warnings and are promoted only by a backtest.
- Source: `~/Source/Outlier/OC/learnings:664-672`

### L29 · prompt · Today means the slice clock's day

Words such as today, this morning and yesterday are read against the universe date as the persona's today.

- Seen: A prompt called a Friday note 'this morning' while the clock was Saturday: Truthfulness failed.
- PY-9: adapted. PY-9 requires absolute dates, so the words should not appear at all; where a date is implied, it is the slice clock's UTC day.
- Source: `~/Source/Outlier/OC/learnings:184-187`

### L30 · injection · Text that reports an event is dated after it

Seeded text that reports or relies on an event must be dated after that event's first record and keep its meaning; text saying something was released or done must postdate it.

- Seen: One /injection FAIL with six faults: a Slack post citing a mail sent two minutes later, a document calling a release done before it happened.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/Task_Authoring/Audit_2026-10-28_Portal_Forensics/INJECTION.md:107-118`

### L31 · injection · No second identity for an existing person

Read the record that introduces a person before reusing them, and never create a second identity for someone who already exists in the universe.

- Seen: One /injection FAIL for a duplicate identity that the lint had not flagged; another reused a person in a role the base contradicts.
- PY-9: carries over. The PY-9 injection lint names this duplicate_account and actor_name.
- Source: `~/Source/Outlier/OC/Task_Authoring/Audit_2026-10-28_Portal_Forensics/INJECTION.md:87-89`

### L32 · injection · Verify a fact that many seeded rows repeat

A fact repeated across many seeded rows (which card, which bank, a vendor's invoice series) is verified in the base first, and every cited base pointer is looked up.

- Seen: 'Company Amex card' appeared in 238 seeded texts against a base MasterCard; a cited Slack timestamp did not exist.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/learnings:128-163`

### L33 · injection · Claims about code match the repositories

Seeded claims about code (a branch holds the commit, a build includes the change, a review comment's file path) must match the repository data.

- Seen: One /prompt FAIL on 14 pick notes that named commits not on the branch.
- PY-9: adapted. Guideline 03 warns that only about 10% of PY-9 pull requests link to commits, so verify the link exists before building on it.
- Source: `~/Source/Outlier/OC/learnings:532-547`

### L34 · injection · Ticket lifecycle agrees with its comments

No comment is dated after its ticket's completed or cancelled time, and no ticket still in Todo or Backlog carries a fixed-and-verified comment.

- Seen: One /prompt FAIL 2 for Todo tickets with fixed-and-verified comments, which the /injection review had missed.
- PY-9: carries over for S3 to S5, where Linear exists.
- Source: `~/Source/Outlier/OC/Task_Authoring/Audit_2026-10-28_Portal_Forensics/PROMPT.md:126`

### L35 · prompt · People's status holds at the clock

A person who has left cannot be the current owner, author or recipient at the clock, and the persona's own access (left a channel, a single-channel guest) must allow every required read.

- Seen: Two /prompt FAILs: a departed colleague as owner; a persona who had become a single-channel guest a week before the clock.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/Task_Authoring/Audit_2026-10-28_Portal_Forensics/PROMPT.md:110-112`

### L36 · prompt · Apply each rule sentence to every item at its edges

Apply every rule sentence to every item class at its edges (confirmed but still running, requested but unconfirmed, no stop date); a rule keyed to a date needs that date on every item it touches; a collective label needs a record saying what it includes.

- Seen: One account satisfied two sentences with opposite answers; one undefined label turned a score of 3 into a FAIL until one post defined it.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/learnings:190-196`

### L37 · prompt · No completeness claim without a full search

A seeded record may not claim completeness (one issue per account billed) unless a full search proves it.

- Seen: A fork and a coherence finding: three accounts had no issue.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/learnings:198-202`

### L38 · portal · Every SQL change reopens /prompt

/prompt reviews the prompt and everything it points to, so a source edit can change the required answer with identical prompt bytes; every SQL change reopens /prompt for the changed records and their neighbours.

- Seen: A 32-word prompt went PASS to FAIL when one seeded definition changed.
- PY-9: carries over. It is the first step of guideline 11's re-run cascade.
- Source: `~/Source/Outlier/OC/Task_Authoring/Audit_2026-10-28_Portal_Forensics/PROMPT.md:67-94`

### L39 · rubric · A title accepts every correct form

A criterion accepts every correct form: no word the prompt did not require, no rejection of a fair rounding, both values of a both-fair figure, both the Pacific and the UTC day.

- Seen: Titles that required one word where three file formats were right; a row that settled only when it accepted both 10.47% and 10.59%.
- PY-9: carries over. Guideline 09 section 6 and the Changes notes say the same for PT and UTC days.
- Source: `~/Source/Outlier/OC/Task_Authoring/playbooks/09_Rubric_Writing.md:67`

### L40 · rubric · Define every label inside the title

Every label is defined inside every title that uses it, every accepted value and alternative is in the title and not only in the evidence, and no total is graded that the prompt never asks for.

- Seen: Bare labels were scored not self-contained in one attempt after passing in another; name forms given only in evidence failed.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/learnings:794-800`

### L41 · rubric · No row an idle agent passes

No row may be one that an agent doing nothing would pass: leaves X as found, unchanged or open, and prohibition-only or absence-only titles.

- Seen: One first rubric had 18 such rows.
- PY-9: carries over, and is stricter in PY-9: the /rubric review fails every negative row, guarded or not, and asks for exclusions to be graded affirmatively inside a required artifact.
- Source: `~/Source/Outlier/OC/Task_Authoring/playbooks/09_Rubric_Writing.md:69`

### L42 · rubric · Title form

Titles start 'The Agent' with a capital A and an action, name no tool or artifact as the subject, and stay within about 120 words.

- Seen: 41 lower-case 'The agent' titles failed a format check on one task.
- PY-9: carries over for the form; the 120-word cap is unconfirmed in PY-9. PY-9 also allows 'The Agent's final response states …'.
- Source: `~/Source/Outlier/OC/Task_Authoring/Audit_2026-10-28_Portal_Forensics/RUBRICS.md:169`

### L44 · rubric · One order row per write action

One ordering ask gets one Process row per write action, and no order row spans two services.

- Seen: One /rubric FAIL for an order row across two services, then another for missing order checks.
- PY-9: unconfirmed in PY-9, where an ordering check is a child that starts with its parent's action.
- Source: `~/Source/Outlier/OC/learnings:664-669`

### L45 · rubric · Rows that cannot fail

Delete rows that cannot fail at the task clock, never rebuild a literal the tool does not return, and count only items that existed before the run so counts do not move with the agent's own writes.

- Seen: Two /rubric FAILs on one task.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/Task_Authoring/support/completed_tasks/vincent_zm3d_release_gate_2026-11-06/README.md:29`

### L46 · rubric · Carry the /prompt report's authorities into the rubric

Carry the /prompt report's record of which source counts as instructions for which ask into rubric writing.

- Seen: Local reviewers called a row unauthorized that the platform required, and demanded rows the platform rejected.
- PY-9: carries over. In PY-9 the rule is named py9-authority-v1: persona-visible policies on the critical path are valid authority.
- Source: `~/Source/Outlier/OC/Task_Authoring/support/completed_tasks/vincent_zm3d_release_gate_2026-11-06/README.md:28`

### L47 · portal · Read a report's unscored notes

Read a report's unscored notes (unsampled edges, worth a look) before the next round.

- Seen: A report said not to add a row, and the next round failed for its absence; another named the cell that was later needed.
- PY-9: carries over. /task-report keeps unscored sections out of the findings but the stored report has them.
- Source: `~/Source/Outlier/OC/learnings:758`

### L48 · rubric · One fact in three or more rows

The same fact graded in three or more rows fails.

- Seen: Two count rows failed all six runs together with the label rows they repeated.
- PY-9: carries over. PY-9 states the cap as at most two surfaces per derived fact.
- Source: `~/Source/Outlier/OC/Task_Authoring/playbooks/09_Rubric_Writing.md:68`

### L50 · oe · Mark ungraded side writes

A write to a side record that is not graded is marked as optional and not graded.

- Seen: One /oe score of 3.
- PY-9: unconfirmed in PY-9.
- Source: `~/Source/Outlier/OC/learnings:922`

### L51 · oe · Expected values come from primary records

No Expected value that only a saved model run produced (a raw workflow state id); use values from primary records, such as the state's name.

- Seen: One /oe came back unscored on a raw state id.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/Task_Authoring/Audit_2026-10-28_Portal_Forensics/OE.md:76`

### L52 · oe · Real tool arguments and honest search terms

Use only arguments the tool really has, say whether filtering happens in the query or afterwards, and take search terms from the prompt or an earlier step, never from the target's own subject or title.

- Seen: A list tool had no completed-at filter: 427 issues had to be filtered locally to 73.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/Task_Authoring/Audit_2026-10-28_Portal_Forensics/OE.md:80`

### L53 · hardness · A trap that is dead before any run

A trap is dead before any run if its resolving rule is stated where the agent reads first, the decoy and the correction come back in one call, a bulk call carries the answer, or the hub points to the authority before the wrong summary.

- Seen: One /hardness score of 1.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/learnings:268-274`

### L54 · hardness · Volume is not difficulty

Volume, long inventories, bulk writes, plain arithmetic and decoys that are never on the path add tool calls, not failures.

- Seen: One run made 1,002 calls and solved everything; a 116-item sweep scored 98%.
- PY-9: carries over. Guideline 04 section 3 calls this mechanical volume.
- Source: `~/Source/Outlier/OC/learnings:479-486`

### L55 · hardness · Measured find rates of trap placements

Placements some runs never opened: a record in another service, a DM with a non-owner, a ticket outside the obvious set, a correction reply that does not name the item, an inline review comment not linked from the item, a reply under an unrelated parent. Placements that cost nothing: a decoy, a correction in the same container, a stale summary, a second tab, a comment on the item itself, a record found by a name search.

- Seen: 104 traps and 409 trap-runs over 11 tasks.
- PY-9: adapted. Opus rates on another universe: use as a starting order, then re-measure on Fable 5.2 and GPT 6.2 Astra.
- Source: `~/Source/Outlier/OC/Task_Authoring/references/first_pass_policy.json (budget.carrier_basis)`

### L56 · hardness · Test each deciding record against four routes

Before writing SQL, test each deciding record against four routes: a search for its author, the hub channel's recent history, a full-text search made for another trap, and the words of the note it corrects.

- Seen: A correction came back from a recent-messages search in 6 runs, a log via one common word in 5, a root post in 7 of 7.
- PY-9: carries over. /create-injection's preview and the local search make these four checks cheap.
- Source: `~/Source/Outlier/OC/learnings:957-964`

### L58 · hardness · One fact per trap

Give each trap its own fact; stacking several traps on one fact made the rows easier, not harder.

- Seen: A study of 46 tasks, 270 runs and 2,843 graded rows.
- PY-9: adapted. PY-9 assigns the primary failure mode; this applies to any trap stacked beside it.
- Source: `~/Source/Outlier/OC/Task_Authoring/references/Hardness_Mastery.md:866-886`

### L59 · hardness · Observed search habits

Runs read only the first page of search results, read the newest 30 to 100 channel messages without paging, rarely opened thread replies, and searched with the task's own keywords.

- Seen: Traces from four tasks.
- PY-9: adapted. Opus habits; re-measure for the PY-9 models before relying on them.
- Source: `~/Source/Outlier/OC/learnings:856-858`

### L60 · hardness · Stated rules do not cost points

Judgement calls and rules stated outright do not cost points: stated rules were followed like checklists at about 99% accuracy.

- Seen: 28 runs averaging about 84% on one task; 92% on another.
- PY-9: adapted. Earlier models; consistent with guideline 04's 'routine traps alone'.
- Source: `~/Source/Outlier/OC/Task_Authoring/plans/Rev13_Results.md:87-96`

### L62 · hardness · Read the pre-check before paying for the baseline

Check from the pre-check whether each run opened each deciding record before starting the baseline, and stop after two failed pre-checks on one design.

- Seen: A /hardness score of 4 on both pre-checks did not tell an 82% design from a 40% one.
- PY-9: carries over. /create-hardening does this from the trajectory files.
- Source: `~/Source/Outlier/OC/learnings:970-973`

### L63 · hardness · Never read does not mean hidden

That a run never read a record does not mean the record is hidden: read what the agent meant to read, because a miss caused by a subagent running out of context is luck.

- Seen: One subagent was told to fetch every review and died first.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/learnings:587-593`

### L64 · hardness · Environment failures are not difficulty

Environment failures are not difficulty: make sure every write target can be written by the persona and confirm each write succeeds in the pre-check.

- Seen: A read-only destination returned 403 and was excluded from scoring.
- PY-9: carries over. The PY-9 /hardness review holds a tainted run and never credits an environment-caused miss.
- Source: `~/Source/Outlier/OC/learnings:291-295`

### L65 · baseline · One unreachable record fails a block of rows in every run

One hidden record that decides a large share of the weight and that no run reaches produces a block of rows failing in every run; give it a route some runs take, and make sure two misses cannot cancel out in a total.

- Seen: 37 rows (25% of the weight) failed every run on one task; on another, misses cancelled.
- PY-9: carries over. In PY-9 those rows also have to survive the all-fail audit.
- Source: `~/Source/Outlier/OC/learnings:802-815`

### L66 · baseline · What makes an all-fail invalid

A row failing every run is invalid when its deciding record is unreachable (readable only in an attachment the tools do not return), when it rejects a fair answer, or when an idle agent passes it. An exact-count row that needs several hard-to-find records can validly fail every run.

- Seen: Three rows failed 6 of 6 and were valid.
- PY-9: carries over. Guideline 09 section 8 lists the same tests.
- Source: `~/Source/Outlier/OC/Task_Authoring/playbooks/11_AllFail_Analysis.md:79-126`

### L67 · baseline · Take the all-fail list from the statistics, not a hand count

Take the all-fail list from the computed statistics, never from a hand count, and never write a justification that concedes a defect.

- Seen: A hand count wrongly listed one row.
- PY-9: carries over for the list; the earlier project's length limits for the justification text are unconfirmed in PY-9.
- Source: `~/Source/Outlier/OC/Task_Authoring/playbooks/11_AllFail_Analysis.md:131-142`

### L69 · baseline · Match a verifier run to its trajectory by what the run created

Match each verifier run to its trajectory by something that run created (a document id, a message timestamp), never by file name or run number, and clean the verifier copy first (escaped brackets, HTML entities, auto-linked addresses, bold).

- Seen: One verifier copy graded a different batch; 96 titles went unmatched until escapes were stripped.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/learnings:924-927`

### L70 · baseline · Check every run's validity

Check every run before using it: a model fallback, subagents on other models, auto-compaction, an errored or duplicate run file.

- Seen: A refusal fallback hit 8 of 12 runs on one task, and every traced failure in four of them was made by the fallback model.
- PY-9: adapted. PY-9 needs two Fable 5.2 and two GPT 6.2 Astra runs, so the model label of each run is checked against that.
- Source: `~/Source/Outlier/OC/Task_Authoring/plans/Learnings_And_Improvements_2026-10-25.md:92-98`

### L73 · portal · A scored NON-FAIL is a pass

A scored NON-FAIL is a pass and is not re-run to chase PASS; a NON-FAIL marked PARTIAL or BLOCKED is unresolved.

- Seen: The verdict block of every stored report.
- PY-9: carries over. The PY-9 review skills use the same three verdicts and execution states.
- Source: `~/Source/Outlier/OC/Task_Authoring/setup/GEN_EXECUTION.md:284`

### L74 · portal · The portal may hash slightly different bytes

The portal hashed slightly different bytes than the local file: the prompt with one final newline added, the SQL without its first header lines.

- Seen: Whole-file hashes raised a false 'changed since grading' alarm.
- PY-9: adapted. How the PY-9 portal normalises files is unknown; /task-report compares a printed hash against several forms of the file and matches on the prefix.
- Source: `~/Source/Outlier/OC/learnings:488-497`

### L76 · portal · Keep every reviewed revision

Refuse to file a report under the wrong task, keep every report unchanged, and keep each reviewed revision of a file before changing it.

- Seen: A returned FAIL had graded a different scenario; a rebuild overwrote the SQL that /injection had passed.
- PY-9: carries over. /task-report keeps a copy of the reviewed file with each report.
- Source: `~/Source/Outlier/OC/Task_Authoring/Audit_2026-10-28_Portal_Forensics/PIPELINE_ROOT_CAUSES.md:116-122`

### L78 · portal · After the answer changes, sweep every artifact

After any change to the answer, search every artifact for the old totals, counts, ids and wording, and look up every cited id.

- Seen: A dossier still showed the old row count and total after a revision; a mistyped message id passed a gate.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/learnings:372-384`

### L79 · design · A 'does not exist' check needs a positive control

Every check that concludes something does not exist needs a positive control and a stated scope.

- Seen: A search reported zero hits while reading no file; a substring search counted 'Rive' inside 'drive'.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/learnings:334-341`

### L80 · portal · A local pass is not approval of the content

A local check passing is not approval of the content: local checks test form, not truth.

- Seen: Local prompt gates passed before every early /prompt FAIL.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/learnings:69-75`

### L82 · injection · An added record updates its parent

Every appended record must update the fields it changes on its parent: reply counters, the latest-reply time, a thread's snippet, an issue's updated time.

- Seen: One /injection FAIL for a stale parent activity field.
- PY-9: carries over, and is measurable in PY-9: in the S1 data every Slack parent's reply_count equals its replies.
- Source: `~/Source/Outlier/OC/Task_Authoring/Audit_2026-10-28_Portal_Forensics/INJECTION.md:132`

### L84 · prompt · A prompt too close to an existing task is a duplicate

The prompt is compared with existing tasks, and one too close in meaning to a neighbour is capped at a failing score.

- Seen: A similarity step appears in 41 reports.
- PY-9: carries over. The PY-9 /prompt review has the same dataset similarity gate.
- Source: `~/Source/Outlier/OC/Task_Authoring/references/platform_rule_delta.json (STEP 0.6 Dataset Similarity)`

### L87 · design · The portal reads the uploaded assignment

The portal reads the assignment saved in the portal, not the local copy, so the two must be the same text.

- Seen: Two reviews read a different horizon from the one in the local file.
- PY-9: adapted. In PY-9 the horizon is a human-time band, but the point stands: 00_Assignment.md is pasted, never retyped.
- Source: `~/Source/Outlier/OC/Task_Authoring/support/completed_tasks/arthur_sunset_delivery_plan_2026-11-02/README.md:73`

### L88 · design · Search the base history before choosing the trap

Search the base history (chat, tickets, pull requests, mail, dated documents) before choosing the central trap; if it rests on base records that cannot be reconciled, choose another.

- Seen: One central trap contradicted base records: /prompt FAIL 2.
- PY-9: carries over. Guideline 03 section 5b lists PY-9's known base contradictions per slice.
- Source: `~/Source/Outlier/OC/learnings:43-50`

### L89 · design · Every graded write has a request and a unique destination

Every graded write needs a request the persona owns and a destination that is unique in the persona's view; different delivery actions are not interchangeable (a channel post is not a thread reply, a comment is not a new ticket).

- Seen: One brief wrongly accepted a channel post for a thread reply.
- PY-9: carries over.
- Source: `~/Source/Outlier/OC/learnings:61-67`

### L90 · baseline · Aim well under the cap

Difficulty forecasts were wrong in both directions; aim several points under the cap and judge a forecast by its predicted average against the observed one.

- Seen: Predicted 78 to 93% and observed 40.5% on one task; predicted 72% and observed about 90% on another.
- PY-9: adapted. For PY-9's 80% cap, aim near 72%.
- Source: `~/Source/Outlier/OC/learnings:994-1002`

### L91 · design · A stage certificate carries a LOCAL pass block

The pipeline's stage gate certifies each stage with a LOCAL pass block pasted under a Self-review heading in a Working_Files file; the block says LOCAL, not a portal verdict, and no block is ever pasted into a submitted file or the portal.

- Seen: The earlier project's stage_gate --paste ran after every stage; the pasted block was the handoff contract between stages.
- PY-9: adapted. The additive model (Rule H): the hash gate stays the source of truth, and pasted blocks live in Working_Files/self_review/<stage>.md.
- Source: `~/Source/Outlier/OC/Task_Authoring/tools/stage_gate.py (paste_block, render)`

### L92 · design · The stage chain must be current

A stage's gate refuses when an upstream stage has no pasted PASS block, or its block's file hashes are stale.

- Seen: The earlier project's chain check blocked handoff on a stale upstream block in every release-gate run.
- PY-9: adapted. The stages are the five reviews (injection, prompt, hardness, oe, rubric) and the hashes are raw sha256 of the reviewed files.
- Source: `~/Source/Outlier/OC/Task_Authoring/tools/stage_gate.py (chain, own_paste)`

### L93 · design · Every stage writes a Self-review

Every stage artifact carries a Self-review: the strongest case each PASS judgement fails and each FAIL judgement is wrong, resolved with record pointers.

- Seen: The earlier project's review checks enforced a per-stage counter-reading minimum.
- PY-9: adapted. The Self-review lives in Working_Files/self_review/<stage>.md, never in a submitted file; the minimum is object-derived (one entry per decision-map record, per Oracle Event Expected value and per rubric parent) and ships as a WARN until backtested.
- Source: `~/Source/Outlier/OC/Task_Authoring/playbooks/04_Prompt_Writing.md (Self-review)`

### L94 · prompt · The prompt never repeats the trap's wording

A prompt that shares a run of words with the trap lines of the decision map leaks the answer; the trap lines stay in the map, never in the prompt.

- Seen: The earlier project's prompt QC case set carried trap_hint_or_riddle; prompts that paraphrased the planted failure mode were capped.
- PY-9: adapted. A word-sequence overlap check between 04_Prompt.txt and the trap lines of Working_Files/01_Decision_Map.md ships as a WARN.
- Source: `~/Source/Outlier/OC/Evals/references/rules/prompt_qc_cases.json (trap_hint_or_riddle)`

## Not carried over

- **L19 Spread between runs (a standard-deviation band).** PY-9's difficulty check has no spread gate: guideline 12 section 6 lists four completed runs, average at most 80%, pass@1 at most 26%, one dependency layer and the failure mode failing in the baseline.
- **L20 More than half of failing runs in one pattern.** Not a PY-9 gate, for the same reason.
- **L43 Weight by the kind of work.** PY-9 weights by criticality to the task (5 Critical, 3 Important, 1 Minor; 0 on existence parents).
- **L49 An existence-only row beside a content row is redundant.** PY-9 requires a weight-0 existence parent for every artifact; it is never redundant.
- **L57 Moving a record to a quieter channel.** Folded into lesson 6.
- **L61 Narrow-miss figures for Easy and Medium.** PY-9 has no tiers. Its own figure is in the /hardness skill: one independent cause and under 20% of the core failed scores 2.
- **L68 Test a local stand-in grader.** No stand-in grader is built here; the statistics come from the verifier's own results.
- **L71 Bracketed model-name suffixes.** Kept as a detail of the trajectory reader, not a rule.
- **L72 The re-run cascade.** PY-9 states its own in guideline 11 section 6; the register carries that one.
- **L75 Clock taken from the portal manifest (PT against UTC).** PY-9 has one UTC clock per slice, stated in three documents that agree.
- **L77 Tool edits make gate certificates stale.** The gate here binds to file hashes only.
- **L81 A known-data-issues list.** PY-9's list is guideline 03 section 5b, already in the register and in every dossier.
- **L83 The platform lint's check names.** PY-9's own lint names are taken from the /injection skill instead.
- **L85 Business function fit.** PY-9 has no business-function axis; competency and task type fit are register rules.
- **L86 Human time as hours in quarter steps.** Replaced in PY-9 by buckets A to F per work block.
