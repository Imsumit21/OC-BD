---
name: create-scenario
description: "Design a PY-9 task's scenario from its own slice, through its persona's eyes, before any SQL. Use /create-scenario <label> after /create-goal says the assignment is ready, and again with --query for each new lead. Writes Working_Files/01_Evidence_Dossier.md (what the assignment demands, what the persona can read, search hits marked by visibility, the platform's known data issues at the slice: nine data gaps and every base contradiction on record) and creates the five-line 01_Decision_Map.md once; the user chooses the scenario and the trap. Ends with the design gate (design_gate.py: horizon sketch against the assigned band, window sweep, portal pre-check answers on file, a line in the decision map for every known data issue the design touches): no SQL until it passes."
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
   assigned failure mode and characteristic, what the persona can reach at this slice, the
   storyline hits, and section 5: the data gaps in force (Q1 to Q9) and every base contradiction on
   record up to this slice (B01 on), with the ones the storyline or a query touches marked and
   searched for. Read the whole table, not only the marked rows: the marks come from search terms,
   and a task can stand on a contradiction in other words.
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
6. **Dispose of every known data issue the design touches.** A breach is a hard fail at the portal,
   so this is settled in the design, before any SQL (owner rule O04):

   ```sh
   python3 -I Task_Authoring/tools/known_issues.py <label>
   python3 -I Task_Authoring/tools/known_issues.py <label> --locate B05
   ```

   The first lists what the storyline, the five lines, the sketch and every base record under
   `## Records` touch; the second searches the slice for one contradiction and marks each hit by
   whether the persona can read it. For each `BLOCK`, decide with the user, then write one line
   under `## Known data issues` in the decision map:
   - `- B08: settled by <record id>`: a superseding authoritative record settles it. The record is
     in `## Records`, dated on or before the slice clock, later than the records it supersedes, and
     readable by the persona. Seed one if the base has none.
   - `- B05: lists the contradiction`: the task grades reporting both sides. This is the natural
     design when the assigned failure mode is *Fails to list contradiction*; with *Trusts wrong
     record* the design needs the settling record instead.
   - `- B06: not touched, <why>`: written only after reading the task against the contradiction.
   - `- Q6: <who wrote the message and what in its context shows it>`, and likewise for a Notion
     record (Q1: what dates it outside Notion), a Slack file (Q3: where the fact stands as text), a
     commit or a diff (Q4: the Explorer or portal-chat check that it loads), a redacted value (Q5).

   A line is a claim: verify it in the slice first, and never write one to silence a block. Facts
   about the data cannot be disposed of: `anthonyntran`, the CEO address of another slice, a
   record dated after the slice clock, the S5 CTO's primary calendar. Those are fixed.
7. **Pass the design gate before any SQL.** Every SQL edit reopens `/injection`, so a design problem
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

   No SQL until it says PASS. PASS means only that the sections are filled, the sketch fits the band,
   every answer is on file and every known data issue the design touches has its line; the answers
   and the lines themselves are yours to read. The pre-check text carries the lines, so the portal
   chat sees what the design does about each contradiction.
8. **Tell the user** what was found, what is base data and what would have to be injected, which
   known data issues the design touches and how each is disposed of, and which records still need
   confirming. The user chooses the scenario and the trap.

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
- **Known data issues are hard fails** (`register.py show qc.known_issues_hard_fail`). No single
  value is asked for, expected or graded where the base records contradict each other, unless a
  superseding authoritative record settles it or the task grades listing the contradiction. Only
  rows of the task's slice or an earlier one are used, and both sides of a contradiction are
  checked for date and persona access before a task builds on them. No design rests on a Notion
  stamp, a Slack attachment's bytes, a commit or diff that was not checked, a redacted value, the
  S5 CTO's mailboxes or primary calendar, or on who "posted" a Slack message under the CEO's user
  id in S1 to S4. An empty mailbox returns nothing, not an error.

## What it writes

`Working_Files/01_Evidence_Dossier.md` (rewritten every run), `Working_Files/01_Decision_Map.md`
(created once, never overwritten), and from the gate `Working_Files/checks/design.json` and a
history line.
