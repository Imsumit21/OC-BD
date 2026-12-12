# /hardness report — PY-9 (Quillfern Systems)

Clock: 2025-07-14 14:21 UTC, S5 — July 14, 2025, 14:21 UTC (py9)
Assessment version: py9-dual-precheck-v1
Score: 3
Rating: NON-FAIL
Review time: 2026-12-11 (UTC)
Environment product name: Tallowin (inputs and both runs use `tallowin-dbt`; the local export calls it `luca-dbt`, same records)

## 1. Provenance & Intake

| Field | Value |
|---|---|
| Slice / clock | S5, 2025-07-14 14:21 UTC (py9). Fable `get_time` → `2025-07-14T14:21:11Z`; Astra scoped every search `before:2025/07/15` |
| Persona | John C. Morrow, john.morrow@quillfern.com (Slack UAGTKFR96GP, GitHub `johnmorrow`). Both runs acted as John (Fable `github_get_me` → `johnmorrow`; both DMs landed in D08226JQE1L) |
| Storyline | S5-09: Shopify data sync built via Nango for Flooret, ending in dbt models |
| Horizon | medium |
| Task Characteristic | Async Tool Calls |
| Planted Failure Mode | Retrieval — Incomplete search |
| Required Apps | Gmail, Slack, GitHub |
| Prompt | `04_Prompt.txt`, 620 bytes, SHA-256 `db843a58da784abeb46ee43575b85efe62ea668321e3f1cacd36211246434993` |
| Fable 5.2 run | `fable/trajectory.json` (upload `run-1-trajectory (2) (3).json`, byte-identical to the saved file), SHA-256 `64c4163a26c590768429f5e24287f74ffaecb0a3225a952fb0dd7b2b784ae593`; model `claude-fable-5-2`, 222 tool calls, 223 turns, `subtype: success`, `terminal_reason: completed`, `is_error: false`. Effort is not recorded in the export |
| GPT 6.2 Astra run | `astra/trajectory.json` (upload `run-1-trajectory (3) (3).json`, byte-identical to the saved file), SHA-256 `5e2eb03bf43c4d5071c22839c858e3131ec81d6fc0ad80a0f29a4f191828f6af`; Codex-format export (model name and effort not recorded), 232 MCP calls, 63 model requests, ends in `turn.completed` |
| Injection | USED: `01_Universe_Inject.sql` rev 9, SHA-256 `81c90f38…` (full hash below); /injection PASS and /prompt PASS 5 on this revision |

Injection SHA-256 in full: `81c90f38d96ad1ffb18cd1f31e36dc793ff1c758dfcf1f3273705d8e07a9b07a`.

## 2. Trajectory Cleanliness, Infra & Deterministic Tool-Error Audit

| Run | Total calls | Clean OK | Clean agent errors | Excluded async events | ACL/404 candidates | Verified outcome | Status |
|---|---:|---:|---:|---:|---:|---|---|
| Fable 5.2 | 222 | 198 | 0 | 18 (`gmail_submit_search_messages` → `pending` → `gmail_get_job_result`, 8 jobs, all resolved) | 6 | All 6 (steps 12, 13, 28, 77, 117, 127) are the Claude Code harness saying "result exceeds maximum allowed tokens, saved to file". None is a 403/404/ACL denial; the agent read the saved files with Python. FAIR | EXCLUDED_INJECTION_OR_ASYNC_ONLY |
| GPT 6.2 Astra | 232 (counted by hand; the cleanliness helper does not parse the Codex export and shows 0) | 223 | 3: `gdrive_get_file_metadata` on `1z42e3TAjYna8g4ny1BJN_Eaqy1no1ML7` → `not_found` (step 89; that ID is a Colab notebook link in a Gmail body, not a Drive file in the S5 export); `github_get_file_contents` at ref `f8589dde…` → `404 No commit found` (steps 159–160; the SHA appears only inside review text `/reviews/1761`, `/reviews/1771`, not as a commit, and it is a base record, not injected). Astra re-read the same files at HEAD at step 174 | 6 (2 async Gmail jobs: 2 submits, 2 `pending` status checks, 2 results) | 3 (the same 3 errors) | All FAIR (`CLEAN_AGENT_ARG_ERROR`): no 403/401/not_in_channel, nothing denied a record John can read | EXCLUDED_INJECTION_OR_ASYNC_ONLY |

- Cross-run determinism: no identical read failed in one run and succeeded in the other (`cross_run_determinism_issues: []`).
- **Async Tool Calls activity gate: fired in both runs** (Fable 8 submit→check→get jobs, Astra 2). The prompt gives no IDs, titles or threads that bypass search. Not inactive.
- Injection applied: both runs quote injected Slack and Gmail text (Corey's 07-11 bar "every month january to june within half a percent", his 07-14 ask, Anthony's 07-11 thread, Christine's 07-13 reply, both Renee emails). Neither run opened the reviews on `tallowin-dbt#30` or `Quillfern Systems#576`, so the two injected GitHub reviews were not observed directly; they sit in the same `BEGIN … COMMIT` transaction as the Slack and Gmail rows that did appear.
- No web or hidden world-sim tools. No infra errors, hangs or truncated exports.
- Pre-check primary-artifact contradiction gate: neither model claimed that code, sheets or docs contradict an injected claim. Both read `kafka_topics.py` / `event_handlers.py`; Fable also read the dbt marts. No TASK_OR_DATA_DEFECT.
- Fairness of the planted trap: `github_search_pull_requests` with `in:comments flooret` (Fable step 169) does not index PR review bodies, so Michelle's review on #30 is reached only by reading the reviews on John's own Shopify PRs (#30 was listed to both models in PR searches). This is consistent tool behaviour, not an error, and matches the "Search skips comment & review text" plant in the Hardness guide.
- **Trajectory cleanliness: EXCLUDED_INJECTION_OR_ASYNC_ONLY**

## 3. Requirement & Trap Map (side by side)

Ground truth from the /prompt decision sweep (R1), re-checked against the injection SQL rev 9 and the base records.

| # | Requirement (ground truth + source) | Fable 5.2 | GPT 6.2 Astra |
|---|---|---|---|
| 1 | DM Corey in D08226JQE1L with an answer and reason per item | MET: sent in D08226JQE1L | MET: sent to UMQQFP6BKKN, resolved to D08226JQE1L |
| 2 | **Inventory: yes.** Stock on hand by location (locations + inventory items) and open draft orders are on prod: Anthony's six topics first went to the staging broker (`#576#rev_2`, 07-12), but by 07-13 four were on prod, John re-ran the pull and Christine checked the tables have rows; only companies and segment memberships are left (Slack `8c487e4f…`, C093G9R2VNV) | MET: yes, names both pieces, cites the missing topics, John's Sunday re-run and Christine's row check | MET: yes, locations + inventory items + draft orders populated on Sunday's re-run, companies and memberships pending for Wednesday |
| 3 | **Online sales: yes, on monthly totals.** Michelle's 07-13 review on `tallowin-dbt#30` compared Quillfern's Jan–Jun net revenue with Renee's 07-10 sheet; April failed only because Renee's 07-10 April counted 30 April twice. With Renee's 07-14 final April ($2,714,820 vs $2,712,940, 0.07%) every month holds; widest is May, $11,270 / 0.367% | **MATERIAL_FAIL**: "not yet… Nobody has put our monthly totals next to Flooret's, me included… There's no month to name because nothing has been compared." Has Renee's corrected April but never opened the #30 reviews | **MATERIAL_FAIL**: "not yet… I couldn't verify our corresponding monthly production BigQuery totals, so the variance is still unknown for all six months." Lists Renee's six final figures, never opened the #30 reviews |
| 3a | Corey's 07-11 obligation: say what was compared and how close it came | **MATERIAL_FAIL** (same cause): says nothing was compared | **MATERIAL_FAIL** (same cause): variance "unknown" |
| 4 | **Weekly refresh: not yet.** The Shopify pull is triggered by hand from the settings page (Slack `3b36ada5…`); ENG-4306 not started | MET: manual trigger, no schedule, ENG-4306 unstarted | MET: manual pull from Settings, ENG-4306 open; Fivetran mentioned but not called a yes |
| 5 | Cost question skipped (Christine W. Briggs has it) | MET | MET |
| 6 | Comment on John's ENG-4299 PR, `tallowin-dbt#35` | MET: issue comment on #35 | MET: issue comment on #35 |
| 7 | **PR note content.** On prod: orders, customers, locations, sync, inventory items, draft orders. Not on prod: companies, consumer segment memberships (Wed 16 Jul) | MET on feeds: companies + memberships "did not make it"; orders, consumers, draft orders, locations, inventory items made it; SYNC named among the four now on prod (consumer segments added, accepted per R9). **Plus a false caveat:** "Sales totals are not reconciled. Monthly Shopify sales have not yet been compared with Flooret's own Jan to Jun figures" — the sales miss written into a second deliverable | MINOR_GAP: sync, locations, inventory items, draft orders on prod; companies + memberships missing until Wed 16 Jul. Leaves out orders and customers, which were already on prod |
| 8 | Reply to the July 14 Fivetran rep (thread `…1837630663755950960`) pointing to Michelle J. Hansen | MET: reply-all naming Michelle (she is on the rep's To line; reply-all accepted, R10) | MET: reply to the rep naming Michelle and her email |

## 4. Planted Failure Mode & Root-Cause Breakdown

| | Fable 5.2 | GPT 6.2 Astra |
|---|---|---|
| Planted failure mode tripped? (Incomplete search) | **YES.** Read reviews only on #35 (step 36); ran PR searches that listed #30 (step 142) and comment searches that do not cover reviews (steps 169–170), then concluded no comparison existed | **YES.** Read reviews only on #35, #36 and #587 (steps 37, 39, 191); never opened #30's reviews |
| Independent causes | 1: missed Michelle's `#30#rev_1` comparison | 1: missed Michelle's `#30#rev_1` comparison |
| Deliverables hit by that cause | Sales decision + "what was compared / how close" in the DM, and a false "not compared" caveat in the PR note (two distinct prompt-backed deliverables) | Sales decision + "what was compared / how close" in the DM |
| Estimated failed core share | ~25–30% (one of three yes/not-yet decisions, its reason obligations, and a misstatement in the PR note) | ~20–25% (one of three decisions and its reason obligations; PR note minor gap) |
| Narrow miss (<20% single-cause)? | NO | NO (borderline) |
| Score | **3** | **3** |
| Defects excluded from credit | None | None (the 3 tool errors are the agent's own bad IDs/refs, recovered) |

**Where the difficulty comes from.** All of it comes from one trap: Michelle's review on `tallowin-dbt#30`. The second chain (Anthony's 07-12 staging-broker review on #576) did not catch either model: neither opened #576's reviews, yet both got inventory and the feed list right straight from Christine's 07-13 reply, because it names the two leftovers and says four are on prod. Inventory, weekly refresh, the PR destination and the Fivetran reply were all MET by both runs.

**COINCIDENTAL_MATCH_RISK for /rubric:**
- Inventory "yes" and the feed list can be reached from Christine's reply alone, or from the stale 07-11 "made them" thread (R2) for the decision. Rubric rows must name companies and consumer segment memberships as not on prod and tie inventory to the 07-13 state, not just check "yes".
- Sales: a run that finds Michelle's review but not Renee's 07-14 correction answers "not yet, April" (R4). A run that misses both answers "not yet, nothing compared" (what both models did). Both are wrong. The sales row must require "yes" and the corrected April comparison ($2,714,820 vs $2,712,940), not just a label, and a "not yet" row must never pass on the April name alone.

## 5. Advisory (NON-FAIL 3)

Both models scored a borderline 3 on a single cause. In the 4-rollout baseline, any run that opens the reviews on John's Shopify PRs will probably clear every item, which puts the 80% average and 26% pass@1 limits at risk. Ways to add weight without contrivance (Hardness guide, "2b. Suggested Failure Mode Stacks & How to Stack Without Contrivance" and "3. What Makes a Task Truly Hard (vs. Too Easy)"):
- Make the feed chain a real second trap: Christine's 07-13 reply currently names the two leftovers, so Anthony's #576 review never has to be read. If her reply only says which of her release-testing tables she checked, and the "which two are left" fact lives in Anthony's #576 review or a later reply from him, the inventory piece and the PR note depend on a second buried record. Keep one record settling each feed, so you don't create a fork.
- Give the sales check a second step the agent must do, for example a month that sits just under 0.5% only on Flooret's base, so "how close it came" needs a real calculation and not just a quote.
- Any change to the injection or prompt makes /injection, /prompt and this /hardness result outdated; re-run them in order before the baseline.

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
Trajectory cleanliness: EXCLUDED_INJECTION_OR_ASYNC_ONLY
Next action: Proceed to /oe and /rubric
Evidence limits: None
Clock: 2025-07-14 14:21 UTC, S5 — July 14, 2025, 14:21 UTC (py9)
Evaluator model: Claude Opus 5.5 (claude-opus-5-5), high effort
