# Manual Commands — copy-paste equivalents (PY-9)

Use these when the `/create-*` skills are not installed, or to steer a step by hand. Each section
is the manual equivalent of one command; the skill file it names
(`Task_Authoring/skills/<name>/SKILL.md`) is the source of truth for the steps around it. Run
order and loop-backs: `How_To_Author_A_Task.md`.

Run everything from the workspace root, with `python3 -I`. Below, `<label>` is your task's label
and `T=Task_Authoring/tools` (set it once per shell: `T=Task_Authoring/tools`). The check tools
write their human-readable result into `Task_Authoring/tasks/<label>/Working_Files/`, keep a
record of each check in `Working_Files/checks/`, and take `--json` where it is shown.

No command here writes `04_Prompt.txt`, `08_Oracle_Events.md`, `05_Human_Time.md` or
`09_Rubrics.json`, and none runs SQL anywhere.

---

## Set up (once per clone)

```sh
python3 -I Task_Authoring/skills/install.py             # link the skills into .claude/skills
python3 -I Task_Authoring/skills/install.py --dry-run   # show what it would change
python3 -I universe_export/tools/grab.py status         # which slices are on this machine
```

A slice that is missing: `universe_export/README.md` (download or import), or for S2 the two
rebuild commands in the root `README.md`.

## 0 · Assignment · `/create-goal`

```sh
python3 -I $T/task_new.py <label>                          # first run: creates tasks/<label>/ from the template
# paste the assignment block into tasks/<label>/00_Assignment.md, add "Platform attempt ID: <id>"
python3 -I $T/task_new.py <label>                          # second run: checks it, writes 00_Task_Context.json
python3 -I $T/task_new.py <label> --assignment <file>      # or: copy a saved block in, unchanged
python3 -I $T/visibility.py reach --task <label>           # the fit census: what the persona can read
```

Go on only at `ASSIGNMENT: READY`. The slice is read from the assignment and never inferred.

## 1 · Scenario design · `/create-scenario`

```sh
python3 -I $T/task_explore.py <label>                                         # dossier + empty decision map
python3 -I $T/task_explore.py <label> --query "recount" --query '"week 3" OR targets'
python3 -I $T/task_explore.py <label> --query KPI --after 2021-03-17 --before 2021-04-17 --limit 20
python3 -I $T/task_explore.py <label> --query KPI --all                       # also list hits the persona cannot read
python3 -I $T/visibility.py check --task <label> slack.slack_messages <id> [<id> …]
python3 -I $T/hardness.py <label>                                             # the hardness guide's patterns for the task's failure mode, and its trap plan
python3 -I $T/hardness.py --mode "Bad rule application"                       # the patterns, grading rule and stacks of one failure mode
python3 -I $T/known_issues.py <label>                                         # known data issues the task touches, and the map's line for each
python3 -I $T/known_issues.py <label> --locate B05                            # where one base contradiction sits in the slice
python3 -I $T/known_issues.py --list S2                                       # the data gaps and contradictions in force at a slice
python3 -I $T/design_gate.py <label> --questions                              # the design + 5 questions for the portal chat
python3 -I $T/design_gate.py <label>                                          # the design gate: no SQL until PASS
```

`known_issues.py` writes nothing. Each contradiction or gap it marks `BLOCK` gets one line under
`## Known data issues` in the decision map (`- B08: settled by <record id>`, `- B05: lists the
contradiction`, `- B06: not touched, <why>`, `- Q6: <who wrote it, and how you know>`); the design
gate and every later check read those lines. `known_issues.py --validate` compares the typed-out
file with guideline 03.

`hardness.py` writes nothing either. It prints the hardness guide (guideline 04) for the task's
failure mode and checks the decision map's `## Trap plan` as the design gate does (owner rule O05):
`- pattern:`, `- stack:`, `- careless path:`, `- careful path:`, `- placement:`, `- right answer:`,
`- careless answer:`, `- cascade:`, one line each (`|` between spellings of an answer, `;` between
cascade outputs). `hardness.py --validate` says what it read from guideline 04.

Lookups outside the dossier (they ignore persona access; add `--slice s2` when the task's slice is
not the one marked `*` in `grab.py status`):

```sh
python3 -I universe_export/tools/search.py find "workers comp" --service gmail,slack --sort newest
python3 -I universe_export/tools/search.py get slack_messages <id>
python3 -I universe_export/tools/search.py sql "SELECT id, subject, date FROM gmail_messages WHERE subject LIKE '%KPI%' LIMIT 20"
python3 -I universe_export/tools/search.py tables slack_messages
```

Then fill in `Working_Files/01_Decision_Map.md`: the five lines of guideline 04 section 1, and
under `## Records` one line per record the task relies on:

```text
slack.slack_messages  a97750770a028d7ac60e9886290b591b  # the reply with the revised figure
gmail.gmail_messages  corey.combs2@gmail.com/<message id>  # the week 3 targets
```

Run `task_explore.py <label>` again: the dossier's last section checks every listed record for
existence, date and visibility.

## 2 · Universe injection · `/create-injection`

```sh
python3 -I $T/task_inject.py <label>             # lint 01_Universe_Inject.sql, write 01_Inject_Preview.md
python3 -I $T/task_inject.py <label> --json
```

Exit 1 means a `BLOCK`. Column names and types: `universe_export/py9-sN/_schema/schema.json`.
Then, on the platform: run the SQL in Universe Explorer, compare `_changelog` with the preview,
Save & Next, paste the SQL and the changelog on Injection SQL & Changelog, and run `/injection`.
A task with nothing to seed leaves the SQL as the template and skips `/injection`.

## 2a · Error / async friction (skipped by default) · `/create-error-async`

Only when the assignment's Task Characteristic is Error Recovery or Async Tool Calls. No tool; the
rules it brings:

```sh
python3 -I $T/register.py show design.acl_and_errors_do_not_mix
python3 -I $T/register.py show design.async_configured
python3 -I $T/register.py show prompt.no_error_or_async_mention
python3 -I $T/register.py show prompt.async_no_exact_ids
python3 -I $T/register.py show oe.error_or_async_path_included
python3 -I $T/register.py show baseline.error_or_async_fired
```

Error Recovery is automatic in the builder. An Async task selects its search or list tool on Async
Wait Configuration. Record the setting in `03_Error_Async_Config.txt`.

## 2b · Reference files (skipped by default) · `/create-reference-files`

Only when the scenario genuinely needs an attachment. No tool. Put the files in
`tasks/<label>/02_Reference_Files/`, upload the same files in the builder, and attach them again in
the Eval Portal for `/prompt` and `/oe`:

```sh
python3 -I $T/register.py show prompt.reference_files_attached
python3 -I $T/register.py show universe.slack_file_bytes
```

## 3 · Prompt writing (prep: the brief) · `/create-prompt-writing`

```sh
python3 -I $T/prompt_check.py <label> --brief    # writes Working_Files/04_Prompt_Brief.md
```

Then you write `04_Prompt.txt`, by hand, or `/create-prompt-writing <label> draft` writes it
openly from the brief (owner rule O02).

## 3c · Prompt check · `/create-prompt-writing check`

```sh
python3 -I $T/prompt_check.py <label>            # writes Working_Files/04_Prompt_Check.md
python3 -I $T/prompt_check.py <label> --json
```

Every finding quotes your words and names its rule. Then `/injection` and `/prompt` in the portal.

## 4 · Pre-check intake · `/create-hardening`

Save the two downloaded run files (Fable 5.2 and GPT 6.2 Astra) in
`tasks/<label>/06_PreCheck_Trajectories/`, unchanged.

```sh
python3 -I $T/task_precheck.py <label>                                   # writes Working_Files/06_PreCheck_Analysis.md
python3 -I $T/runs.py Task_Authoring/tasks/<label>/06_PreCheck_Trajectories/<file>.json           # one run: summary
python3 -I $T/runs.py Task_Authoring/tasks/<label>/06_PreCheck_Trajectories/<file>.json --calls   # every call, writes marked W
```

Then `/hardness` in the portal with the run files attached.

## 5 · Baseline (no command)

Platform: trigger 2 Fable 5.2 and 2 GPT 6.2 Astra rollouts at max effort and click Next. Go on
with steps 6 to 8 while they run.

## 6 · Oracle Event writing (prep: the fact ledger) · `/create-oe-writing`

```sh
python3 -I $T/oe_check.py <label> --ledger       # writes Working_Files/08_Fact_Ledger.md
```

Then you type `08_Oracle_Events.md`, or `/create-oe-writing <label> draft` writes it openly from
the ledger (owner rule O02):

```text
OE <n> <what the step does and where to look>
Expected: <exact universe values>
Time: Bucket <A–F>[, grouped with OE <a>-<b>]
```

## 6c · OE check · `/create-oe-writing check`

```sh
python3 -I $T/oe_check.py <label>                # writes Working_Files/08_OE_Check.md
python3 -I $T/oe_check.py <label> --json
```

## 7 · Human time · `/create-humantime`

You type the three fields of the builder's Human Time step in `05_Human_Time.md` (the bucket
lines, the low end, the high end), or `/create-humantime <label> draft` writes them from the
Oracle Events' Time lines (owner rule O02):

```text
OE time buckets:

OE <n> → Bucket <A–F>
OE <a>–<b> → Bucket <A–F>

Total human time, low end (hours): <low>

Total human time, high end (hours): <high>
```

One line per Oracle Event or dash range: never `OE 1, 2, 3` or `OE 1 to 3`, which the builder's
parser cuts at the first number, and never lower-case `bucket`.

```sh
python3 -I $T/oe_check.py <label> --time         # the sums, the midpoint, the horizon band, the time findings
```

Buckets: A 0–0.25 h, B 0.25–0.5, C 0.5–1, D 1–2, E 2–4, F 4–6. The low end adds the low ends
(A counts 0), the high end the high ends. Horizons: normal 2–4 h, medium 4–15 h, long 20–50 h.
Then `/oe` in the portal.

## 8 · Rubric writing (prep: the gradable facts) · `/create-rubric-writing`

```sh
python3 -I $T/rubric_check.py <label> --facts    # writes Working_Files/09_Gradable_Facts.md
```

Then you write the criteria in the Criteria Builder and copy View Rubrics JSON into
`09_Rubrics.json`, unchanged.

## 8c · Rubric check · `/create-rubric-writing check`

```sh
python3 -I $T/rubric_check.py <label>            # writes Working_Files/09_Rubric_Check.md
python3 -I $T/rubric_check.py <label> --json
```

Each export is kept in `Working_Files/rubric_exports/`; the next check lists rows whose weight,
category or dependency changed since the one before. Then `/rubric` in the portal.

## 9 · Verifier (no command)

Platform: confirm all 4 rollouts finished, run Run Verifiers — Baseline once. Save the four run
files in `tasks/<label>/07_Baseline_Trajectories/` and paste the verifier screen as text into
`10_Verifier_Results.md`.

## 10 · All-fail analysis · `/create-allfail`

```sh
python3 -I $T/task_baseline.py <label>           # writes Working_Files/11_AllFail_Sheet.md and 10_Baseline_Analysis.md
python3 -I $T/runs.py Task_Authoring/tasks/<label>/07_Baseline_Trajectories/<file>.json --calls
```

`/create-allfail` drafts `11_AllFail_Audit.md` from the sheet and the runs (owner rule O03): an
intro line with the counts, one block per valid all-fail (the criterion title copied from
`09_Rubrics.json` and one paragraph, 200 to 1400 characters, first sentence naming the figure), and
a `Not justified:` line per invalid row. Plain text, no markdown. Run the tool again until no row is
listed as unaudited; an invalid row is fixed, not justified.

## 11 · Difficulty · `/create-difficulty`

```sh
python3 -I $T/task_baseline.py <label>           # the same tool: average weighted reward, pass@1, per-run table
python3 -I $T/task_baseline.py <label> --json
```

Bars: 4 completed rollouts, average weighted reward 80% or less, pass@1 26% or less. If the
portal's Baseline Difficulty Statistics differ from the tool's numbers, the portal is right.

## 12 · Status, then submit · `/task-status`

```sh
python3 -I $T/gate.py <label>                    # exit 0 only when the task is ready to submit
python3 -I $T/gate.py <label> --json
```

## After every portal round · `/task-report`

```sh
python3 -I $T/task_report.py <report file> --task <label>
python3 -I $T/task_report.py <report file> --task <label> --dry-run          # read it, write nothing
python3 -I $T/task_report.py <report file> --task <label> --review prompt --verdict FAIL --match 3=prompt.unique_ground_truth --candidate 5
python3 -I $T/task_report.py --list --task <label>                           # every filed report, with its round
python3 -I $T/task_report.py --verify --task <label>                         # re-hash the stored reports
```

The third form corrects what the reader got wrong; filing the same file again never counts twice.

## After the task · `/task-archive`

```sh
python3 -I $T/task_archive.py <label>                                        # a submitted task
python3 -I $T/task_archive.py <label> --as skipped --because "<reason>"      # or: --as abandoned
python3 -I $T/learnings.py check                                             # format, and lessons still TO WRITE
```

## Rules and learnings

```sh
python3 -I $T/register.py show rubric.positive_only          # one rule: statement, document, section, quote, severity
python3 -I $T/register.py show qc.no_em_dash                 # the owner's own rule: no em dash in any submitted text
python3 -I $T/register.py match "criterion 3 is not atomic" --review rubric   # which rule a report's words belong to
python3 -I $T/register.py stats
python3 -I $T/register.py validate                           # every citation, against its document
python3 -I $T/reference.py                                   # slices, seats, apps, failure modes, horizons, with sources
python3 -I $T/backtest.py report                             # how often each local check agreed with the portal
python3 -I $T/backtest.py promote <check id>                 # make a warning blocking, if the record supports it
python3 -I $T/backtest.py demote <check id> --because "<reason>"
```

## Attesting a stage · `stage_evidence.py`

A content-addressed, immutable attestation of a stage's local check (port plan, Phase 1). `make`
snapshots the stage's check record plus the sha256 of exactly the files its portal review covers;
the record's file name is the sha256 of its own body, so any later edit shows as a mismatch.
Identity is the label, never a path; staleness is hash-only. `/task-status` reads the records as
plain JSON and only ever adds a WARN line from them (Rule H): the hash gate stays the source of
truth, and a stale or missing attestation never blocks.

```sh
python3 -I $T/stage_evidence.py <label> injection make        # stages: injection, prompt, hardness, oe, rubric
python3 -I $T/stage_evidence.py <label> injection validate
python3 -I $T/stage_evidence.py <label> injection show
```

## Stage gates · `stage_gate.py`

The local certification of one stage: the stage's own check against the current bytes, the chain
(every upstream stage's pasted LOCAL block must still match the bytes on disk), and the
Self-review in `Working_Files/self_review/<stage>.md`. On a LOCAL PASS, `--paste` writes the block
under `## Self-review` there. A block is labelled `LOCAL, not a portal verdict` and is never
pasted into a submitted file or the portal chat.

```sh
python3 -I $T/stage_gate.py <label> prompt --paste
python3 -I $T/stage_gate.py <label> prompt --list
```

## First-pass controls · `first_pass_controls.py`

Runs the stage's first-pass checks (for now, the gate's own three checks) at the mode the register
gives them: a WARN until `backtest.py promote` has earned them `block`. A broken first-pass tool
never takes the gate down.

```sh
python3 -I $T/first_pass_controls.py prompt <label>
python3 -I $T/first_pass_controls.py modes
```

## Final-state visibility · `visibility.py check-sql`

Replays `01_Universe_Inject.sql` once in memory and judges every decision-map record in its final
state, against the persona's access: the seeded row when the SQL touches the record, the base row
otherwise. Never a guessed yes: recipient-only mail, base-only ACL paths and unapplied statements
answer UNSURE with a reason. Refuses unless `checks/inject.json` read exactly the current SQL
bytes, and flags `_changelog` ids the current SQL does not produce (residue from an earlier run).

```sh
python3 -I $T/visibility.py check-sql --task <label> --load-bearing Working_Files/load_bearing.txt
```

## Entities · `entity.py`

Resolves a person across the slice's Slack users by the join ladder: exact email, then exact name,
then name-plus-email-localpart; never joins on numeric tokens.

```sh
python3 -I $T/entity.py <label> resolve "David A. Black"
python3 -I $T/entity.py <label> collisions
```



## Tests

```sh
python3 -I -B -m unittest discover -s Task_Authoring/tests
```
