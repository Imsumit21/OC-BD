# Owner rules

Rules the task owner set for this workspace that no PY-9 document states. Each has the owner's own
words, the date, and what the checks do with it. They sit in `learnings/rule_register.json` with
`origin: owner`.

An owner rule is not a prediction about the Eval Portal. It is enforced because the owner asked
for it, so its checks block from the first day, are left out of the "expects /review …" prediction,
and are not counted in the backtest against portal verdicts. To switch one off:
`python3 -I Task_Authoring/tools/backtest.py demote <check id> --because "<reason>"`.

### O01 · writing · No em dashes

Said on 2026-12-09:

> i want you to check that there should not be any emdashes in prompt oe rubrics or any other writing fields

- Rule: no em dash (`—`, U+2014) appears in any text submitted with a task.
- Where it is checked: `04_Prompt.txt`, `08_Oracle_Events.md`, `05_Human_Time.md`, every title,
  justification and evidence note in `09_Rubrics.json`, `11_AllFail_Audit.md`, and every text value
  the injection SQL writes (a seeded message or mail is writing too).
- Also caught: the horizontal bar (`―`, U+2015), which looks the same, and the spelled-out forms
  `&mdash;` and `—` in a rubric export.
- Not covered: the en dash (`–`, U+2013). The human-time format itself uses it (`OE 3–6 → Bucket B`),
  and so do ranges such as `4–15 h`.
- Not covered: text the task did not write. A base record that already holds an em dash is the
  universe's own; an SQL value is flagged only where the SQL adds or changes it. The pipeline's own
  pages in `Working_Files/` are not submitted.
- Background: no PY-9 guideline or review skill mentions em dashes. In the earlier project one
  `/prompt` report rejected an em-dash finding, so the portal has not been seen to fail a task for
  one. The rule stands because an em dash is widely read as a mark of model-written text, and the
  prompt is screened for exactly that.

### O02 · writing · Disclosed AI drafting permitted

Said on 2026-12-09:

> project team agrees on this to increase throughput

- Rule: `04_Prompt.txt`, `08_Oracle_Events.md`, `09_Rubrics.json` and `05_Human_Time.md` may be
  drafted by the pipeline in this workspace, openly and with the drafting disclosed. No disguise
  and no detector evasion: the text is submitted as drafted, and the Eval Portal sees it for what
  it is.
- What stays in force: every PY-9 rule the portal enforces. Guideline 07 section 4 and guideline
  12 still stand on the portal side: an AI-generated prompt, Oracle Events or rubric scores 1
  (Full Redo / Reject), and an AI-text detector screens every prompt. O02 is a workspace policy,
  not a prediction about the portal; the team accepts that risk.
- What the checks do with it: the AI-text signal checks (for example `prompt.cluster`) stay on and
  fire as WARN. Under O02 a WARN of that kind is the risk report, not a defect to fix by
  rewording: it names the signals the portal's detector may see. Fixing one by disguise is out of
  bounds.
- Not covered: the rest of O01. The no-em-dash rule still blocks, drafted or hand-written.
- Not covered: the task builder's mechanics. The Oracle Events field still blocks pasting and the
  Criteria Builder still expects typed rows, so a drafted file is retyped there by the
  contributor.

### O03 · baseline · All-fail justifications drafted by the pipeline

Said on 2026-12-10:

> after the rubric step, whenever the user gives you the verifier's result, you have to write all fail justifications, like creating all fail skills used to write in the earlier OC repo. Adopt that change, and the structuring of the justification and length should be the same, without mds, obviously

- Rule: once the verifier screen is pasted, `/create-allfail` judges each row that failed every
  finished rollout and drafts `11_AllFail_Audit.md`, openly and disclosed. It is no longer the
  contributor who writes the entries. The structure and length are the earlier project's: an intro
  line with the counts, then one block per valid all-fail (the criterion title copied from
  `09_Rubrics.json` and one paragraph of 200 to 1400 characters whose first sentence is at most 220
  characters and names the expected figure), and a `Not justified:` line per invalid row. Plain
  text, no markdown.
- Why it is safe here, unlike a drafted prompt: the all-fail justification is not screened for AI
  text (guideline 12 names the prompt, Oracle Events and rubrics, not this field). So there is no
  detector risk to accept.
- What stays in force: the portal still QC-scores the justification. A valid all-fail with an
  unfactual or irrelevant justification is a non-fail (`baseline.all_fail_justification_factual`),
  so every clause is grounded in the run files, never invented. An invalid, unreachable or
  judge-error row is named `Not justified:` and fixed, never justified
  (`baseline.all_fail_list_from_statistics`, `baseline.invalid_all_fails`); two or more invalid
  rows fail the task. Claude never justifies an invalid row to reach a count of zero, and never
  recommends deleting a valid row to move the numbers.
- Not covered: the rest of O01. The no-em-dash rule still blocks `11_AllFail_Audit.md`, drafted or
  hand-written.

### O04 · universe · Known data issues are hard fails

Said on 2026-12-10, with six screenshots of the platform's known-base-issues file:

> these are known issues and they are hard fails. SO update everything carefully to produce high quality tasks

- Rule: a task never breaches one of the platform's known data issues: the nine data gaps and identity
  quirks (Q1 to Q9) and the 36 audited base contradictions (B01 to B36), typed out in
  `references/Docs/Known_Data_Issues/Known_Data_Issues.md`. The checks for them block from the first
  day. They do not wait for two portal confirmations as other rule checks do.
- What is new here: only the mode. The rules themselves are the platform's (guideline 03 sections 5
  and 5b, the `/injection` and `/prompt` review skills, the known-base-issues file), so, unlike O01,
  these checks are a prediction about the portal: a block predicts a FAIL, and the checks stay in the
  backtest. Their kind in the tools is `hard`.
- Where it is checked: the design gate (the storyline, the five lines, the sketch and every base
  record under `## Records`), the injection lint (every value the SQL adds or changes), and the
  prompt, Oracle Events and rubric checks. `tools/known_issues.py <label>` shows all of it at once.
- Two kinds of block. A fact about the data blocks until it is gone: `anthonyntran`, the CEO address
  of another slice, a record dated after the slice clock, the S5 CTO's primary calendar. A text or a
  record that touches a contradiction or a gap blocks until the decision map says what the task does
  about it, one line under `## Known data issues`: `settled by <record id>`, `lists the
  contradiction`, `not touched, <why>`, or for a gap how the task stays clear of it. The line turns
  the block into a note; the note still shows the line.
- A line is a claim, not a switch. `settled by` has to name a record from the Records list that
  supersedes the conflicting ones and that the persona can read; `not touched` is written only after
  reading the task against the contradiction. Never write a line to silence a block.
- Severity: the register now scores every one of these rules `fail`, on the owner's word. Where the
  documents themselves only say "never", a stored portal report will confirm or correct the label.
- To turn one check off after a false alarm on a real task:
  `python3 -I Task_Authoring/tools/backtest.py demote <check id> --because "<reason>"`. Prefer
  narrowing its search terms in `references/Docs/Known_Data_Issues/topic_terms.json`.
- Not covered: the search terms for the 36 contradictions are this workspace's reading of each
  table row. A task can stand on a contradiction in words the terms do not hold, so the dossier's
  section 5 is still read in full for every task.

### O05 · design · The hardness guide is followed at every stage

Said on 2026-12-10, with ten screenshots of the hardness guide (`Hardness-guide/` at the workspace root):

> whenever we create a task we make sure we are following these hardness guides to get failure as per task requirement

- What the guide is: guideline 04, "Building a Task That Passes & Failure Modes Guide", word for word. All ten screenshots
  were compared with `references/Docs/text/04_building_a_task_and_failure_modes.txt`, section by section, on 2026-12-11
  (`references/Docs/Hardness_Guide/README.md`). So the pipeline reads guideline 04 and keeps no copy:
  `tools/hardness.py` takes the named trap patterns of each failure-mode sub-type, each sub-type's grading rule, the ten
  suggested stacks, section 3's "do these" and "avoid these" and section 4's self-checks from it on every run.
- Rule: every task builds its core trap from one of guideline 04 section 2's patterns for the assigned sub-type and says
  how, before any SQL, under `## Trap plan` in the decision map: the pattern, the stack (the assigned sub-type always among
  it), the careless and the careful path, where the deciding record sits, the right and the careless answer, and the
  distinct outputs a missed trap changes. Every later stage holds the task to that plan.
- What is new here: only the mode. The rules are the platform's (guideline 04 sections 1 to 3, guideline 09 section 5, the
  /hardness review), so, like O04 and unlike O01, these checks are a prediction about the portal and stay in the backtest.
  The ones a program can decide block from the first day (kind `hard`): the plan is there and complete, its pattern is one
  of the assigned sub-type's, a stack holds the assigned sub-type, the right and careless answers differ, the cascade
  names two or more outputs, the deciding facts sit in two or more of the required apps, and a weighted rubric row names
  the right answer.
- Where it is checked, and how hard:
  - design gate (`design_gate.py`): the plan as above, blocking; a placement that names no non-obvious surface and more
    than three planted modes are warnings; a stack outside the ten suggested is a note. The plan goes into the portal
    pre-check paste.
  - dossier and pages: the evidence dossier lists the patterns, grading rule and stacks of the assigned sub-type; the
    prompt brief, the fact ledger and the gradable-facts page carry the plan and what that stage owes it.
  - prompt check: the right or careless answer in the prompt is a warning, and the trap-wording overlap check also reads
    the plan's careless path, careful path and placement.
  - Oracle Events check: no Expected line naming the right answer is a warning.
  - rubric check: no weighted row naming the right answer blocks; rows tied to the trap carrying 20% of the weight or less
    (task2 lesson 16) and four or more rows grading the same value (artificial masking) are warnings.
  - pre-check and baseline readers: each run is read as fell, avoided, both or neither against the two answers; every run
    avoiding the trap is a warning, and so is the trap's row passing in every baseline run.
- Severity: a hard check enforces a rule scored `fail`. Guideline 04 says a trap that flips only a footnote misses the Hard
  bar but gives no score, so the register scores `design.decision_flip` and `design.upstream_cascade` `fail` on the
  owner's word, as O04 did; a stored portal report will confirm or correct the label.
- A plan line is a claim, not a switch. The right answer is the one the records settle for a careful agent; never write a
  value into the plan, or a spelling into 'right answer', to quiet a check.
- To turn one check off after a false alarm on a real task:
  `python3 -I Task_Authoring/tools/backtest.py demote <check id> --because "<reason>"`.
- Not covered: whether the trap is fair, whether the careful path really reaches one answer and whether a model will fall
  for it. Those stay with the design pre-check in the Eval Portal chat, the /hardness review and the baseline.
