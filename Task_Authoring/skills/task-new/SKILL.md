---
name: task-new
description: "Start a PY-9 task folder and check its assignment. Use for /task-new <label>, and again after the assignment is pasted or corrected. Copies the task template to Task_Authoring/tasks/<label>, reads 00_Assignment.md, checks the slice and clock, the persona's seat, the required apps, the failure mode, the horizon and the task type against the reference documents, and writes Working_Files/00_Task_Context.json."
---

# /task-new <label>

Stage 0 of the pipeline in `Task_Authoring/PLAN.md`. It prepares a task folder and proves the
assignment is usable. It designs nothing.

## Steps

1. **Label.** `<persona>_<short-topic>`, lower case, for example `corey_workers_comp`. If the user
   gave none, ask for one. Do not invent it from the assignment.
2. **Run the tool** from the workspace root:

   ```sh
   python3 -I Task_Authoring/tools/task_new.py <label>
   ```

   If the user pasted the assignment into the chat, write it to a scratch file exactly as pasted
   and add `--assignment <that file>`. The tool copies it into `00_Assignment.md` byte for byte,
   and only while that file is still the blank template.
3. **Report what it printed**: the status, every `ERROR` and `WARN` line with the rule it names,
   and every `NOT READ` line.
4. **Act on the status.**

   | Status | What to do |
   |---|---|
   | `no_assignment` | Tell the user to paste the assignment into `tasks/<label>/00_Assignment.md` and run `/task-new <label>` again |
   | `invalid` | Say which value is wrong and what the reference says it should be. The fix is the user pasting the assignment again, or raising the mismatch in the War Room. Then run again |
   | `blocked` | The slice is not downloaded. Point to `universe_export/README.md`. Do not research with another slice's data |
   | `ready` | Read the warnings aloud; the next stage is `/task-explore` (Phase 2) |

## Rules

- **The slice is read, never inferred.** If `00_Assignment.md` has a clock or a universe id but no
  S1–S5, the tool reports the slice as missing. Ask the user; do not fill it in.
- **Do not edit the values in `00_Assignment.md`.** They are the task builder's. A wrong value is
  reported, not repaired.
- **`NOT READ` lines.** The task builder's real layout is not known yet. If a `NOT READ` line holds
  an assignment value, the reader has a gap: add the label to `tools/assignment.py` with a test in
  `tests/test_assignment.py`. Do not rearrange the user's file to suit the reader.
- **Never open or write** `04_Prompt.txt`, `05_Human_Time.md`, `08_Oracle_Events.md` or
  `09_Rubrics.json` here. They are written by the user, by hand.
- Allowed values come from `Task_Authoring/references/` through `tools/reference.py`. If the tool
  prints `REFERENCE PROBLEM`, a reference file changed its layout: fix the extractor, do not type
  the values in.

## What it writes

`tasks/<label>/` (first run only, from `references/Task_Template`) and
`tasks/<label>/Working_Files/00_Task_Context.json` (every run): the checked assignment, the slice's
clock, apps and seats with their sources, whether the slice data is on this computer, and every
finding with the register rule it applies.
