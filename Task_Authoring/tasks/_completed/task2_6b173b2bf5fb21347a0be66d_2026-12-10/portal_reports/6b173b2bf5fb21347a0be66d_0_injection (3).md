# /injection report: static SQL data integrity (PY-9, Quillfern Systems)

Clock: 2022-05-25 16:35 UTC, S2 — May 25, 2022, 16:35 UTC (py9-s2)
review_version: injection-static-v2
Review time: 2026-12-09 12:52 UTC
Input: `01_Universe_Inject.sql`, 26,886 bytes, SHA-256 `121b6c6917f9e94ff2bd942d8757b6d6f9e09a660c7bf0b026c9aab8624218ee` (saved input revision 6; replaces revision 5, SHA `8343d804…ba9`, which passed the previous review)
Base manifest: py9-s2 v2 (env py9-env-2026-11-18); services read this run: slack (`messages/CAAJB5WSW/2022-02.json` /15–/16, `messages/D03D6LQKJ01/2022-05.json` /50, plus full-scan searches for "principal engineer", "Principal Software Engineer", "officers", "Michelle J. Hansen"), gmail (full-scan searches for "Michelle J. Hansen", "Treasurer", "officers of the Company", "our officers", "Principal Engineer role"; reads of `corey.combs2@gmail.com_1726200899200973709.json` and `betty.hamilton@quillfern.com_1733289953807354672.json`), gdocs (`/docs_documents/438`; full-scan searches), gdrive (full-scan searches), gsheets (full-scan searches)
Lint: `hg_injection_lint.py` injection-lint-v2-py9
Assignment context: S2-08 (Head of Credit Risk search), persona Betty R. Hamilton (CTO and board director), planted failure mode Retrieval: Incomplete search, characteristic ACL

## Summary

Revision 6 makes four changes to revision 5 (diffed line by line):
- **The four 2022-02-14 #general replies are removed.** Their IDs (`0340cffc…`, `5074c7c0…`, `f1207366…`, `7bfaa1ac…`) move into the "earlier revision" cleanup DELETE.
- **The #general parent UPDATE is removed.** The parent `d8f5c40d72759b287366db0e9509acc5` keeps its base counters (1 reply), which matches its 1 base reply.
- **Doc text edits** (both `drive_files.content_text` and `docs_documents.body_text`): "Our only officers are me and Betty R. Hamilton", and the People-list paragraph now says the tab only has planned roles and that Corey adds "everyone else ... including the new principal engineer". `style_runs_json` offsets are updated to match.
- **Sheet People tab:** the last row's Area is now "Sales / ops / rest of eng".

The Doc/Sheet IDs, the DM message, and the Gmail thread are unchanged. Both new facts match base records: Quillfern's Principal Software Engineer hire (Michelle J. Hansen, offer May 13, Justworks enrolment May 19, 2022) and no officer besides Corey and Betty. No demonstrated defect. Two low-impact hygiene advisories (B-1 carried, A-1 new) and the carried content advisories follow.

## Lint flags and resolutions

| Check | Count | Resolution |
|---|---|---|
| All 14 lint checks (23 statements: 8 DELETE, 13 INSERT, BEGIN/COMMIT) | FAIL 0 / CHECK 0 / INFO 0 | Clean. Checks A–C were still run in full. `json_shape` covers only snapshot-annotated columns, so the edited `style_runs_json`, both `grid_json` values and the DM `metadata_json` were re-parsed by hand (all valid, base shape). The 4 `gmail_messages.payload_json = ''` values remain (advisory B-1). |

## Operation ledger (execution order)

| # | Line | Table | Op | Key / predicate | Result |
|---|---|---|---|---|---|
| 1 | L1 | — | BEGIN | — | OK |
| 2 | L3 | gsheets.sheets_sheets | DELETE | spreadsheet_id `f_2f400c2a36d236154f47fc` | Idempotent cleanup of this SQL's own ID; absent from base (516 spreadsheets, prior full scan, unchanged base) |
| 3 | L4 | gsheets.sheets_spreadsheets | DELETE | `f_2f400c2a36d236154f47fc` | Same; no base row removed |
| 4 | L5 | gdocs.docs_documents | DELETE | `f_20af86c7fa1816e750fa13` | Absent from base (570 docs); no base row removed |
| 5 | L6 | gdrive.drive_files | DELETE | id IN (`f_20af…13`, `f_2f40…fc`) | Absent from base (9,114 drive_files); no base row removed |
| 6 | L7 | slack.slack_messages | DELETE | `9157660757f958e84e54119b36919646` | This SQL's own DM ID (re-inserted at #16); `sha256("DU6RY8X4H\|1645214807.367709")[:32]` re-confirmed; no base message at that ts |
| 7 | L9 | slack.slack_messages | DELETE | 8 earlier-revision IDs (4 from rev 4, 4 from rev 5) | All are earlier SQL revisions' own hash IDs; none in base (previous full scan of 187,289 messages). No-op on a fresh universe. See A-1 for the parent counters |
| 8 | L10 | gmail.gmail_messages | DELETE | 4 own message IDs | Not in base (22,720 thread files, previous full scan); no base row removed |
| 9 | L11 | gmail.gmail_threads | DELETE | 2 own thread IDs | Not in base; no base row removed |
| 10 | L14 | gdrive.drive_files | INSERT | `f_20af86c7fa1816e750fa13` Google Doc "Upper90 closing checklist" | PASS (text edited; parent `d_63cf8b35d9a8ee34f25728` = Corey's My Drive root, unchanged) |
| 11 | L68 | gdocs.docs_documents | INSERT | `f_20af86c7fa1816e750fa13` | PASS (body_text identical to drive `content_text`; all 22 style runs land exactly on their heading/list lines) |
| 12 | L111 | gdrive.drive_files | INSERT | `f_2f400c2a36d236154f47fc` Google Sheet "Upper90 closing tracker" | PASS (unchanged) |
| 13 | L151 | gsheets.sheets_spreadsheets | INSERT | `f_2f400c2a36d236154f47fc` | PASS (unchanged) |
| 14 | L162 | gsheets.sheets_sheets | INSERT | (`f_2f40…fc`, 0) "Checklist" | PASS (unchanged; 14 rows × 26 = declared 14 × 26) |
| 15 | L172 | gsheets.sheets_sheets | INSERT | (`f_2f40…fc`, 1) "People" | PASS (Area label edited; 5 rows × 26 = declared 5 × 26) |
| 16 | L183 | slack.slack_messages | INSERT | `91576607…6919646` ts 1645214807.367709, DM `DU6RY8X4H`, Corey I. Combs, top-level | PASS (unchanged) |
| 17 | L211 | gmail.gmail_threads | INSERT | Betty's thread `…/1731188122189936160` | PASS (unchanged) |
| 18 | L218 | gmail.gmail_threads | INSERT | Corey's thread `…/1731188122190767497` | PASS (unchanged) |
| 19 | L225 | gmail.gmail_messages | INSERT | Betty's copy of Corey's 04-26 16:14:09 UTC email | PASS (B-1) |
| 20 | L265 | gmail.gmail_messages | INSERT | Betty's sent reply 04-26 17:03:52 UTC | PASS (B-1) |
| 21 | L317 | gmail.gmail_messages | INSERT | Corey's sent copy of 16:14:09 email | PASS (B-1) |
| 22 | L357 | gmail.gmail_messages | INSERT | Corey's received copy of Betty's reply | PASS (B-1) |
| 23 | L410 | — | COMMIT | — | OK |

## Check A: Records, references and IDs (PASS)

- **Unchanged rows:** the DM, Gmail and Sheet "Checklist" rows are byte-identical to revision 5. The Doc/Sheet rows differ only in text fields. All IDs are unchanged. The revision-5 full-scan results (no collision for the Drive/Docs/Sheets IDs, the DM hash ID and ts, the 2 Gmail thread IDs and the 2 Message-IDs; DM `DU6RY8X4H` members = Betty `UZ2D7J19ILI` + Corey `UMQQFP6BKKN`) still apply to this unchanged base.
- **Removed #general rows:** nothing in revision 6 still references the four deleted reply IDs, and no remaining row points at them.
- **Identities in the new text:** "Betty R. Hamilton" is the S2 persona; "the new principal engineer" resolves to Michelle J. Hansen (see C). No new account, author or user ID is introduced. Corey uses `corey.combs2@gmail.com`, which is correct for S2.

**A-1 ADVISORY (hygiene, only for a universe already seeded with revision 5):** revision 5 ran `UPDATE … SET reply_count = 5, reply_users_count = 5, latest_reply = '1644874270.454854'` on the #general parent `d8f5c40d72759b287366db0e9509acc5`. Revision 6 deletes those four replies but doesn't put the counters back. On a fresh universe this has no effect: the base parent (`messages/CAAJB5WSW/2022-02.json` /15) has `reply_count` 1, `reply_users_count` 1, `latest_reply` `1644706410.077639`, matching its one base reply (/16). But if your Universe Explorer universe already ran revision 5, the parent would still show 5 replies with only 1 present. The zero-cost fix is to add this after the cleanup DELETEs. It restores the exact base values and is harmless on a fresh universe:
`UPDATE slack.slack_messages SET reply_count = 1, reply_users_count = 1, latest_reply = '1644706410.077639' WHERE id = 'd8f5c40d72759b287366db0e9509acc5';`

## Check B: SQL structure and supported schema rules (PASS)

- BEGIN/COMMIT wrapped. Column/value counts match in all 13 INSERTs (unchanged column lists). `''` escaping is correct in the edited text ("I''m", "they''ll", "Officer''s"). `"index"`/`"references"` are quoted, and no generated column (`text_fts`, `body_text_fts`) is set. No Linear/Calendar tables are used (forbidden in S2).
- **Edited JSON:** `style_runs_json` parses to 22 runs. Each `[start, end)` covers exactly one heading or list line of the new body ("Background checks" 1224–1241, "People list" 1695–1706, "Open items" 2140–2150, last list item 2151–2235 = end of body). `grid_json` People parses to 5 × 26, matching `row_count` 5 / `column_count` 26.
- **B-1 ADVISORY (carried, unchanged): `gmail_messages.payload_json = ''` on all 4 Gmail rows.** `''` isn't JSON. The base Gmail export has no `payload` field and the snapshot gives this column no shape, so no breakage is shown, but writing `NULL` (as the SQL already does for `trash_removed_labels_json`) removes the risk at no cost.
- Provisional snapshot items (carried): `explicitly_trashed` (drive_files), `text_style_runs_json` (docs_documents) and `attachment_text` (slack_messages, now on 1 row) are in neither the snapshot nor the base export. These are advisory, but if one is missing live the whole transaction rolls back, so an empty `_changelog` after running means a rollback.

## Check C: Dates, relationships and consistency (PASS)

**Chronology (PASS):** unchanged from revision 5. DM 2022-02-18 20:06:47 UTC (= ts); Gmail 2022-04-26 16:14:09 / 17:03:52 UTC with correct header offsets and threading; Doc created 2022-05-25 15:52:40, modified 16:18:05; Sheet 16:01:13 / 16:16:47. All are ≤ the 2022-05-25 16:35 UTC clock, with created ≤ modified. The Doc's "last updated May 25, 2022" matches.

**Relationships (PASS):** with the replies and the UPDATE both removed, the #general parent ends in its base state (1 reply, consistent). Gmail copies and labels are unchanged and correct.

**New facts against base (PASS):**
- **"including the new principal engineer"** fits the base. Quillfern recruited a Principal (Software) Engineer from Feb 2022 (`C04ED16QXLZ/2022-02.json` /19, JD retitled "Principal Engineer"). Corey to Betty on 2022-05-11 (`D03D6LQKJ01/2022-05.json` /50): Michelle J. Hansen is "potentially joining us as a principal software engineer". Betty's offer letter is dated May 13, 2022 (gdocs `/docs_documents/438`, "Principal Software Engineer", conditional on "complete a background check"). Justworks says enrolment finished on Thu, 19 May 2022 21:01:51 +0000 (`betty.hamilton@quillfern.com_1733289953807354672.json`). The roster has `active_from` 2022-05-31. So on May 25 the hire is accepted and in Justworks but hasn't started, which fits "new" and "adding ... from Justworks".
- **"Our only officers are me and Betty R. Hamilton"** has no contradicting record. Full scans of gdocs, gdrive and gmail for "Treasurer", "officers of the Company" and "our officers" name no other Quillfern officer. Counsel's diligence note in Corey's mailbox (2022-03-02, `corey.combs2@gmail.com_1726200899200973709.json`) says "Treasurer/CFO never elected", which agrees. See C-6 for its CTO-appointment nuance.
- **"Sales / ops / rest of eng"** and "CC adding from Justworks" match the edited Doc paragraph.

**Content rules (PASS):** the edited text is substantive and in Corey's plain voice, with no AI-prose markers (Env 6.4) and no solver/grader-facing text or steering (Env 6.6).

### ADVISORY / CHECK (for /prompt and /oe; not injection defects)

- **C-1 Slack visibility: resolved.** No injected record remains in #general. The decisive Checkr wrap-up is in DM `DU6RY8X4H`, which Betty is a member of.
- **C-2 Checkr PDFs pointer (carried).** "PDFs are saved in Team > Employees on the shared drive" points to real folders, but py9-s2 has no Checkr file there and the folders aren't shared with Betty. The rubric/OEs must not require opening or attaching a Checkr report.
- **C-3 Data-intern decoy (carried).** Malik R. Donnelly (April email) is superseded in base by the Peter Q. Collins intro (May 1/10) and Corey's 2022-05-12 DM "we decided to get a Retool Expert to work with us instead of an intern". This is consistent, and it is the Incomplete-search trap.
- **C-4 Summer engineering intern row (carried).** The base 2022-04-22/23 offer thread shows the intern's Checkr completed, with a disclosed traffic misdemeanor and no explicit "clear". The thread also has external-name pseudonymization. Take care if that row is graded.
- **C-5 Rules stated in the Doc (carried, now wider).** The Doc defines key management and the reports vs yes/no rule. It now also says the tab lists only planned roles and that Corey covers everyone else. Whether this gives away too much is for /prompt and /hardness.
- **C-6 Officer status nuance (new).** The same 2022-03-02 counsel note also says a "new person designated as CTO ... was never appointed". That fits Betty not being formally appointed as of March, while the Doc has Corey calling her an officer in May. No record settles a later appointment either way. The note sits in Corey's mailbox, not Betty's. Keep the rubric/OEs off Betty's formal officer appointment and rely on the Doc's own statement.
- **C-7 Principal engineer row (new).** Michelle J. Hansen's offer is conditional on a background check, and no base record shows that check's result by May 25. The Doc gives that row to Corey, not Betty. If the task asks Betty to report on it, /prompt must confirm a unique answer.

**Known base issues:** none of the 8 cumulative S2 contradictions (Austin launch, funding total, card launch status, min revenue policy, cashback rate) touches Upper90, hiring, interns, officers or background checks.

## Results

| Check | Result | Evidence / unresolved required check |
|---|---|---|
| A — Records, references and IDs | PASS | IDs unchanged and collision-free (revision-5 full scans, unchanged base); removed replies left no dangling references. Advisory A-1: restore the parent counters if the universe already ran revision 5 |
| B — SQL structure and supported schema rules | PASS | Counts, escaping, edited style runs (22/22 aligned) and grid dimensions OK. Advisory B-1 (`payload_json = ''` → NULL); provisional live-column items carried |
| C — Dates, relationships and consistency | PASS | Chronology unchanged and in-slice; parent ends in its consistent base state; principal-engineer and officers facts match base. Advisories C-2 to C-7 for /prompt and /oe |

## Stage dependencies (stage-evidence-v1)

Reusable static facts, valid while the SQL SHA-256 above and the py9-s2 base are unchanged: ID non-collision (Slack, Gmail, Drive, Docs, Sheets), DM/author resolution, chronology, Gmail threading, Doc style alignment, and alignment with the Vincent, Checkr, intern, Michelle J. Hansen (principal engineer) and Upper90 base facts. Not certified: live execution, live column existence, the state of a universe already seeded with revision 5 (A-1), task difficulty.

### FINAL VERDICT: PASS
Execution status: COMPLETE
Next action: Proceed to /prompt
Evidence limits: Static review only; live execution and live column existence not certified (explicitly_trashed, text_style_runs_json, attachment_text not in snapshot or base export); gmail payload_json '' not shown to break the snapshot but NULL is safer (B-1); on a universe already seeded with revision 5 the #general parent keeps reply_count 5 unless restored (A-1)
Clock: 2022-05-25 16:35 UTC, S2 — May 25, 2022, 16:35 UTC (py9-s2)
Evaluator model: Claude Opus 5.5 (claude-opus-5-5)
