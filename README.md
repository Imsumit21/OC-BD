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

## What is not in git

The universe data (`universe_export/py9-*/raw`, `chunks`, `search.sqlite`), the zips in
`universe_export/outbox/`, and screenshots stay on this computer. Each slice's `manifest.json` and
`_schema/schema.json` are tracked, so the schema and the file checksums travel with the repo.
