---
name: create-rubric-writing
description: "Prepare for and check a PY-9 task's rubric criteria. Default (/create-rubric-writing <label>): the gradable facts, that is the writes and expected values the Oracle Events commit the rubric to. With 'check' (/create-rubric-writing <label> check): a lint of the 09_Rubrics.json export that mirrors /rubric (Option A parents and children, weights 0 and 1/3/5, positive-only rows, exemplar words, tool names, overlapping rows, rows changed since the last export, the V3 QC caps). There is no 'draft' in PY-9: it never writes or rewords a criterion."
---

# /create-rubric-writing <label> [check]

Step 8 of `Task_Authoring/Guide/How_To_Author_A_Task.md`. **The criteria are written by the user**
in the Criteria Builder; `09_Rubrics.json` is the builder's View Rubrics JSON export, pasted
unchanged.

| You type | What happens |
|---|---|
| `/create-rubric-writing <label>` | The gradable facts: `Working_Files/09_Gradable_Facts.md` |
| `/create-rubric-writing <label> check` | The check of `09_Rubrics.json`: `Working_Files/09_Rubric_Check.md` |
| `/create-rubric-writing <label> draft` | Refused. The earlier project allowed a model draft; PY-9 forbids it. Say so and offer the gradable facts |

## Steps

1. **Before the user writes** (default), list what the rubric has to cover:

   ```sh
   python3 -I Task_Authoring/tools/rubric_check.py <label> --facts
   ```

   `Working_Files/09_Gradable_Facts.md` lists each Oracle Event as a write or a finding, with its
   expected values. It holds no criterion wording.
2. **After the user pastes the export** (`check`), check it:

   ```sh
   python3 -I Task_Authoring/tools/rubric_check.py <label>
   ```

   The builder's one-line export is sometimes invalid JSON (quotes inside a title are not
   escaped). The reader recovers the rows and says so: compare its row count with the builder.
3. **Go through the findings row by row with the user**: the row number, the words, the rule.
   The user rewrites in the builder and exports again. Each export is kept in
   `Working_Files/rubric_exports/`, and the next check lists rows whose weight, category or
   dependency changed: the builder can alter a row as it is typed.
4. **Then review what a program cannot see**, row by row against the Oracle Events and the fact
   ledger: is each row true in the slice and visible to the persona; does it accept every valid
   phrasing; is there a row that can pass only if the agent avoided the planted failure mode; is
   anything required by the prompt left ungraded. Report by row number; do not supply the row.
5. Then `/rubric` in the portal, and `/task-report` for its report.

## Rules

- **Never write or reword a criterion, a justification or an evidence note.**
- **Option A, one layer.** A parent states existence only, weight 0, Depends on blank. A child
  starts with its parent's words and "and", names the artifact it grades, and carries one property
  at weight 1, 3 or 5. No grandchildren.
- **Positive-only.** The PY-9 `/rubric` review fails every negative row, guarded or not, although
  guideline 09's own worked example contains two (register conflict `negative-criteria`). The
  check flags them; tell the user about the conflict rather than hiding it.
- **No em dashes.** The owner's own rule (`register.py show qc.no_em_dash`): no `—` in any title, justification or evidence note. The check blocks on
  one and quotes the words around it; the user rewrites the row in the builder and exports again. The en dash is not an em dash.
- Weights follow criticality: 5 critical, 3 important, 1 minor, 0 on existence parents only.
- The tally at the end applies the V3 caps to the mechanical findings only. A clean tally is not
  a pass.
- An edit to the rubric after `/rubric` passed reopens `/rubric` and makes the baseline numbers
  stale.

## What it writes

`Working_Files/09_Gradable_Facts.md`, `Working_Files/09_Rubric_Check.md`,
`Working_Files/rubric_exports/<sha>.json`, `Working_Files/checks/rubric.json` and a history line.
Never `09_Rubrics.json`.
