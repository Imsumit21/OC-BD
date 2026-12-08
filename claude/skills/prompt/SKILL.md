---
name: prompt
description: "Audit a PY-9 (Quillfern Systems) task prompt for 9-field assignment fit, storyline & slice coherence, persona/ACL & tool feasibility, Unique Ground Truth, planted failure mode grounding, and originality. Use for /prompt."
model: claude-opus-5-5
effort: high
---

# Prompt quality (PY-9 — Quillfern Systems)

Be a **ruthlessly thorough, evidence-based grader**. Apply the **Ruthless grading standard** in `Evals/WORKFLOW.md`: actively challenge acceptance, substantiate findings, and preserve this stage's scope, evidence limits and scoring rules.

## 1. Intake & PY-9 Slice First

1. Run `python3 Evals/tools/hg_store_input.py list` and inspect `universe_intake` and `injection_intake`.
2. **Time Slice first:** Unless `universe_intake.state == "SELECTED"`, ask `hg_universe.QUESTION` (`S1` `2021-04-18 01:55 UTC` .. `S5` `2025-07-14 14:21 UTC`), wait, and save with `python3 Evals/tools/hg_store_input.py universe "<answer>"`. Copy `report_line` into the final verdict block as `Clock:`.
3. **All 9 PY-9 Assignment Fields required** (saved in `Evals/task_inputs/00_Task_Assigned_Inputs.md` via `save task-details`, validated with `python3 Evals/tools/hg_assignment.py --details-file Evals/task_inputs/00_Task_Assigned_Inputs.md`):
   - **Time Slice** (`S1`–`S5`, single-valued)
   - **Storyline** (1+ `storyline_id` entries from the 200 PY-9 storylines in `Evals/references/assignments/storylines.json`, all in the same slice)
   - **Persona** (single active slice seat: `persona_name`, `persona_role`, `persona_email` in `Evals/references/assignments/seats.json` / `roster.json`)
   - **Competency** (`Finance`, `Ops`, `Engineering`, `Marketing`, `Product Management`, `Leadership` — primary + optional stacked secondary)
   - **Task Skill / Task Type** (1+ of `Retrieval`, `Analysis and synthesis`, `Planning and decision support`, `Authoring`, `Actions`, `Contradictions` — stacking encouraged)
   - **Horizon** (single value: `normal` `2–4 h`, `medium` `4–15 h`, `long` `20–50 h` — manual human effort, no tool-call count floor)
   - **Task Characteristic** (1+ of `Error Recovery`, `Async Tool Calls`, `ACL`, `Ambiguity`, `Multi-Source`, `Dynamic Environment` — stacking allowed; every listed characteristic must be obeyed)
   - **Planted Failure Modes** (`1+` of the 9 `failure_mode_subtype` values in `planted_failure_modes` — every assigned trap must be planted inside one cohesive ask)
   - **Required Apps** (`tool_call_distribution` — subset of the 10 PY-9 apps valid in the slice; `S1–S2` have **no Linear and no Calendar**; retired `Snowflake`, `Confluence`, `Trello`, `GSlides` are forbidden)
   If any of the 9 fields is missing, save partial inputs and ask for the missing field(s) before evaluating.
4. **Injection intake:** Require either saved SQL (`01_Universe_Inject.sql`) or explicit `no-injection` (`hg_store_input.py no-injection`), plus any prompt reference attachments (`reference:<id>`). Never load Oracle Events, rubrics, or trajectories in `/prompt`.

## 2. Mandatory Gates & PY-9 Rules

1. **STEP 0.5 — Injection gate:** If SQL is saved, run `python3 Evals/tools/hg_injection_gate.py`. On `STALE` or `NEVER_REVIEWED`, run Eval 0 (`/injection`) first and record its result in `### Injection Gate`.
2. **STEP 0.6 — Dataset similarity gate:** Run `python3 Evals/tools/hg_similarity.py check` (passing `--task-id <id>` if known) and record it in `### Dataset Similarity`.
3. **Read `Evals/1_Prompt_Eval.md`, `Evals/Docs/guideline-md/07-prompt-writing.md`, `03-quillfern-universe-overview.md`, `04-building-hard-tasks-and-failure-modes.md`, and `10-persona-acl-policy.md`.** Run `python3 Evals/tools/hg_reference.py guide prompt` for shared WORKFLOW sections.
4. **PY-9 Quillfern & Characteristic Checks:**
   - **Absolute dates & UTC slice cutoff:** PY-9 Prompt Writing (`07-prompt-writing.md`) requires **absolute dates** in prompts (e.g., `"July 18, 2025"`, never vague `"last week"` / `"next Friday"`). No asserted past event may post-date the slice UTC cutoff.
   - **Persona ACL (STRONG HARD GATE):** Derive scoped services live from `Evals/references/persona/acl.md` (**6 Scoped:** Gmail, Slack, Calendar [S3–S5], Drive, Docs, Sheets; **4 Unscoped:** GitHub, Linear [S3–S5], Notion, Contacts). Every required read must be reachable by the assigned slice persona (not Explorer god-mode). Enforce Quillfern quirks: Corey email (`corey.combs2@gmail.com` in `S1–S4`, `corey.combs2@quillfern.com` in `S5`), S5 CTO (`michelle.hansen@quillfern.com`) near-empty Gmail & **`404` primary Calendar**, `S1–S4` merged card-era Slack authorship, `anthonytran` GitHub handle, unserved Slack attachment bytes, flat `2023-01-01` Notion timestamps, S5 sparse Drive, and `Luca` vs. `Blackproject` dual naming in S5.
   - **Assigned Characteristic & Planted Failure Mode:**
     - `Error Recovery`: transient timeouts are auto-injected on required servers; prompt must **never** mention injected errors.
     - `Async Tool Calls`: async waits hit search/list only; prompt must **not** hand the agent exact record/file/channel/ticket IDs that bypass search/list discovery.
     - `ACL`: restricted obvious source must have a verified accessible fallback or legitimate escalation path.
     - Verify **every** assigned **Planted Failure Mode** (`1+` `failure_mode_subtypes` in `planted_failure_modes`) is genuinely grounded in the base + seeded universe data inside one cohesive natural ask without breaking Unique Ground Truth (*"hard to find, one answer once found"* — unless `Fails to list contradiction` is in `planted_failure_modes`, where both conflicting authoritative records exist with no tiebreaker on that pair).
   - **Every Required App** in `Required Apps` must carry genuine investigative or action weight (no ornamental read).
   - **Task-creation meta leakage (`Task 8`, hard gate in `hg_prompt_checks.py`) & AI-text syntax cluster (`Task 7`):** Run `python3 Evals/tools/hg_prompt_checks.py lint` — prompts mentioning evaluation/task-creation terms (`rubric`, `oracle event`, `failure mode`, `grading/eval criterion`, `pass@1`, `eval portal`, `time slice`, `universe inject`, `the verifier`, etc.) hard-`FAIL` (`<= 2`); prompts exhibiting a `2+` multi-signal cluster across stacked `"and"` chains, stacked `'s` nominal possessives, `>= 45`-word run-on sentences, and clustered passive voice fail Contrived (`2.7`).
   - **Critical-path requirement authority (`py9-authority-v1`, `Rubric 15`):** Persona-visible governing policies, SOPs, active caps, checklists, and superseding updates discovered on the critical path validly establish obligations without being repeated in `04_Prompt.txt`; unrelated off-path or ACL-inaccessible records do not.
   - Check `Evals/references/known_base_issues.md` (36 base contradictions across `S1–S5`) so no single-answer ask accidentally collides with an unsettled base conflict at `<= slice_cutoff`.

## 3. Bind Record, Deep Recheck & Save Report

1. Run `python3 Evals/tools/hg_record_scaffold.py schema prompt` once for the exact Format-2 JSON schema & enums (do **not** read `hg_*.py` validator source files), generate the deterministic skeleton via `python3 Evals/tools/hg_record_scaffold.py prompt --out /tmp/prompt_check_record.json`, and look up universe SHA-256 digests in O(1) via `python3 Evals/tools/hg_record_scaffold.py hashes <path>...`. Batch universe queries via `hg_search.py search-many`, `hg_search.py lookup`, and `hg_get_many.py`, and complete `clauses`, `premises` with `fact_review`, `unique_ground_truth` (`readings`, `challenge_review`, `comparisons`, `decision_sweep`, `date_windows`, `as_of_checks`, `option_inventory`), and `other_failures`.
2. Save via `python3 Evals/tools/hg_write_output.py prompt-checks --source /tmp/prompt_check_record.json`.
3. Run Phase 5 **Deep Recheck** (`P1–P4` subagents in parallel per `Evals/references/rules/deep_recheck.md`, reminding each pass to batch reads via `search-many` / `lookup` / `hg_get_many.py`), verify every cited record in the main session, update and re-save `prompt-checks` if needed, render the UGT section verbatim via `python3 Evals/tools/hg_prompt_checks.py render-ugt`, emit the exact footer block via `python3 Evals/tools/hg_record_scaffold.py verdict-block prompt --model "<Model>"`, and save `Evals/task_inputs/reports/1_prompt.md` via:
   ```bash
   python3 Evals/tools/hg_write_output.py prompt --source "<completed-report.md>"
   ```
