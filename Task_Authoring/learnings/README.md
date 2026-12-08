# learnings

What the pipeline knows about how a task is judged, and what each portal round has added.

| File | What it holds | Who writes it |
|---|---|---|
| `rule_register.json` | Every rule a task is judged by: one sentence, its document, section and quote, how a breach is scored, and whether a program could check it. Also the places where two documents disagree (`conflicts`) | Seeded from the guidelines; `/task-report` adds each report's evidence |
| `candidate_rules.jsonl` | Report findings that matched no rule, each with the report it came from and the nearest rules | `/task-report` |
| `predictions.jsonl` | One line per stored report: the portal's verdict next to the local prediction | `/task-report` |
| `LEARNINGS.md` | One section per task: what failed, the evidence, the root cause, the fix, the rule | You and Claude, after a report |

Check all of them: `python3 -I Task_Authoring/tools/register.py validate` and
`python3 -I Task_Authoring/tools/learnings.py check`.

## rule_register.json

The `fields` block at the top of the file describes every field. Three things to know:

- **A citation is checked, not trusted.** `register.py validate` finds each rule's section heading
  and quote in the cited document and fails if either is missing. Edit a rule, run validate.
- **`program_checkable`** is `yes` (a program can decide it from the task files and the slice data),
  `partly` (a program finds candidates or checks a necessary part; a person finishes it) or `no`.
  `mechanised` names the check that implements it today; it is `null` until that check is built.
- **`severity`** is how a document says a breach is scored. Where no document says, it is
  `unstated`; several `fail` labels are read from "must" and "never" wording and from the list of
  things a review enforces, so treat them as provisional until a report confirms them.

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
| `local` | `null` until a local check for that review exists (Phase 3); then `{"verdict", "rules", "check"}` |
| `portal` | `{"verdict", "counts_as_pass", "report", "report_sha256", "rules", "unmatched"}`; the round number is in the task's `Working_Files/portal_reports.json` |
| `agree` | `true` or `false` when both sides gave a verdict, else `null` |

File a report before editing the file it reviewed, or the hash will describe the edited file.

## candidate_rules.jsonl

One JSON object per line: `status` (`candidate`), `task`, `report`, `report_sha256`, `finding` (its
number in that report), `review`, `severity`, `excerpt` (the finding's words), `nearest` (the three
closest rules with scores) and `filed_at`. Filing a report again replaces its own lines.
