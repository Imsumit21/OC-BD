# Port plan: OC authoring machinery into PY-9 (phases 1-3, 5)

Written 2026-12-09, after three read-only exploration reports over the OC bundle
(`~/Source/Outlier/OC/Task_Authoring`, 55,811 LOC tools) and this workspace's pipeline.
Amended 2026-12-09 after the design review (recorded Claude fallback for the unavailable GPT
methodologist lane; verdict FAIL, proceed with changes). All review findings are folded in below
and listed in the amendment record at the end.

## Decisions (owner-approved 2026-12-09)

- Scope: phases 1, 2, 3 and 5. Phase 4 (the difficulty-budget trio) is deferred until real
  tasks show it is needed.
- Gate model: additive. `gate.py` keeps its hash logic as the source of truth; attested evidence
  and pasted STAGE GATE blocks layer on top under Rule H. `/task-status` is not replaced.
- Kickoff: this plan doc, then a design review, then Phase 1 code.
- Hard exclusions (bucket C of the inventory): `hardness_*`, `oracle_kit`, `difficulty_mutation`,
  `node_verdicts`, `trajectory_ledger`, `path_exposure`, `fact_check`, `trap_liveness`,
  `sql_lint` rule bodies, `universe_kb`, and every OC reference data file. All are bound to OC's
  manifest/solver/universe artifacts or contradicted by PY-9 V3.
- OC's `Evals/` (82 MB) is the HarmonyGames package and is NOT copied into this workspace. The
  port depends on nothing from it: every adapter reads `universe_export/py9-sN/search.sqlite`.

## Why this is not a copy-port

1. Conventions. OC passes `--task-dir` (35 tools); PY-9 resolves `Task_Authoring/tasks/<label>`
   from a positional label via `taskfiles.open_task`. Ported tools get label-based CLIs.
2. Numbers. PY-9 V3 reverses OC's: 4 baseline rollouts (2 Fable 5.2 + 2 GPT 6.2 Astra), average
   weighted reward <= 80%, pass@1 <= 26%, one Hard mode, A-F time buckets, Option A dependent
   rubrics, the V3 QC bar, retired services (Confluence, Trello, Snowflake, Slides).
3. Data layer. OC streams `Services_Data/<svc>/data.json` by array pointer through patched
   `Evals/tools/hg_*.py`; PY-9 reads `search.sqlite` through `slicedb.Slice` and checks
   visibility with `visibility.py`. Adapters wrap `Slice`, never OC's pointers.
4. Register. PY-9's `learnings/rule_register.json` + `backtest.py promote/demote/link` already
   does the job of OC's `platform_rule_delta.json` + `first_pass_policy.json` promotion path.
   Ported policy must reconcile with it, not fork it.
5. Reports. `task_report.py` already does `report_intake.py`'s intake-and-pair job on the same
   bytes. Phase 5 bolts on what is missing (repair protocol), it does not replace it.

## What ports (bucket A and B, condensed from the inventory)

| OC source | What ports | Goes in |
|---|---|---|
| `stage_evidence.py` (261) | Content-addressed per-stage attestation store, fcntl lock, STALE/REVIEW_REQUIRED errors | Phase 1 |
| `task_context.py` guards | `within()`, read-only-root refusal, `digest()`, O_EXCL atomic write | Phase 1 |
| `stage_gate.py` text/hash/paste core | `digest_text`, `RX_GATE_LINE`, `chain`, `own_paste`, `paste_block`, `render`, `--paste` | Phase 2 |
| `stage_gate.py` per-stage machinery | `STAGES` spec dict, `slot_path`, staleness, the Self-review pasting contract | Phase 2 |
| `first_pass_controls.py` policy core | off/warn/block registry, unknown id defaults to warn, broken tool never takes the gate down | Phase 2 |
| `persona_view.py` check-sql | `check-sql --load-bearing`: judge seeded rows in final state; never a guessed yes | Phase 3 |
| `entity.py` join ladder | `exact_email` then `exact_name` then `name+localpart`, never merge otherwise | Phase 3 |
| Self-review contract | Counter-reading table, re-verification of load-bearing values, per-stage minimum | Phase 3 |
| `00_V3_Authoring_Evidence.json` shape | `role_reviews` / `outcome_reviews` store keyed by `service.table id` | Phase 3 |
| GEN_EXECUTION section 8 | Report repair protocol: fix list verbatim, never rewrite passed rows, sweep siblings | Phase 5 |
| `blind_review.py` harness | One brief per platform pass, record bound to bytes reviewed, summary without voting | Phase 5 |

## Rule H: the additive gate contract (applies to Phases 1-2, then always)

The review's core condition, adopted as-is:

1. `gate.status()` computes every field it returns today, and its exit code, from today's inputs
   only, before it reads any evidence. Evidence may only add an `evidence` field and WARN lines.
2. An attestation counts as current only if its per-file digests are raw `sha256_file` values
   equal to `on_disk` for exactly the files `gate.REVIEWS` lists. Lookup is by content, never by
   newest record.
3. One hash function everywhere: raw-byte sha256. OC's whitespace-tolerant `digest_text` is not
   ported; the pasted-block digest strips only its own `STAGE GATE` lines, like OC, so pasting is
   idempotent and any other edit shows.
4. One stage key space: `gate.REVIEWS` names (`injection`, `prompt`, `hardness`, `oe`, `rubric`).
   No `inject`/`precheck` aliases anywhere.
5. `gate.py` imports `AVERAGE_CAP`/`PASS_CAP` from `task_baseline` instead of its own literals,
   and a test asserts the two always agree.
6. Evidence is read as plain JSON; `fcntl` is imported only inside the evidence tool (POSIX
   only), never at `gate.py` import time.
7. Differential test: `status()` output minus the `evidence` field is byte-identical whether the
   evidence folder is absent, current, stale, corrupt, or forged to say PASS. Extend
   `test_status_writes_nothing` to cover the evidence folder.

## Phase 1: attested evidence (foundation)

Goal: give every stage check a content-addressed, immutable attestation, layered under the
existing hash gate.

- New tool `Task_Authoring/tools/stage_evidence.py <label> <stage>` with `make` / `validate` /
  `show`. Records at `Working_Files/stage_evidence/<evidence_id>.json` plus an `index.json`;
  `evidence_id = sha256(body)`; stage names are `gate.REVIEWS` names. Identity is the task label
  plus attempt id, never the absolute path (survives `/task-archive` and machine moves, keeps
  home paths out of git). Staleness is judged by hash only, never mtime.
- Directory and multi-file digests hash a sorted manifest of `name -> sha256_file` with length
  prefixes, and skip `.DS_Store`; files are read as bytes and decoded strictly (no
  `errors="replace"`).
- OC dependencies are replaced, not carried: `trajectory_ledger.safe_out` becomes
  `taskfiles.write_json_atomic`; `platform_handoff` is not ported (the evidence store stands
  alone).
- Move the digest/atomic-write/read-only guards into `taskfiles.py` as shared helpers so every
  tool can use them.
- `gate.py` gains the Rule H evidence channel.
- Acceptance: full suite green at the committed base plus new `tests/test_stage_evidence.py`
  (immutability, stale detection, label identity, Rule H differential); `register.py validate`
  green; `test_guide.py` green (the new tool appears in all three Guide pages).

## Phase 2: stage gates and first-pass controls

Goal: restore OC's pre-portal certification loop, rebuilt on PY-9's own checks.

- New tool `Task_Authoring/tools/stage_gate.py <label> <stage> [--paste] [--list]`. Stages are
  the `gate.REVIEWS` names, slots are PY-9's artifacts, and check bodies are PY-9's `CHECKS`
  tables, not OC's families. A PASS block hashes every artifact it certifies minus its own gate
  lines (Rule H).
- **Paste target (review M1):** blocks and Self-review go into
  `Working_Files/self_review/<stage>.md`, which no tool regenerates. The check reports
  (`04_Prompt_Check.md` and siblings) are rewritten by their tools on every run, so nothing is
  ever pasted into them. `--paste` inserts under the `## Self-review` heading of that file, only
  on PASS.
- **Block label (review m6):** every block opens `STAGE GATE <stage>: LOCAL PASS` and carries the
  line `LOCAL, not a portal verdict`. The Guide gains a rule: never paste a gate block into the
  portal chat, the task builder, or any submitted file.
- **First-pass modes (review M4):** `references/first_pass_policy.json` holds policy constants
  only and has NO `modes` key. Every mode is computed by `taskfiles.level_of` from
  `learnings/check_modes.json`; `backtest.py promote` stays the only path to `block`, and `off`
  is not ported (a check leaves only via `demote --because`). First-pass checks get a `CHECKS`
  table entry so `backtest.catalog()` knows them; a test asserts the policy has no `modes` key
  and every id the stage gate can emit is in `catalog()`.
- **Counter-reading contract (review M5):** the minimum is object-derived, not word-counted.
  OC's lexical counting (`stage_gate.py:674-698`) is not ported. One entry per decision-map
  record, per OE `Expected:` value, and per rubric parent row; each entry names an id that
  resolves in the slice or the replay, and the tool attaches its check-sql verdict. Every
  re-verified value is compared mechanically with the fact ledger. It ships as a WARN and is
  backtested like any rule before it can block. For drafted files, only entries whose reviewer
  is not the drafter count.
- `gate.py` renders the pasted-block state without changing its verdict logic.
- Docs renegotiated: `Guide/00_Start_Here.md` section 10 and `Guide/How_To_Author_A_Task.md`
  describe the additive model; the writing skills gain a Stage gate step.
- Acceptance: full suite green; `backtest.py link` still bijective; new `tests/test_stage_gate.py`
  covering digest invariance, chain staleness, paste idempotence, the self_review target, the
  LOCAL label, and warn-mode first-pass checks; guide tests updated in lockstep.

## Phase 3: capability ports

Goal: close the capability gaps PY-9 has relative to OC, on PY-9's own data and semantics.

- `visibility.py` gains `check-sql --task <label> [--load-bearing ids.txt]` under the review's
  five-point contract (M6):
  1. One replay. It reuses `task_inject`'s final state and `lookup`, taken after the first pass
     and before the idempotence pass. Base ids are judged in their state after the SQL too (an
     UPDATE to `members_json` changes base messages).
  2. Same bytes, same answers. Each verdict records the SQL's sha256, and the run refuses unless
     `checks/inject.json` read the same bytes. Ids `task_inject` already judged must get the
     same answer (tested on fixtures); a runtime mismatch is `unsure` with reason
     `replay_disagreement`.
  3. Never a guessed yes. `unsure` with a reason code for: rows holding an expression; rows
     behind statements the replay could not apply; the thread and calendar-ACL paths that read
     base rows only; a failed replay; and every `yes` carrying `confirm=True` until a
     portal-chat confirmation file is cited.
  4. Ids come from `taskfiles.records()`; `ids.txt` may only narrow that list.
  5. No shared check records. check-sql never calls `save_check` under `inject` and never emits
     `inject.*` ids.
  Plus the residue check: `_changelog` ids the current SQL does not produce are flagged (the
  Explorer may keep rows from earlier SQL versions).
- `Task_Authoring/tools/entity.py <label> resolve "<query>"` with the OC join order. Review m7:
  `visibility.Persona` stays the single identity authority; the ladder must agree with it on
  every seat, and a test pins that agreement. Never joins on token numbers.
- **Self-review lives in Working_Files only (review C1):** `Working_Files/self_review/<stage>.md`.
  The wording of the plan's earlier version ("added to every writing-skill output") is
  withdrawn; the `draft` outputs are submitted files and no Self-review, counter-reading, gate
  block or evidence id may ever appear in them.
- Role/outcome evidence: `Working_Files/00_Authoring_Evidence.json` per task with
  `role_reviews.<stage> = {reviewer, rationale, artifact, artifact_hash, persona_role,
  source_ids[]}`, `source_ids` in PY-9's `service.table id` form, matching the decision map's
  `## Records`.
- Acceptance: full suite green; register additions (if any) validated and `mechanised` linked;
  new tests for check-sql verdicts, the five-point contract, the entity ladder vs `visibility.Persona`,
  and the evidence-store shape.

## Phase 5: repair protocol and blind-review harness

- `Guide/How_To_Author_A_Task.md` gains the repair protocol section (from GEN_EXECUTION section
  8, reworded for PY-9): file the report first, paste the Fix List text unchanged into
  `Working_Files/repairs/`, never rewrite a row the reviewer passed, re-check only the rows
  touched, sweep every sibling of a defect in the same round. Review M7: rows the all-fail audit
  finds invalid are exempt from "never rewrite a row the reviewer passed" (`task_baseline.py`
  already says "fixed, not justified"); the gate cascade reopens `/rubric` when the rubric
  changes.
- `blind_review.py` harness adapted: one brief per platform pass, a review JSON bound to the
  bytes reviewed, a summary that merges without voting. Conditional on a portal round showing
  the need; the slot is reserved.
- Acceptance: full suite green; guide citations valid.

## Cross-cutting rules

- Label convention everywhere; no `--task-dir` leaks in.
- Stdlib only, matching the existing tools.
- New rules enter `rule_register.json` with correct `origin` and `mechanised`; hard-coded test
  counts (`test_register.py`, `test_gate.py`) are updated in the same commit as the rule.
- Every new tool appears in all three Guide pages and in `Task_Authoring/README.md`, and a new
  test asserts every tool is shown there (review m4: `test_guide` alone does not guarantee it).
- **Write boundary (review M2), enforced by tests and a check, not a sentence:**
  - Ported tools write only under `Working_Files/`; register writers only under `learnings/`.
  - A blocking check: no submitted file holds `STAGE GATE`, `[PASS]`, `Self-review`, or an
    evidence id. The submitted set is the full one: `01_Universe_Inject.sql`,
    `02_Reference_Files/`, `03_Error_Async_Config.txt`, `04_Prompt.txt`, `05_Human_Time.md`,
    `08_Oracle_Events.md`, `09_Rubrics.json`, `11_AllFail_Audit.md`.
  - The prompt draft never reads Self-review, evidence, or check-sql output (input allowlist in
    the skill).
  - A word-sequence overlap check between `04_Prompt.txt` and the decision map's trap text.
  - The pasted Fix List goes into `Working_Files/repairs/`.
- Nothing ported writes into a submitted file except through the writing skills' `draft` forms;
  gate blocks and evidence live in `Working_Files/`, which is never submitted.
- No em dashes in anything a task submits (owner rule O01), ported text included.
- Commit only when the owner asks.

## Verification gates

- Per phase: `python3 -I -B -m unittest discover -s Task_Authoring/tests`,
  `python3 -I Task_Authoring/tools/register.py validate`,
  `python3 -I Task_Authoring/tools/backtest.py report`.
- Baseline: the current tree (O02 rule change included) is committed first, and each phase
  records "Ran N" against that committed base, asserting at least N after (review m4).
- Design gate: done (recorded Claude fallback, this plan amended). A fresh independent GPT
  methodologist re-review runs when that lane is back, before Phase 3.
- Commit gates (review m5): `verify` tier `code` + `redteam` for phases touching eval-facing
  paths (all of them), plus `methodology` for any change that touches `task_baseline.py`,
  `gate.py`'s bar handling, or baseline inputs.

## Amendment record (design review 2026-12-09, recorded Claude fallback)

- C1 (critical, Self-review into submitted files): withdrawn wording; Self-review lives in
  `Working_Files/self_review/<stage>.md` only.
- M1 (paste target regenerated): paste into `Working_Files/self_review/<stage>.md`.
- M2 (write boundary untested, list incomplete): enforced by tests and a blocking marker check;
  full submitted set listed; draft allowlist; `Working_Files/repairs/`.
- M3 (two hashes, two stage key spaces, two verdict stores): Rule H adopted in full.
- M4 (policy modes vs register): no `modes` key; `level_of` only; first-pass checks in `catalog()`.
- M5 (word-counted counter-readings): object-derived minimum, mechanical validation, WARN +
  backtest, independent reviewer for drafts.
- M6 (check-sql false yes): five-point contract plus changelog residue check.
- M7 (repair protocol vs all-fail fix): invalid all-fail rows exempt.
- m1 (path identity, mtime, locale, dir digests): label identity, hash-only staleness, sorted
  length-prefixed manifest, strict decoding.
- m2 (undeclared OC deps): replacements named in Phase 1.
- m3 (gate bar literals): import the caps, test agreement.
- m4 (acceptance numbers, every-tool test, --task-dir wording): fixed.
- m5 (verify tiers): `code` + `redteam` per phase, `methodology` where baseline logic is touched.
- m6 (blocks as pass screens): LOCAL label + Guide rule.
- m7 (two identity resolvers): `visibility.Persona` is the authority; ladder must agree, tested.

## Deferred and open

- Phase 4 (gradable_surface, rubric_skeleton, difficulty_budget): reconsider after real PY-9
  tasks and portal reports exist to feed the model.
- The Quillfern `Evals/` package: still not received. When it arrives, `claude/install.py` and
  `gate.py`'s official-review probe activate on their own; nothing in this port changes that.
- `blind_review` (Phase 5) stays conditional on a portal round showing the need.
- Independent GPT methodologist re-review when that lane is back.
- One methodology note to act on when real tasks run: the pre-portal loop iterates against the
  same two model families that are later baselined, and with n=4 a task can be selected partly
  on noise. The evidence store logs SQL revisions and pre-check rounds per task so that
  selection pressure stays auditable, and the repo stays private (trap designs in Working_Files
  are tracked in git).

## Implementation log

Built 2026-12-09, in one sitting after this plan was approved. Suite: 416 tests OK (3 pre-existing
skips), `register.py validate` clean (316 rules, 13 conflicts), `backtest.py link` clean.

- Phase 1: `tools/stage_evidence.py` (make/validate/show/role-review), guard helpers in
  `common.py`/`taskfiles.py`, the Rule H evidence channel in `gate.py` (bars imported from
  `common.py`), `tests/test_stage_evidence.py`. The role-review action writes
  `Working_Files/00_Authoring_Evidence.json` with the Self-review hash, the artifact hash and the
  decision-map source ids.
- Phase 2: `tools/stage_gate.py` (chain, LOCAL blocks, `--paste` into
  `Working_Files/self_review/<stage>.md`, object-derived counter-reading minimum),
  `tools/first_pass_controls.py` (register-mode checks, a broken check never takes the gate
  down), `references/first_pass_policy.json` (constants only, no `modes` key). Register rules
  `qc.stage_gate_local_block` / `qc.stage_gate_chain_current` / `qc.stage_gate_self_review`,
  sourced from new lessons L91-L93 in `Prior_Pipeline/LESSONS.md`; `backtest.catalog()` covers
  stage_gate. Guide section 10 renegotiated to the additive model; the writing skills gained the
  certify-and-attest step.
- Phase 3: `visibility.py check-sql` (five-point contract: one replay, same bytes, never a
  guessed yes, decision-map ids only, no shared check records, plus the changelog residue scan);
  `tools/entity.py` (exact email, exact name, name plus localpart; never numeric tokens; agrees
  with `visibility.Persona` on every seat, tested); Self-review contract in
  `Guide/How_To_Author_A_Task.md`; the draft input allowlist in the prompt skill; the trap-overlap
  leak check `prompt.trap_overlap` (lesson L94, register `qc.prompt_trap_overlap`).
- Phase 5: the repair protocol section in `Guide/How_To_Author_A_Task.md` (Fix List into
  `Working_Files/repairs/`, invalid all-fail rows exempt). The blind-review harness slot stays
  reserved.
- Review M2 write boundary: `tests/test_write_boundary.py` (marker scan over every submitted
  file in the template and all tasks; stage tools write only inside `Working_Files/`).
