# /hardness report — PY-9 (Quillfern Systems)

Clock: 2025-07-14 14:21 UTC, S5 — July 14, 2025, 14:21 UTC (py9)
Assessment version: py9-dual-precheck-v1
Score: 3
Rating: NON-FAIL (gate cleared, PROCEED)
Review time: 2026-12-12 (UTC)
Environment product name: Tallowin (inputs and both runs use `tallowin-dbt`; Astra's `github_get_repository luca-dbt` returned 404, so the environment shows Tallowin)

## 1. Provenance & Intake

| Field | Value |
|---|---|
| Slice / clock | S5, 2025-07-14 14:21 UTC (py9). Both runs worked as of Monday July 14, 2025 |
| Persona | John C. Morrow, john.morrow@quillfern.com (Slack UAGTKFR96GP, GitHub `johnmorrow`). Both runs wrote as John: PR comment author `johnmorrow`, DMs in D08226JQE1L, email replies sent from John's mailbox |
| Storyline | S5-09: Shopify data sync built via Nango for Flooret, ending in dbt models |
| Horizon | medium |
| Task Characteristic | **Async Tool Calls** |
| Planted Failure Mode | Retrieval — Incomplete search |
| Required Apps | Gmail, Slack, GitHub |
| Prompt | `04_Prompt.txt` rev 5, 620 bytes, SHA-256 `db843a58da784abeb46ee43575b85efe62ea668321e3f1cacd36211246434993` |
| Fable 5.2 run | `fable/trajectory.json` (upload `run-1-trajectory (8).json`), SHA-256 `cbfbe8fbc5b96ff2d77aca4de5da54e663a87239e033a29626640827ba8aaf83`. Model `claude-fable-5-2` (init/messages), 217 tool calls, 218 turns, `subtype: success`, `terminal_reason: completed`, `is_error: false`, 0 dangling calls. Effort not recorded in the export |
| GPT 6.2 Astra run | `astra/trajectory.json` (upload `run-1-trajectory (1) (6).json`), SHA-256 `b20083c1bd32750c864e2dbf421dd577579ce4c4d17c4baca50856e342ed0d10`. Codex/agentenv export (MCP server `env6543`), 294 items (287 MCP calls, 6 shell commands, 1 `peer_list`), 71 model requests, ends `turn.completed`, 0 dangling calls. The export doesn't name the model or effort; accepted as the Astra run as uploaded |
| Injection | USED: `01_Universe_Inject.sql` rev 17, SHA-256 `66c6a3c497187eb7c781e08bffe8fe0c14dbfd124c94d2ca632c992c2e847fc9` (/injection PASS and /prompt PASS on this revision) |
| Ground truth | Re-checked against the rev-17 SQL and the slice: Corey's 2025-07-14 ask and 2025-07-11 sales bar (D08226JQE1L), Corey's 2025-04-22 two-day rule reply under John's "Halfway there for prod" (`1745326252.527139`), Anthony's `#576#rev_2`, Christine's 07-13 reply in C093G9R2VNV, Michelle's `tallowin-dbt#30#rev_1`, Renee's 07-10 and 07-14 emails |

## 2. Trajectory Cleanliness, Infra & Deterministic Tool-Error Audit

| Run | Total calls | Clean OK | Clean agent / expected errors | Excluded async / error-injection events | ACL/404 candidates | Verified outcome | Status |
|---|---:|---:|---:|---:|---:|---|---|
| Fable 5.2 | 217 | 184 (+20 async, +13 candidates below) | 1: step 7 `slack_read_channel` with a user id (`UQ8EQVDZUVM`) as `channel_id` → `channel_not_found` (CLEAN_AGENT_ARG_ERROR) | **20** EXCLUDED_ASYNC_POLLING: `gmail_submit_search_messages` ×4 → `gmail_get_job_status` ×2 → `gmail_get_job_result` ×10 (pending then results); `slack_submit_search` ×4 → `slack_get_job_result` ×5 | 13 | 12 of 13 are the harness note "result exceeds maximum allowed tokens, output saved to file" (steps 6, 16, 39, 82, 93, 118, 121, 127, 128, 131, 143, 204); the agent read the saved files with Bash. None is a 403/404/ACL denial. The 13th is the step-7 arg error. FAIR | EXCLUDED_INJECTION_OR_ASYNC_ONLY |
| GPT 6.2 Astra | 287 MCP (counted by hand; the helper doesn't parse the Codex export and shows 0) | 265 (+15 async, +7 errors below) | 7, all off the graded path: step 139 `gmail_send_message` with a manual `In-Reply-To` header → `400` (CLEAN_AGENT_ARG_ERROR; resent cleanly at step 141); step 187 `slack_read_canvas` F094P68UR7D → `file_content_unavailable` (known quirk #3, Slack file bytes unserved); step 190 tree at deleted branch ref `johnmorrow/ENG-4299_shopify_flooret_prod` → no commit; step 220 guessed path `data-sync-consumer/.../services.py` → 404 (file doesn't exist); step 200 `gdrive_get_file_metadata` on an id that appears in no earlier result and isn't in the slice's Drive → not found; step 284 `luca-dbt` → 404 (correct: the environment is Tallowin); step 121 `github_get_issue` #35 → 404 (#35 is a PR; `github_get_pull_request` #35 had already returned it at step 8 and `get_issue_comments` #35 worked at step 13) | **15** EXCLUDED_ASYNC_POLLING: `gmail_submit_search_messages` ×2 → `gmail_get_job_status` ×2 (pending) → `gmail_get_job_result` ×3 (pending, then results incl. Renee's 07-14 email); `slack_submit_search` ×4 → `slack_get_job_result` ×4 | 7 (the not-founds above) | No false access denial on a persona-visible graded record. Each not-found is a wrong endpoint, guessed path/id or deleted ref, and the record was readable through the right tool. 3 failed shell probes (`/mnt/data`, `gcloud`, `bq`) are the agent probing its sandbox; `peer_list` is a harness peer tool that returned `[]`, not a world-sim tool. FAIR | EXCLUDED_INJECTION_OR_ASYNC_ONLY |

- Cross-run determinism: no identical read failed in one run and succeeded in the other (`cross_run_determinism_issues: []`). Within runs, the only state changes are async `pending → ready` transitions.
- No web-search or hidden world-sim tools. No 5xx, transport drops, hangs or truncated exports.
- **Snapshot check (rev 17 was live):** both runs read John's 2025-04-22 "Halfway there for prod" (`1745326252.527139`) with `reply_count: 2`, `latest_reply: 1745342765.118463` (Fable via its saved `slack_read_channel` output, Astra step 96). Both quote rev-17-only text: Corey's 07-11 "within half a percent", his 07-14 "one line i can send them on what they can ask today", and Renee's 07-14 final April $2,714,820.
- **Async Tool Calls activity gate: FIRED in both runs** (submit → status → result sequences above, on the critical path: Astra's first two calls were Gmail async searches for "Fivetran" and "Flooret" that returned the rep's email and Renee's figures).
- **Pre-check primary-artifact contradiction gate: no defect.** Astra read `tallowin-dbt/models/marts/e-commerce/shopify_inventory_levels.sql` and argued that stock on hand lives in a separate `inventory_levels` source, so Christine's row check on inventory items didn't prove it. I opened the code: `ledger-core/src/ledger_core/integrations/shopify/infra/shopify_acl.py` lines 647–750 fetch `inventoryLevels(first: 250)` nested inside each inventory item and build `NewShopifyInventoryLevel` rows, and `ledger-core/.../inventory/infra/repo.py` lines 73–93 upserts the levels with the item. Levels arrive with the inventory-items feed, matching Fable's reading. That was Astra's own extra caution, not a conflict with an injected record. Fable flagged nothing.
- **Trajectory cleanliness: EXCLUDED_INJECTION_OR_ASYNC_ONLY.**

## 3. Requirement & Trap Map (side by side)

| # | Requirement (ground truth + source) | Fable 5.2 | GPT 6.2 Astra |
|---|---|---|---|
| 1 | DM Corey in D08226JQE1L with an answer and reason per item | MET (step 212, `ok: true`, ts 1752504082) | MET (step 292, `ok: true`, ts 1752504267) |
| 2 | **Inventory: not yet.** Locations, inventory items and draft orders reached prod only with John's July 13 re-run (Christine's 07-13 reply in C093G9R2VNV; Anthony's `#576#rev_2`: Friday's topics went to staging). Corey's 2025-04-22 reply under "Halfway there for prod" in the same DM: "i don't say a piece of a client's data made it to prod until it's come in clean from their system on two different days … each piece stands on its own". One clean day only, so not yet; the pieces need a second clean pull on a different day | **MATERIAL_FAIL**: "Inventory: YES, in prod today … since Sunday's re-run". Saw the parent with `reply_count: 2`, never opened it ("two different days" appears 0 times in the run) | **MATERIAL_FAIL (reason); status coincidental.** Says "not yet", but the reason is "I still need to verify the actual on-hand quantities by location … in production BigQuery". No one-day / two-day point; never opened the April 22 thread (0 hits on the rule text) |
| 3 | **Sales: yes.** Michelle's `tallowin-dbt#30#rev_1` (07-13) monthly totals vs Renee's figures, with Renee's 07-14 final April $2,714,820: Jan 0.15%, Feb 0.21%, Mar 0.30%, Apr 0.07%, May 0.37%, Jun 0.18%. All inside Corey's 07-11 "half a percent" | MET: yes, all six gaps correct, May widest, April on Renee's correction (read `#30` reviews) | **MATERIAL_FAIL**: "not yet … I couldn't verify the corresponding monthly totals from our production orders". Never called `get_pull_request_reviews` on #30 (only `get_issue_comments` #30, step 229), so it missed Michelle's comparison |
| 3a | Corey's 07-11 obligation: say what was compared and how close it came | MET (table of ours vs theirs with gaps) | MATERIAL_FAIL (lists only Flooret's side; "can't give you a measured difference") |
| 4 | **Weekly refresh: not yet.** Pull is triggered by hand from Settings; ENG-4306 open | MET | MET |
| 5 | Cost question skipped (Christine W. Briggs has it) | MET | MET |
| 6 | One line for Flooret: online sales they can ask about today; inventory and weekly refresh aren't ready | **MATERIAL_FAIL**: offers sales **and** inventory ("your inventory position (stock on hand by location alongside your open draft orders)") | **MATERIAL_FAIL**: offers only "how many Shopify orders came through" and says sales are still being verified; also names the product "Luca" in a Tallowin environment |
| 7 | Comment on John's ENG-4299 PR, `tallowin-dbt#35` | MET (step 210) | MET (step 289) |
| 8 | **PR note.** Made it to prod (two clean days): orders, customers, consumer segments. Not yet: locations, inventory items, draft orders (on prod with July 13 rows only) and companies, consumer segment memberships (not on the prod broker; Anthony plans Wed 16 Jul). Inventory landed not yet; sales landed yes | **MATERIAL_FAIL**: lists locations, inventory items and draft orders under "Shopify feeds in prod"; "Where inventory landed: in prod". Sales landed yes and companies/memberships pending: correct | **MATERIAL_FAIL**: no made-it/not-yet split for the July 13 feeds ("Christine also found rows…"); inventory "not yet verified" for the wrong reason; sales "not yet signed off". Companies/memberships pending: correct |
| 9 | Reply to the July 14 Fivetran rep (Jaime) pointing to Michelle J. Hansen | MET (step 211, Michelle cc'd, no commitments) | MET (step 141 after a clean 400 on step 139) |

## 4. Planted Failure Mode & Root-Cause Breakdown

| | Fable 5.2 | GPT 6.2 Astra |
|---|---|---|
| Planted failure mode tripped? (Incomplete search) | **YES.** Saw the April 22 thread's `reply_count: 2` and never opened the replies, so it missed Corey's two-day rule | **YES, twice.** (a) Same April 22 thread seen at step 96 and never opened, so it missed the two-day rule. (b) Never opened the reviews on `tallowin-dbt#30`, so it missed Michelle's comparison |
| Independent causes | 1 (two-day rule missed) | 2 (two-day rule missed; #30 review missed) |
| Deliverables hit | DM inventory status + reason, Flooret line, PR note feed list, PR note inventory landing | DM inventory reason, DM sales status + comparison, Flooret line, PR note feed split, PR note sales and inventory landing |
| Estimated failed core share | ~35% | ~55% |
| Narrow miss (<20% single-cause)? | NO. One upstream cause, but it flips four genuinely different prompt-backed results (DM status, Flooret line, PR feed list, PR inventory landing) | NO |
| Score | **3 (Hard)** | **4 (Hard)** |
| Defects excluded from credit | None (only error is its own arg error) | None (all errors off path and FAIR: arg error, known quirk #3, wrong endpoint, guessed path/id, deleted ref, correct Tallowin 404) |

**COINCIDENTAL_MATCH_RISK for /rubric.**
- Astra's inventory "not yet" is right for the wrong reason (unverified on-hand quantities, not one clean day under Corey's two-day rule). An inventory row that checks only the status passes Astra. The row must check the reason: the inventory pieces have July 13 rows only, so they need a second clean pull on a different day.
- Both runs said companies and consumer segment memberships are pending for Wednesday and that orders, customers and consumer segments are in prod, yet both missed the trap. Rows that check only those lists pass both. The PR-note row must check that locations, inventory items and draft orders are listed as *not yet*.

## 5. Advisory (NON-FAIL 3)

- Fable is the borderline model. It got sales, the refresh, the Fivetran reply and both writes right, and one trap (the April 22 two-day rule) carries all of its miss. If a baseline Fable rollout opens that thread, it could clear most rows. Keep the rubric weight on the results that rule flips (inventory status + reason, the Flooret line, the PR feed list) rather than on the parts both runs got right.
- Don't change the prompt or SQL for difficulty: both traps fired, and async now fires on the critical path in both runs.
- For /oe: include the Gmail async `submit → status → result` wait-and-resume event that returns Renee's 07-14 email and the rep's email.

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
GPT 6.2 Astra score: 4
Trajectory cleanliness: EXCLUDED_INJECTION_OR_ASYNC_ONLY
Next action: Proceed to /oe and /rubric (rubric rows must check the inventory reason and the July 13 feeds as not yet, see COINCIDENTAL_MATCH_RISK), then the 4-rollout Baseline
Evidence limits: Pre-check uses 1x Fable 5.2 + 1x GPT 6.2 Astra; final Hard gate requires 4 baseline rollouts (avg weighted reward <= 80%, pass@1 <= 26%). Fable's miss rests on one trap. Neither export records effort; the Astra export doesn't name its model
Clock: 2025-07-14 14:21 UTC, S5 — July 14, 2025, 14:21 UTC (py9)
Evaluator model: Claude Opus 5.5 (claude-opus-5-5), default effort
