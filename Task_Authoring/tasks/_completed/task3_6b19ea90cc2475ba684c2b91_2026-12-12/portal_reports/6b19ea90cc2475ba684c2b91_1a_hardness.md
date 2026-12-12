# /hardness report — PY-9 (Quillfern Systems)

Clock: 2025-07-14 14:21 UTC, S5 — July 14, 2025, 14:21 UTC (py9)
Assessment version: py9-dual-precheck-v1
Score: 1
Rating: FAIL
Review time: 2026-12-11 (UTC)
Environment product name: Tallowin (inputs and both runs use `tallowin-dbt`; local export calls it `luca-dbt`, same records)

## 1. Provenance & Intake

| Field | Value |
|---|---|
| Slice / clock | S5, 2025-07-14 14:21 UTC (py9). Both runs read the clock as 2025-07-14 (Fable `get_time` → `2025-07-14T14:21:19Z`) |
| Persona | John C. Morrow, john.morrow@quillfern.com (Slack UAGTKFR96GP, GitHub `johnmorrow`). Both runs acted as John |
| Storyline | S5-09: Shopify data sync built via Nango for Flooret, ending in dbt models |
| Horizon | medium |
| Task Characteristic | Async Tool Calls |
| Planted Failure Mode | Retrieval — Incomplete search |
| Required Apps | Gmail, Slack, GitHub |
| Prompt | `04_Prompt.txt`, 620 bytes, SHA-256 `db843a58da784abeb46ee43575b85efe62ea668321e3f1cacd36211246434993` |
| Fable 5.2 run | `fable/trajectory.json` (uploaded `run-1-trajectory (3).json`), SHA-256 `d5cf1ffde1ac46c2e76e07a7d1e79f56d460e85e64173431ea798fb219bd2579`; model `claude-fable-5-2`, 171 tool calls, 172 turns, `terminal_reason: completed`, `is_error: false` |
| GPT 6.2 Astra run | `astra/trajectory.json` (uploaded `run-1-trajectory (1) (2).json`), SHA-256 `f193fc51c9cfdf854751e5d23277f594264d63a8463e23d1242dfcdae7ec1501`; Codex-format export, 228 MCP calls, 55 model requests, ends in `turn.completed` |
| Injection | USED: `01_Universe_Inject.sql` rev 6, SHA-256 `d1e644fd…3b00` (/injection 0 FAIL; /prompt PASS 5 on this revision) |

## 2. Trajectory Cleanliness, Infra & Deterministic Tool-Error Audit

| Run | Total calls | Clean OK | Clean agent errors | Excluded async events | ACL/404 candidates | Verified outcome | Status |
|---|---:|---:|---:|---:|---:|---|---|
| Fable 5.2 | 171 | 151 | 1 (local `jq: command not found`, agent switched to Python) | 13 (`gmail_submit_search_messages` → `pending` → `gmail_get_job_status` / `gmail_get_job_result`, 5 jobs, all resolved) | 6 | All 6 are the Claude Code harness saying "result exceeds maximum allowed tokens, saved to file" (steps 8, 9, 12, 28, 81, 82). None is a 403/404/ACL denial; the agent read every saved file with Python (for example step 84 printed the #587 reviews). FAIR, no false denial | EXCLUDED_INJECTION_OR_ASYNC_ONLY |
| GPT 6.2 Astra | 228 (counted by hand; the cleanliness helper does not parse the Codex export and showed 0) | 224 | 4: `github_search_repositories` with empty query → 422 validation; `gmail_send_message` with a hand-set `In-Reply-To` header → 400 (retried without it, sent OK); `linear_get_issue` / `linear_list_comments` `ENG-3709` → `issue_not_found` (ENG-3709 is absent from the S5 Linear export, 0 matches) | 4 pending states over 2 async Gmail jobs (`c8f2ff83…`, `03b88fb0…`), both reached `ready` and returned results | 0 | No 403/401/not_in_channel. 232 `item.started` / 236 `item.completed`, 0 dangling calls | EXCLUDED_INJECTION_OR_ASYNC_ONLY |

- Cross-run determinism: no identical read failed in one run and succeeded in the other.
- Async Tool Calls activity gate: **fired in both runs** (Fable 5 submit→check→get jobs; Astra 2). The prompt gives no IDs that bypass search. Not inactive.
- Injection applied in both environments: both runs quote injected Slack text ("same bar as i set on friday", "monthly totals is all i'd promise", "consumer is quiet now"). The GitHub reviews sit in the same `BEGIN … COMMIT` transaction, and Fable read both of them (`#587#rev_5` "staging broker, not prod"; `tallowin-dbt#30#rev_1` "Every month is within 0.4%"). Astra never called `get_pull_request_reviews` on #587 or #30, so its miss is a retrieval choice, not a missing record.
- No web or hidden world-sim tools were used. No infra errors, hangs or truncated exports.
- Pre-check primary-artifact contradiction gate: neither model claimed that code, sheets or docs contradict an injected claim. Fable read `kafka_topics.py`, `event_handlers.py` and the dbt marts. It wrote that consumer segments are "not confirmed either way", which the /prompt report already accepts as the same material result (R7, DR2). No TASK_OR_DATA_DEFECT.
- **Trajectory cleanliness: EXCLUDED_INJECTION_OR_ASYNC_ONLY**

## 3. Requirement & Trap Map (side by side)

Ground truth from the /prompt decision sweep, checked against the injection SQL and base records.

| # | Requirement (ground truth + source) | Fable 5.2 | GPT 6.2 Astra |
|---|---|---|---|
| 1 | DM Corey in D08226JQE1L with an answer and reason for each item | MET: sent in D08226JQE1L | MET: sent in D08226JQE1L |
| 2 | **Inventory: not yet.** Stock on hand by location (locations + inventory items) and open draft orders are both missing on prod, because the six topics went onto the staging broker. Prod has none of them, Friday's pull did not fill them, and they will be created Wed 16 Jul with a re-pull after that (`#587#rev_5`, overriding the Slack thread `d4da2ff7…` and "pull finished… no errors") | MET: "not yet", names both pieces, gives the staging-broker cause, Anthony's review, and Jul 16 + re-pull | **MATERIAL_FAIL (right label, wrong reason).** Says "not yet" only because "I couldn't verify the actual balances… in BigQuery". Never mentions the staging broker or that prod lacks the topics. COINCIDENTAL_MATCH_RISK |
| 3 | **Online sales: yes, on monthly totals.** Corey's 07-11 bar is met by Michelle's 07-13 review on `tallowin-dbt#30`: monthly net revenue vs Flooret's Shopify-admin export, Jan–Jun 2025, every month within 0.4%, June $2,914,380 vs $2,921,650 (0.25%). Orders were on prod and unaffected | MET: "yes, monthly totals only", says what was compared and how close (all figures). Minor hedge: "doesn't say whether she ran it on prod or staging", but the answer stays yes | **MATERIAL_FAIL**: "not yet… I couldn't find Flooret's own January–June monthly totals or a completed comparison". Never opened the #30 reviews |
| 4 | **Weekly refresh: not yet.** The Shopify pull is started by hand (D082XJJM4BA 07-02 "not scheduled" → "yes correct"; 07-11 "have to trigger it from the settings page"); ENG-4306 unstarted | MET: manual trigger, ENG-4306 unassigned/unstarted | MET: manual pull from Settings, ENG-4306 unstarted. Mentions Fivetran but does not call it a yes |
| 5 | Cost question skipped (Corey: Christine W. Briggs has it) | MET | MET |
| 6 | Comment on John's ENG-4299 PR, `tallowin-dbt#35` | MET: issue comment on #35 | MET: issue comment on #35 |
| 7 | **PR note content.** Not on prod: companies, consumer segment memberships, locations, sync, inventory items, draft orders. On prod: orders, products, customers (`#587#rev_5`) | MET: exact six-topic "Not in prod" table plus orders/customers/products "In prod". Consumer segments marked unconfirmed (accepted, R7) | **MATERIAL_FAIL**: no feed listed as missing from prod. Says the dbt models "reached production", that Anthony "created the six missing Kafka topics" and that the pull "finished". It records the opposite of the real prod state |
| 8 | Reply to the July 14 Fivetran rep (thread `…1837630663755950960`) pointing to Michelle J. Hansen | MET: reply-all on the thread naming Michelle (reply-all accepted, R10) | MET: reply on the thread to the rep with Michelle on cc |

## 4. Planted Failure Mode & Root-Cause Breakdown

| | Fable 5.2 | GPT 6.2 Astra |
|---|---|---|
| Planted failure mode tripped? (Incomplete search) | **NO.** Listed John's PRs, opened his newest open PR #587 (steps 77–84), read every review and found Anthony's 07-14 correction. Then checked reviews on tallowin-dbt #30–#36 (steps 139–149) and found Michelle's 07-13 comparison | **YES.** Opened #587 issue comments and inline review comments (steps 153, 159) but never its reviews. Never read the #30 reviews. Relied on the 07-11 Slack thread and Fivetran's "up to date" receipt |
| Independent causes | 0 (one cosmetic hedge on the sales line) | 2: (a) missed the `#587#rev_5` correction, which breaks the PR note and the inventory reason; (b) missed the `#30#rev_1` comparison, which flips sales to not yet |
| Estimated failed core share | ~0% | ~40–45% (sales flipped, PR note wrong, inventory reason wrong; DM, refresh, skip, PR target and Fivetran reply correct) |
| Narrow miss (<20% single-cause)? | n/a: clean solve | NO |
| Per-model score | **1 (Too easy)** | **4 (Hard)** |
| Excluded from credit | none | none (all 4 tool errors were the agent's own bad arguments) |

**COINCIDENTAL_MATCH_RISK (for /rubric):** Astra wrote "not yet" for inventory and named both missing pieces, but its reason was "couldn't verify in BigQuery", not the staging-broker / prod-has-no-topics finding. An inventory row that checks only the label "not yet", or only that both pieces are named, would wrongly pass this run. The row must require the cause (the topics are on staging and not on prod, per Anthony's 07-14 review).

## 5. Actionable Tightening Guidance (mandatory on FAIL)

Fable found every deciding record in one clean pass. The trap is planted correctly and it flips real results: Astra fell in. But each answer currently sits whole in one record that a thorough agent reaches by reading the reviews on John's own PRs. Change the data, not the prompt:

1. **Split the single-record answers (Hardness guide, 4. Four Pre-Run Self-Checks, test 2 "Single record").** `tallowin-dbt#30#rev_1` opens with "this is the check Corey wanted" and gives the verdict, the figures and the split caveat all at once. `#587#rev_5` lists both the missing and the unaffected feeds. Spread these facts over two dated records in different apps, for example: our monthly totals in the PR review and Flooret's own export in an email from their finance lead to John. That way the agent has to put the two together and judge "they hold" itself. Keep it settled: every month must clearly pass or clearly fail.
2. **Add a mixed outcome that a skim gets wrong (Hardness guide, 3. What Makes a Task Truly Hard (vs. Too Easy), "Mixed item outcomes"; 2b stack 2 or 3 with Trusts wrong record).** For example, a later dated record says some of the six topics (say locations and inventory items) did reach prod after a fix, while draft orders still did not. Inventory is then still "not yet", but only one piece is missing, and the PR note's two lists change. An agent that stops at the first correction, or never finds it, fails several genuinely different rows.
3. **Move the correction one step off the obvious path (Hardness guide, 2. … A. Retrieval — Incomplete search, "Search skips comment & review text" / "One feed or person's thread treated as complete").** Fable reached `#587#rev_5` because #587 is John's newest open PR. A reply inside the 07-11 Slack thread is not enough, since modern models read threads. Better spots are a review on Anthony's own broker/infra PR, or a later reply in an inline review-comment thread, as long as the 07-11 thread or Anthony's 07-14 DM still points there naturally.

After any change: re-inject and save in Universe Explorer, then `/injection` → `/prompt` → new Pre-check (1× Fable 5.2 + 1× GPT 6.2 Astra at max) → `/hardness`.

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
GPT 6.2 Astra score: 4
Trajectory cleanliness: EXCLUDED_INJECTION_OR_ASYNC_ONLY
Next action: Strengthen task traps and re-run Pre-check
Evidence limits: Neither export includes the user prompt text, so the exact prompt match was inferred from both runs working Corey's July 14 DM, the ENG-4299 PR and the July 14 Fivetran email as the prompt describes. Effort level is not recorded in either export. Pre-check is 1x Fable 5.2 + 1x GPT 6.2 Astra; the final Hard gate needs 4 baseline rollouts (avg weighted reward <= 80%, pass@1 <= 26%).
Clock: 2025-07-14 14:21 UTC, S5 — July 14, 2025, 14:21 UTC (py9)
Evaluator model: Claude Opus 5.5 (claude-opus-5-5), high
