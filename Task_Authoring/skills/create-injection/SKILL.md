---
name: create-injection
description: "Implement the /create-scenario design as injection SQL for a PY-9 slice, lint it and preview what the agent would find. Use /create-injection <label> every time 01_Universe_Inject.sql changes and before the user runs it in Universe Explorer or asks for the /injection review. Nothing is executed: the SQL is read as data, checked against the schema and the downloaded rows, and played forward in memory."
---

# /create-injection <label>

Step 2 of `Task_Authoring/Guide/How_To_Author_A_Task.md`. The injection SQL is one of the files
that may be drafted with Claude; the checks are the same whoever wrote it.

## Steps

1. **Draft or edit `01_Universe_Inject.sql`** for the design in the decision map. Column names,
   types and keys come from `universe_export/py9-sN/_schema/schema.json`; ids and timestamp formats
   are copied from neighbouring base rows, never invented from memory. Keep `01_Changelog.md` in
   step: one line per row added, changed or removed.
2. **Lint it** from the workspace root:

   ```sh
   python3 -I Task_Authoring/tools/task_inject.py <label>
   ```

3. **Fix every BLOCK** (the SQL cannot work as written) and read every WARN (a rule the /injection
   review enforces looks broken). Each finding names its rule in
   `learnings/rule_register.json`; quote the rule's source when the user asks why.
4. **Read `Working_Files/01_Inject_Preview.md` with the user**: every row as the agent would see
   it, whether the persona can read it, and the `_changelog` rows the Explorer should list.
5. **The user runs the SQL in Universe Explorer**, compares `_changelog` with the preview, and
   clicks Save & Next. Then the `/injection` review in the Eval Portal; file its report with
   `/task-report`.

## Rules

- **Never run SQL against Universe Explorer**, and never against `search.sqlite` (it is read-only).
- **Known traps:** Gmail `internal_date` is a bigint of milliseconds (the timestamp belongs in
  `date`, whatever guideline 05's example shows); Linear and Notion store dates as text, so copy an
  existing string's format exactly; nothing may be dated after the slice clock; S1 and S2 have no
  Linear or Calendar.
- Injected text must read like the people in the slice wrote it: no stub bodies, no evaluation
  words, no instructions to a reader.
- **No em dashes in seeded text.** The owner's own rule (`register.py show qc.no_em_dash`): a
  seeded message or mail is writing too. Never draft one into the SQL. The lint blocks on an em
  dash in any text value the SQL adds or changes; a base record that already holds one is left
  alone.
- A row the persona cannot read is a design decision, not a default. Say so when the preview shows
  one.
- **A task with nothing to seed** leaves the SQL as the template (`BEGIN;` and `COMMIT;` with
  nothing between). The lint says "a no-injection task", the user says so in the portal, and
  `/injection` is skipped.
- An edit to the SQL after `/injection` passed reopens all five reviews (`/task-status` shows it).

## What it writes

`Working_Files/checks/inject.json`, a line in `Working_Files/checks/history.jsonl`, and
`Working_Files/01_Inject_Preview.md`.
