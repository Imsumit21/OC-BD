---
name: create-rubric-writing
description: "Prepare for, draft and check a PY-9 task's rubric criteria. Default (/create-rubric-writing <label>): the gradable facts, that is the writes and expected values the Oracle Events commit the rubric to. 'draft' (/create-rubric-writing <label> draft): writes the criteria rows openly, with no disguise (owner rule O02), for the contributor to type into the Criteria Builder. With 'check' (/create-rubric-writing <label> check): a lint of the 09_Rubrics.json export that mirrors /rubric (Option A parents and children, weights 0 and 1/3/5, positive-only rows, exemplar words, tool names, overlapping rows, rows changed since the last export, the V3 QC caps)."
---

# /create-rubric-writing <label> [check]

Step 8 of `Task_Authoring/Guide/How_To_Author_A_Task.md`. **The criteria are written by the user
in the Criteria Builder, or drafted openly by the `draft` form** (owner rule O02) and typed into
the builder; `09_Rubrics.json` is always the builder's View Rubrics JSON export, pasted unchanged.

| You type | What happens |
|---|---|
| `/create-rubric-writing <label>` | The gradable facts: `Working_Files/09_Gradable_Facts.md` |
| `/create-rubric-writing <label> draft` | Writes the criteria rows to `Working_Files/09_Criteria_Draft.md` for the builder. Disclosed and undisguised (O02); the contributor types them in the Criteria Builder |
| `/create-rubric-writing <label> check` | The check of `09_Rubrics.json`: `Working_Files/09_Rubric_Check.md` |

## Steps

1. **Before the user writes** (default), list what the rubric has to cover:

   ```sh
   python3 -I Task_Authoring/tools/rubric_check.py <label> --facts
   ```

   `Working_Files/09_Gradable_Facts.md` lists each Oracle Event as a write or a finding, with its
   expected values, and under `## Known data issues` the base contradictions the design touches
   with the decision map's line for each. It holds no criterion wording.
2. **To draft it** (`draft`), write `Working_Files/09_Criteria_Draft.md`: Option A, one layer
   (weight-0 existence parents; children that start with the parent's words and "and", at weights
   1, 3 or 5), positive-only rows, no em dashes, every row grounded in the ledger. No row grades
   one value over a base contradiction unless the decision map settles it with a record; where the
   map says `lists the contradiction`, the row grades reporting both sides. No row grades the time
   of the agent's own write, a Notion stamp, a Slack file's contents, an unchecked commit or
   diff, or a value behind a `<REDACTED_…>` marker. Say that it is drafted. The contributor types
   the rows into the Criteria Builder and pastes the export; then run `check`.
3. **After the export is pasted** (`check`), check it:

   ```sh
   python3 -I Task_Authoring/tools/rubric_check.py <label>
   ```

   The builder's one-line export is sometimes invalid JSON (quotes inside a title are not
   escaped). The reader recovers the rows and says so: compare its row count with the builder.
4. **Go through the findings row by row with the user**: the row number, the words, the rule.
   The user rewrites in the builder and exports again, or the draft is corrected and retyped. Each
   export is kept in `Working_Files/rubric_exports/`, and the next check lists rows whose weight,
   category or dependency changed: the builder can alter a row as it is typed.
5. **Then review what a program cannot see**, row by row against the Oracle Events and the fact
   ledger: is each row true in the slice and visible to the persona; does it accept every valid
   phrasing; is there a row that can pass only if the agent avoided the planted failure mode; is
   anything required by the prompt left ungraded. Report by row number; a drafted file is
   corrected in the `draft` form.
6. Then `/rubric` in the portal, and `/task-report` for its report.
7. **Certify and attest** once the check passes and before the portal round:
   `python3 -I Task_Authoring/tools/stage_gate.py <label> rubric --paste`, then
   `stage_evidence.py <label> rubric make` and `stage_evidence.py <label> rubric role-review --reviewer "<who reviewed it>"`.

## Rules

- **Draft openly or not at all.** The `draft` form writes criteria rows and says it is drafted.
  Never disguise the output, and never write the rows into `09_Rubrics.json`: that file is only
  the builder's export.
- **Option A, one layer.** A parent states existence only, weight 0, Depends on blank. A child
  starts with its parent's words and "and", names the artifact it grades, and carries one property
  at weight 1, 3 or 5. No grandchildren.
- **Positive-only.** The PY-9 `/rubric` review fails every negative row, guarded or not, although
  guideline 09's own worked example contains two (register conflict `negative-criteria`). The
  check flags them; tell the user about the conflict rather than hiding it.
- **No em dashes.** The owner's own rule (`register.py show qc.no_em_dash`): no `—` in any title, justification or evidence note. The check blocks on
  one and quotes the words around it; the user rewrites the row in the builder and exports again. The en dash is not an em dash.
- **The trap's row and its weight** (owner rule O05, the hardness guide). The gradable-facts page
  carries the decision map's trap plan and the assigned sub-type's grading rule from guideline 04
  (for Bad rule application: word the row so a hedge fails, "classifies Account X as Hold", not
  satisfied by "either Cut or Hold"). The check **blocks** when no weighted row's title names the
  plan's right answer (`rubric.catches_failure_mode`); it warns when the rows naming it, with the
  children under them, carry 20% of the weight or less (a run that misses only the trap would still
  clear the 80% bar) and when four or more rows grade the same value (artificial masking). Each
  output in the plan's cascade gets its own distinct row; never pad rows to move the numbers. If a
  row grades the right answer in other words, add those words to `right answer` in the plan only
  when a grader would accept them as the same answer.
- **Known data issues block** (owner rule O04). "Never write a single-value rubric over an
  unsettled base conflict unless settled by a superseding authoritative record or graded as
  Fails to list contradiction" is the platform's own sentence. A title that touches a
  contradiction on record at the slice, a Notion time, a Slack attachment, a commit or diff or a
  redacted value blocks until the decision map has its line; a row that grades when the agent's
  write happened, `anthonyntran`, or the CEO address of another slice blocks outright. Never
  reword a row to dodge the search terms.
- Weights follow criticality: 5 critical, 3 important, 1 minor, 0 on existence parents only.
- The tally at the end applies the V3 caps to the mechanical findings only. A clean tally is not
  a pass.
- An edit to the rubric after `/rubric` passed reopens `/rubric` and makes the baseline numbers
  stale.

## What it writes

`Working_Files/09_Gradable_Facts.md`, `Working_Files/09_Rubric_Check.md`,
`Working_Files/rubric_exports/<sha>.json`, `Working_Files/checks/rubric.json` and a history line;
the `draft` form also writes `Working_Files/09_Criteria_Draft.md`. Never `09_Rubrics.json`.
