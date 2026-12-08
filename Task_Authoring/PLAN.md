# Task authoring pipeline for PY-9: plan

Written 2026-12-08. Status: Phase 0 done; Phases 1–5 not started.

## Goal

Take one PY-9 assignment from "pasted from the task builder" to "submitted with five pass
screens" in as few Eval Portal rounds as possible, and get better at it with every report the
portal returns.

It follows the shape of the previous pipeline in `~/Source/Outlier/OC/Task_Authoring`: a task
folder with numbered files, one command per stage, deterministic checks before each portal review,
and a rule register that grows from stored portal reports. It starts the same way that one did:
without the official `Evals/` package, learning the platform's rules from its reports.

## What is different from the OC pipeline

1. **You write the prompt, the Oracle Events and the rubrics.** The OC bundle kept a "local
   exception" that let a model draft them. PY-9 states the rule three times (workflow 2.1, portal
   guide §2, failure-mode guide §5), screens every prompt with an AI-text detector, and blocks
   pasting into the OE field. So for those three files the pipeline prepares (verified facts,
   coverage lists, structure rules) and checks (lints and reviews of what you wrote). It does not
   draft or reword them. Everything else is assisted: research, the decision map, trap design,
   injection SQL, time-bucket arithmetic, trajectory analysis, the all-fail audit.
2. **The universe is a local database, not unpacked bundles.** `universe_export/` downloads a slice
   and builds `search.sqlite`. Every lookup, ID check and visibility check runs against that file.
3. **Five slices instead of two dates.** The slice is read from the assignment and never guessed;
   a task on a slice that has not been downloaded stops with that message.
4. **Smaller first.** OC grew to 66,000 lines of tools. This starts with the checks the PY-9
   guidelines state outright and adds one only when a portal report shows it is needed.

## The stages

They follow the four official stages (guideline 02). Each command writes into the task folder's
`Working_Files/` and ends with a local check that must pass before the matching portal review.

| # | Command | What the pipeline does | What you do | Portal review |
|---|---|---|---|---|
| 0 | `/task-new <label>` | Copies the template, reads `00_Assignment.md`, validates it (persona is a seat at that slice, required apps exist there, failure-mode sub-type is one of the 9), writes `00_Task_Context.json` | Paste the assignment | |
| 1 | `/task-explore` | Researches the storyline in the slice database: candidate deciding facts with record ids, which of them the persona can see, base contradictions nearby, and trap options for the assigned failure mode. Writes the 5-line `01_Decision_Map.md` and `01_Evidence_Dossier.md` | Choose the scenario and trap | |
| 2 | `/task-inject` | Drafts `01_Universe_Inject.sql` for the chosen design and lints it: real tables and columns, new ids above the base maximum, every time on or before the slice clock, parents before replies, persona reachability, no Linear or Calendar in S1–S2, no stub bodies. Applies it to a scratch copy of the database to show what the agent will find | Run it in the Explorer, check `_changelog`, Save & Next | `/injection` |
| 3 | `/task-prompt` | Brief: what the ask must settle, destinations to name, absolute dates, what must not appear. Check: lints `04_Prompt.txt` (relative dates, tool names, meta terms, Markdown, ids, answer-key clauses, the AI-syntax cluster signals) and reviews it for a single ground truth | **Write `04_Prompt.txt`** | `/prompt` |
| 4 | `/task-precheck` | Reads the two pre-check trajectories: did each model reach the trap, fall into it, and on what step. Says whether the trap needs deepening in the data | Run both pre-checks, download the JSON | `/hardness` |
| 5 | `/task-oe` | Fact ledger: every step's record ids and exact values, verified against the database plus your SQL. Check: format, `Expected:` values, every required app and write covered, no non-actions, bucket totals inside the horizon | **Write `08_Oracle_Events.md` and `05_Human_Time.md`** | `/oe` |
| 6 | `/task-rubric` | List of gradable facts from your OEs. Check: Option A structure (weight-0 parents, one-layer children that start with the parent action and name the container), one property per row, weights 1/3/5, no vague exemplars, a row that catches the failure mode, the V3 QC bar tally | **Write the rubrics; paste `09_Rubrics.json`** | `/rubric` |
| 7 | `/task-baseline` | Reads the four baseline trajectories and the verifier results: completed runs, average weighted reward, pass@1, and an audit sheet for every all-fail row | Run the verifier, rate the all-fails | |
| 8 | `/task-report <file>` | Files a portal report into the task, reads its verdict and findings, matches them to the rule register, and lists anything new | Save each report | |
| 9 | `/task-archive` | Moves the finished task to `tasks/_completed/`, writes its section in `LEARNINGS.md` | | |

`/task-report` is the one that runs after every portal round, pass or fail.

## How it learns

Three files in `learnings/` and one loop.

- `rule_register.json`: every rule a task is judged by. Each entry has the stage, the rule in one
  sentence, where it comes from, whether the wording is the platform's own or reconstructed, how
  the platform scores it, and the local check that implements it (or none, when it needs
  judgement).
- `LEARNINGS.md`: one section per task: what failed, the stored report that shows it, the root
  cause, the fix that worked, the general rule.
- `predictions.jsonl`: for each portal round, what the local checks predicted and what the portal
  returned, keyed by the hash of the file that was reviewed.

The loop, after each portal report:

1. **File it** unchanged under the task's `portal_reports/`, bound to the task's attempt id.
2. **Read it**: verdict, review version, scoring table, issues found.
3. **Match** each issue to a register rule. A match updates `last_seen` and `hits`.
4. **Anything unmatched is a new rule.** It enters the register with the report excerpt as its
   source and `wording: verbatim` or `reconstructed`.
5. **Mechanise what a program can decide.** New checks start in warn mode. A check moves to
   blocking only after it agrees with the stored reports in a backtest.
6. **Record the prediction pair**, so the gap between local checks and the portal is a number.

Before the first report exists, the register is seeded from the 12 guideline documents and the
"Changes in PY-9 & V3" notes, each rule citing its document and section.

## What it needs that is missing today

| Missing | Effect | Plan |
|---|---|---|
| Official `Evals/` package | The five review skills in `claude/` cannot run locally | Use our own checks; wire the official skills in when the package arrives |
| Portal report samples | The report parser is a guess until one exists | Build intake to store any file first; fit the parser to the first real reports |
| Slices S2–S5 | Only S1 tasks can be researched locally | Collect them with the downloader kit in `universe_export/` |
| Trajectory JSON samples | Pre-check and baseline analysis cannot be built blind | Build stage 4 and 7 after the first pre-check |
| Raw file bytes (`_files`) | Drive file and attachment contents are text-only | Use the extracted text; verify in the Explorer when a task depends on a file |

## Phases

| Phase | Builds | Done when |
|---|---|---|
| 0 | Repo structure, git, reference documents as text, task template, this plan | Done 2026-12-08 |
| 1 | `/task-new`, assignment validation, rule register seeded from the guidelines, `/task-report` intake, learnings files | A real assignment validates and a stored report files cleanly |
| 2 | `/task-explore`, persona visibility from guideline 10, `/task-inject` with SQL lint and scratch-database apply | An S1 scenario goes from assignment to linted SQL |
| 3 | Checks for the prompt, Oracle Events, human time and rubrics | Each check runs on a hand-written file and cites a register rule for every finding |
| 4 | `/task-precheck` and `/task-baseline` | They reproduce the portal's difficulty numbers from the run files |
| 5 | Backtests, a stage gate, `/task-archive`, official `Evals/` wired in | A new check cannot go blocking without a backtest |

Phase 1 can start now. Phases 2 and 3 need one real assignment to build against.
