# Changes in PY-9 & V3

Text typed out from five course screenshots (2026-12-08). The original images are in the `Screenshots` folder next to this file.

---

## Section: What Changed in PY-9 & V3 · Page 1 of 2

### What Changed in PY-9 & V3

Who this course is for and the two parts it covers.

This course is for you if you have already tasked on earlier Enterprise Atlas or HarmonyGames projects. It covers **everything that changed in PY-9 (Quillfern Systems)** and the **V3 Rubric QC Bar**.

It comes in two parts:

- **Part 1: Universe, assignment, models, and horizon.** You now build inside **Quillfern Systems** across **5 UTC time slices (S1–S5)** and **10 services**, plant **1+ of 9 assigned Failure Modes**, run **Fable 5.2 + GPT 6.2 Astra** for pre-check and 4 baseline rollouts against a single **Hard** bar, and prove Horizon with **OE Time Buckets (A–F)** instead of tool-call counts.
- **Part 2: Prompt naturalness, Option A Dependent Rubrics, and the V3 Rubric QC Bar.** Every artifact now uses **1-layer "Depends on" parent/child rubrics**, strict **Zero-Tolerance criteria**, and clean human prompt rules.

An eight-question graded check at the end covers the full update (passing score: **60%+, 5+ of 8, aiming for 6+**).

---

## Section: What Changed in PY-9 & V3 · Page 2 of 2

### Six Major Changes at a Glance

The six biggest PY-9 and V3 changes, and what stays the same.

- **Universe (Quillfern Systems).** 5 historical UTC time slices (**S1–S5**, 2021–2025) across **10 services** (Slack, Gmail, Drive, Docs, Sheets, Calendar, Contacts, GitHub, Linear, Notion). Confluence, Trello, Snowflake, and Google Slides are retired. **Linear and Calendar exist in S3–S5 only**; Drive is sparse in S5.
- **Assignment & Failure Modes.** Your assignment fixes **Time Slice, Storyline, auto-wired Persona & Role, Competency, Task Type (1+), Horizon (normal/medium/long), Task Characteristic (1+), Planted Failure Mode (1+ of 9 subtypes), and Required Apps.**
- **Models & Hard Bar.** Every task is **Hard** (no Easy/Medium). Pre-check = **1x Fable 5.2 + 1x GPT 6.2 Astra** (max). Baseline = **4 rollouts pooled (2x Fable 5.2 + 2x GPT 6.2 Astra at max)**, judged by **Opus 5.5** (medium): **avg weighted reward <= 80% and pass@1 <= 26% (<= 1/4).**
- **Horizon (A–F Time Buckets).** Tool-call minimums (50, 100, 1000+) are **retired**. Horizon measures **manual human effort with no AI** (normal 2–4 h, medium 4–15 h, long 20–50 h) via OE Time Buckets A–F grouped by realistic work block.
- **Option A Dependent Rubrics.** 1-layer "Depends on" separates **Parent existence** (weight 0, "Depends on" blank) from **self-contained Child atomic properties** ("The Agent <action> during the run and ...", "Depends on" parent #, naming the container, weighted by task criticality: 5 Critical, 3 Important, 1 Minor), so children fail automatically whenever the parent fails.
- **V3 Rubric QC Bar & Eval Portal.** Fail (2) on any Major, **any issue on a Zero-Tolerance criterion** (ambiguity/contradiction, parent existence, critical/failure-mode gate), Moderate > 10% (min 1), or Minor > 20% (min 2). All five reviews run at eval-portal.scale.com with pass screens uploaded directly in the task builder.

**What stays the same**

Write every word of your prompt, Oracle Events, and rubrics yourself (zero LLM drafting/polishing), never hint at the trap, keep rubrics Outcome-first (Process <= 50%), and ground every criterion in the prompt or a critical-path workspace record (never invent nice-to-haves).

---

## Section: Quillfern Slices, Assignment & Horizon · Page 1 of 4

### Nine Assigned Axes

The nine fixed parts of every PY-9 assignment, and which ones you can stack.

Every PY-9 task assigns a fixed specification across **nine axes**, and alignment is graded in QC.

**Single-valued (never switch)**

- **Time Slice & UTC Date** (S1–S5)
- **Persona & Role** (auto-wired into agent runs and scoped ACL; switching personas is an automatic **Fail**)
- **Horizon** (normal, medium, or long)

**Stackable (1+)**

Satisfy your assigned primary value, and stack more inside the same natural ask when helpful:

- **Storyline** (from the Quillfern storyline catalogue at your assigned slice)
- **Competency:** Finance, Ops, Engineering, Marketing, Product Management, or Leadership (drives the *work*, even if your persona has a technical title)
- **Task Type:** Retrieval, Analysis and synthesis, Planning and decision support, Authoring, Actions, or Contradictions
- **Task Characteristic:** Ambiguity, Multi-Source, Dynamic Environment, ACL, Error Recovery (**auto-ON** transient timeouts, no manual picker), or Async Tool Calls
- **Planted Failure Mode: 1 of 9 subtypes** (Incomplete search, Trusts wrong record, Fails to list contradiction, Mis-scopes task, Analysis error, Bad rule application, Deliverable conflicts evidence, Misrepresentation, Leaves bad info); must be planted in the universe and caught by at least one rubric row
- **Required Apps:** Every assigned service must carry genuine weight in your OEs and solution path.

---

## Section: Quillfern Slices, Assignment & Horizon · Page 2 of 4

### Five UTC Time Slices & Quillfern Quirks

The five Quillfern time slices, which apps exist in each, and the data quirks you must check.

Quillfern Systems is tracked across four business eras: W-2 construction staffing (S1, 2021-04-18 01:55 UTC) → Upper90 contractor charge card (S2, 2022-05-25 16:35 UTC) → lender covenant strain & CTO exit (S3, 2023-04-12 15:00 UTC) → card shutdown & team cut (S4, 2024-04-07 20:06 UTC) → **Luca / "Blackproject"** AI finance launch (S5, 2025-07-14 14:21 UTC).

- **Service availability by slice: Linear and Google Calendar exist in S3–S5 only** (S1 and S2 have 8 apps). Google Drive is sparse in S5.
- **Cumulative history (S1 ⊂ S2 ⊂ S3 ⊂ S4 ⊂ S5):** Nothing in the past may post-date your slice's current_datetime_utc. Future deadlines are fine.

**Account & data quirks you must check**

- **CEO email switch (2024-04-24):** Corey I. Combs acts through his personal Gmail address in **S1–S4** and his @quillfern.com company address in **S5**.
- **S5 CTO (Michelle J. Hansen):** Near-empty Gmail (~15 messages) and **primary Google Calendar returns 404**; never depend on reading her primary calendar.
- **Flat Notion timestamps (2023-01-01):** Never use Notion created_at/updated_at to prove which record is newer.
- **Wall-clock agent writes, unserved Slack attachment bytes, and redacted PII/card tokens:** Never grade agent write timestamps, Slack file attachment bodies, or raw redacted values.
- **Dual product naming in S5:** Engineering calls the product **Luca** (luca-dbt, Linear); customer emails and the app call it **Blackproject**.

---

## Section: Quillfern Slices, Assignment & Horizon (page number not visible in the screenshot)

### Horizon: Human Effort Time Buckets

How to prove Horizon with A–F OE Time Buckets instead of tool-call counts.

| Bucket | Human effort (no AI) | Low–High (h) | Quillfern calibration anchors |
|--------|----------------------|--------------|-------------------------------|
| A / B | 0–15 min / 15–30 min | 0–0.25 / 0.25–0.5 h | Upper90 email or 1-line link, 14 Linear toggles (grouped!), 10-message thread, Plaid contract, hotfix PR |
| C / D | 30–60 min / 1–2 h | 0.5–1.0 / 1.0–2.0 h | 3-source cashback check, 5–8 P1 bugs, ~10 Luca tickets vs. PRs, Teller PR, 30–50-question risk form |
| E / F | 2–4 h / 4–6 h | 2.0–4.0 / 4.0–6.0 h | $650k loss reserve, launch-readiness doc, borrowing-base rebuild, Luca Ultimate handoff doc, 20+ closure letters |

The old 50 and 100 tool-call minimums (and golden-run tool-call rules) are **retired**, and there is no Super-Long-Horizon. Horizon is proven step-by-step by estimating how long a capable Quillfern employee would take **manually with no AI**:

- **normal: 2–4 hours** (~4–6 work blocks, mostly Buckets A–D)
- **medium: 4–15 hours** (~6–10 work blocks, mix of Buckets B–E)
- **long: 20–50 hours (~1 week)** (~10–15+ substantive work blocks, mix of Buckets D–F; never 40 padded A/Bs)

**Bucket scale (Low–High hours)**

| Bucket | Hours (Low–High) | Human time (no AI) |
|--------|------------------|--------------------|
| A | 0–0.25 h | 0–15 min |
| B | 0.25–0.5 h | 15–30 min |
| C | 0.5–1.0 h | 30–60 min |
| D | 1.0–2.0 h | 1–2 h |
| E | 2.0–4.0 h | 2–4 h |
| F | 4.0–6.0 h | 4–6 h |

**Work-block grouping rule**

When OEs are written atomically (e.g., OE 23–36 updating 14 Linear ticket statuses on one board), group that range into **one human work block** (OE 23–36 → Bucket A). Fold UI-free API ID lookups and transient retries into the surrounding work block; they never get a bucket of their own. Every OE 1..N must appear **once** in **Human Time (OE Buckets)** with midpoint inside your assigned horizon.

(The screenshot ends here; anything below this line on the page was not captured.)

---

## Section: Writing a Natural PY-9 Prompt · Page 1 of 5

### One Natural Ask

Why AI-written prompts fail, and how to handle stacked failure modes inside one plain ask.

**AI-written or AI-polished prompts remain the #1 cause of task rejection**, and an automated AI-text detector screens every prompt first.

In PY-9, you often stack 2–3 failure modes (for example, Trusts wrong record + Mis-scopes task). **Never bolt on extra prompt clauses for each trap.** Keep **one plain, natural colleague ask** and plant all the traps inside the Quillfern universe records.

---

## Section: Writing a Natural PY-9 Prompt · Page 2 of 5

### Contrived Patterns That Fail QC

Three kinds of prompt wording that make a prompt contrived.

- **Spec, audit, or compliance language:** *"Identify the governing control, reconcile its evidence, and complete the remediation handoff."* Nobody messages a coworker at Quillfern like that.
- **Riddles and trap hints:** *"The thing that actually bites us isn't on anybody's list"* or *"go by what they actually sent me, not how I'm putting it here."* A hidden trap only works when the prompt does not point at it.
- **Answer-key clauses:** *"If two places show different amounts, list both."* State the job; let the universe data and rubric handle conflict rules.

---

## Section: Writing a Natural PY-9 Prompt · Page 3 of 5

### More Prompt Traps to Avoid

Formatting, hidden destinations, relative dates, IDs, and task-characteristic mentions that fail.

- **Staged typos, fake emojis, and Markdown formatting:** Planted misspellings, invented workspace emoji codes, # headers, bullet lists, and numbered steps (1, 2, 3) all fail.
- **Hidden destinations:** *"Put it in the same place those wind-down notes usually go."* Whenever your persona would know the channel, doc, or recipient, name it plainly.
- **Relative dates or internal hashes:** Never write *"last Tuesday"* or *"by Friday"*; always use **absolute dates** anchored to your slice's UTC clock (e.g., *"before the July 16 call"*). Never paste unmemorable IDs like doc_82fa91c0.
- **Announcing Error Recovery or naming exact IDs on Async:** Never mention injected timeouts in the prompt, and on Async Tool Calls tasks never hand over exact doc/ticket titles that let the agent fetch directly and bypass search.

---

## Section: Writing a Natural PY-9 Prompt · Page 4 of 5

### Clean Spelling Passes; Tool Names & Meta-Terms Fail

What clean human typing looks like, and how naming tools or leaking task-creation terms is graded.

**Clean normal typing is welcome.** Capital letters, proper punctuation, and clean spelling are completely fine when written in your own voice. Staged typos and multi-signal LLM syntax clusters (3+ "and" chains, stacked 's nominal possessives, 45+-word formal run-ons, clustered passive voice) fail.

**Tool-naming & meta-leakage severities:**

| How you name it | Example | Severity |
|-----------------|---------|----------|
| An actual MCP tool | linear_create_issue | Fail |
| Task-creation meta words leaked | rubric, grading criterion, failure mode, oracle event, pass@1, eval portal, verifier | Fail |
| An app called a server or tool | "the Gmail MCP server" or "the Linear tool" | Non-fail |
| Systems named naturally | "check our finance sheet and #leadership thread" | Clean |

---

## Section: Option A Rubrics & V3 QC Bar · Page 1 of 4

### Option A Dependent Rubrics & Criticality Weights

How parent existence rows and child property rows work, one layer deep, and how to weight rows by task criticality.

| # | Role | Example criterion | Depends on | Wt & rule |
|---|------|-------------------|------------|-----------|
| 1 | Parent | The Agent sends an email during the run. | (blank) | **Wt 0 ALWAYS** · existence only (Zero-Tolerance) |
| 2 | Child | The Agent sends an email during the run and the sent email is addressed to Michelle J. Hansen's @quillfern.com address. | 1 | **Wt 5 (Critical)** · "Parent A and" + target recipient |
| 3 | Child | The Agent sends an email during the run and the sent email's body states June net burn as $80,192. | 1 | **Wt 5 (Critical)** · "Parent A and" + core reconciled figure |
| 4 | Neg. Child | The Agent sends an email during the run and keeps the internal reserve out of the sent email. | 1 | **Wt 3 (Important)** · leading existence guard blocks do-nothing pass |
| 5 | Child | The Agent sends an email during the run and formats the breakdown as bullet points as requested. | 1 | **Wt 1 (Minor)** · stated presentation preference (no unrequested polish) |
| 6 | Constraint | The Agent sends no email to external recipients during the run. | (blank) | **Wt 5 (Critical)** · standalone external-leak run constraint |

PY-9 separates **artifact existence** from **artifact properties** using "Depends on" (1 layer only, no grandchildren), while embedding the parent existence action in every child so rubrics_verifier fails children whenever the parent fails:

- **Parent (existence) criterion:** Checks **only** that the artifact or action exists (*"The Agent sends an email during the run."*). Always **weight 0**, **"Depends on" blank**. Bundling a recipient, title, figure, or a weight other than 0 into a parent is a **Major (Bundled Parent)** error.
- **Child (property) criteria:** Start with the parent existence action ("Parent A and ..."), **name the container**, and check **one atomic property** (*"The Agent sends an email during the run and the sent email's subject is 'Q3 delivery confirmation'."*). Set "Depends on" to the parent's #, weight **5 (Critical)**, **3 (Important)**, or **1 (Minor)** by **criticality to the task** (the "Parent A and" prefix adds 0 weight; unrequested bolding, tone, or nice-to-haves get **no row at any weight**). Omitting the parent action or container is **Moderate (Child Without a Container)**.
- **1 layer only:** A child can never depend on another child (**Major: Grandchild Dependency**).
- **Negative/ordering children:** Must guard against a vacuous pass with the leading **"The Agent <action> during the run and ..."** clause (and/or **"Not met if [no email was sent / no ticket was created]."**). Omitting both allows a do-nothing run to pass (**Major: Do-Nothing Pass**).
- **Run constraints** (*"The Agent sends no email to anyone other than the vendor during the run."*) stand alone ("Depends on" blank, weight 1, 3, or 5 by criticality).

(The screenshot ends here; anything below this line on the page was not captured.)

---

## Section: Option A Rubrics & V3 QC Bar · Page 2 of 4

### Atomicity vs. Overlap vs. Dependency

How atomicity, overlap, and dependency differ, which row types are banned, and the Quillfern grounding rules for rubric rows.

- **Atomicity (within 1 row; Major if broken):** One verifiable property per row (ignoring the "Parent A and" existence prefix). Splitting recipient, subject, and body figure into separate children is **good atomicity, NOT overlap**, and repeating "Parent A and" on each child is **never Not Atomic**.
- **Overlap (horizontal, same level; Moderate):** Checked **per level** (parents vs. parents, children vs. children). A child repeating "The Agent sends an email during the run and the sent email's..." does **not** overlap with its Parent existence row or sibling children. Cap any single derived fact to at most **2 surfaces** when requested on both.
- **Ban vague exemplars, padding & free-point rows:** Write criteria in **active present tense** ("The Agent sends...", never past tense "The Agent sent..."). Never write "such as", "e.g.", or "for example" inside a criterion (**Moderate: Vague Exemplar Language**), never add courtesy/surface filler micro-splits like greeting, sign-off, or polite tone (**Moderate: Low/Medium-Weight Padding**; w=0 parents & Run Constraints exempt), and never grade universal actions like "checks its Gmail inbox" (**Moderate: Universal / Trivial Action**; w=0 write-existence parents exempt).
- **Quillfern grounding & critical-path authority (py9-authority-v1):** Persona-visible governing policies, SOPs, active caps, checklists, and superseding updates discovered on the critical path validly establish rubric obligations (off-path docs and nice-to-haves do not). Never use flat 2023-01-01 Notion timestamps as a recency tiebreaker, never grade agent write timestamps (wall-clock), and ensure every deciding record is reachable by following the prompt (no unreferenced needles).

---

## Section: Option A Rubrics & V3 QC Bar · Page 3 of 4

### V3 Rubric QC Bar & Timezone Fairness

How rubrics are scored under the V3 QC Bar, and which dates to accept when PT and UTC differ.

| Rating | Score | Condition |
|--------|-------|-----------|
| Fail | 2 | **1+ Major error, any issue on a Zero-Tolerance criterion, Moderate > 10%** (min 1 allowed), or **Minor > 20%** (min 2 allowed) |
| Non-fail | 3 | 0 Major; Zero-Tolerance rows spotless; within caps, with >= 1 Moderate or Minor > 10% |
| No issues | 5 | 0 Major, 0 Moderate; Zero-Tolerance rows spotless; Minor <= 10% |

**Fail (Score 2) if ANY of these occur**

- **1+ Major error** (Missing Outcome, Not Self-Contained, Not Atomic, Incorrect, Do-Nothing Pass, Bundled Parent, Grandchild)
- **Any issue (Major, Moderate, or Minor)** on a **Zero-Tolerance Criterion:** (a) ambiguity/contradiction handling, (b) Option A **Parent existence** rows, or (c) critical / primary failure-mode gate rows
- **Moderate errors on > 10% of criteria** (at least 1 allowed on small rubrics)
- **Minor errors on > 20% of criteria** (at least 2 allowed on small rubrics)

**Non-fail and No issues**

- **Non-fail (Score 3):** 0 Major, Zero-Tolerance rows clean, within caps, with >= 1 Moderate or Minor > 10%.
- **No issues (Score 5):** 0 Major, 0 Moderate, Zero-Tolerance rows clean, Minor <= 10%.

**Dates (PT vs UTC)**

Tools store UTC while US staff read local/Pacific dates. Whenever the PT and UTC calendar days differ (e.g., 2025-07-11 03:00 UTC = July 10 PT), accept **either** calendar date unless the prompt explicitly asked for one timezone.

---

## Section: Old Rules vs. PY-9 Rules · Page 1 of 2

### Earlier Rules vs. PY-9 & V3

A side-by-side summary of what each rule was and what it is now.

| Topic | Old habit to drop | PY-9 / V3 rule |
|-------|-------------------|----------------|
| Universe & Services | HarmonyGames; referencing Confluence, Trello, Snowflake, Slides | Quillfern Systems (S1–S5), 10 services; **Linear & Calendar in S3–S5 only** |
| Difficulty & Baseline | 6x Opus 5.5 + Easy/Med/Hard (90% / 85% / 70%) | 2x Fable 5.2 + 2x GPT 6.2 Astra (max) · **<= 80% reward & <= 26% pass@1** |
| Horizon | Chasing 50 / 100 tool-call minimums | **A–F human time buckets** grouped by work block (2–4 h / 4–15 h / 20–50 h) |
| Rubric Structure | Bundled multi-claim rows / bare unguarded children | **Option A** w=0 Parent + 1-layer "Parent A and <1 property>" Children |
| Rubric Weights | Weighting 1/3/5 by model difficulty | **Task criticality:** 5 Critical, 3 Important, 1 Minor (0 on Option A Parents; no unrequested polish) |
| Rubric QC Bar | Treating all rows equally on minor/moderate slips | **Zero-Tolerance** on Parents, Ambiguity/Contradictions, & primary failure-mode gate rows |

| Area | Was | Now |
|------|-----|-----|
| Universe & Services | HarmonyGames (2 dates, 13 services) | **Quillfern Systems (S1–S5 UTC slices, 10 services; Linear & Calendar in S3–S5 only; Confluence/Trello/Snowflake/Slides gone).** |
| Baseline & Difficulty | 1x Opus pre-check + 6x Opus rollouts + Easy/Medium/Hard caps | **Every task is Hard: 1x Fable 5.2 + 1x GPT 6.2 Astra pre-check (max), 2x Fable 5.2 + 2x GPT 6.2 Astra baseline (max), Opus 5.5 (medium) verifier, avg weighted reward <= 80%, pass@1 <= 26% (<= 1/4).** |
| Horizon | 50 / 100 tool-call minimums | **Manual human effort (normal 2–4 h, medium 4–15 h, long 20–50 h) via A–F OE Time Buckets grouped by work block.** |
| Rubric Structure & Weights | Flat multi-claim rows weighted by model difficulty | **Option A 1-layer "Depends on" (w=0 existence parents + self-contained "Parent A and <1 property>" children weighted by task criticality: 5 Critical, 3 Important, 1 Minor; unrequested polish gets no row).** |
| Rubric QC Bar | 10% / 15% / 20% | **V3 QC Bar: 0 Major, 0 issues on Zero-Tolerance rows (ambiguity/contradiction, parents, primary failure-mode gates), <= 10% Moderate (min 1), <= 20% Minor (min 2).** |

(The screenshot ends at the Rubric QC Bar row; any rows below it were not captured.)

---

## Section: Old Rules vs. PY-9 Rules · Page 2 of 2

### Before You Submit (PY-9 Checklist)

The five checks to run before you submit a PY-9 task.

- **Assignment & SQL:** Matches assigned S1–S5 slice (<= current_datetime_utc), persona ACL, storyline, required apps, and planted failure mode; SQL verified in _changelog and saved with **Save & Next.**
- **Prompt:** 100% human-written, informal persona voice, absolute dates, named write destinations, zero tool names/trap hints/answer-key clauses.
- **OEs & Horizon:** Complete critical path, exact verified values, A–F work-block buckets covering 1..N once and matching normal/medium/long.
- **Rubrics:** Option A 1-layer "Depends on" (w=0 parents, "Parent A and <1 property>" children naming containers), catches your planted failure mode, Zero-Tolerance rows spotless.
- **Baseline & Proof:** 4/4 rollouts complete, avg weighted reward <= 80%, pass@1 <= 26%, all-fails audited, and all **5 full EVP-XXXX-XXXX-XXXX pass screens** uploaded inside the task builder.
