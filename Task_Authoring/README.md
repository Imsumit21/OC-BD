# Task_Authoring

The authoring pipeline for PY-9 (Quillfern Systems) tasks. It prepares and checks each part of a
task before the Eval Portal reviews it, and records what every portal report teaches.

**Status: the structure is in place; the stage commands are not built yet.** See `PLAN.md` for the
design and the build order.

## Layout

| Path | Contents |
|---|---|
| `PLAN.md` | The pipeline design, the stages, how it learns, and the phases |
| `references/Docs/` | The 12 official guideline documents (`pdf/`, and `text/` for searching) and the "Changes in PY-9 & V3" notes |
| `references/universe/` | The Quillfern universe overview page and the catalogue of agent tools |
| `references/Task_Template/` | The folder a new task starts from |
| `learnings/` | `LEARNINGS.md` (per-task lessons) and `rule_register.json` (every rule, with its source) |
| `tasks/` | One folder per task |

## Who writes what

The prompt, the Oracle Events and the rubrics are written by you, by hand. That is the project's
rule, and prompts are screened for AI text. For those three the pipeline supplies verified facts
before you write and a check after. It drafts and checks everything else, including the injection
SQL.

## Start a task (until `/task-new` exists)

```sh
cp -R Task_Authoring/references/Task_Template Task_Authoring/tasks/<label>
```

Paste the assignment into `00_Assignment.md`. Look records up with the search tool described in
`universe_export/README.md`.
