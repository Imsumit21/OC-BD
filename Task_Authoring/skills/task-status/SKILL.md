---
name: task-status
description: "Show where a PY-9 task stands and which portal passes an edit has made stale. Use for /task-status <label> at the start of a session, after any edit to a reviewed file, and before submitting. For each of the five reviews it shows whether the file is written, the local check and whether it is of the current file, the latest filed portal report, and whether that pass still stands; then the baseline numbers and the next step."
---

# /task-status <label>

The stage gate of `Task_Authoring/Guide/How_To_Author_A_Task.md`. It reads file hashes recorded when each
report was filed; it trusts nothing typed into a status file, and it writes nothing.

## Steps

1. **Run it** from the workspace root:

   ```sh
   python3 -I Task_Authoring/tools/gate.py <label>
   ```

2. **Read the table to the user** and the `NEXT:` line. A pass stands only while every file that
   review depends on is unchanged since its report was filed (guideline 11 section 6):

   | Review | Reopened by an edit to |
   |---|---|
   | `/injection` | the SQL |
   | `/prompt` | the SQL, the prompt |
   | `/hardness` | the SQL, the prompt |
   | `/oe` | the SQL, the prompt, the Oracle Events, the human time |
   | `/rubric` | the SQL, the prompt, the rubric |
   | the baseline numbers | the SQL or the prompt (four new runs), the rubric (the verifier again) |

3. **Before an edit to a file that already passed**, tell the user which reviews it will reopen.
   Putting the reviewed bytes back restores the pass.
4. **Ready to submit** means: every review passes on the current files, a pass screen for each is
   saved in `pass_screens/` with the review's name in its file name (`oe_pass.png`), and the
   baseline numbers are inside the bar for the current rubric and prompt. Anything less, say what
   is missing.
5. **A task with no seeded data**: when the SQL holds no statement between `BEGIN;` and `COMMIT;`
   the gate shows `/injection` as "no injection" and does not wait for it. Confirm with the user
   that this is meant, not a file they have yet to fill in.

## How well the local checks agree with the portal

```sh
python3 -I Task_Authoring/tools/backtest.py report
python3 -I Task_Authoring/tools/backtest.py promote <check id>
python3 -I Task_Authoring/tools/backtest.py demote <check id> --because "<reason>"
```

A rule check is a warning until the portal has confirmed it twice with no false alarm; only then
may `promote` make it blocking. Never edit `learnings/check_modes.json` by hand to get round that.

## Rules

- A report must be filed with `/task-report` **before** the reviewed file is edited again, or the
  gate cannot tie the verdict to the bytes that were reviewed.
- "Evals/ is not here" means the official review skills in `claude/` cannot run locally; the five
  reviews run in the Eval Portal only.
