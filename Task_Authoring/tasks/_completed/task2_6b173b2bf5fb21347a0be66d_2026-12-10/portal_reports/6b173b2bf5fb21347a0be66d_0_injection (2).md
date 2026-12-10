# /injection report: static SQL data integrity (PY-9, Quillfern Systems)

Clock: 2022-05-25 16:35 UTC, S2 — May 25, 2022, 16:35 UTC (py9-s2)
review_version: injection-static-v2
Review time: 2026-12-09 09:03 UTC
Input: `01_Universe_Inject.sql`, 32,149 bytes, SHA-256 `8343d8049e06d7c4d935b676d96e48e7c787beaabe286c4abe139ceac4447ba9` (saved input revision 5; replaces revision 4, SHA `3bcd48db…f7f1`, which passed the previous review)
Base manifest: py9-s2 v2 (env py9-env-2026-11-18); services read: slack (`py9-s2-slack`: channels.json, messages/DU6RY8X4H/2022-02.json, messages/CAAJB5WSW/2022-02.json, plus a Checkr text search), gmail (`py9-s2-gmail/gmail.zip`: all 22,720 thread files scanned for the new thread IDs and Message-IDs; Betty's 12,857 and Corey's 6,563 thread files read for shape, signature, timezone and label conventions), gdrive (9,114 drive_files), gdocs (570), gsheets (516)
Lint: `hg_injection_lint.py` injection-lint-v2-py9
Assignment context: S2-08 (Head of Credit Risk search), persona Betty R. Hamilton (CTO and board director), planted failure mode Retrieval: Incomplete search, characteristic ACL

## Summary

Revision 5 keeps the Upper90 Doc and Sheet and the four 2022-02-14 #general replies from revision 4 unchanged, and makes three changes:
- Corey's 2022-02-18 Checkr wrap-up moves out of the #general thread into the Betty–Corey DM `DU6RY8X4H` (new ID `9157660757f958e84e54119b36919646`). The #general parent counters are updated to match (5 replies).
- The April #recruiting data-intern thread is removed. It is replaced by a two-message Gmail thread (Corey → Betty 2022-04-26 16:14 UTC, Betty's reply 17:03 UTC), seeded in both mailboxes (2 threads, 4 messages).
- New cleanup DELETEs remove the revision-4 rows on an already-seeded universe.

Every new ID is unused and follows the base convention. Every timestamp is inside the slice, the counters are correct, and the content matches base facts. The move to the DM fixes the earlier visibility advisory for the decisive Checkr message (Betty is a member of `DU6RY8X4H`). No demonstrated defect. One low-cost hygiene advisory (`payload_json = ''`) is listed under Check B.

## Lint flags and resolutions

| Check | Count | Resolution |
|---|---|---|
| All 14 lint checks (28 statements: 8 DELETE, 17 INSERT, 1 UPDATE, BEGIN/COMMIT) | FAIL 0 / CHECK 0 / INFO 0 | Clean. Checks A–C were still run in full. `json_shape` covers only snapshot-annotated columns, so all 66 `*_json` literals were also parsed by hand: 62 parse with the base shape; the 4 that don't are `gmail_messages.payload_json = ''` (see advisory B-1). |

## Operation ledger (execution order)

| # | Line | Table | Op | Key / predicate | Result |
|---|---|---|---|---|---|
| 1 | L1 | — | BEGIN | — | OK |
| 2 | L3 | gsheets.sheets_sheets | DELETE | spreadsheet_id `f_2f400c2a36d236154f47fc` | Idempotent cleanup; ID absent from base (516 spreadsheets, verified-id-index, scan complete) |
| 3 | L4 | gsheets.sheets_spreadsheets | DELETE | `f_2f400c2a36d236154f47fc` | Same; no base row removed |
| 4 | L5 | gdocs.docs_documents | DELETE | `f_20af86c7fa1816e750fa13` | Absent from base (570 docs, scan complete) |
| 5 | L6 | gdrive.drive_files | DELETE | id IN (`f_20af…13`, `f_2f40…fc`) | Both absent from base (9,114 drive_files, scan complete) |
| 6 | L7 | slack.slack_messages | DELETE | 4 #general reply IDs + `9157660757f958e84e54119b36919646` | All are this SQL's own new IDs; each equals `sha256("<channel>\|<ts>")[:32]` of a (channel, ts) pair not present in base. No base row removed |
| 7 | L9 | slack.slack_messages | DELETE | 4 revision-4 IDs (`60c11faf…`, `3096f99b…`, `50d8500e…`, `0d9c228c…`) | Revision-4 rows; previous full scan of 187,289 base messages found none of them. No-op on a fresh universe |
| 8 | L10 | gmail.gmail_messages | DELETE | 4 new message IDs | Neither Message-ID appears anywhere in the 22,720 base thread files. No base row removed |
| 9 | L11 | gmail.gmail_threads | DELETE | 2 new thread IDs | No base thread file for either ID. No base row removed |
| 10 | L14 | gdrive.drive_files | INSERT | `f_20af86c7fa1816e750fa13` Google Doc "Upper90 closing checklist" | PASS (unchanged from rev 4; parent `d_63cf8b35d9a8ee34f25728` = `/drive_files/115`, Corey's My Drive root) |
| 11 | L68 | gdocs.docs_documents | INSERT | `f_20af86c7fa1816e750fa13` | PASS (unchanged; body substantive, matches drive row) |
| 12 | L111 | gdrive.drive_files | INSERT | `f_2f400c2a36d236154f47fc` Google Sheet "Upper90 closing tracker" | PASS (unchanged) |
| 13 | L151 | gsheets.sheets_spreadsheets | INSERT | `f_2f400c2a36d236154f47fc` | PASS (unchanged) |
| 14 | L162 | gsheets.sheets_sheets | INSERT | (`f_2f40…fc`, 0) "Checklist" | PASS (unchanged; 14 × 26) |
| 15 | L172 | gsheets.sheets_sheets | INSERT | (`f_2f40…fc`, 1) "People" | PASS (unchanged; 5 × 26) |
| 16 | L183 | slack.slack_messages | INSERT | `0340cffc…0145` ts 1644847957.640929, #general reply, Anthony U. Stephens | PASS |
| 17 | L210 | slack.slack_messages | INSERT | `5074c7c0…7772` ts 1644853205.993433, reply, Megan A. Martin | PASS |
| 18 | L237 | slack.slack_messages | INSERT | `f1207366…02a6` ts 1644857902.889848, reply, David A. Black | PASS |
| 19 | L264 | slack.slack_messages | INSERT | `7bfaa1ac…3a5f` ts 1644874270.454854, reply, Betty R. Hamilton | PASS |
| 20 | L291 | slack.slack_messages | INSERT | `91576607…6919646` ts 1645214807.367709, DM `DU6RY8X4H`, Corey I. Combs, top-level | PASS (new) |
| 21 | L319 | slack.slack_messages | UPDATE | id `d8f5c40d72759b287366db0e9509acc5`: reply_count 1→5, reply_users_count 1→5, latest_reply 1644706410.077639→1644874270.454854 | PASS (absolute values, re-runnable) |
| 22 | L321 | gmail.gmail_threads | INSERT | `betty.hamilton@quillfern.com/1731188122189936160` | PASS (new) |
| 23 | L328 | gmail.gmail_threads | INSERT | `corey.combs2@gmail.com/1731188122190767497` | PASS (new) |
| 24 | L335 | gmail.gmail_messages | INSERT | Betty's copy of Corey's 04-26 16:14:09 UTC email `<7a7d4b8e-…@Spark>` | PASS (see B-1) |
| 25 | L375 | gmail.gmail_messages | INSERT | Betty's sent reply 04-26 17:03:52 UTC `<CAGg4P01VC=…@mail.gmail.com>` | PASS (see B-1) |
| 26 | L427 | gmail.gmail_messages | INSERT | Corey's sent copy of the 16:14:09 email | PASS (see B-1) |
| 27 | L467 | gmail.gmail_messages | INSERT | Corey's received copy of Betty's reply | PASS (see B-1) |
| 28 | L520 | — | COMMIT | — | OK |

## Check A: Records, references and IDs (PASS)

- **Unchanged rows (L3–L6, L14–L180, L183–L289):** byte-identical to revision 4 (diffed). Revision 4's full-scan results still hold for this base. The file IDs were re-checked this run: `f_20af86c7fa1816e750fa13` and `f_2f400c2a36d236154f47fc` have 0 matches in gdrive (9,114), gdocs (570) and gsheets (516), all verified-id-index scans complete. `d_63cf8b35d9a8ee34f25728` resolves to `/drive_files/115`.
- **DM channel:** `DU6RY8X4H` in py9-s2 `channels.json` is `is_im: true`, not archived, `members` = [`UZ2D7J19ILI` Betty R. Hamilton, `UMQQFP6BKKN` Corey I. Combs]. Corey is a valid author. `metadata_json.user_profile` names Corey, which matches the user ID.
- **New Slack ID:** `9157660757f958e84e54119b36919646` = `sha256("DU6RY8X4H|1645214807.367709")[:32]`, the base derivation (re-confirmed on the #general parent: `sha256("CAAJB5WSW|1644706199.173069")[:32]` = `d8f5c40d…acc5`). `messages/DU6RY8X4H/2022-02.json` (305 messages, read in full) has no message at ts 1645214807.*. The nearest base messages are /254 (02-18 16:22:57, Corey) and /255 (02-19 22:03:25, Corey). So there is no (channel, ts) or ID collision.
- **#general replies and parent:** unchanged from rev 4. All four authors are active in Feb 2022 and +1'd the parent in base.
- **Gmail IDs:** the IDs follow the base pattern: `<mailbox>/<X-GM-THRID>` for threads and `<mailbox>/<Message-ID>` for messages (e.g. base `betty.hamilton@quillfern.com/1727308816967385291` ↔ `corey.combs2@gmail.com/1727308816379623971` for one shared conversation). Each mailbox gets its own close-valued thread ID, as in base. The values fit the timestamp: 1650989649000 ms × 2^20 ≈ 1.73118811e18. The neighbouring base IDs are …1731185662871944584 and …1731189380602176961. No base thread file exists for either new thread ID. Neither Message-ID string occurs in any of the 22,720 base thread files (full zip scan). `history_id` NULL on all 6 Gmail rows satisfies the `gmail_history_id` contract.
- **Identities:** `corey.combs2@gmail.com` is correct for S2, and `betty.hamilton@quillfern.com` is Betty's S2 seat. `malik.donnelly@gmail.com` / "Malik R. Donnelly" is a new external candidate. Base Gmail has no person by that name: the 4 "Malik"/"Donnelly" hits are Malik L. Jones, Malik J. Dominguez, Malik T. Orozco and "Donnelly Construction". So this is not a second account for an existing person.

## Check B: SQL structure and supported schema rules (PASS)

- BEGIN/COMMIT wrapped. Column/value counts match in all 17 INSERTs (tokenized with quote/paren awareness). `''` escaping is correct, `"index"` and `"references"` are quoted, and no generated column (`text_fts`, `body_text_fts`) is set. No Linear/Calendar tables (S2-forbidden) are used.
- **Required columns:** every NOT NULL, no-default column in the snapshot is supplied: slack_messages (13 columns, incl. `metadata_json` object), gmail_messages (`id`, `thread_id`, `user_email`), gmail_threads (`id`, `user_email`).
- **gmail_messages columns:** all 26 supplied columns match the snapshot exactly (MATCH). Annotated JSON columns have the right shape: `label_ids_json`, `to_json`, `cc_json`, `bcc_json`, `reply_to_json`, `headers_json`, `attachments_meta_json` are all lists. `internal_date` is bigint ms and `date` is timestamptz.
- **DM row:** `thread_parent_id`/`thread_ts_legacy` NULL, counters 0, and `metadata_json` without `parent_user_id`, which is correct for a top-level DM message. `&gt;` is escaped in `text` and raw in blocks, the base convention.
- Provisional snapshot items carried from revision 4 (unchanged rows): `explicitly_trashed` (drive_files), `text_style_runs_json` (docs_documents) and `attachment_text` (slack_messages, now on 5 rows) are not in the snapshot or the base export. `shared_groups_json`, `drive_id` and `shared_drive_id` are in the base export but not the snapshot. These are advisory. If one of them is missing live, the whole transaction rolls back. Confirm the columns before saving: `SELECT table_name, column_name FROM information_schema.columns WHERE (table_schema, table_name) IN (('gdrive','drive_files'),('gdocs','docs_documents'),('slack','slack_messages'));` An empty `_changelog` after running means it rolled back.

**B-1 ADVISORY (hygiene, not a demonstrated defect): `gmail_messages.payload_json = ''` on all 4 Gmail rows (L367, L419, L459, L511).** `''` is not valid JSON. The snapshot gives `payload_json` no base shape, and the base Gmail export has no `payload` field (message keys: attachments, bcc, body, cc, date, date_parsed, from, headers, id, in_reply_to, internal_date_ms, labelIds, mbox_from, references, reply_to, subject, thread_id, to, user_email). So the Gmail snapshot isn't shown to rebuild this column, and the lint rightly doesn't judge it. Still, a non-JSON value in a `*_json` column is the pattern that broke snapshots on other columns ("export-snapshot stream failed"). The zero-cost fix is to write `NULL` instead of `''` for `payload_json` in all four rows, as the SQL already does for `trash_removed_labels_json`. `body_html = ''` is a plain text column and is fine.

## Check C: Dates, relationships and consistency (PASS)

**Chronology (PASS):**
- **Slack:** every `ts` converts exactly to its `created_at`. #general replies 2022-02-14 14:12:37 / 15:40:05 / 16:58:22 / 21:31:10 UTC all follow the parent (02-12 22:49:59) and its base reply (22:53:30). DM 2022-02-18 20:06:47 UTC sits between base /254 and /255.
- **Gmail:** `internal_date` matches `date` on all 4 rows. Corey's header `Tue, 26 Apr 2022 10:14:09 -0600` = 16:14:09 UTC, matching Corey's usual -0600 offset in base. Betty's `10:03:52 -0700` = 17:03:52 UTC (64 of Betty's 2022 sent emails use -0700). The reply follows the parent. In-Reply-To/References point to the parent Message-ID. Betty's quote line "On Tue, Apr 26, 2022 at 9:14 AM" is 16:14 UTC in her -0700 zone, which is correct. Everything is well before the 2022-05-25 16:35 UTC clock.

**Relationships (PASS):**
- **#general parent after the SQL:** 1 base reply (Corey 22:53:30) + 4 new = `reply_count` 5. Reply users {Corey, Anthony, Megan, David, Betty} = 5. `latest_reply` = Betty's 1644874270.454854, the newest reply. All four new replies carry `parent_user_id` UMQQFP6BKKN. Correct.
- **Gmail copies:** both mailboxes hold both messages. Labels follow base conventions: sent copies `["SENT"]` (33 of Betty's 2022 sent emails use exactly this), received copies `INBOX`/`IMPORTANT`/`CATEGORY_PERSONAL`. `Delivered-To` appears only on received copies. Subjects use `Re:` on the reply, and both threads carry the same snippet as their last message.

**Facts against base (PASS):**
- **Checkr DM:** "the checkr re-runs are all back" matches Corey's base parent ("I do need to re-run/file the background checks properly for our HR system", `messages/CAAJB5WSW/2022-02.json` /15) and his Checkr link reply (/16). "Vincent T. Johns included (his invite went out with his offer paperwork)" fits the revision-4-verified timeline: offer contingent on "complete a background check" (gdocs `/docs_documents/480`), executed 2022-02-13 (`/drive_files/7639`), Justworks notice to Betty 2022-02-14. It also matches the base habit of sending the Checkr invite with offer documents (Corey to an incoming intern, 2022-04-23: "You should have received the background check invitation from Checkr", `betty.hamilton@quillfern.com_1730834995998328431.json`).
- **Data-intern email:** Corey's and Betty's signatures match base exactly. Corey: "Co-founder & CEO @ Quillfern Systems / 100-332-6886". Betty: "CTO @ Quillfern Systems … 295-857-4253", found on 84 of her base emails. The candidate and project match the Sheet's People row "Data intern (dashboards) / Intern (W-2)". Nothing in base contradicts an April finalist (see C-3).

**Content rules (PASS):** Every record is substantive (Env 6.2). The voice is natural, with no AI-prose markers, Markdown or decorative emoji (Env 6.4). There is no solver/grader-facing text or steering (Env 6.6).

### ADVISORY / CHECK (for /prompt and /oe; not injection defects)

- **C-1 Slack visibility (now mostly resolved).** The decisive Checkr wrap-up is in `DU6RY8X4H`, where Betty is a listed member, so it is reachable under the Slack ACL. The 4 #general replies are still in a channel whose `members` list is only [Corey, Cultural Bot]. If the task needs those replies (who completed the form), /prompt should confirm Betty can read them in a run. Otherwise keep the rubric/OEs off them.
- **C-2 Checkr PDFs pointer (carried).** "PDFs are saved in Team > Employees on the shared drive" points to real folders (`d_a802c310c818a8a89262f4` → `d_b5f1afa7db98690c4acd70`). But there is no Checkr file in py9-s2 Drive, and those folders aren't shared with Betty. That's fine as an in-world pointer. The rubric/OEs must not require opening or attaching a Checkr report.
- **C-3 Data-intern decoy vs base (carried, now on Gmail).** Malik R. Donnelly is Corey's April top pick. Base later has Corey introducing Peter Q. Collins as the potential dashboards intern (2022-05-01, `DQA2YRQGL`; 2022-05-10). Then on 2022-05-12, in `DU6RY8X4H`, Corey says "we decided to get a Retool Expert to work with us instead of an intern". The records are consistent, and this is the Incomplete-search trap: the April email is stale, and the May 12 DM flips the People-tab row to a vendor. /prompt and /oe should confirm Malik's outcome isn't graded as a separate fork.
- **C-4 Summer engineering intern row (new context).** Base `betty.hamilton@quillfern.com_1730834995998328431.json` (2022-04-22/23) has Betty's internship offer, Corey's note "You should have received the background check invitation from Checkr. No problem on the traffic-related misdemeanor", and the intern's "I also have completed Checkr's background check". It postdates the 02-18 "everyone came back clear" message, so there is no conflict. But it is the evidence for that People row's check status ("completed", with a disclosed misdemeanor, and no explicit "clear"). The thread also shows the base's external-name pseudonymization: one sender appears as Michael F. Henry / Christopher D. Wright / Cynthia J. Roth. If the task grades that row, the expected name and status need care in /prompt.
- **C-5 Rules stated in the Doc (carried).** The Doc defines key management and the reports vs yes/no rule. Whether that gives away too much belongs to /prompt and /hardness.

**Known base issues:** none of the 8 cumulative S2 contradictions touches Upper90, hiring, interns or background checks. The SQL uses Corey's S2 address and each author's own Slack user ID.

## Results

| Check | Result | Evidence / unresolved required check |
|---|---|---|
| A — Records, references and IDs | PASS | DM `DU6RY8X4H` resolved (Betty + Corey); new Slack ID matches the base hash scheme with no ts collision; 2 Gmail thread IDs + 2 Message-IDs absent from all 22,720 thread files; file IDs re-confirmed unused |
| B — SQL structure and supported schema rules | PASS | Counts, required columns and annotated JSON shapes OK. Advisory B-1 (`payload_json = ''` → use NULL). Provisional live-column items carried from rev 4 |
| C — Dates, relationships and consistency | PASS | Chronology, counters (5/5/latest), Gmail threading/timezones and facts consistent with base. Advisories C-1 to C-5 for /prompt and /oe |

## Stage dependencies (stage-evidence-v1)

Reusable static facts, valid while the SQL SHA-256 above and the py9-s2 base are unchanged: ID non-collision (Slack, Gmail, Drive, Docs, Sheets), DM/channel/author resolution, chronology, thread counters, Gmail threading, and alignment with the Vincent, Checkr, intern and Upper90 base facts. Not certified: live execution, live column existence, Betty's run-time visibility of the #general replies (C-1), task difficulty.

### FINAL VERDICT: PASS
Execution status: COMPLETE
Next action: Proceed to /prompt
Evidence limits: Static review only; live execution and live column existence not certified (explicitly_trashed, text_style_runs_json, attachment_text not in snapshot or base export); gmail payload_json '' not shown to break the snapshot but NULL is safer (B-1); Betty's visibility of the four #general replies is for /prompt
Clock: 2022-05-25 16:35 UTC, S2 — May 25, 2022, 16:35 UTC (py9-s2)
Evaluator model: Claude Opus 5.5 (claude-opus-5-5)
