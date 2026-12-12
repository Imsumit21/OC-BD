# Task builder: the Human Time step

The text the task builder shows on its Human Time step, word for word, as the owner pasted it on
2026-12-11. The step has three required fields. `05_Human_Time.md` holds one part per field, under
the field's own name, and `/create-humantime` checks them (`tools/oe_check.py --time`).

This is the platform's own wording, kept unchanged so the register can cite it. The one em dash in
it is the builder's; nothing a task submits may hold one (owner rule O01).

Where it differs from guideline 06 (`Docs/text/06_horizon_human_time_buckets.txt`), the builder
wins, because it is the form the task is entered in:

| Question | Guideline 06 | The builder's fields |
|---|---|---|
| Is there a Bucket 0? | Yes, for API-only steps and retries | No: buckets A to F; fold those steps into the surrounding work block |
| Low end of Bucket A | 0.1 h | 0 h |
| Where the totals go | One breakdown with its totals | Two fields of their own: the low end and the high end, in hours |

## OE time buckets

> Bucket your OEs by realistic human work block: one line per OE or dash range with exact-case "Bucket <A–F>" on the same line (e.g. "OE 1 → Bucket A", "OE 23–36 → Bucket A", "OE 37 → Bucket D"). NEVER use comma or "to" lists ("OE 1, 2, 3" or "OE 1 to 3" breaks the parser and drops OEs 2–3) or lowercase "bucket". Every OE 1..N must appear once (no gaps, no double-counting) and match your Oracle Events field. Buckets (capable employee by hand, no AI — see Tab 6 for 6×6 Quillfern competency anchors): A = 0–15 min (0–0.25 h, single-source read/lookup, 1-line link post, or fast mechanical UI batch like sharing 1 doc with 15–20 people or toggling 10–15 ticket statuses), B = 15–30 min (0.25–0.5 h, focused 1–2 source check like ~10-msg thread/single contract/small hotfix PR, simple error-recovery fallback, or ~5–10 quick writes), C = 30 min–1 h (0.5–1.0 h, noisy thread/channel audit, 2–3 source cross-check, triaging 5–8 P1 bugs, or drafting 1 sensitive email / 3 tailored follow-ups), D = 1–2 h (1.0–2.0 h, 3+ app audit, ~10 tickets vs. PRs/staging, medium non-trivial PR review, notice/FAQ or test plan, or 30–50-question vendor questionnaire), E = 2–4 h (2.0–4.0 h, deep cross-system/PR/ledger forensic audit, multi-source reconciliation across dozens of records / 5+ systems, or launch-readiness doc / board pre-read), F = 4–6 h (4.0–6.0 h, major multi-hour workstream: borrowing-base rebuild, cap-table diligence package, end-to-end vendor wind-down, Luca Ultimate engineering handoff doc, 20+ personalized closure letters, full product spec or pivot/runway re-plan). Fold UI-free API lookups and retries into the surrounding work block instead of padding. An LLM check reviews these buckets.

## Total human time, low end (hours)

> Total, low end: add the low end of every work-block bucket (A = 0, B = 0.25, C = 0.5, D = 1, E = 2, F = 4). Example: OE 1 → Bucket B (0.25–0.5 h), OE 2–5 → Bucket D (1–2 h). Total = 0.25 + 1 to 0.5 + 2 = 1.25–2.5 h.

## Total human time, high end (hours)

> Total, high end: add the high end of every work-block bucket (A = 0.25, B = 0.5, C = 1, D = 2, E = 4, F = 6). The range from low to high must fit your horizon (midpoint inside the band; slight low/high overhang is fine): normal 2–4 h, medium 4–15 h, long 20–50 h.

## The anchors, one bucket per row

The same anchors as the first field gives them, set out for reading. The builder's LLM check reads
each work block against them.

| Bucket | By hand, no AI | Low to high (h) | What a block of this size is |
|---|---|---|---|
| A | 0–15 min | 0–0.25 | A single-source read or lookup, a 1-line link post, or a fast mechanical UI batch (sharing 1 doc with 15–20 people, toggling 10–15 ticket statuses) |
| B | 15–30 min | 0.25–0.5 | A focused check of 1–2 sources (a thread of about 10 messages, a single contract, a small hotfix PR), a simple error-recovery fallback, or about 5–10 quick writes |
| C | 30 min–1 h | 0.5–1.0 | A noisy thread or channel audit, a cross-check of 2–3 sources, triaging 5–8 P1 bugs, or drafting 1 sensitive email or 3 tailored follow-ups |
| D | 1–2 h | 1.0–2.0 | An audit across 3 or more apps, about 10 tickets against PRs and staging, a medium non-trivial PR review, a notice, FAQ or test plan, or a vendor questionnaire of 30–50 questions |
| E | 2–4 h | 2.0–4.0 | A deep cross-system, PR or ledger forensic audit, a multi-source reconciliation across dozens of records or 5 or more systems, or a launch-readiness doc or board pre-read |
| F | 4–6 h | 4.0–6.0 | A major multi-hour workstream: a borrowing-base rebuild, a cap-table diligence package, an end-to-end vendor wind-down, the Luca Ultimate engineering handoff doc, 20 or more personalized closure letters, a full product spec or a pivot or runway re-plan |
