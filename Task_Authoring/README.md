# Task_Authoring

The authoring pipeline for PY-9 (Quillfern Systems) tasks. It prepares and checks each part of a
task before the Eval Portal reviews it, and records what every portal report teaches.

**Status: all five phases are built; no PY-9 task has gone through them yet.** One command per
stage, from the pasted assignment to the archived task, under the names the earlier project used
(`/create-scenario`, `/create-injection`, `/create-prompt-writing`, …). The readers of portal
reports, run files and the verifier screen were fitted to the earlier project's files and have not
seen a PY-9 one: `PLAN.md` lists what is proven and what is not.

**New here? Read `Guide/00_Start_Here.md`**, then `Guide/How_To_Author_A_Task.md`. This page is the
reference for the folder.

## Layout

| Path | Contents |
|---|---|
| `Guide/` | The contributor guide: `00_Start_Here.md` (quick-start), `How_To_Author_A_Task.md` (order, checks, loop-backs), `Manual_Commands.md` (the raw command behind each skill) |
| `PLAN.md` | The pipeline design, how it learns, the phases and what is proven |
| `references/Docs/` | The 12 official guideline documents (`pdf/`, and `text/` for searching) and the "Changes in PY-9 & V3" notes |
| `references/Docs/Known_Data_Issues/` | The platform's known-base-issues file, typed out (nine data gaps, 36 base contradictions), the search terms the checks use for each contradiction, and what the downloaded slices show beside it |
| `references/universe/` | The Quillfern universe overview page and the catalogue of agent tools |
| `references/Task_Template/` | The folder a new task starts from |
| `tools/` | The programs behind the commands. Python standard library only |
| `skills/` | The command definitions, one per stage, and `install.py`, which links them into `.claude/skills` |
| `tests/` | The tests and their fixtures |
| `learnings/` | `rule_register.json`, `candidate_rules.jsonl`, `predictions.jsonl`, `check_modes.json`, `LEARNINGS.md`; see `learnings/README.md` |
| `references/Docs/Prior_Pipeline/` | Lessons carried over from the earlier project, each marked unconfirmed in PY-9 |
| `tasks/` | One folder per task |

## Who writes what

The prompt, the Oracle Events, the rubrics and the time buckets are written by you, or drafted
openly by the writing skills' `draft` forms (owner rule O02: disclosed, undisguised, and the
portal's detector and QC risk is the team's). For those the pipeline supplies verified facts
before they are written and a check after. The check tools themselves never open them for writing,
and the tests prove it. The pipeline drafts and checks everything else, including the injection
SQL.

## Set up once

```sh
python3 -I Task_Authoring/skills/install.py        # links the fifteen commands into .claude/skills
```

The links are relative and are committed, so a fresh clone already has them; run it again after
adding a skill. `--uninstall` removes only the links it made.

## Start a task

```
/create-goal <label>            for example  /create-goal task1_6b173b2b0052492dde2d3424
```

or `python3 -I Task_Authoring/tools/task_new.py <label>`.

1. The first run copies `references/Task_Template` to `tasks/<label>/`.
2. Paste the "task assigned inputs" block from the task builder into `tasks/<label>/00_Assignment.md`,
   exactly as shown, and add the attempt ID from the task page on the `Platform attempt ID:` line.
3. Run `/create-goal <label>` again. It checks the assignment and writes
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

## The stages

Each command is a skill (`skills/<name>/SKILL.md`) around one tool. The order, what has to hold
before you move on and where to go on a failure are in `Guide/How_To_Author_A_Task.md`; the raw
commands are in `Guide/Manual_Commands.md`.

| # | Command | Tool | What it does | Portal review |
|---|---|---|---|---|
| 0 | `/create-goal <label>` | `task_new.py`, `visibility.py` | Creates the folder, checks the pasted assignment, prints what the persona can reach | |
| 1 | `/create-scenario <label>` | `task_explore.py`, `visibility.py` | Evidence dossier: storyline hits in the task's slice, each marked by whether the persona can read it; the decision map | |
| 2 | `/create-injection <label>` | `task_inject.py` | Lints `01_Universe_Inject.sql` (drafting it with Claude is allowed) and previews what the agent would find | `/injection` |
| 2a | `/create-error-async <label>` *(skipped by default)* | | What an Error Recovery or Async Tool Calls task has to meet | |
| 2b | `/create-reference-files <label>` *(skipped by default)* | | Where an optional attachment goes and what must be true of it | |
| 3 | `/create-prompt-writing <label>` | `prompt_check.py --brief` | The brief: what the assignment demands of the prompt | |
| 3c | `/create-prompt-writing <label> check` | `prompt_check.py` | Checks the `04_Prompt.txt` you wrote | `/injection` + `/prompt` |
| 4 | `/create-hardening <label>` | `task_precheck.py`, `runs.py` | Reads the two pre-check run files | `/hardness` |
| 6 | `/create-oe-writing <label>` | `oe_check.py --ledger` | The fact ledger: verified facts for every decision-map record | |
| 6c | `/create-oe-writing <label> check` | `oe_check.py` | Checks the `08_Oracle_Events.md` you typed | |
| 7 | `/create-humantime <label>` | `oe_check.py --time` | The bucket arithmetic for `05_Human_Time.md` | `/oe` |
| 8 | `/create-rubric-writing <label>` | `rubric_check.py --facts` | The gradable facts the Oracle Events commit the rubric to | |
| 8c | `/create-rubric-writing <label> check` | `rubric_check.py` | Checks the `09_Rubrics.json` export | `/rubric` |
| 10 | `/create-allfail <label>` | `task_baseline.py` | The all-fail sheet (every row that failed all four runs, with the verifier's words); and it drafts the justifications in `11_AllFail_Audit.md` (O03) | |
| 11 | `/create-difficulty <label>` | `task_baseline.py` | Reward per run, the average, pass@1 | |
| any | `/task-report <file>` | `task_report.py` | Files a portal report; run after every round | |
| any | `/task-status <label>` | `gate.py`, `backtest.py` | Which passes still stand, and the next step | |
| any | `stage_evidence.py <label> <stage> make` | `stage_evidence.py` | Content-addressed attestation of a stage's check (Rule H: WARN only) | |
| any | `stage_gate.py <label> <stage> --paste` | `stage_gate.py` | The chain and the Self-review; pastes the LOCAL block on a pass | |
| any | `first_pass_controls.py <stage> <label>` | `first_pass_controls.py` | First-pass checks at their register mode | |
| any | `visibility.py check-sql --task <label>` | `visibility.py` | Final-state visibility of every decision-map record | |
| any | `known_issues.py <label>` | `known_issues.py` | Which of the platform's known data issues the task touches, in every file, and the decision map's line for each. Writes nothing; the design gate, the injection lint and the prompt, Oracle Events and rubric checks carry the same findings and block on them | |
| any | `hardness.py <label>` | `hardness.py` | The hardness guide (guideline 04, owner rule O05) for the task's failure mode: its patterns, grading rule and suggested stacks, the trap plan as written, and what the design gate says of it. Writes nothing; the design gate, the prompt, Oracle Events and rubric checks and the run readers carry the same plan | |
| any | `entity.py <label> resolve "<query>"` | `entity.py` | The person join ladder over the slice's Slack users | |
| last | `/task-archive <label>` | `task_archive.py` | Moves the task to `tasks/_completed/` and opens its section in `LEARNINGS.md` | |

Steps 5 and 9 are platform steps (trigger the baseline; run the verifier). The writing skills'
`draft` forms write the prompt, the Oracle Events, the buckets and the criteria openly (owner rule
O02); the portal's detector and QC risk is the team's.

Every tool is also a plain command: `python3 -I Task_Authoring/tools/<tool> <label>`. Each writes
its result to `tasks/<label>/Working_Files/` and a JSON record to `Working_Files/checks/`.

### What a check result means

- **BLOCK**: the file cannot work as written (SQL naming a column that does not exist, a rubric
  file with no readable row): 39 checks. Or it breaks one of the owner's own rules
  (`references/Docs/Owner_Rules/OWNER_RULES.md`; today: no em dash in any submitted text): 6 checks,
  one per place such text is written. An owner-rule block is not a prediction about the portal.
  Or it trips over one of the platform's known data issues (the nine data gaps and the 36 base
  contradictions of `references/Docs/Known_Data_Issues/`), or it breaks the hardness guide's trap
  plan: 43 checks of the kind `hard`, which the owner declared hard fails (36 for the known data
  issues, O04; 7 for the trap plan, O05). Those are the platform's own rules, so such a block does
  predict a portal FAIL. A fact about the data blocks until it is gone; a text or record that
  touches a contradiction or a gap blocks until the decision map has a line for it under
  `## Known data issues`, and is then an INFO that shows the line. A trap-plan block is fixed in the
  plan or the design.
- **WARN**: a rule a portal review enforces looks broken. It names the rule in
  `learnings/rule_register.json`, which cites the document and section. 113 checks are of this kind.
  A warning becomes blocking only through `tools/backtest.py promote`, after the portal has
  confirmed that check twice with no false alarm.
- **INFO**: something to look at that is not a breach by itself.
- **PASS** means these checks found nothing. It does not mean the portal will pass the file: whether
  a prompt has one answer, an Oracle Event path is complete, or a rubric is fair is not something a
  program decides. Each skill tells Claude to review those by reading, and to report findings, not
  wording.

### The decision map

`Working_Files/01_Decision_Map.md` is created by `/create-scenario` and filled in by you and Claude:
the five lines of guideline 04 section 1, and under `## Records` one line per record the task
relies on:

```text
slack.slack_messages  a97750770a028d7ac60e9886290b591b  # the reply with the revised figure
```

Later stages read that list: the fact ledger quotes each record, the Oracle Events check verifies
cited ids against it, and the run readers report the first call at which each model opened it.

Under `## Trap plan` it says how the task follows the hardness guide (guideline 04, owner rule O05),
one line per field; `tools/hardness.py` reads it and every later stage holds the task to it:

```text
- pattern: Tempting status field loses to the stated rule
- stack: Trusts wrong record + Bad rule application
- careless path: takes the "Approved" status on the tracker tab
- careful path: applies the covenant clause in the credit memo to the account's days past due
- placement: the clause sits in section 4 of the memo; the status is on the first Sheets tab
- right answer: Hold | on hold
- careless answer: Approved
- cascade: the account's row on the tracker; the reserve total in the email; the account named in the Slack note
```

Under `## Known data issues` it holds one line per base contradiction (B01 to B36) or data gap
(Q1 to Q9) the task touches, saying what the task does about it:

```text
- B08: settled by gmail.gmail_messages corey.combs2@gmail.com/<message id> (the signed terms)
- B05: lists the contradiction
- B06: not touched, the task grades the card limit and never whether the card is live
- Q6: 4be1c0… is Betty's: she signs it and Corey answers her by name
```

Every stage's check reads those lines. `settled by` has to name a record from `## Records`.

### After any edit

```sh
python3 -I Task_Authoring/tools/gate.py <label>
```

A pass stands only while every file that review depends on is unchanged since its report was filed.
An edit to the SQL reopens all five reviews; to the prompt, `/prompt`, `/hardness`, `/oe` and
`/rubric`; to the Oracle Events or the human time, `/oe`; to the rubric, `/rubric`. The baseline
numbers go stale with the SQL, the prompt or the rubric (guideline 11 section 6). A task whose SQL holds no statement is a no-injection task and
does not wait for `/injection`. Save each pass screen in `pass_screens/` with the review's name in
the file name (`prompt_pass.png`).

## File a portal report

```
/task-report <file>          after every portal round, pass or fail
```

or `python3 -I Task_Authoring/tools/task_report.py <file> --task <label>`.

It stores the file byte for byte in `tasks/<label>/portal_reports/` (never overwriting, never twice),
reads the review type, verdict and findings, matches the findings to the rule register, lists the
rest in `learnings/candidate_rules.jsonl`, and adds a line to `learnings/predictions.jsonl` that
pairs the portal's verdict with the local check of the same bytes, when there was one. File the
report **before** editing the reviewed file again.

**The reader has not seen a PY-9 report.** It was fitted to 333 reports of the earlier project, whose
layout the PY-9 review skills also describe. Open the stored report and check what it read; correct
it by filing the same file again with `--review`, `--verdict`, `--match N=<rule id>`
or `--candidate N`. Filing again never double-counts. `--dry-run` writes nothing; `--verify`
re-hashes every stored report.

## Look up a rule

```sh
python3 -I Task_Authoring/tools/register.py show prompt.absolute_dates
python3 -I Task_Authoring/tools/register.py match "criterion 3 is not atomic" --review rubric
python3 -I Task_Authoring/tools/register.py stats
python3 -I Task_Authoring/tools/reference.py          # the allowed values and where each was read
python3 -I Task_Authoring/tools/known_issues.py --list S2      # the known data gaps and base contradictions at a slice
python3 -I Task_Authoring/tools/known_issues.py --validate     # the typed-out known-issues file against guideline 03
python3 -I Task_Authoring/tools/hardness.py --mode "Bad rule application"   # the hardness guide's patterns for one failure mode
python3 -I Task_Authoring/tools/hardness.py --validate         # guideline 04 read as the hardness guide (patterns, stacks, self-checks)
```

## Tests

```sh
python3 -I -B -m unittest discover -s Task_Authoring/tests
python3 -I Task_Authoring/tools/register.py validate      # every rule's citation, against its document
python3 -I Task_Authoring/tools/learnings.py check
python3 -I Task_Authoring/tools/backtest.py report        # how often each local check agreed with the portal
```

The tests read the real reference documents and write only to a temporary folder. They run on a
small made-up slice built in that folder, so they need no universe data; `test_real_slices.py`
additionally checks the facts the tools assume (the clock cut, Slack and Gmail id conventions, which
seats own a mailbox) on every slice that is downloaded, and skips the rest. Fixtures named
`MADE_UP` were invented for the tests and say so in their first lines.
`assignment_s1_builder_layout_PASTED.md` is the task builder's layout as you pasted it. There is no
real PY-9 portal report, run file or verifier screen in the repository yet.
