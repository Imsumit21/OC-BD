# /injection report: static SQL data integrity (PY-9, Quillfern Systems)

Clock: 2022-05-25 16:35 UTC, S2 — May 25, 2022, 16:35 UTC (py9-s2)
review_version: injection-static-v2
Review time: 2026-12-09 08:22 UTC
Input: `01_Universe_Inject.sql`, 25,684 bytes, SHA-256 `3bcd48db5802473046a0f91be007882787580b2390a5154ce6b1c7483077f7f1` (saved input revision 4; replaces revision 3, SHA `0b25244e…7548`, which failed the previous review)
Base manifest: py9-s2 v2 (env py9-env-2026-11-18); services read: slack (`py9-s2-slack/slack.zip`: channels.json, users.json, all 2,076 message files / 187,289 messages), gdrive (`py9-s2-gdrive` data.json, 9,114 drive_files), gdocs (570 docs), gsheets (516 spreadsheets), gmail (`py9-s2-gmail/gmail.zip`, 22,723 thread files)
Lint: `hg_injection_lint.py` injection-lint-v2-py9
Assignment context: S2-08 (Head of Credit Risk search), persona Betty R. Hamilton (CTO and board director), planted failure mode Retrieval: Incomplete search, characteristic ACL

## Summary

Revision 4 keeps the Google Doc "Upper90 closing checklist" and the Google Sheet "Upper90 closing tracker" (tabs Checklist and People), fixes both defects from the previous review, and adds 8 Slack messages:
- 5 replies under the existing 2022-02-12 #general background-check thread (`d8f5c40d72759b287366db0e9509acc5`), plus an UPDATE of that parent's reply counters.
- A new 3-message thread in #recruiting (`C031JSXGXQS`) dated 2022-04-26/27 about a data-intern candidate.

Both earlier defects are fixed: `shared_roles_json` now uses the base list shape, and both files now sit in Corey's My Drive root `d_63cf8b35d9a8ee34f25728`, which matches their `content_path`. All new IDs are unused. The Slack IDs follow the base derivation (`sha256("<channel>|<ts>")[:32]`, checked against the existing parent ID). Every timestamp falls inside the slice, the counters are correct, and the facts are consistent with base records. No demonstrated defect remains. The advisories below are for /prompt and /oe.

## Lint flags and resolutions

| Check | Count | Resolution |
|---|---|---|
| All 14 lint checks (22 statements: 5 DELETE, 14 INSERT, 1 UPDATE) | FAIL 0 / CHECK 0 / INFO 0 | Clean. Checks A–C were still run in full below. `json_shape` covers only snapshot-annotated columns, so `shared_roles_json`, `grid_json`, `style_runs_json` and `metadata_json` content were also parsed by hand: 46 JSON literals, all parse, and all have the base shape. |

## Operation ledger (execution order)

| # | Line | Table | Op | Key / predicate | Result |
|---|---|---|---|---|---|
| 1 | L1 | — | BEGIN | — | OK |
| 2 | L3 | gsheets.sheets_sheets | DELETE | spreadsheet_id `f_2f400c2a36d236154f47fc` | Idempotent cleanup. ID absent from base (516 spreadsheets, verified ID index, scan complete) |
| 3 | L4 | gsheets.sheets_spreadsheets | DELETE | `f_2f400c2a36d236154f47fc` | Same, no base row removed |
| 4 | L5 | gdocs.docs_documents | DELETE | `f_20af86c7fa1816e750fa13` | Absent from base (570 docs, scan complete) |
| 5 | L6 | gdrive.drive_files | DELETE | id IN (`f_20af…13`, `f_2f40…fc`) | Both absent from base (9,114 drive_files, scan complete) |
| 6 | L7 | slack.slack_messages | DELETE | 8 new message IDs | None of the 8 IDs matches any of the 187,289 base message IDs (full scan of all message files). No base row removed |
| 7 | L10 | gdrive.drive_files | INSERT | `f_20af86c7fa1816e750fa13` Google Doc | PASS (parent = Corey's My Drive root; list-shaped shared_roles) |
| 8 | L64 | gdocs.docs_documents | INSERT | `f_20af86c7fa1816e750fa13` | PASS (body 2,064 chars, identical to drive content_text; all 22 style_runs on line boundaries) |
| 9 | L107 | gdrive.drive_files | INSERT | `f_2f400c2a36d236154f47fc` Google Sheet | PASS |
| 10 | L147 | gsheets.sheets_spreadsheets | INSERT | `f_2f400c2a36d236154f47fc` | PASS |
| 11 | L158 | gsheets.sheets_sheets | INSERT | (`f_2f40…fc`, 0) "Checklist" | PASS: row_count 14 = grid rows; column_count 26 = every row width (the earlier advisory is fixed) |
| 12 | L168 | gsheets.sheets_sheets | INSERT | (`f_2f40…fc`, 1) "People" | PASS: row_count 5 = grid rows; 26 = row width |
| 13 | L179 | slack.slack_messages | INSERT | `0340cffc…0145` ts 1644847957.640929, #general reply, Anthony U. Stephens | PASS |
| 14 | L206 | slack.slack_messages | INSERT | `5074c7c0…7772` ts 1644853205.993433, reply, Megan A. Martin | PASS |
| 15 | L233 | slack.slack_messages | INSERT | `f1207366…02a6` ts 1644857902.889848, reply, David A. Black | PASS |
| 16 | L260 | slack.slack_messages | INSERT | `7bfaa1ac…a5f` ts 1644874270.454854, reply, Betty R. Hamilton | PASS |
| 17 | L287 | slack.slack_messages | INSERT | `60c11faf…ef4` ts 1645214807.013321, reply, Corey I. Combs | PASS (see advisories C-2, C-4) |
| 18 | L314 | slack.slack_messages | INSERT | `3096f99b…7e3` ts 1650989649.970573, #recruiting thread parent, Corey | PASS (see advisory C-3) |
| 19 | L341 | slack.slack_messages | INSERT | `50d8500e…c21` ts 1650992632.232296, reply, Betty | PASS |
| 20 | L368 | slack.slack_messages | INSERT | `0d9c228c…4b0` ts 1651067300.726099, reply, Corey | PASS |
| 21 | L396 | slack.slack_messages | UPDATE | id `d8f5c40d72759b287366db0e9509acc5`: reply_count 1→6, reply_users_count 1→5, latest_reply 1644706410.077639→1645214807.013321 | PASS (absolute values, re-runnable) |
| 22 | L398 | — | COMMIT | — | OK |

## Check A: Records, references and IDs (PASS)

- **Slack thread parent:** `d8f5c40d72759b287366db0e9509acc5` is the DB ID of Corey's 2022-02-12 22:49:59 UTC `<!channel>` background-check message (`messages/CAAJB5WSW/2022-02.json` /15, ts 1644706199.173069). This was verified by the base ID scheme `sha256("CAAJB5WSW|1644706199.173069")[:32]`. Its `thread_ts_legacy` matches. The base export shows `reply_count` 1, `reply_users` [UMQQFP6BKKN], and its one reply is Corey's Checkr link at 22:53:30 UTC (/16).
- **New Slack IDs:** all 8 equal `sha256("<channel>|<ts>")[:32]` of their own channel/ts. None collides with the 187,289 base message IDs, and none of the 8 (channel, ts) pairs exists in base (full scan of 2,076 message files).
- **Channels:** `CAAJB5WSW` = #general (public, not archived). `C031JSXGXQS` = #recruiting (public, created 2022-02-03 by Corey, archived by Corey at 2022-04-28 03:23 UTC per `messages/C031JSXGXQS/2022-04.json` /28). The injected thread (2022-04-26 16:14 → 04-27 13:48 UTC) predates the archive.
- **Authors** (users.json + employees_46): `U7DLO2Z0RZ5` Anthony U. Stephens (active 2020-09-09 → 2022-12-19), `UDMQBDEV1EW` Megan A. Martin (2020-07-17 → 2025-03-27), `UFFHG1MGS6T` David A. Black (2019-11-04 → 2026-03-07), `UZ2D7J19ILI` Betty R. Hamilton (2020-02-10 → 2026-02-12), `UMQQFP6BKKN` Corey I. Combs. Everyone is active on their message dates. The names in `metadata_json.user_profile` match the user IDs, and there are no new accounts. All four Feb repliers +1'd the parent in base (`reactions[0].users`), and Betty posts in #recruiting in April 2022 base (/4–/6, /27), so every author was active in the channel at that time.
- **Drive/Docs/Sheets:** IDs unused (verified ID indexes; 9,114 / 570 / 516 records, scans complete). The new parent `d_63cf8b35d9a8ee34f25728` is Corey's My Drive root (`/drive_files/115`: owner `corey.combs2@gmail.com`, `parents []`, `shared_drive_id` null). Its base children (`/drive_files/116`, `/123`, `/140`, `/200`) are personal, private, non-shared-drive items, the same pattern as the new rows. `content_path` follows `<owner_email>/<path>` (id_contracts.json). The docs and gsheets `drive_file_id` values point at drive rows created earlier in the same transaction, so both files are readable (Env 6.1).
- **Identities:** `corey.combs2@gmail.com` is correct for S2. `betty.hamilton@quillfern.com` is Betty's S2 seat (roster.json).

## Check B: SQL structure and supported schema rules (PASS)

- BEGIN/COMMIT wrapped. Column and value counts match in all 14 INSERTs. `''` escaping is correct, and `"index"` is quoted. No generated column (`text_fts`) is set. No text-format date columns are used (no Linear).
- **Required columns:** every NOT NULL, no-default column in the snapshot is supplied for all five tables (slack_messages: id, ts, channel_id, type, text, reply_count, reply_users_count, is_activity_message, reactions_json, files_json, attachments_json, created_at, metadata_json).
- **JSON shapes:** `reactions_json`/`files_json`/`attachments_json` = `'[]'` (array). `metadata_json` = object on all 8 rows. `shared_roles_json` = `[{"email","role"}]` list on both drive rows (fixes previous defect 1; base shape is 7,438/7,438 lists). `parents_json`, `shared_with_emails_json`, `owners_json` and `style_runs_json` are lists, and `grid_json` is a list of 26-wide rows.
- **Slack text conventions** match base. `&gt;` is HTML-escaped in `text` but raw in blocks (base /15 uses `&amp;` in text and `&` in blocks). Mentions use `<@UZ2D7J19ILI>` in text and a `{"type":"user"}` block element, as base #recruiting does.

**Provisional schema-snapshot comparison (advisory, unverified snapshot):**

| Table | Column(s) in SQL not in snapshot | Base export evidence | Status |
|---|---|---|---|
| gdrive.drive_files | `shared_groups_json`, `drive_id`, `shared_drive_id` | Present in base export on drive records | MISMATCH vs snapshot, likely live. Advisory |
| gdrive.drive_files | `explicitly_trashed` | Not in base export | NOT COVERED. Advisory |
| gdocs.docs_documents | `text_style_runs_json` | Not in base export | NOT COVERED. Advisory |
| slack.slack_messages | `attachment_text` | Not in base export or snapshot | NOT COVERED. Advisory |

If any of these four columns does not exist in the live database, the whole transaction rolls back and nothing is seeded. Before saving, confirm them in Universe Explorer:
`SELECT table_name, column_name FROM information_schema.columns WHERE (table_schema, table_name) IN (('gdrive','drive_files'),('gdocs','docs_documents'),('slack','slack_messages'));`
Or drop them from both the column and value lists (all carry neutral values: `FALSE`, `'[]'`, `NULL`). The `_changelog` step will also show it: no rows means the script rolled back.

## Check C: Dates, relationships and consistency (PASS)

**Chronology (PASS):**
- **Slack:** each `ts` converts exactly to its `created_at`. #general replies: 2022-02-14 14:12:37, 15:40:05, 16:58:22, 21:31:10 and 2022-02-18 20:06:47 UTC, all after the parent (02-12 22:49:59) and its base reply (22:53:30). #recruiting: parent 2022-04-26 16:14:09, replies 17:03:52 and 2022-04-27 13:48:20 UTC. That is before the channel was archived (04-28 03:23) and well before the slice clock. "Booked for Thursday afternoon" was posted Wed 04-27, so Thursday is 04-28.
- **Drive/Docs/Sheets:** Doc 15:52:40 → 16:18:05 UTC and Sheet 16:01:13 → 16:16:47 UTC on 2022-05-25, all ≤ 16:35 and created ≤ modified. Both come after Corey's term-sheet email to the board (Wed 25 May 2022 09:45 -0600 = 15:45 UTC). Target dates 5/27–6/10 are plan fields.

**Relationships (PASS):**
- **#general parent counters after the SQL:** 6 replies (1 base + 5 new). The reply users are {Corey, Anthony, Megan, David, Betty}, so the count of 5 is correct, and latest_reply is Corey's 2022-02-18 message. All five new replies carry `parent_user_id` UMQQFP6BKKN, which matches the parent's author.
- **#recruiting parent:** reply_count 2, reply_users_count 2 (Betty, Corey), latest_reply = 1651067300.726099. Correct.

**Facts against base (PASS):**
- The Feb replies ("the signature box is right at the end of the form") match Corey's base reply ("looks like there is a signature at the end … Pls do it at the link below").
- "Vincent T. Johns did his through the link in his offer email" fits the base timeline:
  - 2022-02-10: still a candidate (`messages/DQA2YRQGL/2022-02.json` /128–/134).
  - Offer letter drafted 2022-02-10. Its text makes the offer contingent on "complete a background check" (gdocs `/docs_documents/480`; drive `/drive_files/7640`).
  - Executed copy created 2022-02-13 (`/drive_files/7639`).
  - Justworks enrollment notice to Betty on 2022-02-14 (gmail `betty.hamilton@quillfern.com_1724751235721605728.json`).
  - So a completed Checkr check by 02-18 is consistent. He is the Credit Key hire announced in #general on 2022-03-08 (`messages/CAAJB5WSW/2022-03.json` /2).
- The Upper90 doc facts carry over from the previous review and are still verified: term sheet `/drive_files/5997`, the CP list including "background checks on key management of the Borrower", and the board observer seat dropped.

**Content rules (PASS):** Every record is substantive (Env 6.2). The short Slack replies are natural confirmations that record who completed the form, so they are not stubs or padding. The voice is natural, with no AI-prose markers, Markdown headings or decorative emoji (Env 6.4). There is no solver/grader-facing text or steering (Env 6.6). The Doc's request to Betty is an in-world ask.

### ADVISORY / CHECK (for /prompt and /oe; not injection defects)

- **C-1 Slack persona reachability (highest priority for /prompt).** In py9-s2 `channels.json`, #general `CAAJB5WSW` lists `members` = [Corey, Cultural Bot], and #recruiting `C031JSXGXQS` has 0 members and is archived. Betty (`UZ2D7J19ILI`) is in neither list, although she posts in both channels in base. Her only listed memberships are DMs/MPDMs (e.g. `DU6RY8X4H` with Corey). The ACL policy scopes Slack reads to `members_json`. If the task needs any of the 8 injected Slack messages, /prompt must confirm Betty can actually read them in an agent run. If she can't, the evidence has to move to a surface she can read, for example the Betty–Corey DM `DU6RY8X4H` or an email to her. Persona visibility is outside /injection's static certification, so this does not affect this verdict.
- **C-2 Checkr PDFs pointer.** Corey's 02-18 message says the "PDFs are saved in Team > Employees on the shared drive". The folders exist: `Team` `d_a802c310c818a8a89262f4` → `Employees` `d_b5f1afa7db98690c4acd70`, created 2022-02-09, with per-person subfolders under `Current`. But no Checkr/background-check file exists anywhere in py9-s2 Drive (0 hits for "checkr" and "background check" across all 9,114 drive_files, scan complete). That shared drive's folders are also not shared with Betty. As an in-world pointer this is acceptable (Env 6.3). The rubric/OEs must not require the agent to open, cite or attach a Checkr report.
- **C-3 Data-intern decoy vs base.** The injected 04-26 thread makes Malik R. Donnelly (a new external name, absent from base) Corey's top pick for the dashboards data intern. Base later shows:
  - Corey introduces Peter Q. Collins (HBS) as the potential biz-ops intern for the dashboards on 2022-05-01 (`DQA2YRQGL`) and 2022-05-10 (`D03D6LQKJ01`, `D0337FAHNMP`).
  - On 2022-05-12, in the Betty–Corey DM `DU6RY8X4H`, Corey says: "we decided to get a Retool Expert to work with us instead of an intern".

  The records are consistent: Peter can be the second finalist, and the later DM supersedes both. This reads as the planted Incomplete-search trap: the stale April thread vs the May 12 pivot to a vendor, which flips the People-tab "Data intern / Intern (W-2)" row. /prompt and /oe should confirm the May 12 DM settles the row and that Malik's outcome isn't graded as a separate fork.
- **C-4 Vincent's offer email / letter visibility.** No offer email to Vincent is in base Gmail. His executed offer letter sits in shared drive folder `Team/Terminated/Former Employees/Vincent T. Johns/`, shared with Corey and two external addresses but not with Betty. That folder path is a pre-existing base anachronism, since he is active until 2023-03-02, and the SQL does not build on it. Evidence for his engagement type that Betty can read: the Justworks enrollment and I-9 notices in her mailbox (2022-02-14). Evidence for his check status: the injected Slack message (see C-1).
- **C-5 Rules stated in the Doc.** The Doc defines key management ("officers plus whoever owns credit and underwriting decisions") and the reports-vs-yes/no rule. That is in-world, but whether it gives away too much belongs to /prompt and /hardness.

**Known base issues:** none of the 8 cumulative S2 contradictions (GMV, web-app launch, time-tracker, Austin launch, total funding, card launch status, min revenue policy, cashback rate) touches Upper90, hiring, interns or background checks. The SQL uses Corey's S2 address and builds on no listed quirk. The merged-Slack quirk (#6) doesn't change attribution here: the injected messages use each person's own user ID, consistent with nearby base messages.

## Results

| Check | Result | Evidence / unresolved required check |
|---|---|---|
| A — Records, references and IDs | PASS | Parent `d8f5c40d…acc5` resolved via base ID scheme; 8 Slack IDs + 2 file IDs unused (full scans); channels, authors, root folder and content_path contract verified |
| B — SQL structure and supported schema rules | PASS | Structure, required columns and JSON shapes OK. Provisional: `explicitly_trashed`, `text_style_runs_json`, `attachment_text` not covered by snapshot or base export |
| C — Dates, relationships and consistency | PASS | Chronology, thread counters and facts consistent with base. Advisories C-1 to C-5 handed to /prompt and /oe |

Both previous defects are resolved: (1) `shared_roles_json` shape and (2) the My Drive file parented under a shared-drive folder.

## Stage dependencies (stage-evidence-v1)

Reusable static facts, valid while the SQL SHA-256 above and the py9-s2 base are unchanged: ID non-collision (Slack, Drive, Docs, Sheets), parent/channel/author resolution, chronology, thread counters, and alignment with the Vincent and Upper90 base facts. Not certified: live execution, live column existence, Betty's Slack visibility (C-1), task difficulty.

### FINAL VERDICT: PASS
Execution status: COMPLETE
Next action: Proceed to /prompt
Evidence limits: Static review only; live execution and live column existence not certified (explicitly_trashed, text_style_runs_json, attachment_text not in snapshot or base export); persona Slack visibility (Betty not in channels.json members of #general/#recruiting) is for /prompt
Clock: 2022-05-25 16:35 UTC, S2 — May 25, 2022, 16:35 UTC (py9-s2)
Evaluator model: Claude Opus 5.5 (claude-opus-5-5)
