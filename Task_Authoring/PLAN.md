# Task authoring pipeline for PY-9: plan

Written 2026-12-08. Status: **all five phases are built (2026-12-09)** and no PY-9 task has been run
through them yet. What is proven on real data and what is still unproven is listed under "Status"
at the end; read that before trusting a check.

## Goal

Take one PY-9 assignment from "pasted from the task builder" to "submitted with five pass
screens" in as few Eval Portal rounds as possible, and get better at it with every report the
portal returns.

It follows the shape of the previous pipeline in `~/Source/Outlier/OC/Task_Authoring`: a task
folder with numbered files, one command per stage, deterministic checks before each portal review,
and a rule register that grows from stored portal reports. It starts the same way that one did:
without the official `Evals/` package, learning the platform's rules from its reports.

## What is different from the OC pipeline

1. **The prompt, the Oracle Events, the rubrics and the time buckets are drafted openly.** PY-9
   states the authorship rule three times (workflow 2.1, portal guide §2, failure-mode guide §5),
   screens every prompt with an AI-text detector, and blocks pasting into the OE field. Those
   portal rules stand. By team decision (owner rule O02, 2026-12-09) this workspace drafts the
   four files anyway, disclosed and undisguised, and accepts the detector and QC risk. The writing
   skills' `draft` forms write them; the lints and reviews still check them, and the AI-text signal
   findings act as the risk report. Everything else is assisted as before: research, the decision
   map, trap design, injection SQL, time-bucket arithmetic, trajectory analysis, the all-fail
   audit.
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
| 0 | `/create-goal <label>` | Copies the template, reads `00_Assignment.md`, validates it (persona is a seat at that slice, required apps exist there, failure-mode sub-type is one of the 9), writes `00_Task_Context.json`, prints what the persona can reach | Paste the assignment | |
| 1 | `/create-scenario` | Researches the storyline in the slice database: storyline hits with record ids, which of them the persona can see, the known data issues in force at the slice (the data gaps and every base contradiction on record, the touched ones searched for), and the guideline's playbook for the assigned failure mode. Writes `01_Evidence_Dossier.md` and the 5-line `01_Decision_Map.md`; the design gate blocks until every known data issue the design touches has its line | Choose the scenario and trap | |
| 2 | `/create-injection` | Lints `01_Universe_Inject.sql` (Claude may draft it): real tables and columns, id conventions, every time on or before the slice clock, parents before replies, persona reachability, no Linear or Calendar in S1–S2, no stub bodies. Replays it in memory on top of the slice's rows, twice, to show what the agent will find and that a second run changes nothing | Run it in the Explorer, check `_changelog`, Save & Next | `/injection` |
| 2a, 2b | `/create-error-async`, `/create-reference-files` | Skipped by default. The rules an Error Recovery or Async task, or an attachment, brings | Select the async tool; upload the file | |
| 3 | `/create-prompt-writing`, then `check` | Brief: what the ask must settle, absolute dates, what must not appear. Draft: writes `04_Prompt.txt` openly from the brief (O02). Check: lints `04_Prompt.txt` (relative dates, tool names, meta terms, Markdown, ids, answer-key clauses, the AI-syntax cluster signals, which act as the risk report); Claude reads it for a single ground truth | **Write `04_Prompt.txt` or `draft`** | `/injection` + `/prompt` |
| 4 | `/create-hardening` | Reads the two pre-check trajectories: which records each model opened and at which call, what it wrote, what taints the run | Run both pre-checks, download the JSON | `/hardness` |
| 6 | `/create-oe-writing`, then `check` | Fact ledger: every decision-map record's location, author, date, visibility and exact text, from the database plus your SQL. Draft: writes `08_Oracle_Events.md` openly from the ledger (O02). Check: format, `Expected:` lines, every required app covered, no non-actions, cited ids | **Write `08_Oracle_Events.md` or `draft`** | |
| 7 | `/create-humantime` | The bucket arithmetic for the builder's three Human Time fields: every OE in one block, the sums, the stated low end and high end, the midpoint inside the horizon. Draft: writes `05_Human_Time.md` openly from the OE Time lines (O02) | **Write `05_Human_Time.md` or `draft`** | `/oe` |
| 8 | `/create-rubric-writing`, then `check` | List of gradable facts from your OEs. Draft: writes the criteria rows for the builder (O02). Check: Option A structure (weight-0 parents, one-layer children that start with the parent action and name the container), weights 1/3/5, positive-only rows, no vague exemplars, the V3 QC bar tally | **Write the rubrics (or type the draft); paste `09_Rubrics.json`** | `/rubric` |
| 10 | `/create-allfail` | Binds the verifier's rows to the rubric, writes the all-fail sheet, and drafts the justifications in `11_AllFail_Audit.md` (O03) | Run the verifier; fix any invalid row | |
| 11 | `/create-difficulty` | Completed runs, average weighted reward with the parent cascade, pass@1 | Confirm the difficulty check | |
| any | `/task-report <file>` | Files a portal report into the task, reads its verdict and findings, matches them to the rule register, and lists anything new | Save each report | |
| any | `/task-status` | The stage gate: for each review, whether its pass still stands for the files as they are now, the baseline numbers, and the next step | | |
| last | `/task-archive` | Moves the finished task to `tasks/_completed/`, opens its section in `LEARNINGS.md` with the facts of every round that did not pass | Write the lessons | |

The command names are the earlier project's, kept so contributors do not have to relearn them
(steps 5 and 9 are platform steps). What changed behind each name is in
`Guide/00_Start_Here.md` section 10; the order, checks and loop-backs are in
`Guide/How_To_Author_A_Task.md`.

`/task-report` is the one that runs after every portal round, pass or fail. `/task-status` is the one
to run after any edit: an edit to the SQL reopens all five reviews, to the prompt four, to the Oracle
Events `/oe`, to the rubric `/rubric` (guideline 11 section 6).

## How it learns

Three files in `learnings/` and one loop.

- `rule_register.json`: every rule a task is judged by. Each entry has the stage, the rule in one
  sentence, where it comes from (document, section and a quote that `register.py validate` finds
  in that document), whether the wording is the platform's own or reconstructed, how the platform
  scores it, whether a program could check it, and the local check that implements it (or none).
  It also lists the places where two documents disagree.
- `candidate_rules.jsonl`: report findings that matched no rule, waiting to be confirmed.
- `LEARNINGS.md`: one section per task: what failed, the stored report that shows it, the root
  cause, the fix that worked, the general rule.
- `predictions.jsonl`: for each portal round, what the local checks predicted and what the portal
  returned, keyed by the hash of the file that was reviewed.

The loop, after each portal report:

1. **File it** unchanged under the task's `portal_reports/`, bound to the task's attempt id.
2. **Read it**: verdict, review version, scoring table, issues found.
3. **Match** each issue to a register rule. A match updates `last_seen` and `hits`.
4. **Anything unmatched is a candidate rule**, listed in `candidate_rules.jsonl` with the report
   excerpt and the nearest existing rules. Once confirmed it enters the register with that excerpt
   as its source and `wording: verbatim` or `reconstructed`. It is not added automatically: the
   matching is lexical, and a misread finding must not become a rule.
5. **Mechanise what a program can decide.** New checks start in warn mode. A check moves to
   blocking only after it agrees with the stored reports in a backtest.
6. **Record the prediction pair**, so the gap between local checks and the portal is a number.

Before the first report exists, the register is seeded from the 12 guideline documents and the
"Changes in PY-9 & V3" notes, each rule citing its document and section.

## What it needs that is missing today

| Missing | Effect | Plan |
|---|---|---|
| Official `Evals/` package | The five review skills in `claude/` cannot run locally. Their SKILL.md files are here and were read: 28 register rules come from them | Our own checks; `/task-status` says when `Evals/` appears. Wire the official tools in then |
| A PY-9 portal report | The report reader is fitted to 333 reports of the earlier project, whose layout the PY-9 skills also describe, but no PY-9 report has been read | Store first, read second; check the reader against the first report of each review |
| A PY-9 run file | The run reader is fitted to the earlier project's export (258 files). A Fable 5.2 export should match; a GPT 6.2 Astra export may not | An unknown file is reported as `unknown_format`, never guessed. Fit `tools/runs.py` to the first real file |
| A PY-9 verifier screen | The verifier reader knows the earlier project's two paste layouts | If the paste does not parse it says so and computes nothing |
| Slices S3–S5 | Tasks on those slices cannot be researched locally. S1 and S2 are here | Collect them with the downloader kit in `universe_export/` |
| Raw file bytes (`_files`) | Drive file and attachment contents are text-only | Use the extracted text; verify in the Explorer when a task depends on a file |

## Phases

| Phase | Builds | State |
|---|---|---|
| 0 | Repo structure, git, reference documents as text, task template, this plan | Done 2026-12-08 |
| 1 | `/create-goal`, assignment validation, rule register seeded from the guidelines, `/task-report` intake, learnings files | Built 2026-12-08, committed on `phase-1` |
| 2 | `/create-scenario`, persona visibility from guideline 10, `/create-injection` with SQL lint and in-memory replay | Built 2026-12-09 |
| 3 | Checks for the prompt, Oracle Events, human time and rubrics | Built 2026-12-09 |
| 4 | `/create-hardening`, `/create-allfail` and `/create-difficulty` | Built 2026-12-09 |
| 5 | Backtests, the stage gate (`/task-status`), `/task-archive` | Built 2026-12-09. Wiring in the official `Evals/` waits for the package |

## Status

Built 2026-12-08 and 2026-12-09. Tools in `tools/` (about 7,000 lines, standard library only),
one skill per stage in `skills/` (fifteen), a contributor guide in `Guide/`, tests in `tests/`
(`python3 -I -B -m unittest discover -s Task_Authoring/tests`: 366 tests).

| Part | State | Proven on |
|---|---|---|
| `/create-goal`, assignment validation | Works | The task builder's layout as pasted on 2026-12-08, and the same structure generated for all 33 seats across S1–S5 |
| `rule_register.json` | 311 rules, 13 document conflicts. Four origins: 230 from the guidelines, 28 from the PY-9 review skills in `claude/skills/`, 52 lessons carried over from the earlier project and marked unconfirmed in PY-9, and 1 rule the owner set (no em dash in any submitted text; `references/Docs/Owner_Rules/`). 110 rules are implemented by a check | Every guideline and skill citation is machine-checked against its document |
| Persona visibility | Works | S1 and S2 data. A Gmail message in someone else's mailbox and a domain-shared Drive file are reported as `unsure` or `confirm`, not as visible |
| `/create-scenario` | Works | S1 and S2 |
| `/create-injection` | Works: 34 checks, the SQL replayed twice in memory | The data conventions it enforces hold on every sampled row of S1 and S2 (`tests/test_real_slices.py`). No real injection has gone through `/injection` yet |
| `/task-report` | Works | 333 reports of the earlier project: review type, verdict and attempt id read correctly on all of them. **No PY-9 report yet** |
| `/create-prompt-writing`, `/create-oe-writing` with `/create-humantime`, `/create-rubric-writing` | Work: 15, 24 and 24 checks | Made-up test files only, plus the worked rubric example of guideline 09 and two real rubric exports of the earlier project. **No hand-written PY-9 file yet** |
| `/create-hardening`, `tools/runs.py` | Work | 80 real run files of the earlier project read without a failure; write/read classification fitted to all 313 PY-9 tool names. **No PY-9 run file yet** |
| `/create-allfail`, `/create-difficulty` | Work | Reproduce the recorded per-run rewards and averages of three finished tasks of the earlier project (37, 73 and 153 rows, six runs each). **No PY-9 verifier screen yet** |
| `/task-status`, `tools/backtest.py`, `/task-archive` | Work | Tests only |

How a check earns the right to block: a structural check (the file cannot work as written) blocks
from the start; there are 39. A check of one of the owner's own rules also blocks from the start,
because the owner asked for it and the portal has no say in it; there are 6, all for the em-dash
rule. A check for one of the platform's known data issues blocks from the start too (kind `hard`,
36 of them, added 2026-12-10): the owner declared those hard fails (O04), the rules are the
platform's own, and each stays in the backtest so a false alarm shows. So do 7 checks of the
hardness guide's trap plan (kind `hard`, added 2026-12-11, owner rule O05). Every other check, 113
of them, is a warning until the portal has
confirmed it twice with no false alarm on the same bytes; `tools/backtest.py promote` is the only way
to change that, and the modes are kept in `learnings/check_modes.json`.

The hardness guide (added 2026-12-11). The owner's hardness guide is guideline 04 word for word
(`references/Docs/Hardness_Guide/README.md` records the comparison of its ten screenshots), so
`tools/hardness.py` reads guideline 04 on every run: 47 named trap patterns across the nine
sub-types, each sub-type's grading rule, the ten suggested stacks, section 3's do and avoid lists
and section 4's self-checks; `--validate` says what it read. A task writes `## Trap plan` in the
decision map before any SQL (pattern, stack, careless and careful path, placement, right and
careless answer, cascade). The design gate checks the plan; the prompt, Oracle Events and rubric
checks and the pre-check and baseline readers hold the task to its two answers (owner rule O05).
Unproven: no portal report has yet scored a task built this way, the rubric's 20% weight line
comes from task2 lesson 16, not a document, and the run readers' fell/avoided reading is a
substring match on the plan's spellings, so `both` and `neither` are read by hand.

Known data issues (added 2026-12-10). The platform's known-base-issues file (nine data gaps, 36
base contradictions by slice) is typed out in `references/Docs/Known_Data_Issues/` and read by
`tools/known_issues.py` on every run; `--validate` holds it against guideline 03 sections 5 and 5b.
The design gate, the injection lint and the prompt, Oracle Events and rubric checks each run its
detectors on their own file, and a hit that is not a plain fact about the data is disposed of by
one line in the decision map (`## Known data issues`). The search terms for the 36 contradictions
are this workspace's reading of each row and are unproven on real reports: a dry run on the two
real tasks of 2026-12-10 found nothing in a prompt, Oracle Event, rubric row or seeded value, and
found Notion records, file-only Slack messages and messages under the CEO's Slack user id among
the decision-map records. `What_The_Slices_Show.md` lists where the downloaded slices differ from
the file's wording.

Open:

- **Check the report reader on the first PY-9 report of each review**, the run reader on the first
  Fable and Astra files, and the verifier reader on the first verifier screen. Each says plainly when
  it could not read something; none of them guesses.
- **Document conflicts the checks had to take a side on** (all listed in the register's
  `conflicts`): negative rubric rows (guideline 09 allows guarded ones and shows two in its own
  example; the `/rubric` skill fails every one: the check follows the skill); bucket 0 (guideline 06
  has it; the builder's Human Time fields, the `/oe` skill and the Changes notes list A to F only:
  the check follows the builder and shows both sums); `/oe` NON-FAIL; a reply-only trap in a thread. A QM's answer would settle them.
- **Severity labels are a reading of the documents.** Reports will confirm or correct them, and the
  V3 QC tally in `/create-rubric-writing` inherits that uncertainty.
- **At S1 and S2 only two seats (Corey I. Combs and Betty R. Hamilton) own a Gmail mailbox.** Every
  other persona reaches Gmail only as a recipient of mail stored in those two. Whether the agent's
  Gmail tools show such mail to the persona must be confirmed in the Eval Portal chat before a task
  depends on it.
- **The storyline is recorded, not checked**: the references hold no storyline catalogue.
- The 52 carried-over lessons are in `references/Docs/Prior_Pipeline/LESSONS.md` with where each was
  seen. PY-9 rules win every disagreement; a lesson becomes a confirmed rule only when a PY-9 report
  shows it.
