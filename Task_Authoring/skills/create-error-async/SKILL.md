---
name: create-error-async
description: "Decide what a PY-9 task's Error Injection or Async Wait step needs and make it safe. Skipped by default: run /create-error-async <label> only when the assignment's Task Characteristic is Error Recovery or Async Tool Calls (the task builder hides the step for every other task). Says what the builder does on its own, what the user selects, and which rules the prompt, the Oracle Events and the baseline then have to meet."
---

# /create-error-async <label>

An optional step between `/create-injection` and `/create-prompt-writing` in
`Task_Authoring/Guide/How_To_Author_A_Task.md`. There is no tool behind it: it reads the assignment
and the rule register.

## Steps

1. **Read the characteristic** from `tasks/<label>/Working_Files/00_Task_Context.json`
   (`assignment.task_characteristic`). If it holds neither `Error Recovery` nor
   `Async Tool Calls`, say so and stop: the builder hides the step, nothing is injected, and
   `03_Error_Async_Config.txt` stays as the template.
2. **Error Recovery** (guideline 02 section 1.4): errors are on automatically and no picker is
   shown. Transient timeouts are injected across the task's required servers at the benchmark
   rates: Gmail 15%, Drive/Docs/Sheets 20%, Slack 20%, Linear 15%, GitHub/Calendar/Notion 10%.
   Nothing is configured by hand.
3. **Async Tool Calls**: the user selects the search or list tool(s) on Async Wait Configuration
   (default wait 30–35 s). Async affects search and list only, never a direct fetch.
4. **Check the design against the rules** and tell the user which ones this task now carries.
   Show each rule's source with `python3 -I Task_Authoring/tools/register.py show <rule id>`:

   | Rule | What it demands |
   |---|---|
   | `design.acl_and_errors_do_not_mix` | No forced error sits on a scoped tool whose access denial the agent has to reason about |
   | `design.async_configured` | On an Async task a search or list tool is actually set to async in the builder |
   | `prompt.no_error_or_async_mention` | The prompt never announces the error or the wait |
   | `prompt.async_no_exact_ids` | On an Async task the prompt gives no exact id or title that allows a direct fetch |
   | `oe.error_or_async_path_included` | The retry, fallback or submit → check → get path is an Oracle Event of its own |
   | `baseline.error_or_async_fired` | The error or the async sequence actually fired in the run files |

5. **The user records the setting** in `03_Error_Async_Config.txt`, exactly as the task builder
   shows it.

## Where the later stages check it

`/create-prompt-writing check` flags words that announce an error or a wait;
`/create-oe-writing check` flags a path with no retry, fallback or wait step;
`/create-hardening` and `/create-difficulty` flag a run in which no transient error fired, and, on
a task with no Error Recovery, a run that hit a server error (that run is tainted: reset and run
again).

## Rules

- **Friction is never a difficulty lever.** The difficulty lives in the records
  (`/create-scenario`); the error or the wait is the assigned characteristic, nothing more.
- Universe Explorer does not preview forced errors or async waits; only the agent runners and the
  verifier apply them. Do not conclude from the Explorer that a path works under errors.
- Whether a retry is its own time bucket is an open document conflict (`bucket-zero` in the
  register): the `/oe` review lists buckets A to F only, so a plain retry is folded into its work
  block and a real pivot to a fallback gets its own.

## What it writes

Nothing. `03_Error_Async_Config.txt` is the user's record of the builder's setting.
