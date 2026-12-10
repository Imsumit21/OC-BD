# /injection report: static SQL data integrity (PY-9, Quillfern Systems)

Clock: 2022-05-25 16:35 UTC, S2 — May 25, 2022, 16:35 UTC (py9-s2)
review_version: injection-static-v2
Review time: 2026-12-09 13:45 UTC
Input: `01_Universe_Inject.sql`, 28,484 bytes, SHA-256 `fdc669fba14e1553c131a47f22a4bbcc7371cb43a9f1aea97f0b140cddef348d` (saved input revision 8; replaces revision 6, SHA `121b6c69…18ee`, which passed the previous review)
Base manifest: py9-s2 v2 (env py9-env-2026-11-18). Services read this run: slack (`messages/DU6RY8X4H/2022-05.json`, all 200 messages; full-scan searches for "Melissa O. Smith", "Melissa", "checkr", "I-9"), gmail (full-scan subject searches for "checkr", "background", "Michelle J. Hansen"; full-scan "I-9"; bounded body searches for "Melissa O. Smith", "Michelle J. Hansen", "checkr"; reads of threads `betty.hamilton@quillfern.com_1731633350044876393`, `_1732766293854934207`, `_1732012121322371161`, `_1733289747470319138`, `_1733289953807354672`, `_1733363920801918233`), gdocs (`/docs_documents/438` title and body; search "Melissa O. Smith"), gdrive, contacts and gsheets (searches for "Melissa O. Smith")
Lint: `hg_injection_lint.py` injection-lint-v2-py9
Assignment context: S2-08 (Head of Credit Risk search), persona Betty R. Hamilton (CTO and board director), planted failure mode Retrieval: Incomplete search, characteristic ACL

## Summary

Revision 8 makes three changes to revision 6 (diffed line by line):
- **New Slack DM** `2f81e8ce5c288f6f0733cfee044052c7` in DM `DU6RY8X4H`, 2022-05-20 17:12:08 UTC, from Corey I. Combs: "re Melissa O. Smith - justworks and his part of the I-9 are done. haven't sent his checkr invite yet, figured i'd send it on his first day when he brings in his I-9 docs". Its ID is also added to the own-ID cleanup DELETE (L7).
- **Doc** (both `drive_files.content_text` and `docs_documents.body_text`): ", including the new principal engineer" is removed from the People-list paragraph. The last two `style_runs_json` offsets move by −38 (the exact length of the removed text).
- **Sheet People tab:** a new row "Engineering / Principal engineer / Full-time", with `row_count` 5 → 6.

The new DM fits the base exactly. The base uses "Melissa O. Smith" as the in-body alias for Michelle J. Hansen, the Principal Software Engineer hire, with "he/his" pronouns in the same DM. Justworks emailed Betty on 2022-05-19 that the hire had completed their part of the I-9. No base record shows a Checkr invite or check for this hire by the slice cut. No defect was found. The advisories from the earlier review are carried (A-1, B-1), with new content advisories for /prompt and /oe.

## Lint flags and resolutions

| Check | Count | Resolution |
|---|---|---|
| All 14 lint checks (24 statements: 8 DELETE, 14 INSERT, BEGIN/COMMIT) | FAIL 0 / CHECK 0 / INFO 0 | Clean. Checks A–C were still run in full. `json_shape` covers only snapshot-annotated columns, so the edited `style_runs_json`, both `grid_json` values and the new DM `metadata_json` were re-parsed by hand (all valid, base shape). The 4 `gmail_messages.payload_json = ''` values remain (advisory B-1). |

## Operation ledger (execution order)

| # | Line | Table | Op | Key / predicate | Result |
|---|---|---|---|---|---|
| 1 | L1 | — | BEGIN | — | OK |
| 2 | L3 | gsheets.sheets_sheets | DELETE | spreadsheet_id `f_2f400c2a36d236154f47fc` | Idempotent cleanup of this SQL's own ID; absent from base |
| 3 | L4 | gsheets.sheets_spreadsheets | DELETE | `f_2f400c2a36d236154f47fc` | Same; no base row removed |
| 4 | L5 | gdocs.docs_documents | DELETE | `f_20af86c7fa1816e750fa13` | Absent from base; no base row removed |
| 5 | L6 | gdrive.drive_files | DELETE | id IN (`f_20af…13`, `f_2f40…fc`) | Absent from base; no base row removed |
| 6 | L7 | slack.slack_messages | DELETE | `91576607…6919646`, `2f81e8ce…044052c7` | This SQL's own DM IDs (re-inserted at #16 and #17); no base message at either ts |
| 7 | L9 | slack.slack_messages | DELETE | 8 earlier-revision IDs | Earlier SQL revisions' own hash IDs; none in base. No-op on a fresh universe (see A-1) |
| 8 | L10 | gmail.gmail_messages | DELETE | 4 own message IDs | Not in base; no base row removed |
| 9 | L11 | gmail.gmail_threads | DELETE | 2 own thread IDs | Not in base; no base row removed |
| 10 | L14 | gdrive.drive_files | INSERT | `f_20af86c7fa1816e750fa13` Google Doc "Upper90 closing checklist" | PASS (one clause removed; parent `d_63cf8b35d9a8ee34f25728` unchanged) |
| 11 | L68 | gdocs.docs_documents | INSERT | `f_20af86c7fa1816e750fa13` | PASS (body_text = drive `content_text`, 2,197 chars; 22/22 style runs align with their lines) |
| 12 | L111 | gdrive.drive_files | INSERT | `f_2f400c2a36d236154f47fc` Google Sheet "Upper90 closing tracker" | PASS (unchanged) |
| 13 | L151 | gsheets.sheets_spreadsheets | INSERT | `f_2f400c2a36d236154f47fc` | PASS (unchanged) |
| 14 | L162 | gsheets.sheets_sheets | INSERT | (`f_2f40…fc`, 0) "Checklist" | PASS (unchanged; grid 14 × 26 = declared) |
| 15 | L172 | gsheets.sheets_sheets | INSERT | (`f_2f40…fc`, 1) "People" | PASS (new Principal engineer row; grid 6 × 26 = declared 6 × 26) |
| 16 | L183 | slack.slack_messages | INSERT | `91576607…6919646` ts 1645214807.367709, DM `DU6RY8X4H` | PASS (unchanged) |
| 17 | L210 | slack.slack_messages | INSERT | `2f81e8ce…044052c7` ts 1653066728.583127, DM `DU6RY8X4H`, `UMQQFP6BKKN`, top-level | PASS (new; see A and C) |
| 18 | L238 | gmail.gmail_threads | INSERT | Betty's thread `…/1731188122189936160` | PASS (unchanged) |
| 19 | L245 | gmail.gmail_threads | INSERT | Corey's thread `…/1731188122190767497` | PASS (unchanged) |
| 20–23 | L252–L384 | gmail.gmail_messages | INSERT | 4 copies of the 2022-04-26 dashboards-intern exchange | PASS (unchanged; B-1) |
| 24 | L437 | — | COMMIT | — | OK |

## Check A: Records, references and IDs (PASS)

- **New DM ID and ts:** `sha256("DU6RY8X4H|1653066728.583127")[:32]` = `2f81e8ce5c288f6f0733cfee044052c7`, the same convention as the existing DM row (`sha256("DU6RY8X4H|1645214807.367709")[:32]` = `91576607…6919646`, re-confirmed). Base `messages/DU6RY8X4H/2022-05.json` has 200 messages and none at ts `1653066728.583127`, so there is no collision. The `client_msg_id` `5d2e8f61-0b7a-4c39-9e1d-7a4f3c2b8e90` is a well-formed UUID and doesn't appear in any py9-s2 ID index.
- **Channel and author:** `DU6RY8X4H` is the Betty (`UZ2D7J19ILI`) + Corey (`UMQQFP6BKKN`) DM, as established in the earlier review on the unchanged base. `user_profile` real_name is "Corey I. Combs" = `UMQQFP6BKKN`. No new account or user ID is introduced.
- **Named person "Melissa O. Smith":** this isn't a new identity. It is the base's own in-body alias for Michelle J. Hansen. The offer letter (gdocs `/docs_documents/438`, title "Quillfern Systems - Michelle J. Hansen Offer Letter") opens "To: Michelle J. Hansen / Melissa O. Smith,". Betty's Justworks emails (`_1733289747470319138`, `_1733289953807354672`) use both names for one person in a single body. In the same DM, Corey writes on 2022-05-12 "i'll send a note to Melissa O. Smith so he knows we're progressing", and Betty writes on 2022-05-16 "I'm guessing you're setting up Justworks for Melissa O. Smith?". The alias is also used for unrelated people in 2021 (e.g., a Bellevue real-estate contact), see C-9.
- **Unchanged rows:** Doc/Sheet/Gmail IDs and the first DM are unchanged, so the revision-5/6 full-scan collision results still apply to this unchanged base.

**A-1 ADVISORY (carried; only for a universe already seeded with revision 5):** revision 5's UPDATE set the #general parent `d8f5c40d72759b287366db0e9509acc5` to `reply_count = 5`. Later revisions delete those replies but don't put the counters back. On a fresh universe this has no effect, because the base parent has 1 reply and is consistent. If your Universe Explorer universe ever ran revision 5, add after the cleanup DELETEs:
`UPDATE slack.slack_messages SET reply_count = 1, reply_users_count = 1, latest_reply = '1644706410.077639' WHERE id = 'd8f5c40d72759b287366db0e9509acc5';`

## Check B: SQL structure and supported schema rules (PASS)

- BEGIN/COMMIT wrapped. The new DM INSERT uses the same 24-column list as the existing DM row, with 24 values. Escaping is correct ("haven''t", "i''d"). No generated column (`text_fts`, `body_text_fts`) is set. No Linear/Calendar tables are used (forbidden in S2).
- **JSON:** the new DM `metadata_json` is an object (base shape), and its rich-text block text equals the message `text`. `reactions_json`/`files_json`/`attachments_json` are `'[]'` (list, base shape). `style_runs_json` has 22 runs, and every `[start, end)` covers exactly one heading or list line ("Background checks", "People list" 1695–1706, "Open items" 2102–2112, last list item 2113–2197 = end of body). The People `grid_json` parses to 6 × 26, matching `row_count` 6 / `column_count` 26.
- **B-1 ADVISORY (carried): `gmail_messages.payload_json = ''` on all 4 Gmail rows.** `''` isn't JSON. The base export has no `payload` field and the snapshot gives no shape, so no breakage is shown, but `NULL` removes the risk at no cost.
- Provisional snapshot items (carried): `explicitly_trashed` (drive_files), `text_style_runs_json` (docs_documents) and `attachment_text` (slack_messages, now on 2 rows) are in neither the snapshot nor the base export. If one is missing live the whole transaction rolls back, so an empty `_changelog` after running means a rollback.

## Check C: Dates, relationships and consistency (PASS)

**Chronology (PASS):** the new DM ts 1653066728.583127 = 2022-05-20 17:12:08 UTC = `created_at`, before the 2022-05-25 16:35 UTC clock. It comes after Justworks' I-9 email (2022-05-19 20:58 UTC) and enrolment email (21:01 UTC), and after Betty's 2022-05-16 Justworks question. Nothing in base sits at that time (the DM has no 2022-05-20 messages). "his first day" is a future plan, consistent with the offer letter's start "on or around May 30, 2022" and roster `active_from` 2022-05-31. All other timestamps are unchanged and in-slice.

**New facts against base (PASS):**
- **"justworks and his part of the I-9 are done"** matches base: "Michelle J. Hansen has completed their part of the I-9 ... remind Melissa O. Smith to bring in their work authorization documents" (Betty, 2022-05-19) and "Michelle J. Hansen has finished enrolling on Justworks" (2022-05-19). "when he brings in his I-9 docs" restates that email.
- **"haven't sent his checkr invite yet"** has no contradicting record. The Gmail subject scans for "checkr" (55 hits) and "background" (35) found nothing between 2022-04-01 and the cut, and the "Michelle J. Hansen" subject scan (19 hits) shows only intro, reference-check, I-9 and Justworks mail. The Slack "checkr" scan (112 hits) found only Michael A. Gonzales' Checkr link (`DQA2YRQGL`, May 2022) and a Checkr bot notice in another DM in 2022-04/05. The offer letter's condition ("all we need for this offer to be final is to complete a background check") is still unmet on May 25. That is a realistic in-world gap, not an impossible state (Env 6.3).
- **Pronoun "his":** the base uses he/his for this hire in the same DM (2022-05-11, 2022-05-12), so the new DM matches base usage.
- **Doc ↔ Sheet:** with the clause removed, the Doc no longer says Corey adds the principal engineer. The Sheet now lists "Principal engineer" as a planned eng row, which falls under "the eng/data rows from the plan" that the Doc gives to Betty. There is no internal contradiction. The base recruited for this role from Feb 2022 (earlier review: `C04ED16QXLZ/2022-02.json` /19), which supports it being in the Q2 plan.

**Content rules (PASS):** the new DM is substantive, lowercase and terse in Corey's DM voice, and it mirrors the base's own "Re: Michael A. Gonzales - background check link sent from Checkr ..." phrasing. It has no AI-prose markers (Env 6.4) and no solver/grader-facing text or steering (Env 6.6).

### ADVISORY / CHECK (for /prompt and /oe; not injection defects)

- **C-2 Checkr PDFs pointer (carried).** "PDFs are saved in Team > Employees on the shared drive" points to real folders, but py9-s2 has no Checkr file there and the folders aren't shared with Betty. The rubric/OEs must not require opening or attaching a Checkr report.
- **C-3 Data-intern decoy (carried).** Malik R. Donnelly (April email) is superseded in base by the Peter Q. Collins intro and Corey's 2022-05-12 DM about a Retool Expert. This is consistent, and it is the Incomplete-search trap.
- **C-4 Summer engineering intern row (carried).** The base offer thread from 2022-04-22/23 shows the intern's Checkr completed with a disclosed traffic misdemeanor and no explicit "clear". Take care if that row is graded.
- **C-5 Rules stated in the Doc (carried).** The Doc defines key management, the reports vs yes/no rule, and that the tab lists only planned roles. Whether this gives away too much is for /prompt and /hardness.
- **C-6 Officer status nuance (carried).** A 2022-03-02 counsel note in Corey's mailbox says a "new person designated as CTO ... was never appointed". Keep the rubric/OEs off Betty's formal officer appointment.
- **C-7 Principal engineer row (updated; replaces the earlier C-7).** The row is now Betty's. The records give: name Michelle J. Hansen (offer letter, Justworks), engaged W-2 full-time (offer letter appendix: "full-time exempt position"; Justworks payroll enrolment), background check not started (Checkr invite planned for the first day), and not key management under the Doc's definition, so the Doc's rule is a yes/no only. /prompt should confirm this is the unique answer, and /oe that Betty can reach both the DM and the Justworks email (both are in her own Slack DM and mailbox).
- **C-8 Readiness date (unchanged text, newly noted).** The Doc says "everything on our side needs to be ready by June 1", the tracker targets run to 6/10, and the prompt uses June 10, 2022. This is a plausible human inconsistency, not SQL corruption, but /prompt should check that the deadline the task grades against is settled.
- **C-9 Alias resolution.** The new DM names the hire only as "Melissa O. Smith" and never says "principal engineer". The link rests on base records that pair the two names (offer letter body, Justworks I-9/enrolment emails, May 10–21 DM history). The same alias also stands for unrelated people in 2021 Gmail. Rubric rows should accept "Michelle J. Hansen" (the canonical roster name), and /prompt should confirm the link is unambiguous for a careful reader.

**Known base issues:** none of the 8 cumulative S2 contradictions (Austin launch, funding total, card launch status, min revenue policy, cashback rate) touches Upper90, hiring, interns, officers or background checks. The alias pairing in C-9 is a base pseudonymization pattern (quirk 9: use the exact names in the records), and the SQL doesn't worsen it.

## Results

| Check | Result | Evidence / unresolved required check |
|---|---|---|
| A — Records, references and IDs | PASS | New DM hash ID/ts/client_msg_id collision-free (full DM month file, ID indexes); author and channel resolve; "Melissa O. Smith" is the base alias of Michelle J. Hansen, not a new identity. Advisory A-1 carried |
| B — SQL structure and supported schema rules | PASS | 24/24 columns on the new DM; JSON shapes valid; 22/22 style runs aligned after the −38 shift; People grid 6 × 26 = declared. Advisory B-1 and provisional live-column items carried |
| C — Dates, relationships and consistency | PASS | DM 2022-05-20 is in-slice and follows the 2022-05-19 Justworks I-9/enrolment emails; no base Checkr record for the hire before the cut; Doc and Sheet now agree on who owns the row. Advisories C-2 to C-9 for /prompt and /oe |

## Stage dependencies (stage-evidence-v1)

Reusable static facts, valid while the SQL SHA-256 above and the py9-s2 base are unchanged: ID non-collision (Slack, Gmail, Drive, Docs, Sheets), DM/author resolution, chronology, Gmail threading, Doc style alignment, People grid shape, and alignment with the Vincent, Checkr, intern, Michelle J. Hansen / "Melissa O. Smith" (principal engineer: I-9, Justworks, no Checkr invite by the cut) and Upper90 base facts. Not certified: live execution, live column existence, the state of a universe already seeded with revision 5 (A-1), task difficulty.

### FINAL VERDICT: PASS
Execution status: COMPLETE
Next action: Proceed to /prompt
Evidence limits: Static review only; live execution and live column existence not certified (explicitly_trashed, text_style_runs_json, attachment_text not in snapshot or base export); gmail payload_json '' not shown to break the snapshot but NULL is safer (B-1); on a universe already seeded with revision 5 the #general parent keeps reply_count 5 unless restored (A-1); Gmail body-text Checkr scan hit its match limit, so the no-Checkr-invite finding rests on complete subject scans plus a complete Slack scan
Clock: 2022-05-25 16:35 UTC, S2 — May 25, 2022, 16:35 UTC (py9-s2)
Evaluator model: Claude Opus 5.5 (claude-opus-5-5)
