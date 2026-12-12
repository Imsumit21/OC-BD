# PY-9 (Quillfern Systems) task workspace

Authoring workspace for Enterprise Atlas Commercial PY-9 tasks. Layout and state: `README.md`.
Pipeline design and build order: `Task_Authoring/PLAN.md`.

## Rules

- **Slice first.** Every task is on one slice (S1–S5). Read it from the task's `00_Assignment.md`;
  if it is missing, ask. Never infer it. Use only that slice's data.
- **Disclosed AI drafting.** `04_Prompt.txt`, `08_Oracle_Events.md`, `09_Rubrics.json` and the
  time buckets may be drafted by Claude in this pipeline, openly and without disguise (owner rule
  O02 in `Task_Authoring/references/Docs/Owner_Rules/OWNER_RULES.md`). A draft still follows every
  other rule: no em dashes, absolute dates, the task builder's line formats, the required apps. The
  Eval Portal's detector and QC (guidelines 07 and 12) still screen the submitted text; that risk
  is the team's, accepted. Never disguise a draft or reword it to game the detector. Injection
  SQL, the decision map and analysis may be drafted as before.
- **Never run SQL against Universe Explorer.** The user runs queries there. Local lookups use the
  slice's `search.sqlite`, which is read-only.
- **The local search ignores persona access.** Before relying on a record, check the persona can
  read it (mailbox owner, channel members, file sharing; guideline 10).
- **Portal reports are evidence.** Store each one unchanged in the task's `portal_reports/` and
  record what it teaches in `Task_Authoring/learnings/`.
- **No em dashes in anything that is submitted.** The owner's rule
  (`Task_Authoring/references/Docs/Owner_Rules/OWNER_RULES.md`): no `—` in the prompt, the Oracle
  Events, the human-time lines, the rubric rows, the all-fail justifications, or text seeded by the
  injection SQL. The checks block on one. Never put one into SQL you draft; when reviewing what the
  user wrote, point each one out and let the user reword. The en dash in `OE 3–6` is not one.
- **Known data issues are hard fails.** The platform's known-base-issues file (nine data gaps Q1
  to Q9, 36 base contradictions B01 to B36 by slice) is typed out in
  `Task_Authoring/references/Docs/Known_Data_Issues/`, and by owner rule O04 its checks block from
  the first day, at the design gate and in the SQL, prompt, Oracle Events and rubric checks. Run
  `python3 -I Task_Authoring/tools/known_issues.py <label>` before the SQL and before every portal
  round. Never write one value over a base contradiction (in an ask, an `Expected:` line or a
  rubric row) unless a superseding authoritative record in `## Records` settles it or the task
  grades listing the contradiction; never build on a Notion created or edited time, a Slack
  attachment's contents, an unchecked commit or diff, a redacted value, the time of the agent's
  own write, or a later slice's row. A hit that is not a plain fact about the data is disposed of
  by one line under `## Known data issues` in the decision map. Write a line only after verifying
  it in the slice; never write one to silence a block, and never reword a text to get past the
  search terms.
- **The hardness guide is followed.** The owner's hardness guide is guideline 04 word for word
  (`Task_Authoring/references/Docs/Hardness_Guide/README.md`), and by owner rule O05 every task builds
  its core trap from one of section 2's patterns for the assigned failure mode and writes it, before
  any SQL, under `## Trap plan` in the decision map: pattern, stack, careless and careful path,
  placement, right and careless answer, and the distinct outputs a missed trap changes. Run
  `python3 -I Task_Authoring/tools/hardness.py <label>` for the patterns of the task's failure mode.
  The design gate blocks on an incomplete plan, a pattern of another sub-type, a stack without the
  assigned one, equal answers, a one-output cascade and deciding facts in fewer than two required
  apps; the rubric check blocks when no weighted row names the right answer. The plan is a claim
  about the records: never write a value or a spelling into it to quiet a check.
- **Commit only when asked.**

## The stages

One skill per stage, in `Task_Authoring/skills/`, under the names contributors know from the
earlier project. In order: `/create-goal`, `/create-scenario`, `/create-injection`,
(`/create-error-async`, `/create-reference-files`: skipped by default), `/create-prompt-writing`,
`/create-hardening`, `/create-oe-writing`, `/create-humantime`, `/create-rubric-writing`,
`/create-allfail`, `/create-difficulty`; then `/task-report` (after every portal round),
`/task-status` (after any edit) and `/task-archive`. Keep these names: do not rename a skill.

The three writing skills have three forms: the bare command prepares facts, `draft` writes the
file openly (owner rule O02), and `check` checks what was written. A local check's PASS means its
mechanical checks found nothing, never that the portal will pass the file. The contributor guide
is `Task_Authoring/Guide/` (`00_Start_Here.md` first).

## Looking things up

```sh
cd universe_export
python3 -I tools/search.py find "workers comp" --service gmail,slack --sort newest
python3 -I tools/search.py get slack_messages <id>
python3 -I tools/search.py sql "SELECT ... FROM gmail_messages ..."
python3 -I tools/grab.py status
```

Guideline text: `Task_Authoring/references/Docs/text/NN_*.txt`. Column types and keys for
injection SQL: `universe_export/py9-s1/_schema/schema.json`. The known data gaps and base
contradictions in force at a slice: `python3 -I Task_Authoring/tools/known_issues.py --list S2`. The
hardness guide's patterns for a failure mode: `python3 -I Task_Authoring/tools/hardness.py --mode "Bad rule application"`.

## Known traps in the reference material

- Guideline 05's Gmail INSERT example writes a timestamp into `internal_date`. That column is a
  `bigint` of milliseconds; the timestamp belongs in `date`.
- Linear and Notion store dates as text. Copy the existing string format exactly.
- `/injection` checks `*_json` shapes against the service export, not the Explorer rows. Drive
  `shared_roles_json` downloads as an object (`{"email": "role"}`), but seeded rows must use the
  export's list (`[{"email": ..., "role": ...}]`); confirmed in the portal chat on 2026-12-09.
- A seeded Drive file must agree with its parent folder's drive: a My Drive file (`shared_drive_id`
  NULL) never goes in a shared-drive folder (`owner_email` "Resource: …").
- Slack channel membership differs between the downloaded `members_json` and the export the reviews
  read. At S2 the export lists Betty in no public channel, only DMs and group DMs, though
  `visibility.py` says she is in 89 channels. Put graded Slack evidence in a DM or group DM the persona
  is party to.
- One person carries several names in the base data (sender name, sign-off, file name, payroll notice), and
  one name can sit on many unrelated threads. Tie a person together by email address or Slack user id, and
  let every rubric row that names a person accept all of the names.
- A Slack message with no replies has no thread fields. Seeding the first reply under a base parent needs an
  UPDATE of the parent (`thread_ts_legacy` = its own ts, `reply_count`, `reply_users_count`, `latest_reply`,
  the thread keys in `metadata_json`), copied from a base thread in the same conversation.
- The S1 and S2 databases are already cut at their slice clocks, despite the overview page saying
  otherwise.
- At S1 and S2 only Corey I. Combs and Betty R. Hamilton own a Gmail mailbox. Every other persona
  reaches Gmail only as a recipient of mail stored in those two: confirm in the Eval Portal chat
  before a task depends on such a message.
- The known-issues file and the downloaded slices do not always read alike
  (`Task_Authoring/references/Docs/Known_Data_Issues/What_The_Slices_Show.md`). Notion page stamps
  are mostly date-only and bunched on a few dates locally, with the edit time equal to the creation
  time, not `2023-01-01`: copy a neighbouring row's format, and never use one for order. A `github_users` row named `anthonyntran` exists in every slice, but all of
  Anthony N. Tran's pull requests and commits are under `anthonytran`. Every local pull request
  links to commits, though the file says about one in ten does for the agent: a commit or diff
  needs its own check in the Explorer or the portal chat. Redaction markers look like
  `<REDACTED_BANK_ACCOUNT>`. Corey has two Slack users (`UMQQFP6BKKN`, `UQ8EQVDZUVM`); in S1 to
  S4 the first also carries the CTO's and engineers' messages.
- The S5 rows downloaded from Universe Explorer on 2026-12-10 (env 116622) are a renamed build of
  the export the portal reviews read: they say "Tallowin", `tallowin-dbt` and channel `tallowin`
  where the export says "Luca", `luca-dbt` and `luca`. Record ids for Slack, Linear and Gmail
  match; GitHub ids carry the repo name, so they differ. Settled by an /admin answer on
  2026-12-10: the live environment renamed Luca to Tallowin on 2026-12-09, SQL uses the Tallowin
  names (`Quillfern Systems/tallowin-dbt#30`), and the portal treats the two names as the same.
- No PY-9 portal report, run file or verifier screen has been read yet. The readers were fitted to
  the earlier project's files: check each against the first real file and say what it misread.
- `claude/CLAUDE.md` is the official skills' instruction file. It applies only once `Evals/` is
  installed.
