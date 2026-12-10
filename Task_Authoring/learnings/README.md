# learnings

What the pipeline knows about how a task is judged, and what each portal round has added.

| File | What it holds | Who writes it |
|---|---|---|
| `rule_register.json` | Every rule a task is judged by: one sentence, its document, section and quote, how a breach is scored, and whether a program could check it. Also the places where two documents disagree (`conflicts`) | Seeded from the guidelines; `/task-report` adds each report's evidence |
| `candidate_rules.jsonl` | Report findings that matched no rule, each with the report it came from and the nearest rules | `/task-report` |
| `predictions.jsonl` | One line per stored report: the portal's verdict next to the local prediction | `/task-report` |
| `check_modes.json` | Which rule checks have been promoted to blocking, with the evidence. Absent until the first promotion | `tools/backtest.py promote` and `demote` only |
| `LEARNINGS.md` | One section per task: what failed, the evidence, the root cause, the fix, the rule | `/task-archive` opens the section with the facts; you and Claude write the lessons |

Check all of them: `python3 -I Task_Authoring/tools/register.py validate` and
`python3 -I Task_Authoring/tools/learnings.py check`.

## rule_register.json

The `fields` block at the top of the file describes every field. Three things to know:

- **A citation is checked, not trusted.** `register.py validate` finds each rule's section heading
  and quote in the cited document and fails if either is missing. Edit a rule, run validate.
- **`program_checkable`** is `yes` (a program can decide it from the task files and the slice data),
  `partly` (a program finds candidates or checks a necessary part; a person finishes it) or `no`.
  `mechanised` names the check that implements it today, or is `null`. It is written by
  `tools/backtest.py link` from the tools' own `CHECKS` tables; do not edit it by hand.
- **`origin`** says where a rule comes from: `py9-guideline` (the 12 documents and the Changes
  notes), `py9-review-skill` (the official review skills in `claude/skills/`, which are the reviews
  the portal runs), or `prior-project` (a lesson from the earlier project, with
  `confirmed_in_py9: false` until a PY-9 report shows it). PY-9 wins every disagreement; the
  disagreements are listed in `conflicts` with the side the checks take. A fourth origin, `owner`,
  is a rule the task owner set that no PY-9 document states
  (`references/Docs/Owner_Rules/OWNER_RULES.md`). Its checks block from the start, are left out of
  the portal prediction, and are not counted in the backtest.
- **`severity`** is how a document says a breach is scored. Where no document says, it is
  `unstated`; several `fail` labels are read from "must" and "never" wording and from the list of
  things a review enforces, so treat them as provisional until a report confirms them. The rules
  for the platform's known data issues (guideline 03 sections 5 and 5b, and the typed-out
  `references/Docs/Known_Data_Issues/Known_Data_Issues.md`) are all scored `fail` on the owner's
  word (owner rule O04, `qc.known_issues_hard_fail`), and their checks have the kind `hard`: they
  block from the first day, still predict the portal, and stay in the backtest. The hardness guide's
  trap-plan checks have the same kind (owner rule O05, `qc.hardness_guide_followed`); the rules they
  enforce (`design.trap_from_playbook`, `design.decision_flip`, `design.upstream_cascade`,
  `design.cross_service`, `rubric.catches_failure_mode`) are scored `fail` on the owner's word.

Promoting a candidate: when a finding in `candidate_rules.jsonl` is a real rule, add it to `rules`
by hand with `"source": {"report": "<stored report path>", "excerpt": "<the finding's words>"}` and
`"wording": "verbatim"` or `"reconstructed"`, then run `/task-report` on that report again with
`--match <finding number>=<new rule id>`. When it is an existing rule in other words, only run the
`--match`.

## predictions.jsonl

One JSON object per line.

| Field | Meaning |
|---|---|
| `at` | When the report was filed (UTC) |
| `task`, `slice`, `attempt_id` | The task folder, its slice and its platform attempt id |
| `review` | `injection`, `prompt`, `hardness`, `oe` or `rubric` |
| `reviewed_file`, `reviewed_sha256` | The task file that review judges (`01_Universe_Inject.sql`, `04_Prompt.txt`, `06_PreCheck_Trajectories`, `08_Oracle_Events.md`, `09_Rubrics.json`) and its SHA-256 **at the moment the report was filed**; `null` when the file is empty or still the template |
| `local` | `null` when no local check of that review read exactly these bytes; otherwise `{"verdict"` (what it expected the portal to say)`, "check"` (its own PASS, WARN or FAIL)`, "rules", "checks", "at"}` |
| `portal` | `{"verdict", "counts_as_pass", "report", "report_sha256", "rules", "unmatched"}`; the round number is in the task's `Working_Files/portal_reports.json` |
| `agree` | `true` or `false` when both sides gave a verdict, else `null` |

File a report before editing the file it reviewed, or the hash will describe the edited file.

## check_modes.json and the backtest

`python3 -I Task_Authoring/tools/backtest.py report` reads `predictions.jsonl` and counts, per local
check: **confirmed** (it fired and the portal's findings matched its rule), **false alarm** (it fired
and the portal passed the file) and **missed** (the portal's findings matched its rule and the check,
run on the same bytes, did not fire). A rule check starts as a warning. `backtest.py promote <check>`
makes it blocking only with two confirmations and no false alarm, and records that evidence in
`check_modes.json`; `demote <check> --because "<reason>"` turns it back. A missed finding is a
reason to improve the check or to mark the rule `program_checkable: no`. A `hard` check (the
known data issues) blocks without a promotion; `demote` is how one is turned into a warning after
a false alarm on a real task. When a portal finding names a base contradiction that the check did
not fire on, widen that row's terms in `references/Docs/Known_Data_Issues/topic_terms.json`; when
the check fired on a task the contradiction does not touch, narrow them.

## candidate_rules.jsonl

One JSON object per line: `status` (`candidate`), `task`, `report`, `report_sha256`, `finding` (its
number in that report), `review`, `severity`, `excerpt` (the finding's words), `nearest` (the three
closest rules with scores) and `filed_at`. Filing a report again replaces its own lines.
