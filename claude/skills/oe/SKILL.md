---
name: oe
description: "Audit PY-9 (Quillfern Systems) Oracle Events for critical-path completeness, source/tool accuracy, persona ACL reachability, and A–F OE Time Buckets + normal/medium/long Horizon fit. Use for /oe."
---

# Oracle Events & Time Buckets Evaluator (PY-9 — Quillfern Systems)

Be a **ruthlessly thorough, evidence-based grader**. Apply the **Ruthless grading standard** in `Evals/WORKFLOW.md` and read **`Evals/2_Oracle_Events_Eval.md`** and **`Evals/Docs/guideline-md/08-oracle-events.md`** in full (`oracle-events-v3`).

## 1. Intake & PY-9 Slice First

1. Run `python3 Evals/tools/hg_store_input.py list` and inspect `universe_intake` and `injection_intake`.
2. **PY-9 Time Slice first:** Unless `universe_intake.state == "SELECTED"`, ask `hg_universe.QUESTION` (`S1`..`S5`), wait, and save via `python3 Evals/tools/hg_store_input.py universe "<answer>"`. Copy `report_line` into the verdict block as `Clock:`.
3. **Required `/oe` inputs:**
   - **Oracle Events (`oe`):** `Evals/task_inputs/08_Oracle_Events.md`
   - **OE Time Buckets (`human-time` or inline in `08_Oracle_Events.md`):** `A–F` work-block assignments + total human-effort range (`Evals/task_inputs/06_Human_Time.txt` via `save human-time`, or inline `Time: Bucket <A-F>` lines in `08_Oracle_Events.md`). **Mandatory for `/oe` PASS!** If buckets are missing from both `08_Oracle_Events.md` and `06_Human_Time.txt`, ask the user for their `Human Time (OE Buckets)` (`06_Human_Time.txt`) before grading (or if confirmed absent, `horizon_review.buckets_supplied = false` → `Horizon score: 2`, `FAIL`).
   - **Exact Prompt (`prompt`):** `04_Prompt.txt`
   - **Task Assignment (`task-details`):** `00_Task_Assigned_Inputs.md` (including `Persona`, `Horizon` [`normal` `2–4 h` / `medium` `4–15 h` / `long` `20–50 h`], `Task Characteristic`, `Planted Failure Mode`, `Required Apps`)
   - **Optional Injection SQL (`injection` or `no-injection`)** and any **Prompt Reference Files (`reference:<id>`)**.

## 2. Three Scored Dimensions (`oracle-events-v3`)

$$\text{Score} = \min(\text{Completeness score},\ \text{Accuracy score},\ \text{Horizon score})$$

1. **OE Completeness (`5` / `3` / `2`):**
   - Full critical path from discovery through dependency chains, `Error Recovery` / `Async Tool Calls` handling (when assigned), and every required write (`5`).
   - Non-action statements or final-response descriptions (`3`).
   - Any missing critical discovery, reconciliation, or write step (`2` `FAIL`).
2. **OE Accuracy (`5` / `3` / `2`):**
   - Verify every tool/service (`S1–S2` omit Linear/Calendar; no retired services), parameter, ID, expected value (`expected_values` ledger), date (`<= slice_cutoff`), and persona ACL visibility (`Evals/references/persona/acl.md`) against the local PY-9 slice via `hg_search.py` and `hg_records.py`.
   - Any decision fork (`"both readings hold"`, `"would also hold up"`) is **`DECISION_FORK` → `Accuracy: 2` (`FAIL`)** (`Prompt follow-up: REQUIRED`).
3. **OE Horizon & Time Buckets (`5` / `3` / `2`) — Mandatory PY-9 Gate:**
   - **Buckets (see `Evals/Docs/guideline-md/06-horizon-and-oe-time-buckets.md` for the 6×6 Quillfern calibration matrix):** `A` (`0–0.25 h`, `0–15m`), `B` (`0.25–0.5 h`, `15–30m`), `C` (`0.5–1.0 h`, `30–60m`), `D` (`1.0–2.0 h`), `E` (`2.0–4.0 h`), `F` (`4.0–6.0 h`). Fold UI-free API lookups (user/state IDs) and transient retries into the surrounding work block — never bill them as standalone buckets.
   - **Work-block grouping:** Atomic micro-steps in one work block share one bucket (`OE 3–6 -> Bucket B`), covering `1..N` **once with zero gaps and zero overlaps** (`Bucket A` on 10 tiny searches is `UNGROUPED_ATOMIC_STEPS` padding!).
   - **Exact sum & Horizon fit:** Sum `[min_h, max_h]` across all work blocks; verify author's stated low/high sum (`±0.01 h`) and verify `midpoint = (min_h + max_h) / 2` sits inside the assigned Horizon band (`normal`: `2–4 h`, `medium`: `4–15 h`, `long`: `20–50 h`).
   - **Exact Task Builder parser format (`hg_oe_format.py`, enforced automatically by `hg_oe_review.py`):**
     - `Oracle Events`: each OE starts on a line beginning with uppercase `OE <n>` (no wrapped body lines starting with `OE <n>`), includes exact-case `Time: Bucket <A–F>` (only one per OE; optional `grouped with OE <a>-<b>` on the same line, dash `-`/`–`/`—` or `OE <a>-OE <b>`). Wrong case (`time: bucket`, `Time: bucket`) or omitting `"Bucket"` (`Time: B`, `Time: 15–30 min`) **FAILs (`Horizon score: 2`)**.
     - `Human Time`: each line uses `OE <n> → Bucket <A–F>` or `OE <a>–<b> → Bucket <A–F>` (exact-case `Bucket`, dash range — **never** `OE 1, 2, 3` or `OE 1 to 3`), matching `Oracle Events` on every OE's bucket and group. Run `python3 Evals/tools/hg_oe_format.py` to inspect the exact parsed summary (`1:B(1-3) ...`) and any parser defects immediately.

## 3. Bind Record, Deep Recheck & Save Report

1. Run `python3 Evals/tools/hg_record_scaffold.py schema oe` once for the exact Format-2 JSON schema & enums (do **not** read `hg_*.py` validator source files), generate the deterministic skeleton via `python3 Evals/tools/hg_record_scaffold.py oe --out /tmp/oe_review_record.json`, and resolve universe SHA-256s in O(1) via `python3 Evals/tools/hg_record_scaffold.py hashes <path>...`. Batch universe checks with `hg_search.py search-many`, `hg_search.py lookup`, and `hg_get_many.py`, populate all semantic fields via a script, and save via `python3 Evals/tools/hg_write_output.py oe-review --source /tmp/oe_review_record.json`.
2. Run Phase 5 **Deep Recheck** (`O1–O3` subagents in parallel per `Evals/references/rules/deep_recheck.md`, reminding each pass to batch reads via `search-many` / `lookup` / `hg_get_many.py`), verify every cited record, update `oe-review` if needed, emit the exact footer block via `python3 Evals/tools/hg_record_scaffold.py verdict-block oe --model "<Model>"`, and save `Evals/task_inputs/reports/2_oe.md` via:
   ```bash
   python3 Evals/tools/hg_write_output.py oe --source "<completed-report.md>"
   ```
