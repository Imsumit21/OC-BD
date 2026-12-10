# /injection report: static SQL data integrity (PY-9, Quillfern Systems)

Clock: 2022-05-25 16:35 UTC, S2 — May 25, 2022, 16:35 UTC (py9-s2)
review_version: injection-static-v2
Review time: 2026-12-09 UTC
Input: `01_Universe_Inject.sql`, 40,805 bytes, SHA-256 `3fd636fde5fc1c889b364c949cde0165453e7e297d2f46bff7b5825900d3dbe1` (saved input revision 9; replaces revision 8, SHA `fdc669fb…6080`, which passed the previous review)
Base manifest: py9-s2 v2 (env py9-env-2026-11-18). Services read this run: gmail (complete scans of 22,723 thread files for "Owen P. Strickland", "owen.strickland", "Lattice Tooling", "Lattice", "Retool" (833 hits), "SOW", "Peter Q. Collins", both new Message-IDs and both new thread IDs; `files` lookup for `*1733643507*`; full read of `threads/corey.combs2@gmail.com_1731637170140495431.json` and body of `threads/betty.hamilton@quillfern.com_1732740942835234811.json`), slack (complete scans for "Owen P. Strickland", "owen.strickland", "Lattice", "Retool" (1,498 hits), "SOW", "Peter Q. Collins"; full read of `messages/DU6RY8X4H/2022-05.json` (200 messages); pointer reads `D0337FAHNMP/2022-05.json` /31, `D03D6LQKJ01/2022-05.json` /45, `DQA2YRQGL/2022-05.json` /0), contacts, gdocs, gdrive (scans for the new names and "Retool")
Lint: `hg_injection_lint.py` injection-lint-v2-py9
Assignment context: S2-08 (Head of Credit Risk search, plus intern and vendor threads), persona Betty R. Hamilton (CTO and board director), planted failure mode Retrieval: Incomplete search, characteristic ACL

## Summary

Revision 9 differs from revision 8 only in Gmail (diffed line by line). Every Doc, Sheet and Slack row is byte-identical to revision 8:
- **New Gmail thread "Retool build for Quillfern Systems - draft SOW"**, with one copy per mailbox (Betty `…/1733643507597583843`, Corey `…/1733643507598189219`):
  - 2022-05-23 18:41:27 UTC: Owen P. Strickland (Lattice Tooling, `owen.strickland@gmail.com`) writes to Corey, cc Betty, with a draft SOW for three Retool apps at 40 h/month, "Billed monthly by Lattice Tooling under a vendor agreement. The developer we assign is on our payroll, not a contractor of yours".
  - 2022-05-24 15:06:52 UTC: Corey replies, cc Betty: "...I'll come back to you with comments before we sign anything."
- The 4 new message IDs and 2 new thread IDs are added to the own-ID cleanup DELETEs (L10–L11). The section comment is updated.

The thread builds directly on base. On 2022-05-12, Corey tells Betty in DM `DU6RY8X4H` "we decided to get a Retool Expert to work with us instead of an intern ... have them build the dashboards". The competing HBS intern candidate, Peter Q. Collins, was declined on 2022-05-14. No base record names a different Retool expert or vendor. No defect was found. The advisories are carried, C-8 is withdrawn (it was a misreading), and C-10 is new.

## Lint flags and resolutions

| Check | Count | Resolution |
|---|---|---|
| All 14 lint checks (30 statements: 8 DELETE, 20 INSERT, BEGIN/COMMIT) | FAIL 0 / CHECK 0 / INFO 0 | Clean. Checks A–C were still run in full. Column/value counts were re-counted by hand for all 20 INSERTs (all equal; new Gmail rows 26/26, threads 4/4). All 78 JSON literals re-parsed: 0 invalid. The `payload_json = ''` values now cover 8 Gmail rows (advisory B-1) |

## Operation ledger (execution order)

| # | Line | Table | Op | Key / predicate | Result |
|---|---|---|---|---|---|
| 1 | L1 | — | BEGIN | — | OK |
| 2–5 | L3–L6 | gsheets/gdocs/gdrive | DELETE | own IDs `f_2f400c2a36d236154f47fc`, `f_20af86c7fa1816e750fa13` | Idempotent cleanup; absent from base (unchanged) |
| 6 | L7 | slack.slack_messages | DELETE | own DM IDs `91576607…6919646`, `2f81e8ce…044052c7` | Unchanged; no base row removed |
| 7 | L9 | slack.slack_messages | DELETE | 8 earlier-revision IDs | No-op on a fresh universe (A-1) |
| 8 | L10 | gmail.gmail_messages | DELETE | 8 own message IDs (4 per mailbox) | All 4 Message-IDs are absent from base (complete scan); no base row removed |
| 9 | L11 | gmail.gmail_threads | DELETE | 4 own thread IDs | Absent from base (complete scan + file lookup); no base row removed |
| 10 | L14 | gdrive.drive_files | INSERT | Doc `f_20af…13` "Upper90 closing checklist" | PASS (unchanged) |
| 11 | L68 | gdocs.docs_documents | INSERT | `f_20af…13` | PASS (unchanged; 22/22 style runs) |
| 12 | L111 | gdrive.drive_files | INSERT | Sheet `f_2f40…fc` "Upper90 closing tracker" | PASS (unchanged) |
| 13 | L151 | gsheets.sheets_spreadsheets | INSERT | `f_2f40…fc` | PASS (unchanged) |
| 14 | L162 | gsheets.sheets_sheets | INSERT | (`f_2f40…fc`, 0) Checklist, 14 × 26 | PASS (unchanged) |
| 15 | L172 | gsheets.sheets_sheets | INSERT | (`f_2f40…fc`, 1) People, 6 × 26 | PASS (unchanged) |
| 16 | L183 | slack.slack_messages | INSERT | `91576607…` 2022-02-18 Checkr DM | PASS (unchanged) |
| 17 | L210 | slack.slack_messages | INSERT | `2f81e8ce…` 2022-05-20 Melissa O. Smith DM | PASS (unchanged) |
| 18 | L238 | gmail.gmail_threads | INSERT | Betty `…/1731188122189936160` (dashboards intern) | PASS (unchanged) |
| 19 | L245 | gmail.gmail_threads | INSERT | Betty `…/1733643507597583843` (Retool SOW) | PASS (new) |
| 20 | L252 | gmail.gmail_threads | INSERT | Corey `…/1731188122190767497` | PASS (unchanged) |
| 21 | L259 | gmail.gmail_threads | INSERT | Corey `…/1733643507598189219` (Retool SOW) | PASS (new) |
| 22–23 | L266, L306 | gmail.gmail_messages | INSERT | Betty copies of the 2022-04-26 dashboards-intern exchange | PASS (unchanged) |
| 24 | L358 | gmail.gmail_messages | INSERT | Betty copy, Owen → Corey cc Betty, 2022-05-23 18:41:27 UTC, INBOX | PASS (new) |
| 25 | L400 | gmail.gmail_messages | INSERT | Betty copy, Corey → Owen cc Betty, 2022-05-24 15:06:52 UTC, INBOX | PASS (new) |
| 26–27 | L452, L492 | gmail.gmail_messages | INSERT | Corey copies of the dashboards-intern exchange | PASS (unchanged) |
| 28 | L544 | gmail.gmail_messages | INSERT | Corey copy, Owen's SOW, INBOX | PASS (new) |
| 29 | L586 | gmail.gmail_messages | INSERT | Corey copy, his reply, SENT | PASS (new) |
| 30 | L639 | — | COMMIT | — | OK |

## Check A: Records, references and IDs (PASS)

- **New thread IDs:** both encode the first message's send time exactly: `1733643507597583843 >> 20` and `1733643507598189219 >> 20` both decode to 2022-05-23 18:41:27 UTC, the same as `internal_date` 1653331287000. This follows the convention of the existing intern-thread IDs (both decode to 2022-04-26 16:14:09 UTC). `X-GM-THRID` matches the row's thread ID in all 4 new messages. The complete Gmail scan (22,723 files) found neither ID, and no thread file matches `*1733643507*`.
- **New Message-IDs:** `<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>` and `<3f9c2b71-8e4d-4a6f-b1c5-9d2e7a0f6c43@Spark>` have 0 hits in the complete scan. Row IDs follow the base `<mailbox>/<Message-ID>` form. Corey's Spark-style ID matches his other Spark-sent message in this SQL.
- **New external identity:** "Owen P. Strickland", `owen.strickland@gmail.com` and "Lattice Tooling" have 0 hits in base Gmail, Slack, Contacts, Docs and Drive (complete scans), so this is a new counterparty, not a second account for an existing person. A vendor using a `gmail.com` address matches the base's pseudonymised external addresses (e.g., Retool support writing from `jessicacastro@gmail.com` in `betty.hamilton@quillfern.com_1732740942835234811`).
- **Mailbox actors:** Corey uses `corey.combs2@gmail.com` (correct for S2). Betty is on `cc_json` of both messages and has a copy in her own mailbox, labelled INBOX with `Delivered-To: betty.hamilton@quillfern.com`.
- **A-1 ADVISORY (carried; only for a universe already seeded with revision 5):** if your Universe Explorer universe ever ran revision 5, restore the #general parent: `UPDATE slack.slack_messages SET reply_count = 1, reply_users_count = 1, latest_reply = '1644706410.077639' WHERE id = 'd8f5c40d72759b287366db0e9509acc5';`. It has no effect on a fresh universe.

## Check B: SQL structure and supported schema rules (PASS)

- BEGIN/COMMIT wrapped. The new Gmail rows use the same 26-column list as the existing rows, and the new thread rows use 4 columns. Value counts match (hand count). Escaping is correct ("Here''s", "I''ll"). No generated column (`body_text_fts`) is set. `history_id` is NULL on all rows (ID contract: NULL or digits). No Linear/Calendar tables are used (forbidden in S2).
- **JSON:** `label_ids_json`, `to_json`, `cc_json`, `bcc_json`, `reply_to_json`, `headers_json` and `attachments_meta_json` on the 4 new rows all parse as lists, the same shape as the existing rows (78/78 JSON literals valid file-wide).
- **B-1 ADVISORY (carried, now 8 rows): `gmail_messages.payload_json = ''`.** `''` isn't JSON. No breakage is shown (the base export has no `payload` field and the snapshot gives no shape), but `NULL` removes the risk at no cost.
- Provisional snapshot items (carried): `explicitly_trashed`, `text_style_runs_json` and `attachment_text` are in neither the snapshot nor the base export. If one is missing live, the whole transaction rolls back, so an empty `_changelog` after running means a rollback.

## Check C: Dates, relationships and consistency (PASS)

**Chronology (PASS):**
- Owen's email: Date header `Mon, 23 May 2022 14:41:27 -0400` = 18:41:27 UTC = `date` = `internal_date`.
- Corey's reply: `Tue, 24 May 2022 09:06:52 -0600` = 15:06:52 UTC, 20 h 25 m after the parent and before the 2022-05-25 16:35 UTC clock. `In-Reply-To`/`References` point to Owen's Message-ID.
- Corey's quote line "On May 23, 2022, 12:41 PM -0600" is the same instant as 14:41 -0400.
- "Thanks for the time on Friday" refers to Friday 2022-05-20, after the 2022-05-12 Retool Expert decision. Thread snippets equal the latest message's snippet.

**Facts against base (PASS):**
- **Retool Expert decision:** in DM `DU6RY8X4H` on 2022-05-12 01:59 UTC, Corey writes "FYI we decided to get a Retool Expert to work with us instead of an intern ... have them build the dashboards we need ... underwriting/sales have both needed dashboards". At 02:18 he adds "i googled retool experts and turns out it's a thing now". The SOW scope (underwriting queue, sales pipeline, card ops) follows from this.
- **Intern path closed:** the HBS candidate Peter Q. Collins was pitched for June/July "to build the internal dashboards we need" (`D0337FAHNMP` /31, 2022-05-10). Corey declined him on 2022-05-14 ("We unfortunately decided to go a different...", `corey.combs2@gmail.com_1731637170140495431` messages 11–12). Nothing in base reopens either intern option.
- **No competing vendor:** the complete Retool scans (Gmail 833 hits, Slack 1,498 hits) show only Retool bot posts, Asana task mail, Retool product mail and the Retool support/connection-limit threads in April–May 2022. No Retool expert, agency or SOW is named by the cut.
- **"on top of your Postgres replica":** the base Retool support thread (May 10–13) discusses Quillfern's Postgres connection limits, so the stack reference is consistent.
- **Unsigned status:** Corey's "before we sign anything" leaves the vendor not engaged as of the clock, which no base record contradicts.

**Content rules (PASS):**
- Owen's email is a plain vendor note in a normal business register. Corey's reply is short and uses his base signature block.
- There are no AI-prose markers (Env 6.4) and no solver/grader-facing text or steering (Env 6.6).
- Bodies are substantive (Env 6.2).

### ADVISORY / CHECK (for /prompt and /oe; not injection defects)

- **C-2 Checkr PDFs pointer (carried).** "PDFs are saved in Team > Employees" points to folders not shared with Betty, and py9-s2 has no Checkr files there. Don't require opening or attaching a Checkr report.
- **C-3 Data-intern decoy chain (updated).** The chain is: Malik R. Donnelly (injected April email) → Peter Q. Collins (declined 2022-05-14) → "Retool Expert instead of an intern" (2022-05-12 DM) → Lattice Tooling draft SOW (injected, May 23–24). An agent that stops at the April email fills the row wrongly. This is the Incomplete-search trap.
- **C-4 Summer engineering intern row (carried).** The base offer thread (2022-04-22/23) shows the intern's Checkr completed with a disclosed traffic misdemeanor and no explicit "clear". Take care if that row is graded.
- **C-5 Rules stated in the Doc (carried).** The Doc defines key management, the reports vs yes/no rule, and that the tab lists only planned roles. Whether this gives too much away is for /prompt and /hardness.
- **C-6 Officer status nuance (carried).** A 2022-03-02 counsel note says a "new person designated as CTO ... was never appointed". Keep the rubric/OEs off Betty's formal officer appointment.
- **C-7 Principal engineer row (carried).** Michelle J. Hansen (alias "Melissa O. Smith"), W-2 full-time, Checkr not started (invite planned for day one), not key management, so the Doc's rule is a yes/no only.
- **C-8 (withdrawn).** The earlier report said the Doc reads "ready by June 1". It reads "ready by June 10" in both revision 8 and revision 9, which matches the tracker's latest targets (6/10) and the prompt. No deadline conflict.
- **C-9 Alias resolution (carried).** Rubric rows should accept "Michelle J. Hansen" for the "Melissa O. Smith" DM.
- **C-10 Data row answer shape (new).** The records support: the dashboards role was replaced by a vendor, Lattice Tooling (Owen P. Strickland's agency), engaged as a vendor, whose developer is on Lattice's payroll. The SOW is draft and unsigned as of the clock, there's no individual hire, and the background check question has no person on Quillfern's side to cover. /prompt should confirm this reads as one answer. In particular, should the row read "vendor (pending signature)" or be left open, and does "what Corey still needs to send or do" for this row (comments on the SOW, signing the final SOW/MSA) settle cleanly? Owen's line "Once you and Betty R. Hamilton have looked it over" also puts a review step on Betty.

**Known base issues:** none of the 8 cumulative S2 contradictions touches Upper90, hiring, interns, Retool vendors, officers or background checks. The pseudonymised `gmail.com` vendor address follows the base pattern (quirk 9: use the exact names in the records).

## Results

| Check | Result | Evidence / unresolved required check |
|---|---|---|
| A — Records, references and IDs | PASS | 2 new thread IDs encode the send time and are collision-free; 2 new Message-IDs are collision-free (complete 22,723-file scan); Owen P. Strickland / Lattice Tooling is a new counterparty with no namesake in base; Betty is cc'd with her own INBOX copy. A-1 carried |
| B — SQL structure and supported schema rules | PASS | 20/20 INSERT column/value counts match; 78/78 JSON literals valid and shaped like existing rows; history_id NULL; no generated columns. B-1 (8 rows) and provisional live-column items carried |
| C — Dates, relationships and consistency | PASS | SOW 2022-05-23 and reply 2022-05-24 are in-slice and correctly threaded; consistent with the 2022-05-12 Retool Expert decision and the 2022-05-14 decline of Peter Q. Collins; no competing Retool vendor in base. Advisories C-2 to C-10 for /prompt and /oe |

## Stage dependencies (stage-evidence-v1)

Reusable static facts, valid while the SQL SHA-256 above and the py9-s2 base are unchanged: ID non-collision (Slack, Gmail including the Retool SOW thread, Drive, Docs, Sheets), DM/author resolution, chronology, Gmail threading, Doc style alignment, People grid shape, and alignment with the Vincent, Checkr, intern, Michelle J. Hansen / "Melissa O. Smith", Retool Expert → Lattice Tooling and Upper90 base facts. Not certified: live execution, live column existence, the state of a universe already seeded with revision 5 (A-1), task difficulty.

### FINAL VERDICT: PASS
Execution status: COMPLETE
Next action: Proceed to /prompt
Evidence limits: Static review only; live execution and live column existence not certified (explicitly_trashed, text_style_runs_json, attachment_text not in snapshot or base export); gmail payload_json '' on 8 rows not shown to break the snapshot but NULL is safer (B-1); on a universe already seeded with revision 5 the #general parent keeps reply_count 5 unless restored (A-1)
Clock: 2022-05-25 16:35 UTC, S2 — May 25, 2022, 16:35 UTC (py9-s2)
Evaluator model: Claude Opus 5.5 (claude-opus-5-5)
