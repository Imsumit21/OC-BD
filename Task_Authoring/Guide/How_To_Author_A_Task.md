# How to Author a Task — Flow Guide (PY-9, Quillfern Systems)

Run shell commands from the workspace root with `python3 -I`. In Claude Code the `/create-*` and
`/task-*` commands work as written once `python3 -I Task_Authoring/skills/install.py` has linked
them.

> **First time here?** Start with `Guide/00_Start_Here.md` for setup, the task folder and the
> slices; this guide takes over from there.

This guide owns the **order, the checks and the loop-backs**. Each skill file
(`skills/<name>/SKILL.md`) owns its own steps; the guideline documents in
`references/Docs/text/` own the rules; `learnings/rule_register.json` lists every rule with the
document, section and words it comes from. Builder step names are the ones guideline 02 uses.

## The shape of a PY-9 task

Four stages (guideline 02): **Explore and seed** the universe, **write the prompt and validate
early** (`/injection`, `/prompt`, two pre-check runs, `/hardness`), establish **ground truth** while
the baseline runs (Oracle Events, time buckets, rubrics, `/oe`, `/rubric`), and **prove it**
(verifier, all-fail audit, difficulty check).

The universe carries the difficulty. The planted failure mode lives in the records; the prompt is
a short request in the persona's voice. A careless agent should fall into the assigned failure
mode; a careful one should reach one defensible outcome ("hard to find, one answer once found",
guideline 04 section 1).

```mermaid
flowchart TD
  A["00 · Paste the assignment block<br/>slice never inferred"] --> G["/create-goal<br/>folder · assignment check · fit census"]
  G -->|invalid or blocked| A
  G --> S["/create-scenario<br/>evidence dossier · decision map · records"]
  S --> I["/create-injection<br/>SQL · lint · preview"]
  I -->|BLOCK or WARN| I
  I -.->|only when assigned or needed| F["/create-error-async · /create-reference-files<br/>(skipped by default)"]
  F --> PB
  I --> PB["/create-prompt-writing → 04 brief (facts only)"]
  PB --> HP(["You write 04_Prompt.txt, or /draft it"])
  HP --> PC["/create-prompt-writing check"]
  PC -->|findings| HP
  PC --> EP{{"/injection + /prompt"}}
  EP -->|"FAIL in the wording"| HP
  EP -->|"FAIL rooted in the data"| I
  EP --> PRE["PLATFORM · Save & Next<br/>1 Fable 5.2 run + 1 GPT 6.2 Astra run"]
  PRE --> H["/create-hardening<br/>did each run open the deciding record · what did it write"]
  H --> Q{"Did a model fall for the trap<br/>on substantive work?"}
  Q -->|"no: it breezed through"| S
  Q -->|yes| EH{{"/hardness<br/>run files attached"}}
  EH -->|FAIL| S
  EH --> BASE["PLATFORM · trigger 4 baseline rollouts<br/>2 Fable 5.2 + 2 GPT 6.2 Astra · do not wait"]
  BASE --> L["/create-oe-writing → 08 fact ledger (facts only)"]
  L --> HO(["You write or draft the OEs and buckets"])
  HO --> OC["/create-oe-writing check · /create-humantime"]
  OC -->|findings| HO
  OC --> EO{{"/oe"}}
  EO -->|FAIL| HO
  EO --> RP["/create-rubric-writing → 09 gradable facts (facts only)"]
  RP --> HR(["You write the criteria in the builder<br/>paste the export into 09_Rubrics.json"])
  HR --> RC["/create-rubric-writing check"]
  RC -->|findings| HR
  RC --> ER{{"/rubric"}}
  ER -->|FAIL| HR
  ER --> V["PLATFORM · verifier on the 4 rollouts<br/>(all must have finished)"]
  V --> AF["/create-allfail → sheet + drafted justifications"]
  AF -->|"invalid all-fail"| HR
  AF --> D["/create-difficulty<br/>average ≤ 80% · pass@1 ≤ 26%"]
  D -->|"a band fails"| H2["/create-hardening on the baseline runs"]
  H2 --> S
  D --> ST["/task-status → ready to submit"]
  ST --> DONE(["Submit · /task-archive"])
```

Rounded nodes are yours: hand-written files and platform steps. Hexagons are Eval Portal reviews,
run by you in the portal. After every hexagon, pass or fail, file its report with
`/task-report <file>`. After any edit to a file a review has already read, run
`/task-status <label>`.

## Who writes what

PY-9 states the rule three times (guideline 02 section 2.1, guideline 11 section 2, guideline 04
section 5): the prompt, the Oracle Events and the rubrics are written by you, with no model
drafting or polishing. Prompts are screened for AI text, and the Oracle Events field blocks
pasting. Those portal rules still stand. This workspace, by team decision, permits disclosed
drafting instead (owner rule O02, 2026-12-09): the writing skills' `draft` forms write the files
openly, no disguise, and the portal's detector and QC risk is accepted.

| Artifact | Written by | The pipeline's part |
|---|---|---|
| Decision map, evidence dossier, record list | **You and Claude together** | `/create-scenario` retrieves and checks visibility; you choose the scenario and the trap |
| Injection SQL (`01_Universe_Inject.sql`), changelog | **Claude may draft; you run it** | `/create-injection` lints it against the slice and previews what the agent will find |
| **Prompt** (`04_Prompt.txt`) | **You, by hand, or the `draft` form (O02)** | `/create-prompt-writing` gives the brief, `draft` writes the file openly, `check` reports defects with the rule behind each |
| **Oracle Events** (`08_Oracle_Events.md`) | **You, typed, or the `draft` form (O02)** | `/create-oe-writing` gives a verified fact ledger, `draft` writes the file openly, `check` reports defects |
| **Time buckets** (`05_Human_Time.md` and the `Time:` lines) | **You, typed, or the `draft` form (O02)** | `/create-humantime` writes them on `draft`, does the arithmetic and reports it; it never tunes a bucket |
| **Rubric criteria** (`09_Rubrics.json`) | **You, in the Criteria Builder, or typed from the `draft` form (O02)** | `/create-rubric-writing` lists the gradable facts, `draft` writes the rows, `check` reports defects row by row |
| **All-fail justifications** (`11_AllFail_Audit.md`) | **`/create-allfail`, drafted (O03)** | `/create-allfail` judges each all-fail row and drafts the justifications; you run the verifier and fix any invalid row |
| Run analysis, difficulty numbers, the status of every review | **The pipeline** | `/create-hardening`, `/create-difficulty`, `/task-status` |

## Toolbox — what to run when

| When | Run | Why |
|---|---|---|
| Before designing anything | `visibility.py reach --task <label>` · the dossier from `task_explore.py <label>` | Know what the persona can read at the slice, and what the guideline says about the assigned failure mode and characteristic |
| Following a lead | `task_explore.py <label> --query "…" [--after] [--before] [--all]` · `universe_export/tools/search.py find "…"` | Search the task's own slice, cut at the clock, each hit marked by visibility |
| Proving a record is reachable | `visibility.py check --task <label> <service.table> <id>` | The search ignores access; this applies guideline 10 (`yes` / `no` / `unsure`) |
| Writing the SQL | `universe_export/py9-sN/_schema/schema.json` · `search.py get <table> <id>` on a neighbouring row | Real column names and types; ids and date formats copied from base rows |
| After every SQL change | `task_inject.py <label>` | Schema, ids, chronology, threading, persona reach, a second run changing nothing |
| Why a finding matters | `register.py show <rule id>` | The document, section and quoted words behind the rule, and how a breach is scored |
| After any run | `task_precheck.py <label>` · `runs.py <file> --calls` | Which records each run opened and at which call, what it wrote, what taints it |
| After the verifier | `task_baseline.py <label>` | Reward per run with the parent cascade, the average, pass@1, the all-fail sheet |
| After every portal round | `task_report.py <file> --task <label>` | The report stored unchanged; its findings matched to rules; the local check paired with the verdict |
| After any edit | `gate.py <label>` | Which passes still stand, and the next step |
| Attesting a stage | `stage_evidence.py <label> <stage> make` · `validate` | Content-addressed attestation of a stage's check (Rule H: WARN only, the hash gate stays the source of truth) |
| Certifying a stage | `stage_gate.py <label> <stage> --paste` | The chain and the Self-review; on a LOCAL PASS pastes the block under `## Self-review` in `Working_Files/self_review/<stage>.md` |
| First-pass checks | `first_pass_controls.py <stage> <label>` · `modes` | The stage's first-pass checks at their register mode; a broken check never takes the gate down |
| Final-state visibility | `visibility.py check-sql --task <label> [--load-bearing ids.txt]` | Every decision-map record judged in its final state; never a guessed yes |
| Resolving a person | `entity.py <label> resolve "<query>"` · `collisions` | The join ladder: exact email, exact name, name plus localpart; never numeric tokens |
| After a task | `backtest.py report` · `learnings.py check` | How often each local check agreed with the portal; lessons still to write |

## Stage by stage

| # | Step | Command / action | What has to hold before you move on | On failure go to |
|---|---|---|---|---|
| 0 | Assignment | Paste the block into `00_Assignment.md`; `/create-goal <label>` | Status `ready`; every reach warning read | Paste again, or the War Room; get the slice if `blocked` |
| 1 | Scenario | `/create-scenario <label>`; fill in the decision map with Claude, then its horizon sketch, window sweep and design pre-check (`design_gate.py <label> --questions` into the portal chat) | The five lines of the decision map written; every relied-on record listed under `## Records` and visible to the persona (`yes`, or confirmed in the portal chat); one answer once found; `design_gate.py <label>` says PASS (the sketch's midpoint inside the horizon, every pre-check answer stored and read) | More research; a different angle on the storyline; more real work if the horizon is short |
| 2 | Universe | `/create-injection <label>`; you run the SQL in Universe Explorer, compare `_changelog` with the preview, **Save & Next**; paste SQL and changelog on Injection SQL & Changelog | No `BLOCK`; every `WARN` fixed or understood; the preview matches what you meant | Step 1 if the design cannot be seeded |
| 2a | Friction *(only for Error Recovery or Async Tool Calls)* | `/create-error-async <label>`; select the async tool on Async Wait Configuration if the task is Async | The fallback or wait path exists in the data; no forced error on a tool whose access denial matters | Step 1 |
| 2b | Files *(only when the scenario needs one)* | `/create-reference-files <label>`; upload in the builder | Every fact in the file holds at the slice clock; the file does not give the answer | Drop the file |
| 3 | Prompt writing (prep) | `/create-prompt-writing <label>` | You have read the brief | Step 1 or 2 if the brief shows a gap |
| 3w | **Prompt** | You write `04_Prompt.txt`, every word, or `draft` writes it openly | | |
| 3c | Prompt check | `/create-prompt-writing <label> check` | No finding left that you have not fixed or deliberately kept; Claude's reading finds one defensible answer | Step 3w; step 2 if the defect is in the data |
| 3g | Certify and attest | `stage_gate.py <label> prompt --paste`; `stage_evidence.py <label> prompt make` and `role-review` | The LOCAL block is pasted into `Working_Files/self_review/prompt.md` and the attestation is current | Step 3w |
| 3e | Evals | `/injection`, then `/prompt`; ask the four self-check questions of guideline 04 section 4 in the portal chat first | PASS, or NON-FAIL with a complete run; pass screens saved | `/prompt` FAIL → fix the root, usually in the data (step 2), not by adding rules to the prompt |
| 4 | Pre-check | Platform: 1 Fable 5.2 and 1 GPT 6.2 Astra run at max effort; save both files in `06_PreCheck_Trajectories/`; `/create-hardening <label>` | Both runs finished and clean; at least one model fell for the trap on substantive work | Step 1 and 2: deepen the trap in the universe, then `/injection` → `/prompt` → pre-check again |
| 4e | Hardness | `/hardness` with the run files attached | PASS or NON-FAIL; pass screen saved | Step 1 |
| 5 | Baseline | Platform: trigger 2 Fable 5.2 and 2 GPT 6.2 Astra rollouts; **click Next, do not wait** | Triggered | |
| 6 | Oracle Event writing (prep) | `/create-oe-writing <label>` (while the baseline runs) | Every record in the ledger found and readable by the persona | Step 1 or 2 for a record that is missing or unreadable |
| 6w | **Oracle Events** | You type `08_Oracle_Events.md`, or `draft` writes it openly (pasting is still blocked in the builder, so a draft is retyped) | | |
| 6c | OE check | `/create-oe-writing <label> check` | No finding left; Claude's reading finds the path complete and every `Expected:` value in the ledger | Step 6w |
| 6g | Certify and attest | `stage_gate.py <label> oe --paste`; `stage_evidence.py <label> oe make` and `role-review` | The LOCAL block is pasted into `Working_Files/self_review/oe.md` and the attestation is current | Step 6w |
| 7 | Human time | You type the buckets, or `draft` writes them; `/create-humantime <label>` | Every OE in exactly one block; the stated total is the sum; the midpoint is inside the horizon | Regroup honestly, or change the scenario; never tune a bucket |
| 7e | Eval | `/oe` | PASS; pass screen saved | Step 6w or 7 |
| 8 | Rubric writing (prep) | `/create-rubric-writing <label>` | You have read the gradable facts | |
| 8w | **Criteria** | You write them in the Criteria Builder (or type the `draft` rows); copy View Rubrics JSON into `09_Rubrics.json` | | |
| 8c | Rubric check | `/create-rubric-writing <label> check` | No finding on a parent; no negative row; the tally inside the V3 caps; a row that passes only if the agent avoided the planted failure mode | Step 8w |
| 8g | Certify and attest | `stage_gate.py <label> rubric --paste`; `stage_evidence.py <label> rubric make` and `role-review` | The LOCAL block is pasted into `Working_Files/self_review/rubric.md` and the attestation is current | Step 8w |
| 8e | Eval | `/rubric` | PASS or NON-FAIL; pass screen saved | Step 8w |
| 9 | Verifier | Platform: confirm all 4 rollouts finished with no errors, run Run Verifiers — Baseline once; save the run files in `07_Baseline_Trajectories/`, paste the results into `10_Verifier_Results.md` | All 4 completed | Re-run an errored rollout |
| 10 | All-fails | `/create-allfail <label>` drafts `11_AllFail_Audit.md`; you enter the justifications on Rate All-Fail Rubrics — BASELINE and fix any invalid row | Every all-fail row has a block or a not-justified line; fewer than 2 invalid (aim for none) | Step 8w for a broken row, then `/rubric` and the verifier again |
| 11 | Difficulty | `/create-difficulty <label>`; compare with Baseline Difficulty Statistics | 4 completed rollouts; average weighted reward ≤ 80%; pass@1 ≤ 26%; one layer of dependencies; the failure-mode row caught failures | Fix unfair rows first; if still too easy, `/create-hardening` on the baseline runs, then step 1 |
| 12 | Submit | `/task-status <label>`; run the guideline 11 section 7 checklist; submit; `/task-archive <label>` | `ready to submit`: every review passes on the current files, every pass screen is saved, the numbers are inside the bar | The step the status names |

"Finished and clean" for a run means: the export has a final result, one model answered
throughout, every call has a result, and no server error hit a task that has no Error Recovery.
A tainted run is run again, not argued from.

## After every portal round

```sh
python3 -I Task_Authoring/tools/task_report.py <report file> --task <label>
```

or `/task-report <file>`. Do it for a PASS as well as a FAIL, and **before** you edit the reviewed
file: the report is stored byte for byte in `portal_reports/`, its findings are matched to the rule
register, and the verdict is paired with the local check that read exactly those bytes. That pair
is how a local check earns the right to block.

Reading a FAIL (guideline 04 section 5): change only what failed, and settle it in the data where
you can. Reviews are deterministic; do not re-run one unchanged.

| Verdict | Counts as a pass for |
|---|---|
| PASS | every review |
| NON-FAIL with a complete run | `/injection`, `/prompt`, `/hardness`, `/rubric` |
| NON-FAIL on `/oe` | Unsettled. Guideline 11 says `/oe` returns only PASS or FAIL; the `/oe` review skill can score a middle value. `/task-report` records it as stated and marks it unknown; ask a QM |
| FAIL | nothing: a hard block with no override |

## Self-review, stage gates and attestations

Every stage ends with a Self-review, a certification, and an attestation, all of them local. They
live in `Working_Files/` only: none of this text is ever pasted into the task builder, the Eval
Portal chat, or a submitted file, and a gate block is labelled `LOCAL, not a portal verdict` for
exactly that reason.

- **Self-review** (`Working_Files/self_review/<stage>.md`, one file per stage): the strongest case
  that each PASS judgement is wrong and each FAIL judgement is a false positive, each resolved
  with a record pointer. The minimum is object-derived, not word-counted: one counter-reading per
  decision-map record, per Oracle Event `Expected:` value, and per rubric parent row, each naming
  an id that resolves in the slice or the replay. For a drafted file, only counter-readings by a
  reviewer other than the drafter count. Re-verified values are compared with the fact ledger
  mechanically.
- **Stage gate** (`python3 -I Task_Authoring/tools/stage_gate.py <label> <stage> [--paste]`):
  certifies the stage's own local check against the current bytes, checks the chain (an upstream
  stage's pasted block must exist and still match the bytes on disk) and the Self-review. On a
  LOCAL PASS, `--paste` writes the block under `## Self-review` in
  `Working_Files/self_review/<stage>.md`. The block never appears in a submitted file, and pasting
  it never changes any artifact's hash.
- **Attestation** (`python3 -I Task_Authoring/tools/stage_evidence.py <label> <stage> make`):
  a content-addressed record of the check verdict and the sha256 of the files it read, addressed
  by the sha256 of its own body. `/task-status` reads attestations as a second channel and only
  ever adds a WARN line from them (Rule H): the hash gate stays the source of truth, and a stale
  or missing attestation never blocks.

## Repair protocol after a report

File the report with `/task-report` first, before any edit. Then fix like this:

1. Paste the report's Fix List text unchanged into `Working_Files/repairs/<review>_r<round>.md`;
   do not paraphrase it.
2. Never rewrite a row the reviewer passed. The one exemption: a row the all-fail audit finds
   invalid is fixed, not justified (`/create-difficulty` states it the same way).
3. Re-check only the rows you touched.
4. Sweep every sibling of a defect in the same round: a wording defect found in one prompt line
   is looked for in the Oracle Events and the rubric before you run anything again.
5. Re-run the review only on the edited files; a review is deterministic, so never re-run one
   unchanged.

## The re-run cascade

A pass screen must belong to the version you submit. If you revise an artifact after passing,
re-run what depends on it (guideline 11 section 6). `/task-status` tracks this from file hashes.

| If you edit | Re-run, in order |
|---|---|
| Injection SQL | Re-inject and Save in the Explorer → `/injection` → `/prompt` → new pre-check and `/hardness` → 4 new baseline runs → `/oe` → `/rubric` → verifier |
| Prompt | `/prompt` → new pre-check and `/hardness` → 4 new baseline runs → `/oe` → `/rubric` → verifier |
| Oracle Events or time buckets | `/oe` → `/rubric` only if the rubric changed too |
| Rubrics | `/rubric` → verifier on the current 4 baseline runs |

Putting the reviewed bytes back restores the pass. So before editing a file that has passed, run
`/task-status` and count what the edit will cost.

## Transfer to the platform

You perform the transfer and all Eval Portal work. The pipeline prepares and checks the files; it
uploads nothing.

| File in the task folder | Where it goes |
|---|---|
| `00_Assignment.md` | Nothing to enter: the builder fixes all ten axes. It is your copy of them |
| `01_Universe_Inject.sql`, `01_Changelog.md` | Run in Universe Explorer, verify `_changelog`, Save & Next; paste both on Injection SQL & Changelog. Save the same SQL in the Eval Portal |
| `03_Error_Async_Config.txt` | Your record of Error Injection (automatic) or of the tool selected on Async Wait Configuration |
| `02_Reference_Files/` | Reference Files in the builder, and attached again in the Eval Portal for `/prompt` and `/oe` |
| `04_Prompt.txt` | Write Prompt; the exact same text in the Eval Portal |
| `06_PreCheck_Trajectories/` | Downloaded from the two pre-check runs; attached in the Eval Portal for `/hardness` |
| `08_Oracle_Events.md` | Oracle Events, typed (pasting is blocked) |
| `05_Human_Time.md` | Human Time (OE Buckets): the work blocks and the low and high totals |
| `09_Rubrics.json` | Comes **from** the builder: copy View Rubrics JSON into this file, unchanged, and give the same JSON to `/rubric` |
| `07_Baseline_Trajectories/`, `10_Verifier_Results.md` | Downloaded and copied from the baseline runs and Run Verifiers — Baseline |
| `11_AllFail_Audit.md` | Drafted by `/create-allfail`; the justifications you enter on Rate All-Fail Rubrics — BASELINE |
| `pass_screens/` | The full pass screen of each review, with the EVP code readable, uploaded on the matching Screenshot Upload step. Name each file after its review (`prompt_pass.png`) |
| `portal_reports/` | Every report the portal returns, filed with `/task-report` |

## Open questions the checks had to take a side on

Two documents disagree in a few places. Each is listed under `conflicts` in the rule register with
both quotes. Until a QM or a portal report settles them, the checks do this:

| Question | What the checks do |
|---|---|
| May a rubric hold a negative row? Guideline 09 allows guarded ones and shows two in its own example; the `/rubric` review skill fails every negative row | Flag every negative row. An affirmative row satisfies both documents |
| Is there a Bucket 0, and does A start at 0.1 h? Guideline 06 says yes; the `/oe` review skill and the Changes notes list A to F only, A from 0 | Follow the review skill; show both sums; say which one a stated total matches |
| Can `/oe` return NON-FAIL? | Record it as stated; do not count it as a pass |
| Is a reversal in a later reply of the same thread a working trap? Guideline 04 lists it; in the earlier project a thread read returned the correction with the original | Do not rest a task on it alone. `/create-hardening` shows whether each run opened the reply |

## Rules that cost the most cycles

- **Put the difficulty in the records, never in the prompt.** A vaguer prompt fails Unique Ground
  Truth; a deeper trap in the data does not.
- **Check visibility before you design around a record.** The search and the Explorer show
  everything; the agent sees only what the persona can read. At S1 and S2 only two seats own a
  mailbox.
- **Nothing presented as past may be dated after the slice clock.** That holds for seeded rows,
  the prompt, the Oracle Events and reference files alike.
- **File every report before you touch the file it reviewed.** Otherwise the verdict cannot be
  tied to the bytes it judged.
- **Count the cascade before an edit.** An SQL edit after `/rubric` passed costs all five reviews,
  six new runs and the verifier.
- **Do not wait for the baseline.** Trigger the four rollouts and write the Oracle Events and the
  rubric while they run.
- **Fairness first, then difficulty.** Fix a broken all-fail row and re-run the verifier before
  reading the average. A fair task that is too easy is hardened in the universe; never delete
  valid rows or add unfair ones.
- **A tainted run is not evidence.** A server error on a task with no Error Recovery, a fallback
  model or a cut-short export means: run it again.
- **No em dashes in anything submitted.** This workspace's own rule, not the portal's
  (`references/Docs/Owner_Rules/OWNER_RULES.md`): an em dash reads as model-written text. The
  prompt, Oracle Events, human-time, rubric, SQL and all-fail checks each block on one and quote
  the words around it. Such a block is not a prediction that the portal will fail the file.
- **A local PASS is not a portal pass.** The checks see structure and wording. One answer, a
  complete path and a fair rubric are read by Claude, by you and by the portal.
- **Never get round a check.** A warning becomes blocking only through `backtest.py promote`,
  after the portal has confirmed it twice; a warning you believe is wrong is a reason to file the
  report that proves it, not to silence it.
- **The readers have not seen PY-9 files yet.** The report, run-file and verifier readers were
  fitted to the earlier project's files. On the first real file of each kind, compare what the
  tool printed with the file, and say what it misread.
- **Lessons from the earlier project are leads, not rules.** They are in
  `references/Docs/Prior_Pipeline/LESSONS.md`, marked unconfirmed. Where one disagrees with a PY-9
  document, PY-9 wins.
