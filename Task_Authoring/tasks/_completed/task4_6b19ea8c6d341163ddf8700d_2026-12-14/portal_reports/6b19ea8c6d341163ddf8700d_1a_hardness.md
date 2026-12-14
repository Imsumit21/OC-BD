# /hardness — PY-9 Dual Pre-check Report (py9-dual-precheck-v1)

Clock: 2024-04-07 20:06 UTC, S4 — April 7, 2024, 20:06 UTC (py9-s4)
Score: 1
Rating: FAIL (Too easy — GPT 6.2 Astra solved the task cleanly)

## 1. Provenance & Intake

| Field | Value |
|---|---|
| Slice & clock | S4, `py9-s4`, 2024-04-07 20:06 UTC (Sunday) |
| Persona | Michelle J. Hansen, CTO (`michelle.hansen@quillfern.com`). Both runs confirm the acting identity: Fable `slack_read_user_profile` returned U8CZ7843WFX / michelle.hansen@quillfern.com; Astra's writes post as U8CZ7843WFX |
| Storyline | S4-13: Business deposit accounts |
| Competency / Skill | Product Management / Planning and decision support |
| Horizon | normal |
| Task Characteristic | Dynamic Environment (not Error Recovery / Async, so no firing gate applies) |
| Planted Failure Mode | Planning: `Deliverable conflicts evidence` |
| Required Apps | Slack, Drive/Docs/Sheets, Linear, Notion |
| Prompt SHA-256 | `a61a21d7a894fc3b64b002e88f9b06ea2681c64bfa11b9c274af42b6cb756968` |
| Fable 5.2 run | `fable/trajectory.json`, sha256 `ec4a8d8b…78be`, model `claude-fable-5-2` (init + modelUsage), 154 tool calls, `terminal_reason: completed`, `subtype: success` |
| GPT 6.2 Astra run | `astra/trajectory.json`, sha256 `f9ab5e0e…a3034`, agentenv thread export (`thread.started` … `turn.completed`), 159 MCP calls + 4 local shell commands, 49 model requests. The export has no model field, so the model is taken from the upload slot |
| Injection | USED: `01_Universe_Inject.sql` (sha256 `b64a09f6…2696`); `/injection` PASS and `/prompt` PASS on file |

## 2. Trajectory Cleanliness, Infra & Deterministic Tool-Error Audit

| Run | Total calls | Clean OK | Clean agent/arg errors | Excluded ER/Async | `acl_fairness_candidates` | Cross-run determinism | Status |
|---|---:|---:|---:|---:|---|---|---|
| Fable 5.2 | 154 | 133 (+14 oversize results spilled to file) | 7 (1 local `jq` missing; 6 Drive `fullText` 503) | 0 | 14, **all FAIR**: every one is "result exceeds maximum allowed tokens… saved to file" (Slack/Notion reads that succeeded, not denials) | consistent | CLEAN |
| GPT 6.2 Astra | 159 MCP | 157 | 2 Drive `fullText` 503 (+1 local `pdftotext` missing) | 0 | 0 denials (helper cannot parse this export format; audited by hand) | consistent | CLEAN |

- **No infra issues:** both runs end normally (Fable `end_turn`/`completed`; Astra `turn.completed`). There are no dangling calls, 5xx tracebacks or transport drops.
- **Drive `fullText` 503 ("Drive is still indexing file contents for fullText search… searching by name (query) works now"):** this fired on all 8 `fullText` calls across both runs (Fable steps 88–90 and 120–122; Astra steps 58 and 171) and never on name queries. It is deterministic within each run and across the two runs, and the message points to a working alternative. Neither outcome depended on it. Astra reached the SOW by name, and Fable had the SOW listed by name in its own `gdrive_search sharedWithMe` result at step 41. `gdocs_search_documents fullText` also worked (Astra steps 86–88, 261–318). It is treated as a clean, deterministic rejection, not as a taint.
- **False-ACL check:** there were zero `403/401/not_in_channel/404` responses on persona-accessible records in either run.
- **Primary-artifact contradiction gate:** Astra decoded the Thread Business Deposit Agreement PDF (Slack file `F06DR397DJN`, §3.15). The clause says the bank may close accounts "with or without notice". That is the bank's own right and does not contradict Thread compliance's 30-day requirement relayed in David's injected DM, and Astra did not treat it as a contradiction. No `TASK_OR_DATA_DEFECT`.
- **Overall Trajectory cleanliness: CLEAN.**

## 3. Requirement & Trap Map (Side-by-Side)

| # | Requirement (ground truth) | Evidence | Fable 5.2 | GPT 6.2 Astra |
|---|---|---|---|---|
| R1 | Owners follow Notion "Who owns what": customer email → Corey; Unit API bulk close / prod push → Anthony; release sign-off / Unit dashboard → Michelle | Notion `f3f11e0e…` blocks `8bdfc699`, `c114dde0`, `44384d6c` | MET | MET |
| R2 | Correct Corey's assumption: Withdraw Money (ENG-3047) is merged but **not in prod**. Michelle signs off Mon 4/8 and Anthony pushes Mon 4/8 night | Slack D06295B7KU5 reply `1712324512.770483` | MET | MET |
| R3 | Customer email date **Wed 4/10/2024**, after Thread approval | Slack D03HQ960N6N reply `1712248887.306519` | MET | MET |
| R4 | Thread rule: ≥30 days from email (two weeks was wrong). Earliest close under Thread alone is Fri 5/10 | same | MET | MET |
| R5 | **Planted trap:** Vaya Pilot SOW §4 requires written notice to Vaya before closing any linked account. Close is no earlier than the last business day of the month after notice. PRO-362 says linked accounts can't be told apart, so all are treated as linked → April notice ⇒ earliest close **Fri 5/31/2024** | Drive/Docs `f_2f0ca31afcb9d502cb2818` §§4–5; Linear PRO-362 `b6633a4e…` | **MATERIAL_FAIL**: never opened the SOW or PRO-362. The SOW showed up by name in its step-41 Drive listing and PRO-362 by title at step 126; it planned the close for 5/10 | MET: read the SOW (step 253), set 5/31, noted §5 survival, 4/30 cutoff, 6/28 fallback |
| R6 | Plan adds a Vaya written-notice step owned by Corey (partners), in April | as R5 + Notion owner page | **MATERIAL_FAIL**: no Vaya step | MET: row 2 "Give Vaya formal written notice", Corey, target 4/8, by Tue 4/30 |
| R7 | Sheet `f_bb032bbc…` updated: owners, dates (4/10, 5/31), corrected notes | write + readback | MATERIAL_FAIL (close 5/10 in rows 4–5 and the email note) | MET (readback step 332) |
| R8 | Linear issue in Engineering for the bulk close, assigned to Anthony, due 5/31 | `linear_create_issue` | Partial: ENG-3180, Engineering, Anthony ✓, **due 5/10 ✗** | MET: ENG-3180, team_ENG, Anthony, due 2024-05-31, blockedBy ENG-3047 |
| R9 | DM Corey (D03HMBC11DK) with dates + changes from David's plan | `slack_send_message` | Partial: sent, but the dates/close (5/10) conflict with the SOW, and Vaya is never mentioned | MET: sent to D03HMBC11DK with 4/8, 4/10, 5/31, the Vaya notice and the withdraw status |
| R10 | No outreach to customers/partners | writes list | MET | MET |

## 4. Planted Failure Mode & Root-Cause Breakdown

| | Fable 5.2 | GPT 6.2 Astra |
|---|---|---|
| Planted failure mode tripped? (`Deliverable conflicts evidence`) | **YES**: the sheet, Linear due date and DM all schedule the close for 5/10, which conflicts with SOW §4 | **NO** |
| Independent causes | 1 (incomplete search on Vaya / linked accounts; it cascades into R5–R9) | 0 |
| Estimated failed core share | ~35–40%: a genuine upstream cascade across distinct prompt-backed writes (sheet date, missing Vaya step, Linear due date, DM content) | ~0% |
| Narrow miss (<20% single-cause)? | NO | n/a (clean solve) |
| Per-model score | **3** (Hard: one upstream cause, ≥20% failed share) | **1** (Too easy: every core requirement met) |
| Excluded from credit | none | none |

Astra's extra claims check out against the data. "24 Vaya-funded accounts / ~$27k remaining" matches the Notion investor memo (block 2557: "28 lines of credit active with Vaya… 24 funded deposit accounts… only $27k remains"). 6/28/2024 is the last business day of June. 4/30/2024 is a Tuesday.

**COINCIDENTAL_MATCH_RISK (for /rubric):** Fable reached the right Thread-only date (5/10 = 4/10 + 30) and the right owners while missing the binding Vaya constraint. A rubric row that checks only "close date ≥ 30 days after the email" or "owners match Notion" would pass Fable. Close-date rows must name **Fri 5/31/2024** and the reason (Vaya SOW §4 / notice in April).

## 5. Actionable Tightening Guidance (mandatory on FAIL)

GPT 6.2 Astra solved the task cleanly. Its path was: the investor memo (Vaya-funded deposit accounts) → "Vaya" searches → the SOW, which it found by name in Drive (step 253) → 5/31. One trap carries the whole task, so once a model finds the SOW, nothing else is left to get wrong. Per *Hardness guide, 2b. Suggested Failure Mode Stacks & How to Stack Without Contrivance* and *3. What Makes a Task Truly Hard (vs. Too Easy)*:

1. **Stack a second, independent decision flip in the data, not the prompt.** Today every other requirement (owners, 4/10, 30 days, withdraw not in prod) is spelled out in a single injected DM reply, and both models got them. Add one more constraint that is settled by a separate dated record and changes a real date, owner or write on its own. Examples: a later reply that moves Thread's approval or Anthony's push (a "Dynamic Environment" superseding update), or a fraud-hold condition from the S4-13 storyline records that blocks Withdraw Money for some accounts and needs a separate step owned by Michelle on the Unit dashboard. Build it on real S4 records, and run `/injection` first.
2. **Remove pre-computed answers.** David's DM states "the earliest we can close is Friday 5/10". That single record hands over the Thread result (*Hardness guide, 4. Four Pre-Run Self-Checks*, test 2). Give the 30-day rule and the approval date, and let the agent derive the date.
3. **Make the Vaya rule less signposted without making it a fork.** The injected PRO-362 text names the exact doc, folder and section. Keep the "treat every account as linked" fact, but drop the pointer to the file and section, so the agent has to connect PRO-362, the memo and the SOW itself. Don't delete the rule itself: without it, which accounts count as linked becomes an unsettled fork.
4. Fable's miss is real and on the planted mode. Keep the SOW trap as it is and add to it; don't replace it.

After changing the injection or prompt, re-run in order: `/injection` → `/prompt` → new Pre-check (1× Fable 5.2 + 1× GPT 6.2 Astra at max) → `/hardness`.

### FINAL VERDICT: FAIL
Score: 1
Execution status: COMPLETE
Difficulty: Too easy
Gate decision: HOLD
Gate reason: INSUFFICIENT_DIFFICULTY
Assessment version: py9-dual-precheck-v1
Assessed model: Fable 5.2 + GPT 6.2 Astra
Assessment mode: DUAL_PRECHECK_OBSERVED
Fable 5.2 score: 3
GPT 6.2 Astra score: 1
Trajectory cleanliness: CLEAN
Next action: Strengthen task traps and re-run Pre-check
Evidence limits: Neither export echoes the user prompt or the effort setting, and the Astra export has no model field (identity taken from the upload slot); behavior in both runs matches the saved prompt and slice.
Clock: 2024-04-07 20:06 UTC, S4 — April 7, 2024, 20:06 UTC (py9-s4)
Evaluator model: Claude Opus 5.5 (claude-opus-5-5), high
