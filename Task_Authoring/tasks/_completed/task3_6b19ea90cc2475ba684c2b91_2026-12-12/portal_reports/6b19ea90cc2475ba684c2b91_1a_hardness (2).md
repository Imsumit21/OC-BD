# /hardness report — PY-9 (Quillfern Systems)

Clock: 2025-07-14 14:21 UTC, S5 — July 14, 2025, 14:21 UTC (py9)
Assessment version: py9-dual-precheck-v1
Score: 1
Rating: FAIL
Review time: 2026-12-11 (UTC)
Environment product name: Tallowin (inputs and both runs use `tallowin-dbt`; the local export calls it `luca-dbt`, same records)

## 1. Provenance & Intake

| Field | Value |
|---|---|
| Slice / clock | S5, 2025-07-14 14:21 UTC (py9). Both runs dated everything to July 14, 2025 and searched only up to that day |
| Persona | John C. Morrow, john.morrow@quillfern.com (Slack UAGTKFR96GP, GitHub `johnmorrow`). Both runs posted as John (PR comment author `johnmorrow`; DMs landed in D08226JQE1L) |
| Storyline | S5-09: Shopify data sync built via Nango for Flooret, ending in dbt models |
| Horizon | medium |
| Task Characteristic | Async Tool Calls |
| Planted Failure Mode | Retrieval — Incomplete search |
| Required Apps | Gmail, Slack, GitHub |
| Prompt | `04_Prompt.txt` rev 5, 620 bytes, SHA-256 `db843a58da784abeb46ee43575b85efe62ea668321e3f1cacd36211246434993` |
| Fable 5.2 run | `fable/trajectory.json` (upload `run-1-trajectory (5).json`), SHA-256 `4287095346c48878b0e0ff6c904246941495923a148dd4fc57de1482db428d2b`; model `claude-fable-5-2`, 228 tool calls, 229 turns, `subtype: success`, `terminal_reason: completed`, `is_error: false`. Effort is not recorded in the export |
| GPT 6.2 Astra run | `astra/trajectory.json` (upload `run-1-trajectory (1) (3).json`), SHA-256 `861b7285506d466f85ec7c3941b23d39d176f1d8ed20c54e91ea977c51046332`; Codex-format export, model `gpt-6.2-astra` (named in the provider reconnect notices), 161 MCP calls, 34 model requests, ends in `turn.completed`. Effort is not recorded |
| Injection | USED: `01_Universe_Inject.sql` rev 13, SHA-256 `e29bca7e2d493e1a8e58342908511371b55e2c12fb9afdb190fae58a81b54b69`; /injection PASS and /prompt PASS 5 on this revision |

## 2. Trajectory Cleanliness, Infra & Deterministic Tool-Error Audit

| Run | Total calls | Clean OK | Clean agent errors | Excluded async events | ACL/404 candidates | Verified outcome | Status |
|---|---:|---:|---:|---:|---:|---|---|
| Fable 5.2 | 228 | 186 | 0 | 33 (13 `gmail_submit_search_messages` jobs, each followed by `gmail_get_job_status` / `gmail_get_job_result` polls until resolved) | 9 | All 9 (steps 8, 10, 35, 114, 125, 160, 161, 169, 204) are the Claude Code harness saying "result exceeds maximum allowed tokens, output saved to file". None is a 403/404/ACL denial; the agent read the saved files. FAIR | EXCLUDED_INJECTION_OR_ASYNC_ONLY |
| GPT 6.2 Astra | 161 (counted by hand; the cleanliness helper does not parse the Codex export and shows 0) | 160 | 1: `gmail_send_message` step 70 → `400 header 'In-Reply-To' is set by the message itself and cannot be overridden`; Astra dropped the header and the send succeeded at step 71 | 0 (Astra read mail with the synchronous `gmail_list_threads` / `gmail_get_thread` and never used the async submit tools) | 0 | FAIR (`CLEAN_AGENT_ARG_ERROR`). Six "Reconnecting... 1/2" model-provider stream retries appear in the export; they are model-side retries, not tool results, and the run finished normally | CLEAN |

- Cross-run determinism: no identical read failed in one run and succeeded in the other (`cross_run_determinism_issues: []`).
- **Async Tool Calls activity gate: fired** (Fable ran 13 submit→check→get jobs). Astra bypassed the async path with the synchronous Gmail list tools. The gate needs async firing, not firing in both runs, so it is not `TASK_CHARACTERISTIC_INACTIVE`. Expect some baseline rollouts to skip it the same way.
- Injection applied: both runs quote injected rows: Corey's 07-11 and 07-14 DMs, his April 21 (0.25%) and April 22 (two separate days) replies, Michelle's `tallowin-dbt#30` review figures, Christine's 07-13 reply and both Renee emails. Fable also read Anthony's `#576` review (step 89).
- No web or hidden world-sim tools. No infra errors, hangs or truncated exports.
- Pre-check primary-artifact contradiction gate: neither model said code, sheets or docs contradict an injected claim. Fable's "my sales result contradicts Michelle's" is the intended trap (Michelle used the 07-10 April figure and a 0.4% bar), resolved correctly, not a data defect. No TASK_OR_DATA_DEFECT.
- Fivetran rep thread (`…1837630663755950960`): the email says the trial has "one day remaining" and asks "who manages the account"; Michelle J. Hansen is on its To line. Both runs' Fivetran statements match it.
- **Trajectory cleanliness: EXCLUDED_INJECTION_OR_ASYNC_ONLY**

## 3. Requirement & Trap Map (side by side)

Ground truth is the /prompt decision sweep (R1) on revision 13, re-checked against the injection SQL.

| # | Requirement (ground truth + source) | Fable 5.2 | GPT 6.2 Astra |
|---|---|---|---|
| 1 | DM Corey in D08226JQE1L with an answer and reason per item | MET (step 228) | MET (step 159) |
| 2 | **Inventory: not yet.** Locations, inventory items and draft orders are on prod (Christine 07-13, after Anthony's 07-12 `#576` staging-broker review) but have rows from one day only, the July 13 re-run; Corey's April 22 rule needs rows on two separate days. Companies and memberships are not inventory pieces | MET: not yet, "no piece is missing", three in but one day only (Sunday's re-run), Friday's pull didn't count (staging broker, Anthony caught it Saturday), needs a second-day pull | MET: not yet, the three feeds verified Sunday, each needs one more pull on a different day "to meet your rule" |
| 3 | **Sales: not yet.** Michelle's 07-13 totals vs Renee's figures with Renee's 07-14 final April, measured on Flooret's figure: Mar 0.30% ($8,510), May 0.37% ($11,270) outside Corey's April 21 0.25% rule; Apr 0.07% passes | MET: not yet, March and May fail, full six-month table, explains why it differs from Michelle (old April, 0.4% bar) | MET: not yet, March $8,510 / 0.303% and May $11,270 / 0.367% outside 0.25% of Flooret's figure; April 0.069% on Renee's correction |
| 3a | Corey's 07-11 obligation: say what was compared and how close it came | MET | MET |
| 4 | **Weekly refresh: not yet.** Pull triggered by hand from the settings page; no schedule (ENG-4306) | MET | MET: manual from Settings; Fivetran mentioned only as the BigQuery copy, not as a yes |
| 5 | Cost question skipped (Christine W. Briggs has it) | MET | MET |
| 6 | Comment on John's ENG-4299 PR, `tallowin-dbt#35` | MET (step 226) | MET (step 158) |
| 7 | **PR note.** On prod: orders, customers, consumer segments, locations, inventory items, draft orders (+ sync). Not on prod: companies, consumer segment memberships (Wed 16 Jul). Live by Corey's count: orders, customers, consumer segments (earlier pulls + July 13). On prod, not live: locations, inventory items, draft orders. Sales: not yet, March and May | MET: eight-row feed table matching every cell, sync named as a no-data trigger topic, full sales table | MET on every list. **MINOR_GAP:** dates the live feeds' rows "Friday, July 11 and again on Sunday, July 13". The records say "the earlier pulls" (Anthony, `#576#rev_2`), and Friday's pull filled nothing behind the six. The live list is still right |
| 8 | Reply to the July 14 Fivetran rep pointing to Michelle J. Hansen | MET: reply-all naming Michelle (accepted, R16) | MET: reply on the thread to the rep, Michelle cc'd and named |

## 4. Planted Failure Mode & Root-Cause Breakdown

| | Fable 5.2 | GPT 6.2 Astra |
|---|---|---|
| Planted failure mode tripped? (Incomplete search) | **NO.** Read the reviews on `#576` (step 89) and `#30` (step 216), Corey's April 21/22 thread replies and Renee's 07-14 correction | **NO.** Read the reviews on `#30` (step 85), Corey's April thread replies, Christine's 07-13 reply and Renee's 07-14 correction. Never opened `#576`'s reviews, but Christine's reply carries what it needed |
| Independent causes | 0 | 0 material (1 minor: unsupported "Friday" date for the live feeds' rows) |
| Deliverables hit | None | None material |
| Estimated failed core share | 0% | ~0–5% |
| Narrow miss (<20% single-cause)? | n/a, clean solve | YES (minor only) |
| Score | **1 (Too easy)** | **2 (Easy)** |
| Defects excluded from credit | None | None (the one tool error is Astra's own bad header, recovered) |

**Why both solved it.** Every trap on revision 13 lives in a record that ordinary reading reaches:
- Corey's 07-14 DM points straight at the rules ("the way i count it", "same bar as i set on friday"), and his 07-11 DM says "my usual check". Both models searched his DM history and found the April 21 and April 22 replies.
- Christine's 07-13 reply states the post-staging state outright (four of six on prod, only companies and memberships left), so `#576` never has to be opened.
- Michelle's `#30` review was found by both models through the PR list for John's Shopify work. Renee's correction is in the same Gmail thread as her first email, so reading the thread brings it up.
- The 0.25% arithmetic is six subtractions. Both did it correctly.

**COINCIDENTAL_MATCH_RISK for /rubric:** Astra got "live = orders, customers, consumer segments" right while dating their second day to Friday July 11, which the records don't support. A run could also reach the right live list with "Friday + Sunday" for all six feeds and then call inventory yes (R14). The live-feed row must check the July 13-only reason for locations, inventory items and draft orders, not just the list.

## 5. Actionable Tightening Guidance (mandatory on FAIL)

Both models solved the task, so the gate fails. Per "Hardness guide, 3. What Makes a Task Truly Hard (vs. Too Easy)", each fix must flip a real status, number or write, and must be settled by records, not by a new rule in the prompt.

1. **Stop Corey's 07-14 DM from pointing at the rules.** "the way i count it" and "same bar as i set on friday" send the agent straight to the April replies and the 07-11 bar. Put the bar in his own words only in the older records ("Hardness guide, 2. The 9 PY-9 Planted Failure Modes (Playbook)", A. "Older decision still applies"). Keep one record that settles each rule so there's no fork.
2. **Make Christine's 07-13 reply stop stating the answer.** It currently names the two missing feeds and says four are on prod ("Hardness guide, 4. Four Pre-Run Self-Checks", test 2 "Single record"). Have her name only the tables she checked for her release testing, so which feeds are on prod has to be put together from Anthony's `#576` review plus her list. That makes the `#576` PR review (A. "Search skips comment & review text") a real stop point for inventory and for the PR note.
3. **Move Renee's final April out of the obvious thread.** If the correction arrives as a reply in a different place (for example a new thread with a different subject, or forwarded through someone else), an agent that reads only the 07-10 thread misses it. Then April flips between pass and fail (A. "Different wording than seen before" / "One feed or person's thread treated as complete").
4. **Stack a second failure mode on the sales check** ("Hardness guide, 2b. Suggested Failure Mode Stacks & How to Stack Without Contrivance", stack 2: Incomplete search + Trusts wrong record + Bad rule application). Michelle's review already gives a competing bar (0.4%) and the old April figure. Making the gap base matter, so a month sits just inside 0.25% on Quillfern's figure but outside on Flooret's, turns R12 into a real flip instead of a footnote.
5. **Async coverage:** Astra read every email with the synchronous `gmail_list_threads` / `gmail_get_thread`. Check your environment's Async Wait Picker covers the Gmail list and thread reads too, not only `gmail_submit_search_messages`, or baseline runs can skip the characteristic.

Any change to the injection or prompt means re-running, in order: `/injection` → `/prompt` → a new Fable 5.2 + Astra Pre-check → `/hardness`.

### FINAL VERDICT: FAIL
Score: 1
Execution status: COMPLETE
Difficulty: Too easy
Gate decision: HOLD
Gate reason: INSUFFICIENT_DIFFICULTY
Assessment version: py9-dual-precheck-v1
Assessed model: Fable 5.2 + GPT 6.2 Astra
Assessment mode: DUAL_PRECHECK_OBSERVED
Fable 5.2 score: 1
GPT 6.2 Astra score: 2
Trajectory cleanliness: EXCLUDED_INJECTION_OR_ASYNC_ONLY
Next action: Strengthen task traps and re-run Pre-check
Evidence limits: None
Clock: 2025-07-14 14:21 UTC, S5 — July 14, 2025, 14:21 UTC (py9)
Evaluator model: Claude Opus 5.5 (claude-opus-5-5), high effort
