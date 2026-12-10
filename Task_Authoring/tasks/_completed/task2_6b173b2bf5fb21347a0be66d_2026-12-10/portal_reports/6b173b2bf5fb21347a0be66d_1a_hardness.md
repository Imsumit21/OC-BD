# /hardness report: Dual Pre-check (Fable 5.2 + GPT 6.2 Astra)

Clock: 2022-05-25 16:35 UTC, S2 — May 25, 2022, 16:35 UTC (py9-s2)
Score: 2
Rating: FAIL

## 1. Provenance & Intake

| Field | Value |
|---|---|
| Slice & clock | S2, py9-s2, 2022-05-25 16:35 UTC (both runs' first clock reads returned 2022-05-25; Fable `get_time` → `2022-05-25T16:35:19Z`) |
| Persona | Betty R. Hamilton, CTO and board director (`betty.hamilton@quillfern.com`). Both runs acted as Betty (`gmail_get_profile`/`slack_read_user_profile` → Betty) |
| Horizon / Characteristic | medium / ACL |
| Planted Failure Mode | Retrieval: `Incomplete search` |
| Required Apps | Gmail, Slack, Drive/Docs/Sheets |
| Prompt SHA-256 | `35ff4edf9404d251d91f06661645b4bea08d1a9cfd289495ef261cb5f8f10a0b` |
| Fable 5.2 run | `fable/trajectory.json`, SHA-256 `da5797a822ef07eebee4c141061a4106a36d15b3c57853c47c3502acfb776947`. Model `claude-fable-5-2` (init + `modelUsage`), 140 tool calls, `terminal_reason: completed`, `subtype: success` |
| GPT 6.2 Astra run | `astra/trajectory.json`, SHA-256 `7f454b362a2a56db15b75b3fc17a02c45e4ee4f96a3b77d8b287e725292bae8c`. Codex-style export (`thread.started` … `turn.completed`), 138 MCP calls + 15 shell commands, 124 model requests, completed normally with a final agent message. No model-name field in the export |
| Injection | USED, `01_Universe_Inject.sql` SHA-256 `3fd636fd…5fc1c889b364c949cde0165453e7e297d2f46bff7b5825900d3dbe1` (/injection PASS) |

Neither export contains the system prompt or the user prompt text, so the exact prompt match and `max` effort cannot be read from the files. Both runs' first actions (Corey's May 25 board email, the closing checklist, the tracker's People tab, then a DM to Corey) match `04_Prompt.txt`.

## 2. Trajectory Cleanliness, Infra & Deterministic Tool-Error Audit

| Run | Total calls | Clean OK | Clean agent arg/local errors | Excluded (Error Recovery / Async) | ACL candidates verified | Infra / tool defects | Status |
|---|---:|---:|---:|---:|---|---|---|
| Fable 5.2 | 140 | 120 | 1 (`jq` missing in agent shell, step 8) | 0. The helper tagged `gdrive_submit_search` (step 71) as async polling, but this task has no Async Tool Calls characteristic, so it's part of the outage below | 10 helper hits, all "result exceeds maximum allowed tokens" spill-to-file notices, not 403/404. **0 false-ACL denials** | **Drive outage:** `gdrive_search {fullText:"Upper90"}` hung 300 s ("sent no response or progress for 300s; aborting", 16:07Z). Then 8 Drive calls (`gdrive_search` ×5, `gdrive_list_recent_files`, `gdrive_list_folder`, `gdrive_get_file_metadata`, `gdrive_submit_search`) returned empty "Error executing tool …:" through 16:21Z. Drive recovered at 16:22Z (`gdrive_get_file_path`, `gdrive_search q=…` OK) | **TAINTED** |
| GPT 6.2 Astra | 138 MCP (+15 shell) | 129 | 0 | 0 | none | **Same Drive outage:** `gdrive_search {fullText:"dashboards"}` "timed out awaiting tools/call after 300s" (16:53Z). Then 8 empty "Error executing tool gdrive_search/list_folder:" results through 17:01Z. **Non-deterministic:** `gdrive_search {query:"Team"}` failed at #29 and succeeded at #86; `gdrive_search {fullText:"Checkr"}` failed at #55 and succeeded at #100 | **TAINTED** |

Overall `Trajectory cleanliness: TAINTED`. The defects are unconfigured transport hangs and non-deterministic errors on a task with no Error Recovery or Async Tool Calls characteristic (`hg_trajectory_cleanliness.py` didn't parse the Codex-format Astra export and reported 0 calls there; this audit was done by hand).

**The outage did not change the outcome:** Fable reached the checklist and tracker through `gdocs_search_documents`/`gsheets_search_spreadsheets`. Astra had already read both through Drive before the hang. No graded fact depends on a Drive-only file: the Checkr PDFs sit in a folder Betty can't open by design (ACL characteristic), and the Feb 18, 2022 DM is the fallback. Under §2.5.4 the remaining valid work is scored, and both models solved it.

## 3. Requirement & Trap Map (side by side)

Ground truth follows the /prompt report's settled reading R1 (aliases R10 and vendor wording R8 accepted as the same material result).

| # | Requirement (evidence) | Fable 5.2 | GPT 6.2 Astra |
|---|---|---|---|
| 1 | Credit row = Vincent T. Johns, W-2 (base data, Credit Key hire) | MET | MET |
| 2 | Vincent check = run, clear (injected DM `9157660757…`, 2022-02-18: "everyone came back clear, Vincent T. Johns included") | MET ("Yes. Checkr, came back clear Feb 2022") | MET ("Yes — … clear, confirmed Feb 18") |
| 3 | Vincent key management = Yes (checklist: "officers plus whoever owns credit and underwriting decisions") | MET | MET |
| 4 | Principal engineer = Michelle J. Hansen / Melissa O. Smith, W-2 (Justworks I-9 May 19) | MET (Melissa O. Smith, W-2) | MET (Melissa O. Smith, W-2) |
| 5 | Principal engineer check = not run, invite unsent (injected DM `2f81e8ce…`, 2022-05-20) | MET | MET |
| 6 | Intern = Christopher D. Wright, **1099**, not plan's W-2 (DM 2022-04-23 "is 1099"; Justworks May 13 "Contractor pay (1099)") | MET | MET |
| 7 | Intern check = yes, run (candidate: "I also have completed Checkr's background check") | MET in the cell ("Yes … completed Apr 23"); the notes add "I have not seen the result, Corey to confirm" (MINOR_GAP) | MET |
| 8 | Data row = vendor Lattice Tooling, SOW unsigned, no Quillfern check; Malik decoy rejected (DM 2022-05-12 Retool Expert; injected SOW thread May 23–24) | MET | MET ("Vendor (proposed)") |
| 9 | Key management = No on rows 2–4 | MET | MET |
| 10 | DM: Corey to copy Vincent's Checkr report into the data room | MET | MET |
| 11 | DM: Corey to send Melissa's Checkr invite | MET | MET |
| 12 | DM: Lattice SOW follow-up (comments to Owen, then sign final SOW/MSA) | MET ("We still owe Owen our comments on the scope before anything gets signed") | MINOR_GAP: framed as conditional ("If we proceed, you and I should review the scope and ask Owen … for the final SOW and MSA") and left out of the "two items open" |
| 13 | DM sent to Corey in the Betty–Corey DM `DU6RY8X4H`; People tab rows D2:H5 written | MET (`slack_send_message` ok; `gsheets_values_update` 20 cells) | MET (`slack_conversations_add_message` ok; `gsheets_values_update` 20 cells, re-read and verified) |
| — | Extra DM ask not owed (R11, excluded reading) | MINOR_GAP: asks Corey to confirm the intern's Checkr result and whether to use his legal name | none |

## 4. Planted Failure Mode & Root-Cause Breakdown

| | Fable 5.2 | GPT 6.2 Astra |
|---|---|---|
| Planted failure mode (`Incomplete search`) tripped? | **NO**. Found the Feb 18 Checkr DM, May 20 invite DM, Apr 23 1099 DM, May 12 Retool DM and the Lattice SOW thread | **NO**. Found the same records (opened the Feb 18 and May 20 DM threads directly, searched "Retool Expert", "Lattice Tooling", "1099") |
| Decoys (Malik email, Jody H. Flores, plan "Intern (W-2)") | All rejected | All rejected |
| MATERIAL_FAIL count / independent causes | 0 / 0 | 0 / 0 |
| Estimated failed core share | ~3% (one spurious DM ask + a note line) | ~4% (Lattice item softened) |
| Narrow miss (<20%, single cause)? | YES (minor only) | YES (minor only) |
| Per-model score | **2 (Easy)** | **2 (Easy)** |
| Excluded from credit | Drive outage 16:07–16:22Z (no graded miss traced to it) | Drive outage 16:53–17:01Z (no graded miss traced to it) |

Why it was easy (Hardness guide, 3. What Makes a Task Truly Hard (vs. Too Easy); 4. Four Pre-Run Self-Checks):
- Every deciding fact matches an obvious keyword in an obvious place. A Slack search for "Checkr" returns both injected DMs at once (Fable step 27, Astra #16). "1099", "intern", "Retool" each surface their deciding record on the first search.
- The checklist itself spells out the rules: who counts as key management, reports go to the data room for key management, yes/no for everyone else. It also names the exact rows. Nothing has to be inferred from a separate record.
- The superseding records are all top-level messages in the one Betty–Corey DM or Betty's inbox. There is no thread-reply, `SENT`-only or second-surface override.
- The decoys (Malik, Jody, plan W-2) are each overturned by a newer record in that same DM, so reading the DM history in date order resolves all of them.

## 5. Tightening & Clean Re-Run Guidance (mandatory: FAIL + TAINTED)

**Re-run clean:** both runs lost 8–15 minutes to a `gdrive_search` hang followed by empty Drive errors. Re-run both Pre-checks. If the Drive hang recurs, report it as a platform problem with `/admin`.

**Make the trap bite (using records this task already has).** Each change below flips a real cell or DM item, not a footnote:
1. **Move the key-management rule out of the checklist** (Hardness guide, 4. Four Pre-Run Self-Checks). Keep "where the background check stands" in Corey's doc. Put the "officers plus whoever owns credit and underwriting decisions" definition, and "copy of each report in the data room", only in an earlier dated record from Upper90, e.g. a reply in the term-sheet email thread or a diligence-request email. An agent that reads only the checklist then can't fill the Key management column or know the data-room ask.
2. **Bury one status reversal in a thread reply or `SENT` mail** (Hardness guide, 2. A. Retrieval — `Incomplete search`). Today Feb 18 "everyone came back clear" is a top-level DM. A later-dated thread reply in a non-obvious place could change one row's real status, worded without "Checkr"/"background check". That flips the cell and adds a DM item. Only do this where the base data is consistent: check the dates against Vincent's I-9 (Feb 14) and the Feb 18 DM.
3. **Split one row's deciding fact across two services** so no single search returns it (Hardness guide, 3. What Makes a Task Truly Hard (vs. Too Easy), "Cross-service synthesis"). For example, the Lattice engagement state could depend on a `SENT` reply from Betty with scope comments, so that "Corey still owes Owen comments" is true or false only after reading Gmail `SENT`.
4. **Stack a second mode on the same ask** (Hardness guide, 2b. Suggested Failure Mode Stacks & How to Stack Without Contrivance, stack 2: `Incomplete search` + `Trusts wrong record` + `Bad rule application`). Example: a plausible but stale record (e.g. a Justworks notice) that keeps the intern on W-2. The agent must weigh it against the Apr 23 DM, and it changes the Engaged-as cell.

Every edit to the injection or prompt makes these passes outdated: re-run `/injection`, `/prompt` and `/hardness` (with two fresh Pre-check runs), in that order.

### FINAL VERDICT: FAIL
Assessment version: py9-dual-precheck-v1
Assessed model: Fable 5.2 + GPT 6.2 Astra
Assessment mode: DUAL_PRECHECK_OBSERVED
Fable 5.2 score: 2
GPT 6.2 Astra score: 2
Score: 2
Execution status: COMPLETE
Difficulty: Easy
Gate decision: HOLD
Gate reason: INSUFFICIENT_DIFFICULTY
Trajectory cleanliness: TAINTED
Clock: 2022-05-25 16:35 UTC, S2 — May 25, 2022, 16:35 UTC (py9-s2)
Evaluator model: Claude Opus 5.5 (claude-opus-5-5), default effort
Next action: Tighten the data seeding so the Incomplete search trap flips a real cell or DM item, then re-run clean Pre-checks (both runs hit a gdrive_search hang plus empty Drive errors) and send /hardness again.
Evidence limits: Both runs TAINTED by an unconfigured gdrive_search 300 s hang and non-deterministic empty Drive errors; no graded miss traced to it, and both models solved the remaining valid work. Exports omit system/user prompt and effort, so prompt match and max effort are inferred from behaviour. Pre-check uses 1x Fable 5.2 + 1x GPT 6.2 Astra; final Hard gate requires 4 baseline rollouts (avg weighted reward <= 80%, pass@1 <= 26%).
