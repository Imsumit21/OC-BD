# Enterprise Atlas Commercial, PY-9 (Quillfern Systems): task workspace

Tools and reference material for authoring PY-9 tasks: a downloader and search for the universe
data, the authoring pipeline, and the official review skills.

## Layout

| Path | What it is | State |
|---|---|---|
| `universe_export/` | Downloads a slice's database tables from Universe Explorer, verifies them, makes them searchable, and packs them for sharing. Self-contained: its own README, tools and test | Working. S1 downloaded and searchable |
| `Task_Authoring/` | The authoring pipeline: plan, guideline documents, task template, tools, learnings, tasks | Phase 1 of 5 built: `/task-new`, `/task-report`, the rule register |
| `claude/` | The official review skills (`/injection`, `/prompt`, `/hardness`, `/oe`, `/rubric`) | Cannot run: they need the official `Evals/` package beside this folder |
| `Evals/` | The official evaluation package | Not received yet |

## Where to start

- **Get or search universe data:** `universe_export/README.md`.
- **Author a task:** `Task_Authoring/README.md`, then `Task_Authoring/PLAN.md`.
- **Look up a rule:** `Task_Authoring/references/Docs/text/` holds the 12 guideline documents as
  plain text.

## What is in git

Each slice's `slice.json`, `manifest.json` and `_schema/schema.json` are tracked, so the schema and
the file checksums travel with the repo.

S2 is also tracked in full as its verified download chunks (`universe_export/py9-s2/chunks/` and
`queries/`, about 1.1 GB, each file under GitHub's 100 MB limit). The table files and the search
database are rebuilt from them:

```sh
cd universe_export
python3 -I tools/grab.py assemble --slice s2   # writes py9-s2/raw/, checks row counts, rewrites manifest.json
git diff py9-s2/manifest.json                  # only "assembled_utc" may change; a changed sha256 means a bad rebuild
python3 -I tools/search.py build s2            # writes py9-s2/search.sqlite
```

Not in git: every other slice's rows, every `raw/` folder and `search.sqlite`, the zips in
`universe_export/outbox/`, and screenshots.
