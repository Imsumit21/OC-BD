# Enterprise Atlas Commercial, PY-9 (Quillfern Systems): task workspace

Tools and reference material for authoring PY-9 tasks: a downloader and search for the universe
data, the authoring pipeline, and the official review skills.

## Layout

| Path | What it is | State |
|---|---|---|
| `universe_export/` | Downloads a slice's database tables from Universe Explorer, verifies them, makes them searchable, and packs them for sharing. Self-contained: its own README, tools and test | Working. S1, S2, S3 and S4 downloaded and searchable on this machine |
| `Task_Authoring/` | The authoring pipeline: plan, guideline documents, task template, tools, learnings, tasks | All five phases built: one command per stage under the earlier project's names (`/create-scenario`, `/create-injection`, …), the rule register, the stage gate, and a contributor guide in `Task_Authoring/Guide/`. Not yet run on a real task |
| `Task_Authoring/plans/` | Design and port plans | `OC_Machinery_Port.md`: OC machinery port, phases 1-3 and 5 (approved 2026-12-09) |
| `claude/` | The official review skills (`/injection`, `/prompt`, `/hardness`, `/oe`, `/rubric`) | Cannot run: they need the official `Evals/` package beside this folder |
| `Evals/` | The official evaluation package | Not received yet |

## Where to start

- **Get or search universe data:** `universe_export/README.md`.
- **Author a task:** `Task_Authoring/Guide/00_Start_Here.md`, then `Task_Authoring/Guide/How_To_Author_A_Task.md`.
- **Look up a rule:** `Task_Authoring/references/Docs/text/` holds the 12 guideline documents as
  plain text.

## What is in git

Each slice's `slice.json`, `manifest.json` and `_schema/schema.json` are tracked, so the schema and
the file checksums travel with the repo.

S2, S3 and S4 are also tracked in full as their verified download chunks (`universe_export/py9-s2/`,
`py9-s3/` and `py9-s4/`, folders `chunks/` and `queries/`; S2 about 1.1 GB, S3 about 2.4 GB, S4 about
3.0 GB; each file under GitHub's 100 MB limit). The table files and the search database are rebuilt
from them (S3 shown; for S2 or S4 replace `s3` with `s2` or `s4`):

```sh
cd universe_export
python3 -I tools/grab.py assemble --slice s3   # writes py9-s3/raw/, checks row counts, rewrites manifest.json
git diff py9-s3/manifest.json                  # only "assembled_utc" may change; a changed sha256 means a bad rebuild
python3 -I tools/search.py build s3            # writes py9-s3/search.sqlite (S3: about 4 GB, 3 minutes)
```

On Windows use `py -3 -I` in place of `python3 -I`.

Not in git: every other slice's rows, every `raw/` folder and `search.sqlite`, the zips in
`universe_export/outbox/`, and screenshots.
