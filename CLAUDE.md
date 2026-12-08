# PY-9 (Quillfern Systems) task workspace

Authoring workspace for Enterprise Atlas Commercial PY-9 tasks. Layout and state: `README.md`.
Pipeline design and build order: `Task_Authoring/PLAN.md`.

## Rules

- **Slice first.** Every task is on one slice (S1–S5). Read it from the task's `00_Assignment.md`;
  if it is missing, ask. Never infer it. Use only that slice's data.
- **Human-written files.** Never draft, rewrite or polish `04_Prompt.txt`, `08_Oracle_Events.md`,
  `09_Rubrics.json` or the typed human-time buckets. For these, supply verified facts and review
  what the user wrote; say what is wrong and why, and let the user reword it. Injection SQL, the
  decision map and analysis may be drafted.
- **Never run SQL against Universe Explorer.** The user runs queries there. Local lookups use the
  slice's `search.sqlite`, which is read-only.
- **The local search ignores persona access.** Before relying on a record, check the persona can
  read it (mailbox owner, channel members, file sharing; guideline 10).
- **Portal reports are evidence.** Store each one unchanged in the task's `portal_reports/` and
  record what it teaches in `Task_Authoring/learnings/`.
- **Commit only when asked.**

## Looking things up

```sh
cd universe_export
python3 -I tools/search.py find "workers comp" --service gmail,slack --sort newest
python3 -I tools/search.py get slack_messages <id>
python3 -I tools/search.py sql "SELECT ... FROM gmail_messages ..."
python3 -I tools/grab.py status
```

Guideline text: `Task_Authoring/references/Docs/text/NN_*.txt`. Column types and keys for
injection SQL: `universe_export/py9-s1/_schema/schema.json`.

## Known traps in the reference material

- Guideline 05's Gmail INSERT example writes a timestamp into `internal_date`. That column is a
  `bigint` of milliseconds; the timestamp belongs in `date`.
- Linear and Notion store dates as text. Copy the existing string format exactly.
- The S1 database is already cut at the S1 clock, despite the overview page saying otherwise.
- `claude/CLAUDE.md` is the official skills' instruction file. It applies only once `Evals/` is
  installed.
