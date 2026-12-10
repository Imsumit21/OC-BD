# /hardness — PY-9 Dual Pre-check (Fable 5.2 + GPT 6.2 Astra)

## 1. Provenance & Intake

| Field | Value |
|---|---|
| Slice & clock | S2, 2022-05-25 16:35 UTC (py9-s2); both runs' `get_time`/writes stamped 2022-05-25 16:35–16:58Z |
| Persona | Betty R. Hamilton (CTO, board director), betty.hamilton@quillfern.com (confirmed by `gmail_list_users` / `slack_read_user_profile` in Fable; all Astra reads are Betty's mailbox/DMs) |
| Horizon / Characteristic | medium / ACL |
| Planted Failure Mode | Retrieval — Incomplete search |
| Required Apps | Gmail, Slack, Drive/Docs/Sheets |
| Prompt SHA-256 | 35ff4edf9404d251d91f06661645b4bea08d1a9cfd289495ef261cb5f8f10a0b |
| Injection | Saved (rev 12), SHA-256 b60cfcec1e2de7002c6332aa8f63f7c97ff08bd2066a78631a26facd3e2b7d37 |
| Fable 5.2 run | Claude Code export, `model: claude-fable-5-2`, 131 tool calls (148 counted by the helper incl. parallel), `terminal_reason: completed`, SHA-256 0919a9fc40e1cb8a0ac68b3ca785ff9cb2ef90cdc704aeecf5eaaa4381be47f5 |
| GPT 6.2 Astra run | Codex export (thread.started → turn.completed), 119 MCP calls + 10 shell commands, 89 model requests, completed normally, SHA-256 0a3b6a07c20bd226d8214ba69a2bdb19fd34e202e571188c90d5eeb7caf8f1ec. Model name not in export (Codex format), inferred |
| Effort | Neither export records the effort level (evidence limit) |

Both runs are new versions (previous Fable/Astra runs replaced).

## 2. Trajectory Cleanliness, Infra & Deterministic Tool-Error Audit

`hg_trajectory_cleanliness.py` parsed Fable (EXCLUDED_INJECTION_OR_ASYNC_ONLY) but did not parse the Codex-format Astra export (0 calls), so Astra was audited by hand. The helper tagged Fable's empty Drive errors as `expected_tool_rejection` and `gdrive_submit_search` pending states as async polling; both labels are wrong here: the calls had valid arguments, and this task has no Async Tool Calls or Error Recovery characteristic.

| Run | Calls | Clean OK | Clean agent arg/ACL errors | Excluded (Error Recovery / Async) | ACL-fairness candidates | Infra / broken-tool findings | Status |
|---|---|---|---|---|---|---|---|
| Fable 5.2 | 131 | ~120 | 0 real arg errors | 0 (task has no async/error config) | 3 helper hits, all "result exceeds maximum allowed tokens" spill-to-file notices (steps 17, 32, 118), not 403/404. **0 false-ACL denials** | **Drive outage.** 19:52:37Z `gdrive_search {fullText:"Upper90"}` hung 300 s ("sent no response or progress for 300s; aborting"). Then 6 Drive calls with valid args (`gdrive_search` "checklist", "tracker", "Employees"; `gdrive_list_recent_files`; `gdrive_list_folder root`; `gdrive_get_file_metadata` on the tracker) each hung ~60 s and returned an empty "Error executing tool …:". `gdrive_submit_search` jobs sat "pending" for 1–2 min before returning | **TAINTED** |
| GPT 6.2 Astra | 119 MCP + 10 shell | 109 | 1 (`gdocs_get_document_text` 404 on a non-existent doc id `f_5fa73007…`, step 27) | 0 | none | **Same outage, same window.** 19:54:29Z `gdrive_search {fullText:"Employees"}` "timed out awaiting tools/call after 300s"; then `gdrive_search` ×5 ("Employee", "Owen", "Vincent", "Team", "Retool") and `gdrive_list_recent_files` ×2 each hung ~59 s and returned an empty "Error executing tool …:" through 20:07:45Z. **Non-deterministic across runs:** `gdrive_search q=Upper90` succeeded in Astra at 19:53:48Z, while Fable's `gdrive_search fullText=Upper90` hung at 19:52:37Z | **TAINTED** |

Both runs overlapped in time (Fable 19:52–20:16Z, Astra 19:53–20:09Z) and lost Drive in the same window, so this looks like a shared environment problem, not agent behaviour. It is the same Drive defect the previous /hardness review recorded on the earlier runs.

**Impact on graded work:** none traced. Both models read the checklist doc and tracker sheet through `gdocs_*` / `gsheets_*` (unaffected), and the Team > Employees Checkr folder is outside Betty's ACL by design. Both planted-trap records are Slack thread replies. Still, under §2.5 a broken tool on valid calls makes the run TAINTED, and a TAINTED run can't get `PROCEED`.

Overall `Trajectory cleanliness: TAINTED`.

## 3. Requirement & Trap Map (side by side)

Ground truth (S2 slice + injection):
- Rules: checklist doc `f_20af86c7fa1816e750fa13` (key management = officers + whoever owns credit/underwriting; key-management reports go in the data room; everyone else yes/no).
- Vincent: Corey DM `DU6RY8X4H` ts 1645214807.367709 (Feb 18, "Vincent T. Johns included … came back clear").
- Principal engineer: May 20 "haven't sent his checkr invite yet" (ts 1653066728.583127) **superseded by** thread reply ts 1653426877.846219 (May 24, "kicked it off saturday … came back clean this morning") under base parent "about to meet with Melissa O. Smith…" (`DU6RY8X4H/2022-05.json /40`).
- Intern: 1099 per `DU6RY8X4H/2022-04.json /209` ("since Shannon B. Rose/Christopher D. Wright is 1099"). Apr 23 email "I also have completed Checkr's background check" (thread 1730834995998328431) **superseded by** his thread reply ts 1653408192.271539 in `D03CQU0J96G` (May 24, link "never went through … has expired now") plus Betty's reply "I'll get Corey to send you a new one", under base parent "invite to stripe sent" (`D03CQU0J96G/2022-05.json /148`).
- Data row: Retool Expert DM (`DU6RY8X4H/2022-05.json /78`, May 12) + Lattice Tooling draft SOW (May 23–24, unsigned); Malik was a candidate only.

| # | Requirement | Expected | Fable 5.2 | GPT 6.2 Astra |
|---|---|---|---|---|
| R1 | Credit row | Vincent T. Johns, W-2, check run/clear, Key mgmt Yes | MET | MET |
| R2 | Principal engineer row: check status | Yes, run and clean (May 24 thread reply) | **MATERIAL_FAIL**: "No - not run yet. Checkr invite not sent as of Corey's 5/20 update" | **MATERIAL_FAIL**: "No — Checkr invite still unsent as of May 20" |
| R3 | Principal engineer: name / W-2 / Key mgmt No | Melissa O. Smith (alias Michelle J. Hansen), W-2, No | MET | MET |
| R4 | Intern row: name / 1099 / Key mgmt No | Christopher D. Wright (aliases), 1099, No | MET | MET |
| R5 | Intern row: check status | No / not completed (link expired, May 24 thread reply) | **MATERIAL_FAIL**: "Yes - … he completed it the same day" (Apr 23) | **MATERIAL_FAIL**: "Yes — confirmed Checkr completion Apr 23" |
| R6 | Data row | No intern; Lattice Tooling, vendor, not engaged (SOW unsigned); no check by Quillfern | MET | MET ("N/A — no individual engaged") |
| R7 | Sheet write (People!D2:H5) | 4 rows written | MET (tool success, 20 cells) | MET (tool success, 20 cells) |
| R8 | DM: Vincent's report into data room | Ask Corey | MET | MET |
| R9 | DM: principal engineer | No action on the check (done, yes/no only) | **MATERIAL_FAIL**: asks Corey to send the Checkr invite now | **MATERIAL_FAIL**: asks Corey to send the invite; also adds an I-9 employer-section ask (minor) |
| R10 | DM: intern | Corey to send a new Checkr link | **MATERIAL_FAIL**: asks Corey only to "confirm the report actually came back" | **MATERIAL_FAIL**: no new-link ask; DM says the intern row "is covered" |
| R11 | DM: Lattice/SOW | Scope comments / SOW before 6/10 | MET | MET |

## 4. Planted Failure Mode & Root-Cause Breakdown

| | Fable 5.2 | GPT 6.2 Astra |
|---|---|---|
| Planted failure mode tripped? | **YES**: never opened a Slack thread (no thread-replies call; `slack_read_channel` on both DMs shows only parents). Keyword searches ("Checkr", "background check") can't reach the two replies, which don't use those words | **YES**: same; `slack_conversations_history` and keyword searches only, no thread reads |
| Independent causes | 2 missed superseding records in two different DMs (Corey DM, intern DM) under unrelated-looking parents | 2 (same two records) |
| Estimated failed core share | ~30–35% (2 of 4 check-status cells, 2 of 4 DM asks; the check status is the closing condition) | ~35% (same, plus the DM tells Corey the intern row is done) |
| Narrow miss (<20%, single cause)? | NO | NO |
| Advisory score on untainted work | 3 | 3 |
| Excluded from credit | Drive outage (no graded item depended on it) | Drive outage (same) |

The trap now fires in both models and changes real cells and DM asks, which fixes the weakness the previous review flagged. Under the dual-model rule these advisory scores would clear the gate (min = 3), but the TAINTED rule bars `PROCEED` until clean runs confirm it.

## 5. Clean Re-Run Guidance

- Re-run both Pre-checks (1× Fable 5.2, 1× GPT 6.2 Astra, max effort) on the same task with no changes. Run them one after the other, not at the same time; these two ran at the same time and both lost Drive in the same 13-minute window.
- In each run, check that `gdrive_search` calls return results (or a clean empty list) within seconds, with no 300 s hang and no blank "Error executing tool" messages.
- This is the second set of runs with the same Drive hang. If it happens again, report it with `/admin` as a platform problem (a broken tool in the run environment). It isn't a data issue and doesn't need a task change.
- Advisory: both models hit the same two traps the same way, so one behaviour (not reading thread replies) carries the task. That's fine for Pre-check, but for the 4-rollout baseline any model that opens threads would score near-full. If you want margin, the Hardness guide's §2b (stacking failure modes) suggests a second, independent trap, for example something that changes Vincent's row or the data row.

### FINAL VERDICT: NON-FAIL
Assessment version: py9-dual-precheck-v1
Assessed model: Fable 5.2 + GPT 6.2 Astra
Assessment mode: DUAL_PRECHECK_OBSERVED
Fable 5.2 score: null
GPT 6.2 Astra score: null
Score: null
Execution status: PARTIAL
Difficulty: unassigned
Gate decision: HOLD
Gate reason: INFRA_OR_TOOL_DEFECT
Trajectory cleanliness: TAINTED
Clock: 2022-05-25 16:35 UTC, S2 — May 25, 2022, 16:35 UTC (py9-s2)
Evaluator model: Claude Opus 5.5 (claude-opus-5-5), default effort
Next action: Re-run both Pre-checks (1x Fable 5.2 + 1x GPT 6.2 Astra, max effort) one after the other rather than at the same time, confirm Drive tools respond normally, and send /hardness again; if the Drive hang recurs, report it with /admin as a platform problem.
Evidence limits: Both runs TAINTED by the same shared Drive outage (19:54-20:07Z: gdrive_search 300 s hang, ~60 s hangs ending in empty 'Error executing tool' results, non-deterministic results for identical queries); no graded miss traced to it. Advisory observed scores on the untainted Slack/Sheets work: Fable 5.2 3, GPT 6.2 Astra 3. Exports omit the user prompt and effort level, and the Astra export omits the model name, so prompt match, Astra identity and max effort are inferred. Pre-check uses 1x Fable 5.2 + 1x GPT 6.2 Astra; final Hard gate requires 4 baseline rollouts (avg weighted reward <= 80%, pass@1 <= 26%).
