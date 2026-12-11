# Start Here — contributor quick-start

One page to go from a fresh checkout to your first stage. It covers only the things that stop you
in the first hour: which slice your assignment selects, where your task folder goes, the
assignment file, the first command, the search helpers, and the order of the stages. The method
lives in `Guide/How_To_Author_A_Task.md`; the raw commands behind each skill live in
`Guide/Manual_Commands.md`.

Run every command from the workspace root (the folder holding `Task_Authoring/`,
`universe_export/` and `claude/`), and always call Python as `python3 -I`.

**If you authored tasks in the earlier project**: the commands have the same names
(`/create-scenario`, `/create-injection`, `/create-prompt-writing`, …) and come in the same order.
What changed is in §10.

## 1 · The halves of the workspace

| Path | Role | You |
|---|---|---|
| `universe_export/` | The slice data, one folder per slice, with a downloader and a local search | Run its tools; never edit the data |
| `claude/` | The official review skills (`/injection`, `/prompt`, `/hardness`, `/oe`, `/rubric`) | Read-only. They cannot run here until the official `Evals/` package arrives |
| `Task_Authoring/` | The authoring half: skills, tools, template, guides, learnings | Write here, inside your task folder |

`Task_Authoring/` prepares the task and checks it. The five Eval Portal reviews are run by you, in
the portal, against what it produces. The pipeline never runs them for you, and its own PASS is
never a portal verdict.

## 2 · The 60-second version

```sh
# 1. Link the commands into .claude/skills (once per clone; safe to repeat)
python3 -I Task_Authoring/skills/install.py

# 2. See which slices are on this machine
(cd universe_export && python3 -I tools/grab.py status)

# 3. Start the task: creates Task_Authoring/tasks/<label>/ from the template
python3 -I Task_Authoring/tools/task_new.py task1_6b173b2b0052492dde2d3424

# 4. Paste the assignment into tasks/<label>/00_Assignment.md (§5), then run it again
python3 -I Task_Authoring/tools/task_new.py task1_6b173b2b0052492dde2d3424

# 5. See what the persona can read at the slice
python3 -I Task_Authoring/tools/visibility.py reach --task task1_6b173b2b0052492dde2d3424
```

Steps 3 to 5 are what `/create-goal <label>` does. Then start `/create-scenario <label>` and
follow the stage table in §7. At any point, `/task-status <label>` says where the task stands and
what comes next.

## 3 · The five slices

| Slice | Clock (UTC) | Persona "today" | Universe id | Seats | Linear and Calendar |
|---|---|---|---|---|---|
| S1 | 2021-04-18 01:55 | Sunday 18 April 2021 | `py9-s1` | 6 | do not exist |
| S2 | 2022-05-25 16:35 | Wednesday 25 May 2022 | `py9-s2` | 9 | do not exist |
| S3 | 2023-04-12 15:00 | Wednesday 12 April 2023 | `py9-s3` | 7 | exist |
| S4 | 2024-04-07 20:06 | Sunday 7 April 2024 | `py9-s4` | 6 | exist |
| S5 | 2025-07-14 14:21 | Monday 14 July 2025 | `py9` | 5 | exist |

These values are read from the reference documents on every run
(`python3 -I Task_Authoring/tools/reference.py` prints them with their sources); the table is here
for orientation only.

A slice has to be downloaded before a task on it can be researched. `grab.py status` shows what is
here. S2 travels with the repository as verified download chunks and is rebuilt with two commands
(root `README.md`, "What is in git"); every other slice is downloaded from Universe Explorer or
imported from a contributor's pack (`universe_export/README.md`). A task on a slice that is not
here stops with that message. It never falls back to another slice.

Each slice database is already cut at its clock: nothing in it is dated later.

## 4 · The slice comes from the assignment — never infer it

The assignment's Time Slice line selects the slice. There is no default: if the slice is missing
the tools stop, and you ask. Only that slice's data is read for the task.

Common rejections, as the tool prints them:

| In the assignment | Result |
|---|---|
| A clock and a universe id but no `S1`–`S5` | `ERROR slice is missing from the assignment. The slice is never inferred from the clock or the universe id; ask for it.` |
| A clock that is not the slice's | `ERROR current_datetime_utc '2021-04-19 01:55 UTC' is not the S1 clock 2021-04-18T01:55:00Z (Sunday).` |
| A persona who is not a seat at that slice | `ERROR persona 'Nobody Here' is not a seat at S1. Seats at S1: Corey I. Combs, Betty R. Hamilton, David A. Black, …` |
| Linear or Calendar on an S1 or S2 task | `ERROR required app Linear does not exist at S1; it exists in S3–S5 only.` |
| A failure mode that is not one of the nine | `ERROR failure mode 'Analysis — Guessing' names none of the 9 sub-types. Allowed: …` |
| A slice that is not downloaded | `ERROR S3 has not been downloaded: …/py9-s3/search.sqlite is missing. Stop here; collect the slice with universe_export/tools/grab.py before any research.` |

A wrong value is reported, never repaired. Paste the assignment again, or raise the mismatch in the
War Room. Never switch personas.

## 5 · The task folder and the assignment file

Every task has its own folder, `Task_Authoring/tasks/<label>/`, and every command takes the label.
A label is `task<n>_<attempt id>`, lower case: a running number and the task's platform attempt ID,
for example `task1_6b173b2b0052492dde2d3424`. You will build several tasks for the same persona, so
the attempt ID, not the persona's name, is what tells them apart.

Paste the "task assigned inputs" block from the task builder into `00_Assignment.md` exactly as it
is shown, and add the attempt id from the task page on its own line:

```text
🕒 Time Slice: S1 · 2021-04-18 01:55 UTC (py9-s1)
The company exits W-2 staffing and starts testing emergency trades
📖 Storyline: S1-38 — Four-KPI test scoreboard for staffing and marketplace, Mar 17-Apr 16 2021: targets, revisions and 5/5 vs 2/5
👤 Assigned Persona (auto-set): David A. Black — Director, community & marketplace ops
Email: david.a.black@quillfern.com (auto-wired into agent runs & scoped ACL — never switch personas)
🎯 Competency & Task Skill: Leadership · Analysis and synthesis
⏱️ Horizon: medium
normal 2–4 h · medium 4–15 h · long 20–50 h of manual human effort (no AI)
🪤 Planted Failure Mode: Analysis — Analysis error
Task Characteristic: Ambiguity
🧩 Required Apps: Gmail, Slack
Platform attempt ID: <the attempt id from the task page, the same one as in the label>
```

Do not reword, reorder or tidy it. Lines the reader cannot place are printed as `NOT READ`, never
dropped. Without the attempt id the task still works, but portal reports cannot be tied to it.

The numbered files in the folder are the ones that go into the task builder; `Working_Files/`
holds what the pipeline produces. `references/Task_Template/README.md` lists who writes each file.

## 6 · What `/create-goal` gives you

```sh
python3 -I Task_Authoring/tools/task_new.py <label>
python3 -I Task_Authoring/tools/visibility.py reach --task <label>
```

The first writes `tasks/<label>/Working_Files/00_Task_Context.json` and prints a status:

| Status | Meaning | What to do |
|---|---|---|
| `no_assignment` | Nothing is pasted yet | Paste the block into `00_Assignment.md`, run again |
| `invalid` | A value is wrong; the line names it and the rule | Paste again or raise it in the War Room; run again |
| `blocked` | The slice is not on this machine | Get the slice (§3) |
| `ready` | Go on | `/create-scenario <label>` |

The second is the fit census: what the persona can read, per service, at the slice. Read its `WARN`
lines before designing anything. Two facts it will show you on S1 and S2:

- **Only Corey I. Combs and Betty R. Hamilton own a Gmail mailbox.** Every other persona reaches
  Gmail only as a recipient of mail stored in those two mailboxes. Whether the agent's Gmail tools
  show such mail to the persona has to be confirmed in the Eval Portal chat before a task depends
  on it.
- **A persona may have nothing in Drive, Docs or Sheets shared with them by name** (David A. Black
  at S1 has none). Files open to anyone or to the whole domain are reported as `unsure`, not as
  visible, until you have confirmed one in the Eval Portal chat.

A thin reach is a constraint for the design, never a reason to change the persona.

## 7 · Stages, skills and checks (in order)

Each `/create-*` command is a skill in `Task_Authoring/skills/<name>/SKILL.md`. The three writing
stages have three forms: the bare command prepares facts, `draft` writes the file openly (owner
rule O02, §10), and `check` checks what was written.

| # | Skill | You | It writes (in `Working_Files/`) | Portal review |
|---|---|---|---|---|
| 0 | `/create-goal` | Paste the assignment | `00_Task_Context.json` | |
| 1 | `/create-scenario` | Choose the scenario and the trap; list the records | `01_Evidence_Dossier.md`, `01_Decision_Map.md` | |
| 2 | `/create-injection` | Run the SQL in Universe Explorer; Save & Next | `01_Inject_Preview.md` | `/injection` |
| 2a | `/create-error-async` *(skipped by default; only for Error Recovery or Async Tool Calls)* | Select the async tool, if any | | |
| 2b | `/create-reference-files` *(skipped by default; only when the scenario needs a file)* | Upload the files | | |
| 3 | `/create-prompt-writing` → **write or `draft`** → `/create-prompt-writing check` | **Write `04_Prompt.txt` (or `draft`)** | `04_Prompt_Brief.md`, `04_Prompt_Check.md` | `/injection` + `/prompt` |
| 4 | *platform*: 2 pre-check runs → `/create-hardening` | Download both run files | `06_PreCheck_Analysis.md` | `/hardness` |
| 5 | *platform*: trigger the 4 baseline rollouts | Click Next; do not wait | | |
| 6 | `/create-oe-writing` → **type or `draft`** → `/create-oe-writing check` | **Type `08_Oracle_Events.md` (or `draft`)** | `08_Fact_Ledger.md`, `08_OE_Check.md` | |
| 7 | `/create-humantime` | **Type the buckets and the two totals in `05_Human_Time.md` (or `draft`)** | (the same check record) | `/oe` |
| 8 | `/create-rubric-writing` → **write or `draft`** → `/create-rubric-writing check` | **Write the criteria (or type the draft); paste `09_Rubrics.json`** | `09_Gradable_Facts.md`, `09_Rubric_Check.md` | `/rubric` |
| 9 | *platform*: verifier on the 4 rollouts | Paste the screen into `10_Verifier_Results.md` | | |
| 10 | `/create-allfail` | Run the verifier; fix any invalid row | `11_AllFail_Sheet.md`; drafts `11_AllFail_Audit.md` (O03) | |
| 11 | `/create-difficulty` | Confirm the difficulty check | `10_Baseline_Analysis.md` | |
| 12 | `/task-status`, then `/task-archive` | Submit | a section in `learnings/LEARNINGS.md` | |

Two commands belong to no single step:

- **`/task-report <file>`** after every portal round, pass or fail. It stores the report unchanged
  and records what it teaches. File it before you edit the reviewed file again.
- **`/task-status <label>`** after any edit. A pass stands only while the files that review read
  are unchanged; an edit to the SQL reopens all five reviews.

## 8 · What a check result means

| Level | Meaning |
|---|---|
| `BLOCK` | The file cannot work as written (SQL naming a column that does not exist, a rubric file with no readable row), or it breaks one of the owner's own rules (an em dash in a submitted text), or it trips over one of the platform's known data issues (one value graded over a base contradiction, a Notion stamp, `anthonyntran`). Fix it; for a known data issue the fix is the design, or a line in the decision map that says what the task does about it (`Guide/How_To_Author_A_Task.md`, "Known data issues") |
| `WARN` | A rule a portal review enforces looks broken. The line names the rule; `python3 -I Task_Authoring/tools/register.py show <rule id>` shows the document, the section and the quoted words. Treat it as a defect to fix |
| `INFO` | Something to look at that is not a breach on its own |
| `PASS` | These mechanical checks found nothing. It does not mean the portal will pass the file |

Whether a prompt has one answer, an Oracle Event path is complete or a rubric is fair is not
something a program decides. After each `check`, Claude reads the file against the decision map
and the slice and reports what it finds, as observations with record ids, never as replacement
wording; a file written by a `draft` form is fixed in that `draft` form.

A check result can be attested with `stage_evidence.py <label> <stage> make`: a content-addressed
record of the check verdict and the sha256 of the files it read, addressed by the sha256 of its
own body. `/task-status` reads the attestations as a second channel and only ever adds a WARN
line from them (Rule H): the hash gate stays the source of truth, and a stale or missing
attestation never blocks.

`stage_gate.py <label> <stage> --paste` certifies the stage locally: the chain of upstream LOCAL
blocks, the Self-review in `Working_Files/self_review/<stage>.md`, and the stage's own check on
the current bytes. `visibility.py check-sql --task <label>` judges every decision-map record in
its final state after the injection SQL, and `entity.py <label> resolve "<query>"` resolves a
person by the join ladder. See `Guide/Manual_Commands.md` for the exact command lines.

## 9 · Search and visibility

```sh
cd universe_export
python3 -I tools/search.py find "workers comp" --service gmail,slack --sort newest
python3 -I tools/search.py get slack_messages <id>
python3 -I tools/search.py sql "SELECT ... FROM gmail_messages ..."      # read-only
python3 -I tools/search.py find "credit facility" --slice s2             # any command takes --slice
cd ..
python3 -I Task_Authoring/tools/visibility.py check --task <label> slack.slack_messages <id>
python3 -I Task_Authoring/tools/task_explore.py <label> --query "recount OR revised" --all
```

`search.py` searches the slice marked `*` in `grab.py status` unless you pass `--slice`, so name
your task's slice when it is not that one. It ignores persona access: it shows everything, as
Universe Explorer does. The agent and the verifier see only what the
persona can read. So a record is evidence only after `visibility.py check` says `yes`; `unsure`
and anything marked *confirm* go to the Eval Portal chat first. `task_explore.py` always searches
the task's own slice, cuts every search at the slice clock and marks every hit by visibility.

## 10 · Coming from the earlier project

The command names and their order are kept. These are the differences that matter:

| Earlier project | PY-9 |
|---|---|
| Two universes, chosen by the assignment's date | Five slices, S1 to S5, chosen by the assignment's Time Slice line |
| `task_inputs<Label>` folder passed as `--task-dir` | `tasks/<label>/`; every command takes the label |
| `/create-goal` printed a session goal and a fit census | `/create-goal <label>` creates the folder, checks the assignment and prints the fit census |
| `/create-prompt-writing draft`, `/create-oe-writing draft`, `/create-rubric-writing draft` | **Returned, openly.** PY-9 still forbids a model writing or polishing the prompt, the Oracle Events or the rubrics on the portal side, screens prompts for AI text, and blocks pasting into the Oracle Events field. This workspace permits disclosed drafting (owner rule O02) and accepts the portal risk. The bare command (facts only) and `check` remain |
| `check` gave suggested wording | `check` quotes your words, names the rule and says why. You reword |
| `/create-humantime` built a worksheet of minutes after the prompt | `/create-humantime` checks the bucket arithmetic after the Oracle Events: human time is now the sum of the A to F buckets on the Oracle Events, entered as bucket lines, a low end and a high end |
| 1 pre-check run and 6 baseline rollouts, one model | 2 pre-check runs and 4 baseline rollouts: Fable 5.2 and GPT 6.2 Astra |
| Average below 90 / 85 / 70% by mode, fewer than 5 full passes | Average weighted reward 80% or less; pass@1 26% or less (at most 1 of 4) |
| `stage_gate.py <stage> --paste` after every stage, then a release gate | `/task-status <label>` plus `stage_gate.py <label> <stage> --paste`: the hash gate stays the source of truth (Rule H), and the pasted LOCAL block is a second channel that only ever adds WARN lines. A block is labelled LOCAL, never pasted into the portal, and pasting it never changes a file hash |
| `report_intake.py intake` | `/task-report <file>` |
| Flat rubric rows | Option A dependent rubrics: weight-0 existence parents and one layer of children |
| `/create-error-async` configured rates and modes | Error Recovery is automatic (no picker); only an Async task selects a tool |
| Lessons in `learnings/` | Carried over as rules marked "earlier project, unconfirmed in PY-9" (`references/Docs/Prior_Pipeline/LESSONS.md`). Where they disagree with a PY-9 document, PY-9 wins |

## 11 · Don'ts

- Never run SQL against Universe Explorer from here; you run it there. Never write to
  `search.sqlite`.
- Never infer the slice, and never read another slice's data for a task.
- Never invent an assignment value, an email, a role, a date or a record id.
- Never ask Claude to write or reword `04_Prompt.txt`, `08_Oracle_Events.md`, `09_Rubrics.json` or
  the bucket lines. Ask what is wrong and why.
- Never leave an em dash (`—`) in anything you submit: the prompt, the Oracle Events, the bucket
  lines, a rubric row, an all-fail justification, or seeded text. It is this workspace's own rule
  (`references/Docs/Owner_Rules/OWNER_RULES.md`) and every check blocks on one. The en dash in
  `OE 3–6` is fine.
- Never build on one of the platform's known data issues: one value where the base records
  contradict each other, a Notion created or edited time, a Slack attachment's contents, an
  unchecked commit or diff, a redacted value, the time of the agent's own write, the wrong
  address for Corey, `anthonyntran`. They are hard fails and the checks block on them from the
  first day (owner rule O04). Never write a line under `## Known data issues` that you have not
  verified in the slice, and never reword a text to get past the search terms.
- Never design a trap outside the hardness guide. The owner's hardness guide is guideline 04, and by
  owner rule O05 the trap is one of section 2's patterns for the assigned failure mode, written under
  `## Trap plan` in the decision map before any SQL (`python3 -I Task_Authoring/tools/hardness.py <label>`
  lists them). Never write a value or a spelling into the plan to quiet a check.
- Never change a stored portal report or a downloaded run file.
- Never edit `learnings/check_modes.json` by hand to make a warning go away.
- Never edit `claude/` or the slice data; keep every task artifact in its own task folder.

## 12 · Where to read next

| Need | Read |
|---|---|
| Order, checks and loop-backs | `Guide/How_To_Author_A_Task.md` |
| Raw commands behind each skill | `Guide/Manual_Commands.md` |
| What is proven and what is not | `PLAN.md`, section "Status" |
| A rule and where it comes from | `python3 -I Task_Authoring/tools/register.py show <rule id>`; the guideline text in `references/Docs/text/` |
| Getting or sharing slice data | `universe_export/README.md` |
| What earlier tasks taught | `learnings/LEARNINGS.md`, `learnings/README.md` |
| The platform's known data issues | `references/Docs/Known_Data_Issues/Known_Data_Issues.md`; `python3 -I Task_Authoring/tools/known_issues.py --list S2` |
| The hardness guide (trap patterns per failure mode) | Guideline 04, `references/Docs/text/04_building_a_task_and_failure_modes.txt`; `python3 -I Task_Authoring/tools/hardness.py --mode "Bad rule application"` |
