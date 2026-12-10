---
name: create-goal
description: "Start a PY-9 task: create its folder, check the pasted assignment, and show what the assigned persona can reach at the slice. Use /create-goal <label> first, before /create-scenario, and again after the assignment is pasted or corrected. Copies the task template to Task_Authoring/tasks/<label>, reads 00_Assignment.md, checks the slice and clock, the persona's seat, the required apps, the failure mode, the horizon and the task type against the reference documents, writes Working_Files/00_Task_Context.json, and prints the persona's reach per service."
---

# /create-goal <label>

Step 0 of `Task_Authoring/Guide/How_To_Author_A_Task.md`: the start of every task. It prepares the
task folder, proves the assignment is usable, and says what the persona can reach. It designs
nothing and names no storyline, trap or answer.

## Steps

1. **Label.** `task<n>_<attempt id>`, lower case, for example `task1_6b173b2b0052492dde2d3424`: a
   running number and the task's platform attempt ID. Several tasks are built for the same
   persona, so the persona's name does not tell them apart; the attempt ID does. If the user gave
   no label, ask for the attempt ID and the number. Do not invent either. The same attempt ID goes
   on the `Platform attempt ID:` line of `00_Assignment.md`.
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
   | `no_assignment` | Tell the user to paste the assignment into `tasks/<label>/00_Assignment.md` and run `/create-goal <label>` again |
   | `invalid` | Say which value is wrong and what the reference says it should be. The fix is the user pasting the assignment again, or raising the mismatch in the War Room. Then run again |
   | `blocked` | The slice is not downloaded. Point to `universe_export/README.md`. Do not research with another slice's data |
   | `ready` | Go on to step 5 |

5. **Fit census**, once the status is `ready`:

   ```sh
   python3 -I Task_Authoring/tools/visibility.py reach --task <label>
   ```

   It prints, per service, what the persona can read at the slice, and a `WARN` for every thin
   spot: no mailbox of their own, nothing shared with them in Drive, a required app the slice does
   not have.
6. **Tell the user the goal of the task, in facts only**: the slice and the persona's "today", the
   persona and role, the competency and task type, the horizon in hours, the characteristic, the
   planted failure mode, the required apps, and each reach limit with what it means for the design
   (for example: "Gmail is required but David has no mailbox at S1; the Gmail evidence has to be
   mail he is a recipient of, and that basis must be confirmed in the Eval Portal chat"). A thin
   reach is never a reason to change the persona or skip the task: it is a constraint for
   `/create-scenario`. Say which of the platform's known data issues are in force at the slice
   (`python3 -I Task_Authoring/tools/known_issues.py --list <slice>`): the data gaps, and how many
   base contradictions are on record up to it. At S1 to S4 Corey's Slack user id also carries the
   CTO's and engineers' messages; at S5 the CTO's mailboxes are near-empty and her primary
   calendar returns 404, which matters most when she is the persona. The next stage is
   `/create-scenario <label>`.

## Rules

- **The slice is read, never inferred.** If `00_Assignment.md` has a clock or a universe id but no
  S1–S5, the tool reports the slice as missing. Ask the user; do not fill it in.
- **Do not edit the values in `00_Assignment.md`.** They are the task builder's. A wrong value is
  reported, not repaired. Never switch personas.
- **`NOT READ` lines.** If a `NOT READ` line holds an assignment value, the reader has a gap: add
  the label to `tools/assignment.py` with a test in `tests/test_assignment.py`. Do not rearrange
  the user's file to suit the reader.
- **Never open or write** `04_Prompt.txt`, `05_Human_Time.md`, `08_Oracle_Events.md` or
  `09_Rubrics.json` here. They are written by the user by hand, or by the matching writing skill's
  `draft` form (owner rule O02).
- Allowed values come from `Task_Authoring/references/` through `tools/reference.py`. If the tool
  prints `REFERENCE PROBLEM`, a reference file changed its layout: fix the extractor, do not type
  the values in.

## What it writes

`tasks/<label>/` (first run only, from `references/Task_Template`) and
`tasks/<label>/Working_Files/00_Task_Context.json` (every run): the checked assignment, the slice's
clock, apps and seats with their sources, whether the slice data is on this computer, and every
finding with the register rule it applies. The fit census writes nothing.
