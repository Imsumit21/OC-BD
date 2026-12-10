---
name: create-scenario
description: "Design a PY-9 task's scenario from its own slice, through its persona's eyes, before any SQL. Use /create-scenario <label> after /create-goal says the assignment is ready, and again with --query for each new lead. Writes Working_Files/01_Evidence_Dossier.md (what the assignment demands, what the persona can read, search hits marked by visibility, known base contradictions) and creates the five-line 01_Decision_Map.md once; the user chooses the scenario and the trap. Ends with the design gate (design_gate.py: horizon sketch against the assigned band, window sweep, portal pre-check answers on file): no SQL until it passes."
---

# /create-scenario <label>

Step 1 of `Task_Authoring/Guide/How_To_Author_A_Task.md`. Retrieval, then design with the user.
The tool retrieves; it proposes no scenario.

## Steps

1. **Run the first pass** from the workspace root:

   ```sh
   python3 -I Task_Authoring/tools/task_explore.py <label>
   ```

   It refuses a task whose assignment is not `ready` and a slice that is not downloaded. It never
   falls back to another slice.
2. **Read `Working_Files/01_Evidence_Dossier.md`**, all of it: the guideline's own words for the
   assigned failure mode and characteristic, what the persona can reach at this slice, and the
   storyline hits.
3. **Follow leads** with more searches. Every search is cut at the slice clock:

   ```sh
   python3 -I Task_Authoring/tools/task_explore.py <label> --query "plumber signups" --query '"week 3" OR recount'
   python3 -I Task_Authoring/tools/task_explore.py <label> --query KPI --after 2021-03-17 --all
   ```

   `--all` also lists hits the persona cannot read (useful for a restricted-source trap, never as
   the answer's only source). The storyline title's own words are not always in the data: try the
   people, the numbers and the dates.
4. **Check every record the design leans on** before relying on it:

   ```sh
   python3 -I Task_Authoring/tools/visibility.py check --task <label> slack.slack_messages <id>
   ```

   `yes` is safe. `unsure` or a basis marked *confirm* (a Gmail message in someone else's mailbox,
   a domain-shared Drive file) must be confirmed by the user in the Eval Portal chat first.
5. **Fill in `Working_Files/01_Decision_Map.md` with the user**: the five lines of guideline 04
   section 1 and, under `## Records`, one line per record the task relies on
   (`service.table  <row id>  # what it is`). Later stages read that list. Run the tool again: the
   dossier's last section checks each listed record.
6. **Pass the design gate before any SQL.** Every SQL edit reopens `/injection`, so a design problem
   found after the SQL costs a full portal round each time (task2 needed five rounds; three were
   design problems the design text alone would have shown). Fill the three sections under line 5:
   - **`## Horizon sketch`**: one line per work block a person does by hand, with its bucket
     (`- C  Credit row: ...`). Sketch the blocks honestly, then check the midpoint against the
     assigned horizon. If it is short, add real work to the design (a planned item that needs
     evidence from several apps, a second required write); never split steps to pad.
   - **`## Window sweep`**: search the persona's own area for everything in the task window (hires,
     offers, vendor deals, decisions, reversals), one line per search with what it found. Anything
     there that the design does not settle is a fork: settle it in the design (in or out, said in a
     record) before the SQL.
   - **`## Design pre-check`**: print the design and the five questions, ready to paste into the
     Eval Portal chat:

     ```sh
     python3 -I Task_Authoring/tools/design_gate.py <label> --questions
     ```

     Store each answer unchanged in `portal_reports/chat/` and name the file on its line. Read
     every answer: one that finds a fork, a short horizon or an optional write is fixed in the
     design, and the question is asked again.

   Then run the gate:

   ```sh
   python3 -I Task_Authoring/tools/design_gate.py <label>
   ```

   No SQL until it says PASS. PASS means only that the sections are filled, the sketch fits the band
   and every answer is on file; the answers themselves are yours to read.
7. **Tell the user** what was found, what is base data and what would have to be injected, and
   which records still need confirming. The user chooses the scenario and the trap.

## Rules

- **Slice first.** Only the task's own slice. Never infer it, never mix slices.
- **The local search ignores persona access.** A hit is evidence only once `visibility.py` says the
  persona can read it.
- **Never run SQL against Universe Explorer.** The user runs queries there.
- The decision map and analysis may be drafted with the user. Prompt, Oracle Event, rubric and
  bucket wording belongs to the writing skills' `draft` forms, never here.
- Prefer base data. Inject only what the storyline lacks (guideline 05).
- The complexity and the planted failure mode live in the records, never in the prompt
  (guideline 02 section 1.3).
- **Design before SQL.** A scope change made to settle a fork can push the horizon out of its band:
  sketch the horizon again after every design change, and ask the portal again.

## What it writes

`Working_Files/01_Evidence_Dossier.md` (rewritten every run), `Working_Files/01_Decision_Map.md`
(created once, never overwritten), and from the gate `Working_Files/checks/design.json` and a
history line.
