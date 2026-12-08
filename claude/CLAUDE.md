# PY-9 (Quillfern Systems) direct-search task workspace

This workspace contains one task, `Evals/`, `claude/`, and the PY-9 Quillfern Systems slice bundle folders (`<5 GB` per ZIP; services exceeding `5 GB` split into `<slice>-<service>-part1/` and `<slice>-<service>-part2/`) listed in `Evals/UNIVERSE_MAP.md`. **Never extract `<service>.zip` or `<service>-part{1,2}.zip` files inside `py9-s*-*`** — `hg_vfs.py`, `hg_search.py`, `hg_records.py`, and `hg_injection_lint.py` read directly across single-part, multi-part (`part1`/`part2`), and extracted layouts.

**Ask the PY-9 time slice first.** Before anything else in every skill, read `universe_intake` from `python3 Evals/tools/hg_store_input.py list`; unless it is `SELECTED`, ask only:
`Which PY-9 time slice is this task on: S1 (2021-04-18 01:55 UTC), S2 (2022-05-25 16:35 UTC), S3 (2023-04-12 15:00 UTC), S4 (2024-04-07 20:06 UTC), or S5 (2025-07-14 14:21 UTC)?`
Wait, and save the answer with `python3 Evals/tools/hg_store_input.py universe "<answer>"`. There is no default; never infer the slice. Copy `report_line` from `universe_intake` into every report's `Clock:` line.

For every user message supplying task information, follow `Evals/INPUTS.md`. Save every supplied input immediately with `hg_store_input.py` (`task-details`, `prompt`, `injection` or `no-injection`, `fable` + `astra` for `/hardness`, `oe` + `human-time` for `/oe`, `rubric` for `/rubric`, and `reference:<id>`).

Read `Evals/EXECUTION.md` and the selected skill for execution and reference routing:
- Use `python3 Evals/tools/hg_reference.py guide <stage> [--services ...] [--tables ...]` for the applicable shared `WORKFLOW.md` sections, scoring groups, service routes, and SQL schema entries in one call.
- Enforce PY-9 slice service rules (`Evals/ENVIRONMENT.md`): 10 PY-9 services (`contacts`, `gcal`, `gdocs`, `gdrive`, `github`, `gmail`, `gsheets`, `linear`, `notion`, `slack`, plus `gateway`); **`S1` and `S2` omit `linear` and `gcal`**; `Snowflake`, `Confluence`, `Trello`, and `GSlides` are retired and forbidden.
- Enforce PY-9 Persona ACL (`Evals/references/persona/acl.md`): 6 scoped read services (`Gmail`, `Slack`, `GCal`, `GDrive`, `GDocs`, `GSheets`) and 4 unscoped (`GitHub`, `Linear`, `Notion`, `Contacts`), plus Corey's email switch (`corey.combs2@gmail.com` in `S1–S4`, `corey.combs2@quillfern.com` in `S5`) and the 9 Quillfern quirks in `Evals/references/known_base_issues.md`.
- `/hardness` (`py9-dual-precheck-v1`) requires **both** `1× Fable 5.2` (`fable`) and `1× GPT 6.2 Astra` (`astra`) at `max` effort; both must fail substantively (`Score = min(fable_score, astra_score) >= 3`).
- `/oe` (`oracle-events-v3`) requires `A–F` OE Time Buckets + Horizon verification (`Score = min(completeness_score, accuracy_score, horizon_score)`).
- `/rubric` (`py9-rubric-qc-v3`) is evaluation-only (`AUDIT`), enforcing Option A 1-layer `depends_on` (`w=0` existence-only parents + self-contained `"Parent A and <1 property>"` children) and the V3 Rubric QC Bar (Zero-Tolerance Criteria + `10%`/`20%` Moderate/Minor caps).

Use `Evals/SEARCH.md`: batch related terms with `search-many`, check exact IDs with `lookup` or `hg_records.py`, and read known pointers with `get`/`get-many`. Keep runtime caches in `Evals/.cache/` (excluded from ZIPs) and keep prepared slice indexes in `Evals/references/universes/` (included in `Evals.zip`). Never execute SQL or modify slice folders.
