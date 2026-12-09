---
name: task-archive
description: "Close a PY-9 task: move its folder to Task_Authoring/tasks/_completed/ and open its section in learnings/LEARNINGS.md. Use for /task-archive <label> after the task is submitted, or with --as skipped or --as abandoned and a reason when it is dropped. Refuses a task that /task-status does not show as ready unless it is archived as skipped or abandoned."
---

# /task-archive <label>

The last step of `Task_Authoring/Guide/How_To_Author_A_Task.md`. Moving a folder is the small part; the section
in `LEARNINGS.md` is the point.

## Steps

1. **Confirm with the user that the task is submitted** (or is being dropped, and why). Archiving
   moves the whole folder; do not do it on a guess.
2. **Archive** from the workspace root:

   ```sh
   python3 -I Task_Authoring/tools/task_archive.py <label>
   python3 -I Task_Authoring/tools/task_archive.py <label> --as skipped --because "<reason>"
   ```

   Nothing is deleted: reports, run files and working files move with the folder to
   `tasks/_completed/<label>_<date>/`.
3. **Write the lessons with the user.** The tool opens one lesson per portal round that did not
   pass, with the review, round, verdict, report file, hash and matched rules filled in. For each,
   read the stored report again and write: what failed, the root cause, the fix that worked (what
   changed, never prompt, Oracle Event or rubric text to reuse), and the general rule's id in the
   register (existing, or a new one promoted from `candidate_rules.jsonl`).
4. **Check the file and the open items**:

   ```sh
   python3 -I Task_Authoring/tools/learnings.py check          # format, and lessons still TO WRITE
   python3 -I Task_Authoring/tools/backtest.py report          # did the local checks agree with the portal
   ```

5. If a check was confirmed twice with no false alarm, tell the user it can be promoted
   (`/task-status`). If the portal flagged something no check caught, say which rule and whether a
   program could check it.

## Rules

- A lesson's evidence is always a stored file. A lesson with no report behind it says so.
- Commit only when the user asks.
