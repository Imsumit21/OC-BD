---
name: injection
description: "Review optional PY-9 (Quillfern Systems) injection SQL statically for record references, ID collisions, slice service availability (no Linear/Calendar in S1–S2; no retired services), SQL structure, UTC slice cutoff dates, and data consistency. Use for /injection."
---

# Injection data integrity (PY-9 — Quillfern Systems)

Be a **ruthlessly thorough, evidence-based grader**. Apply the **Ruthless grading standard** in `Evals/WORKFLOW.md`: actively challenge acceptance, substantiate findings, and preserve this stage's scope, evidence limits and scoring rules.

**PY-9 Time Slice first.** Before anything else, run `python3 Evals/tools/hg_store_input.py list` and read `universe_intake`. Unless it is `SELECTED`, ask only `hg_universe.QUESTION` and wait:
**Which PY-9 time slice is this task on: S1 (2021-04-18 01:55 UTC), S2 (2022-05-25 16:35 UTC), S3 (2023-04-12 15:00 UTC), S4 (2024-04-07 20:06 UTC), or S5 (2025-07-14 14:21 UTC)?**
Save the answer with `python3 Evals/tools/hg_store_input.py universe "<answer>"`. Never guess or default the slice; it selects `py9-s1`..`py9-s5`, available services, Corey's slice email, and the UTC cutoff clock. Copy `report_line` from `universe_intake` into the verdict block as its `Clock:` line.

Follow `Evals/INPUTS.md` and `Evals/WORKFLOW.md`:
- The only task input required for `/injection` is **injection SQL** (`01_Universe_Inject.sql`), or an explicit `no-injection` answer (`python3 Evals/tools/hg_store_input.py no-injection`), in which case skip `/injection` and tell the user to proceed to `/prompt`.
- Read `Evals/0_Injection_Quality_Eval.md`, `Evals/Docs/guideline-md/05-injection-schema-guide.md`, `Evals/references/schema/README.md`, and `Evals/references/known_base_issues.md`.
- Run `python3 Evals/tools/hg_reference.py guide injection` for the shared WORKFLOW sections and scoring groups.

## Review procedure

1. **Run static SQL lint first:**
   ```bash
   python3 Evals/tools/hg_injection_lint.py
   ```
   Resolve every `FAIL`, `CHECK`, and `INFO` item in the report:
   - `slice_services` (`FAIL`):
     - Retired non-PY9 schemas (`confluence.*`, `trello.*`, `gslides.*`, `snowflake.*`) are **strictly forbidden**.
     - `linear.*` and `gcal.*` are **forbidden in `S1` and `S2`** (Linear and Google Calendar exist in `S3–S5` only).
     - Corey I. Combs uses `corey.combs2@gmail.com` in **`S1–S4`** and switches to `corey.combs2@quillfern.com` on `2024-04-24` (**`S5`**).
   - `future_date` (`FAIL`): Every event timestamp (`created_at`, `updated_at`, `internal_date`, `ts`, etc.) must be **`<=` the selected slice's UTC cutoff**; `created_at <= updated_at`; replies/comments never predate their parent. Only future plan/deadline fields (`due_date`, scheduled future meetings) may post-date the slice clock.
   - `id_contract`, `drive_unreadable` (plus Drive VFS path/file readability — `Env 6.1`), `duplicate_account`, `actor_name`, `generated_column`, `text_time_format`, `missing_required`, `json_shape`, `stub_body` (`Env 6.2`), `prompt_injection` (`Env 6.6`) (`FAIL` / `CHECK`), plus `unknown_actor`, `grader_language`, `padding_comment`, `ai_prose` (`Env 6.4`) (`CHECK`). Realistic in-world business mistakes or planted discrepancy traps are `ADVISORY / CHECK`, never automatic SQL failures (`Env 6.3`).
2. **Verify references & collisions against the local PY-9 slice** using `hg_reference.py routes <service> ...`, `hg_records.py --request <checks.json>`, and `hg_search.py` (`lookup`, `search-many`, `get-many`):
   - Verify foreign keys (`channel_id`, `thread_id`, `user_id`, `repo_id`, `team_id`, `page_id`, `database_id`) exist in the slice's base records or earlier SQL statements, and new Linear/PR numbers sit above existing slice maximums without colliding.
   - Verify actors match active Quillfern employees at that slice (`Evals/references/persona/employees_46.json` and `roster.json`; e.g., Michelle J. Hansen is not active yet at `S2`, Anthony N. Tran's GitHub login is `anthonytran`).
   - Remember `notion.*` base timestamps are flat (`2023-01-01`), and `notion.*` schema entries in `injection.json` are provisional until `py9-env-2026-11-18` DDL is imported (treat Notion column-list differences alone as advisory unless clearly malformed).
   - Do **not** blame pre-existing base contradictions listed in `Evals/references/known_base_issues.md` unless the SQL builds on or worsens them.

## Save report

Use `PASS` / `NON-FAIL` (`PARTIAL`/`BLOCKED` only) / `FAIL` with **no numeric `Score:` line**, `review_version: injection-static-v2`, and emit the exact `### FINAL VERDICT:` footer block via `python3 Evals/tools/hg_record_scaffold.py verdict-block injection --verdict <PASS|NON-FAIL|FAIL> --model "<Model>"`. Save via:
```bash
python3 Evals/tools/hg_write_output.py injection --source "<completed-report.md>"
```
Remind the user on `PASS` that `/injection` is static validation: they must still run the SQL in **Universe Explorer → Database → Query**, confirm every row in `_changelog`, and click **Save & Next** so Agent Runner snapshots the seeded universe.
