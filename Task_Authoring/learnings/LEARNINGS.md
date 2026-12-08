# Task-authoring learnings (PY-9, Quillfern Systems)

One section per task, added when a portal report or a QC result teaches something. Newest first.
A section holds one lesson per thing that went wrong: what failed, the stored report that shows it,
the root cause, the fix that worked, and the rule it belongs to in `rule_register.json`.

## How to write a section

Copy the format below, or print an empty one with
`python3 -I Task_Authoring/tools/learnings.py section <label>`. The check
`python3 -I Task_Authoring/tools/learnings.py check` fails when a section leaves the format.

```text
## <task label> · S<n> · attempt <attempt id> · <YYYY-MM-DD>

### <n>. <the lesson in a few words>
- **Review:** /<review> round <n>, <PASS | NON-FAIL | FAIL> (or: QC score <n>)
- **What failed:** <what the report or reviewer flagged, in one or two sentences>
- **Evidence:** `tasks/<label>/portal_reports/<file>` (sha256 <first 12 characters>), finding <n>: "<its words>"
- **Root cause:** <why it happened: in the data, the prompt, the Oracle Events, the rubrics, or the process>
- **Fix that worked:** <what changed, and the report that shows the pass afterwards>
- **General rule:** `<rule id>` in rule_register.json (existing | new)
```

Rules for a section:

- The heading names the task folder, its slice, its platform attempt id and the date of the lesson.
- Evidence is always a stored file. A lesson with no report behind it says so in **Evidence** and
  is marked `wording: reconstructed` if it becomes a rule.
- **Fix that worked** describes what was changed. It never holds prompt, Oracle Event or rubric
  text to reuse; those are written fresh for every task.
- The line "How to write a section" above is the only `##` heading that is not a task.

<!-- task sections start below this line, newest first -->

No tasks recorded yet.
