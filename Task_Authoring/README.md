# Task_Authoring

The authoring pipeline for PY-9 (Quillfern Systems) tasks. It prepares and checks each part of a
task before the Eval Portal reviews it, and records what every portal report teaches.

**Status: Phase 1 of 5 is built.** `/task-new` and `/task-report` work, and the rule register is
seeded. Research, injection, the checks on your hand-written files and the run analysis are
Phases 2–5. `PLAN.md` has the design, the build order and what is still unproven.

## Layout

| Path | Contents |
|---|---|
| `PLAN.md` | The pipeline design, the stages, how it learns, the phases and their status |
| `references/Docs/` | The 12 official guideline documents (`pdf/`, and `text/` for searching) and the "Changes in PY-9 & V3" notes |
| `references/universe/` | The Quillfern universe overview page and the catalogue of agent tools |
| `references/Task_Template/` | The folder a new task starts from |
| `tools/` | The programs behind the commands. Python standard library only |
| `skills/` | The command definitions (`task-new`, `task-report`) and `install.py`, which links them into `.claude/skills` |
| `tests/` | The tests and their fixtures |
| `learnings/` | `rule_register.json`, `candidate_rules.jsonl`, `predictions.jsonl`, `LEARNINGS.md`; see `learnings/README.md` |
| `tasks/` | One folder per task |

## Who writes what

The prompt, the Oracle Events, the rubrics and the time buckets are written by you, by hand. That
is the project's rule, and prompts are screened for AI text. For those the pipeline supplies
verified facts before you write and a check after. No tool here opens them for writing, and the
tests prove it. It drafts and checks everything else, including the injection SQL.

## Set up once

```sh
python3 -I Task_Authoring/skills/install.py        # links /task-new and /task-report into .claude/skills
```

The links are relative and are committed, so a fresh clone already has them; run it again after
adding a skill. `--uninstall` removes only the links it made.

## Start a task

```
/task-new <label>            for example  /task-new david_kpi_scoreboard
```

or `python3 -I Task_Authoring/tools/task_new.py <label>`.

1. The first run copies `references/Task_Template` to `tasks/<label>/`.
2. Paste the "task assigned inputs" block from the task builder into `tasks/<label>/00_Assignment.md`,
   exactly as shown, and add the attempt ID from the task page on the `Platform attempt ID:` line.
3. Run `/task-new <label>` again. It checks the assignment and writes
   `tasks/<label>/Working_Files/00_Task_Context.json`.

What it checks, with every allowed value read from `references/` at run time:

| Check | Against |
|---|---|
| The slice is given, once, and is S1–S5. It is never inferred from the clock or the universe id | Guideline 03 section 2 |
| The clock and the universe id are that slice's | Guideline 03 section 2 and the overview page, which must agree |
| The persona is a seat at that slice, with that seat's mail address; a differently worded role is a warning | The overview page's seat table for the slice |
| Every required app is one of the ten and exists at the slice (no Linear or Calendar in S1–S2); unused services are refused | The overview page's app table; guideline 03 section 4 |
| Each failure mode is one of the nine category and sub-type pairs | Guideline 04 section 2 |
| The horizon is one of three, and only one; competency, task type and characteristic are allowed values | Guidelines 01 and 06 |
| The slice's data is on this computer and its recorded cutoff is the slice clock | `universe_export/py9-sN/slice.json` |

Status `ready` means go on; `invalid` names the wrong value and the rule; `blocked` means the slice
is not downloaded; `no_assignment` means nothing is pasted yet. Lines it could not place are
listed as `NOT READ`, never dropped.

## File a portal report

```
/task-report <file>          after every portal round, pass or fail
```

or `python3 -I Task_Authoring/tools/task_report.py <file> --task <label>`.

It stores the file byte for byte in `tasks/<label>/portal_reports/` (never overwriting, never twice),
reads the review type, verdict and findings, matches the findings to the rule register, lists the
rest in `learnings/candidate_rules.jsonl`, and adds a line to `learnings/predictions.jsonl`.

**The reader is a guess until a real report exists.** Open the stored report and check what it
read; correct it by filing the same file again with `--review`, `--verdict`, `--match N=<rule id>`
or `--candidate N`. Filing again never double-counts. `--dry-run` writes nothing; `--verify`
re-hashes every stored report.

## Look up a rule

```sh
python3 -I Task_Authoring/tools/register.py show prompt.absolute_dates
python3 -I Task_Authoring/tools/register.py match "criterion 3 is not atomic" --review rubric
python3 -I Task_Authoring/tools/register.py stats
python3 -I Task_Authoring/tools/reference.py          # the allowed values and where each was read
```

## Tests

```sh
python3 -I -B -m unittest discover -s Task_Authoring/tests
python3 -I Task_Authoring/tools/register.py validate      # every rule's citation, against its document
python3 -I Task_Authoring/tools/learnings.py check
```

The tests read the real reference documents and write only to a temporary folder; they need no
universe data. Fixtures named `MADE_UP` were invented for the tests and say so in their first
lines. `assignment_s1_builder_layout_PASTED.md` is the task builder's layout as you pasted it.
There is no real portal report in the repository yet.
