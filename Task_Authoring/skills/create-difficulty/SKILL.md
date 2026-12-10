---
name: create-difficulty
description: "Compute a PY-9 task's baseline difficulty numbers as the Baseline Difficulty Statistics step will count them. Use /create-difficulty <label> after /create-allfail, once the four run files and the verifier results are in the task folder. Checks four completed rollouts (2 Fable 5.2 and 2 GPT 6.2 Astra, none errored), the average weighted reward with the parent-failure cascade (bar 80% or less) and pass@1 (bar 26% or less: at most 1 of 4), and says what to do when a band fails."
---

# /create-difficulty <label>

Step 11 of `Task_Authoring/Guide/How_To_Author_A_Task.md`, the last check before submitting.

## Steps

1. **Run it** from the workspace root (the same tool as `/create-allfail`; run it again after any
   rubric fix and a new verifier run):

   ```sh
   python3 -I Task_Authoring/tools/task_baseline.py <label>
   ```

2. **Report the four checks** of guideline 02 section 4.3 from
   `Working_Files/10_Baseline_Analysis.md`:

   | Check | Bar |
   |---|---|
   | Completed rollouts | All 4: 2 Fable 5.2 and 2 GPT 6.2 Astra at max effort, none errored |
   | Average weighted reward | 80% or less, with a child counted as failed whenever its parent failed |
   | Pass@1 | 26% or less: at most 1 of the 4 runs passes every row |
   | Dependencies and failure mode | One layer only, and the row aimed at the planted failure mode really caught failures |

3. **Check the tool's numbers against the portal's own.** If they differ, the portal is right:
   find out why (rows left unmatched, a paste of an older rubric, runs in another order) and say
   so before anything else.
4. **If a band fails**, the task is too easy. Deepen the trap in the universe or tighten the
   scenario (`/create-hardening` to read where every run got through, then `/create-scenario` and
   `/create-injection`), following the hardness guide (`python3 -I Task_Authoring/tools/hardness.py <label>`,
   owner rule O05). Never delete valid rows or add unfair ones to move the numbers. The analysis
   also says whether the row aimed at the planted failure mode (the weighted row naming the trap
   plan's right answer) failed in any run; a warning when it passed in every run, because QC asks
   that the failure-mode row actually caught failures.
5. **If every band holds**, run `/task-status <label>`: it says whether all five reviews still
   pass on the files as they are now and whether each pass screen is saved.

## Rules

- **Fairness first, then difficulty.** Settle the all-fail audit (`/create-allfail`) and re-run
  the verifier before reading the average: a broken row distorts it.
- The numbers belong to one rubric and one prompt. An edit to either makes them stale;
  `/task-status` shows it.
- The fourth check is partly a reading: the tool counts layers and all-fail rows, but which row
  targets the failure mode is the user's to say.
- Where Error Injection or Async Wait is configured, the error or the async sequence must have
  fired in the run files; the tool flags a run in which it did not.
- The reader has not seen a PY-9 verifier screen or run file yet (see `/create-allfail`).

## What it writes

`Working_Files/10_Baseline_Analysis.md`, `Working_Files/11_AllFail_Sheet.md`,
`Working_Files/checks/baseline.json` and a history line.
