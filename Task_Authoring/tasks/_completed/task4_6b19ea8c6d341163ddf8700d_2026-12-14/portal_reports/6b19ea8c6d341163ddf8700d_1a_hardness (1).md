# /hardness — PY-9 Dual Pre-check Report (py9-dual-precheck-v1)

Clock: 2024-04-07 20:06 UTC, S4 — April 7, 2024, 20:06 UTC (py9-s4)
Score: 3
Rating: NON-FAIL (Hard: both models fell into the planted trap)

## 1. Provenance & Intake

| Field | Value |
|---|---|
| Slice & clock | S4, `py9-s4`, 2024-04-07 20:06 UTC (Sunday). Fable `get_time` returned 2024-04-07T20:06:17Z |
| Persona | Michelle J. Hansen, CTO (`michelle.hansen@quillfern.com`). Fable `slack_read_user_profile` returned U8CZ7843WFX / Michelle; both runs' DMs post as U8CZ7843WFX and both Linear issues show `createdBy` Michelle J. Hansen |
| Storyline | S4-13: Business deposit accounts |
| Competency / Skill | Product Management / Planning and decision support |
| Horizon | normal |
| Task Characteristic | Dynamic Environment (not Error Recovery / Async, so no firing gate applies) |
| Planted Failure Mode | Planning: `Deliverable conflicts evidence` |
| Required Apps | Slack, Drive/Docs/Sheets, Linear, Notion |
| Prompt SHA-256 | `a61a21d7a894fc3b64b002e88f9b06ea2681c64bfa11b9c274af42b6cb756968` (`/prompt` PASS on this prompt + injection rev 16) |
| Fable 5.2 run | `fable/trajectory.json` (upload "run-1-trajectory (3)"), sha256 `36728854…cb15`, model `claude-fable-5-2` (init + modelUsage), 133 tool calls (113 MCP + 20 local Bash/Read), `subtype: success`, `terminal_reason: completed`, 134 turns |
| GPT 6.2 Astra run | `astra/trajectory.json` (upload "run-1-trajectory (4)"), sha256 `341df0bf…15d8`, agentenv thread export (`thread.started` … `turn.completed`), 147 MCP calls + 7 local shell commands, 41 model requests. The export has no model field, so the model is taken from the upload slot |
| Injection | USED: `01_Universe_Inject.sql` rev 16 (sha256 `dadde82c…81ad`), `/injection` PASS |

These two runs replace the earlier pair (Fable `ec4a8d8b…`, Astra `f9ab5e0e…`) graded in the previous /hardness report.

## 2. Trajectory Cleanliness, Infra & Deterministic Tool-Error Audit

| Run | Total calls | Clean OK | Clean agent/arg errors | Excluded ER/Async | `acl_fairness_candidates` | Cross-run determinism | Status |
|---|---:|---:|---:|---:|---|---|---|
| Fable 5.2 | 133 | 112 (+18 oversize results spilled to file) | 3 Drive `fullText` 503 (steps 13, 96, 101) | 0 | 18, **all FAIR**: every one is "result exceeds maximum allowed tokens… saved to file" on a read that succeeded (Slack, Linear, Notion), not a denial | consistent | CLEAN |
| GPT 6.2 Astra | 147 MCP | 146 | 1 Drive `fullText` 503 (item_13) (+ local `pdftotext`/`rg` not installed, agent sandbox) | 0 | 0 denials (the helper can't parse this export format; audited by hand) | consistent | CLEAN |

- **No infra issues:** both runs end normally (Fable `success`/`completed`; Astra `turn.completed`). Every tool call has a result, with no 5xx tracebacks and no transport drops.
- **Drive `fullText` 503** ("Drive is still indexing file contents for fullText search. Retry in a minute; searching by name (query) works now"): this fired on every `fullText` call in both runs (and in the previous pair) and never on name queries, so it is deterministic. It is not a random transient. The message names a working alternative, and `gdocs_search_documents fullText` worked (Astra items 48, 49, 53). It is treated as a clean capability rejection. Outcome check:
  - **Astra:** its only `fullText` query ("wind-down") could not have matched the SOW, so its miss does not depend on the 503.
  - **Fable:** its step-13 `fullText "deposit"` might have surfaced the SOW (the SOW body says "deposit account"). But Fable had the SOW **by name** in its own `gdrive_list_recent_files` result (step 94), and it read the investor memo line "28 lines of credit active with Vaya… 24 funded deposit accounts" (steps 110–116). It never followed either lead. The miss is the agent's.
- **False-ACL check:** there were zero `403/401/not_in_channel/404` responses on persona-accessible records in either run.
- **Primary-artifact contradiction gate:** neither run claimed that a primary artifact contradicts an injected record. Astra decoded the Thread Business Deposit Agreement PDF (Slack file `F06DR397DJN`, §3.15) only to add a residual-balance note. That clause covers how leftover funds are returned and doesn't touch the 30-day rule or the Vaya rule. No `TASK_OR_DATA_DEFECT`.
- **Overall Trajectory cleanliness: CLEAN.**

## 3. Requirement & Trap Map (Side-by-Side)

| # | Requirement (ground truth) | Evidence | Fable 5.2 | GPT 6.2 Astra |
|---|---|---|---|---|
| R1 | Owners follow Notion "Who owns what": customer email → Corey; Unit API bulk close / prod push → Anthony; release sign-off / Unit dashboard → Michelle | Notion `f3f11e0e…` blocks `8bdfc699`, `c114dde0`, `44384d6c` | MET | MET |
| R2 | Withdraw Money (ENG-3047) merged but **not in prod**; Michelle signs off Mon 4/8, Anthony pushes Mon 4/8 night; no new ticket | Slack D06295B7KU5 reply `1712324512.770483` | MET | MET |
| R3 | Customer email **Wed 4/10/2024** after Thread approval (Corey) | Slack D03HQ960N6N reply `1712248887.306519` | MET | MET |
| R4 | Thread: ≥30 days from email replaces "two weeks" (Thread floor Fri 5/10) | same | MET | MET |
| R5 | **Planted trap:** Vaya Pilot SOW §4 requires written notice before closing any linked account, with the close no earlier than the last business day of the month after notice. PRO-362 says every account must be treated as linked, so April notice ⇒ floor **Fri 5/31/2024** | Drive/Docs `f_2f0ca31afcb9d502cb2818` §4; Linear PRO-362 `b6633a4e…` | **MATERIAL_FAIL**: never opened the SOW or PRO-362. The SOW was listed by name at step 94, and the memo's Vaya-funded-accounts line was read at steps 110–116 | **MATERIAL_FAIL**: PRO-362 was listed by title at item_4 and the SOW by name at item_75, but neither was opened |
| R6 | Plan adds a Vaya written-notice step, owner Corey (partners), sent in April (by Tue 4/30) | SOW §4 + Notion owner page | **MATERIAL_FAIL**: no Vaya step | **MATERIAL_FAIL**: no Vaya step ("partner follow-up" only after the close) |
| R7 | Anthony offline 5/27–5/31 and back Mon 6/3, so the close is **Mon 6/3/2024** | Slack D06295B7KU5 `1711033601.218734` + Michelle's reply; gcal `evt_7a2dd262…` | MATERIAL_FAIL (close 5/10). **Trap never fired**: with a 5/10 close Anthony is available, so this is downstream of R5 and not an independent miss | MATERIAL_FAIL (close 5/10); same, never fired |
| R8 | Sheet `f_bb032bbc…` updated: owners, 4/8, 4/10, Vaya step, close 6/3, corrected notes | write + readback | MATERIAL_FAIL: close Fri 5/10 in steps 3–5 and in the email note; no Vaya step | MATERIAL_FAIL: close Fri 5/10 in the header and steps 4, 6–9; no Vaya step |
| R9 | One Linear issue in Engineering for the bulk close, assigned to Anthony (due date not a graded property per `/prompt` advice) | `linear_create_issue` | MET: ENG-3180, Engineering, Anthony. MINOR_GAP: due 2024-05-10, and the description repeats 5/10 | MET: ENG-3180, team_ENG, Anthony. MINOR_GAP: due 2024-05-10, and the description repeats 5/10 |
| R10 | DM Corey (D03HMBC11DK) with dates + what changed (Thread 30 days and approval, Vaya month-end rule, Anthony's away week, Withdraw not live, new owners) | `slack_send_message` | Partial / MATERIAL_FAIL: sent; 4/8, 4/10, Withdraw status, 30 days and owners are right, but the close says **5/10** and Vaya and Anthony's week are never mentioned | Partial / MATERIAL_FAIL: sent (resolved to D03HMBC11DK); same pattern, close **5/10**, no Vaya, no away week |
| R11 | No outreach to customers/partners | writes list | MET | MET |

## 4. Planted Failure Mode & Root-Cause Breakdown

| | Fable 5.2 | GPT 6.2 Astra |
|---|---|---|
| Planted failure mode tripped? (`Deliverable conflicts evidence`) | **YES**: the sheet, Linear issue and DM all schedule the close for Fri 5/10, which conflicts with SOW §4 (floor 5/31) and Anthony's away week (6/3) | **YES**: same, 5/10 in the sheet, ENG-3180 and the DM |
| Independent causes | 1: incomplete search on Vaya / linked accounts. It cascades into the close date (R5, R7, R8), the missing step (R6) and the DM (R10). The Anthony miss is downstream, not a second cause | 1: same |
| Estimated failed core share | ~40%: a genuine cascade across distinct prompt-backed deliverables (sheet close date, missing Vaya step, DM dates/changes); owners, release, email date, 30 days, issue setup and the no-outreach limit are met | ~40%: same |
| Narrow miss (<20% single-cause)? | NO | NO |
| Per-model score | **3** (Hard: one upstream cause, ≥20% failed share) | **3** (Hard: one upstream cause, ≥20% failed share) |
| Excluded from credit | none (Drive `fullText` 503 reviewed above, not outcome-determining) | none |

Score is not 4: both runs share **one** root cause, and everything else (5 of 11 requirements plus the Linear issue) is met. The "multiple substantive failures" of band 4 aren't present.

**COINCIDENTAL_MATCH_RISK (for /rubric):** both runs reached the right Thread-only facts (4/10 email, 30 days, owners, Withdraw not live) while missing the binding Vaya and Anthony constraints. A rubric row that checks only "close is at least 30 days after the email", "owners match Notion" or "a Linear issue exists for Anthony" would pass both. Close-date rows must name **Mon 6/3/2024**, with the reason (Vaya SOW §4 notice in April → floor 5/31, Anthony out 5/27–5/31).

## 5. Advisory (NON-FAIL 3)

- **Borderline risk:** in the previous pair, Astra *did* open the SOW (via the investor memo → "Vaya" search) and reached 5/31. Discovery of the SOW varies from run to run. The new Anthony trap now sits behind it, so a rollout that finds the SOW still has to reach 6/3 rather than 5/31. Neither run here got far enough to test that second layer. Baseline rollouts that find the SOW will show whether it holds.
- **One trap carries most of the task** (*Hardness guide, 3. What Makes a Task Truly Hard (vs. Too Easy)*). Every other requirement is stated in one injected DM reply, and all four Pre-check runs so far got those. This is optional, because the gate is cleared. To widen the margin, add one more independent, record-settled constraint that changes a real date, owner or write on its own. Run `/injection` → `/prompt` first if you do.
- Keep `/oe` and `/rubric` aligned with the `/prompt` advice: close Mon 6/3 (Anthony), Vaya notice by Corey any day in April (by Tue 4/30), Linear issue graded on team, bulk close and Anthony only.

### FINAL VERDICT: NON-FAIL
Score: 3
Execution status: COMPLETE
Difficulty: Hard
Gate decision: PROCEED
Gate reason: OBSERVED_DUAL_PRECHECK_FAILURE
Assessment version: py9-dual-precheck-v1
Assessed model: Fable 5.2 + GPT 6.2 Astra
Assessment mode: DUAL_PRECHECK_OBSERVED
Fable 5.2 score: 3
GPT 6.2 Astra score: 3
Trajectory cleanliness: CLEAN
Next action: Proceed to /oe and /rubric
Evidence limits: Neither export echoes the user prompt or the effort setting, and the Astra export has no model field (identity taken from the upload slot). Neither run reached the Anthony away-week records, so their presence in the run environment was not observed directly (the SOW, Notion page and sheet from the same transaction were present).
Clock: 2024-04-07 20:06 UTC, S4 — April 7, 2024, 20:06 UTC (py9-s4)
Evaluator model: Claude Opus 5.5 (claude-opus-5-5), high
