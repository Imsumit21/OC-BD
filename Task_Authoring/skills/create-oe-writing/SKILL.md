---
name: create-oe-writing
description: "Prepare for and check a PY-9 task's hand-typed Oracle Events. Default (/create-oe-writing <label>): a verified fact ledger for every decision-map record (where it is, who wrote it, when, whether the persona can read it, its exact text). With 'check' (/create-oe-writing <label> check): a lint of 08_Oracle_Events.md that mirrors /oe (the task builder's exact line formats, required apps, non-actions, hedges, hidden tools, cited ids, the error or async step). There is no 'draft' in PY-9: it never writes an Oracle Event."
---

# /create-oe-writing <label> [check]

Step 6 of `Task_Authoring/Guide/How_To_Author_A_Task.md`, done while the four baseline runs
execute. **`08_Oracle_Events.md` is typed by the user.** The task builder blocks pasting into the
Oracle Events field for the same reason. This skill supplies verified facts and checks what was
typed. The time buckets are `/create-humantime`.

| You type | What happens |
|---|---|
| `/create-oe-writing <label>` | The fact ledger: `Working_Files/08_Fact_Ledger.md` |
| `/create-oe-writing <label> check` | The check of `08_Oracle_Events.md`: `Working_Files/08_OE_Check.md` |
| `/create-oe-writing <label> draft` | Refused. The earlier project allowed a model draft; PY-9 forbids it. Say so and offer the ledger |

## Steps

1. **Before the user types** (default), write the fact ledger:

   ```sh
   python3 -I Task_Authoring/tools/oe_check.py <label> --ledger
   ```

   `Working_Files/08_Fact_Ledger.md` holds, for each record under `## Records` in the decision map:
   where it is, who wrote it and when, whether the persona can read it, and its exact text, read
   from the slice database or from the injection SQL. Nothing in it is recalled, and it holds no
   Oracle Event text.
2. **After the user has typed the file** (`check`), check it:

   ```sh
   python3 -I Task_Authoring/tools/oe_check.py <label>
   ```

3. **Go through the findings with the user**, quoting the line and naming the rule. The user
   retypes. The exact form the task builder parses is:

   ```text
   OE <n> <what the step does and where>
   Expected: <exact values>
   Time: Bucket <A–F>[, grouped with OE <a>-<b>]
   ```

4. **Then review what a program cannot see**: is the path complete from the prompt to every
   required write; is each `Expected:` value the value in the ledger; would a careful agent follow
   it without the trap being named. Verify each cited value against the ledger or the slice.
   Report discrepancies with the record id; do not supply the corrected sentence.
5. Run `/create-humantime <label>` for the buckets, then `/oe` in the portal, and `/task-report`
   for its report.

## Rules

- **Never write or reword an Oracle Event or an Expected line.** Supplying a verified value ("the
  reply's `created_at` is 2021-04-18 00:36:50 UTC") is fine; composing the step is not.
- **No em dashes.** The owner's own rule (`register.py show qc.no_em_dash`): no `—` anywhere in `08_Oracle_Events.md`. The check blocks on
  one and quotes the words around it; the user retypes the line. The en dash is not an em dash.
- No non-actions ("does not give up") and no final-response text: those are graded in the rubric.
- On an Error Recovery or Async Tool Calls task the retry, fallback or wait-and-resume path is an
  Oracle Event of its own.
- An edit to the Oracle Events after `/oe` passed reopens `/oe`. `/rubric` is run again only if
  the rubric changed too (guideline 11 section 6).

## What it writes

`Working_Files/08_Fact_Ledger.md`, `Working_Files/08_OE_Check.md`, `Working_Files/checks/oe.json`
and a history line. Never `08_Oracle_Events.md`.
