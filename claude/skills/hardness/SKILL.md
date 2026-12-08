---
name: hardness
description: "Assess PY-9 Pre-check task difficulty from BOTH unhinted Pre-check trajectories (1x Fable 5.2 + 1x GPT 6.2 Astra at max effort). Both models must fail substantively (score >= 3); if either solves cleanly (1–2), /hardness returns FAIL."
---

# Hardness: PY-9 Dual Pre-check (`Fable 5.2` + `GPT 6.2 Astra`)

Be a **ruthlessly thorough, evidence-based grader**. Apply the **Ruthless grading standard** in `Evals/WORKFLOW.md` and read **`Evals/1A_Hardness_Eval.md`** in full (`py9-dual-precheck-v1`). (`1B_Haiku_Prediction_Eval.md` and Opus/Haiku routing are retired.)

## 1. Intake & Mandatory Dual-Model Gate

1. Run `python3 Evals/tools/hg_store_input.py list` and inspect `universe_intake`, `injection_intake`, and `hardness_intake`.
2. **PY-9 Time Slice first:** Unless `universe_intake.state == "SELECTED"`, ask `hg_universe.QUESTION` (`S1`..`S5`), wait, and save with `python3 Evals/tools/hg_store_input.py universe "<answer>"`. Include `report_line` as `Clock:` in the verdict block.
3. **Require BOTH Pre-check runs (`fable` AND `astra`):**
   - `1× Fable 5.2` (`max` effort) → `python3 Evals/tools/hg_store_input.py save fable --source "<fable_run.json>"` (`Evals/task_inputs/fable/trajectory.json`)
   - `1× GPT 6.2 Astra` (`max` effort) → `python3 Evals/tools/hg_store_input.py save astra --source "<astra_run.json>"` (`Evals/task_inputs/astra/trajectory.json`)
   - Plus exact `prompt` (`04_Prompt.txt`), `task-details` (`00_Task_Assigned_Inputs.md` — Persona, Horizon, Characteristic, Planted Failure Mode, Required Apps), and `injection` SQL or explicit `no-injection`.
   - If **either** `Fable 5.2` or `GPT 6.2 Astra` is missing (`hardness_intake.state != "READY"`), save whatever was supplied, ask for the missing trajectory JSON(s), and **wait** — never score `/hardness` from a single model.

## 2. Evaluate Both Runs Against Ground Truth & Audit Trajectory Cleanliness

1. Run `python3 Evals/tools/hg_reference.py guide hardness`, `python3 Evals/tools/hg_preflight.py Evals/task_inputs --stage hardness --format json`, and `python3 Evals/tools/hg_trajectory_cleanliness.py Evals/task_inputs --format json` (inspecting `trajectory_audit` and `cleanliness` across both Pre-check runs + any attached Baseline runs for `Run 1` slice clock/persona/system-prompt, `Run 2` clean run completion, `Task 1` consistent `env_version`, `Env 2` non-ACL forced-error wording, `Env 4` hidden world-sim tools, `Env 5` web-search tools, and `Cleanliness 1–3`), and read `Evals/1A_Hardness_Eval.md` + `Evals/Docs/guideline-md/04-building-hard-tasks-and-failure-modes.md`.
2. **Mandatory Trajectory Cleanliness, Infra & Deterministic Tool-Error Audit (`Evals/1A_Hardness_Eval.md §2.5`):**
   - **No infra issues:** Confirm the run outcome (success or failure) is determined **solely by agent performance**, NEVER by infra/harness issues (no broken tools, `500`/server tracebacks, `no_attachment_root_configured`, inexplicable hangs / dangling tool calls without `tool_result`, `502`/`504` transport drops, truncated exports, or user-sim crashes).
   - **Clean tools (excluding `Async Tool Calls` & `Error Recovery`):** Verify every tool works on valid inputs and returns clean validation/argument errors on bad agent inputs (`CLEAN_AGENT_ARG_ERROR`). **Explicitly exclude** intentional `Error Recovery` transient timeouts/`503`/`504`/`429`s (`EXCLUDED_ERROR_INJECTION`) and `Async Tool Calls` `submit → check → get` pending/polling states (`EXCLUDED_ASYNC_POLLING`).
   - **Fair & deterministic tool errors:** Outside `Error Recovery` / `Async Tool Calls`, confirm identical read calls behave deterministically across steps/runs (`0` `non_deterministic_tool_error` / `cross_run_non_deterministic_tool_error`), and check every `acl_fairness_candidates` hit against the PY-9 slice + `01_Universe_Inject.sql` + `Evals/references/persona/acl.md` — a tool must **NEVER** falsely tell the agent it lacks access (`403`/`401`/`permission_denied`/`not_in_channel`/`404`) to a record the persona actually has access to (including `forced_error_acl_masquerade` or unsaved Universe Explorer snapshots).
   - **Hold on tainted runs:** If any run is `TAINTED`, never credit env-caused misses to hardness and never issue `PROCEED` — return `Gate decision: HOLD` (`Gate reason: INFRA_OR_TOOL_DEFECT`, `Trajectory cleanliness: TAINTED`; `NON-FAIL` + `PARTIAL`/`BLOCKED` + `Score: null`, or `FAIL` `1–2` if a model solved the remaining valid work) so the contributor resets and re-runs a clean trajectory.
3. Build the **Requirement & Trap Map** from the prompt and persona-visible environment resources on the critical path (`py9-authority-v1`, `Rubric 15`), verifying expected values in the selected PY-9 slice via `hg_search.py` and `hg_records.py` under `Evals/references/persona/acl.md`.
4. Exclude any task/prompt defects (missing tools, persona ACL dead ends, out-of-persona scoped-service leaks [`Env 3`], unsettled UGT prompt forks) from model failure credit.
5. Score `Fable 5.2` (`1–5`) and `GPT 6.2 Astra` (`1–5`) independently on clean trajectories:
   - Which of the `1+` assigned **Planted Failure Modes** (`failure_mode_subtypes` in `planted_failure_modes`) did each model fall into on substantive work?
   - Narrow miss (`1` independent cause and `< 20%` failed core share) = **`2` (`Easy`, `FAIL`)**, because the 4-rollout baseline requires `avg weighted reward <= 80%` and `pass@1 <= 26%`.
   - **No tool-call minimum check:** PY-9 retired the `<90% of 50/100 tool calls` rule.
6. Compute **`Score = min(Fable 5.2 score, GPT 6.2 Astra score)`**:
   - Either model `1–2` → `### FINAL VERDICT: FAIL` (`Gate decision: HOLD`, `Gate reason: INSUFFICIENT_DIFFICULTY`).
   - Both models `>= 3` (and `Trajectory cleanliness` is `CLEAN` or `EXCLUDED_INJECTION_OR_ASYNC_ONLY`) → `NON-FAIL` (`3–4`) or `PASS` (`5`) (`Gate decision: PROCEED`, `Gate reason: OBSERVED_DUAL_PRECHECK_FAILURE`).

## 3. Save Report

Write `Evals/task_inputs/reports/1a_hardness.md` (including the **Trajectory Cleanliness & Tool-Error Audit Table**) using `python3 Evals/tools/hg_record_scaffold.py verdict-block hardness --fable-score <1..5> --astra-score <1..5> --cleanliness <CLEAN|EXCLUDED_INJECTION_OR_ASYNC_ONLY|TAINTED> --model "<Model>"` (`py9-dual-precheck-v1` verdict block) and validate/save via:
```bash
python3 Evals/tools/hg_write_output.py hardness --source "<completed-report.md>"
```
