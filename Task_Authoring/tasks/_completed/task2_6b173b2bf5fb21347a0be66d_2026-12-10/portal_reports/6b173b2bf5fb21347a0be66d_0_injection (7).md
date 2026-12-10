# /injection report: static SQL data integrity (PY-9, Quillfern Systems)

Clock: 2022-05-25 16:35 UTC, S2 — May 25, 2022, 16:35 UTC (py9-s2)
review_version: injection-static-v2
Review time: 2026-12-09 18:21 UTC
Input: `01_Universe_Inject.sql` (upload "01_Universe_Inject (7).sql"), 47,756 bytes, 723 lines, SHA-256 `b60cfcec1e2de7002c6332aa8f63f7c97ff08bd2066a78631a26facd3e2b7d37` (saved input revision 12)
Base manifest: py9-s2 v2 (env py9-env-2026-11-18)
Lint: `hg_injection_lint.py` injection-lint-v2-py9
Assignment context: S2-08 (Head of Credit Risk search, plus intern and vendor threads), persona Betty R. Hamilton (CTO and board director), planted failure mode Retrieval: Incomplete search, characteristic ACL

## Summary

This revision keeps every statement of the previous revision (SHA `3fd636fd…`, PASS) byte-for-byte and adds three things:
1. A thread reply from Corey (2022-05-24 21:14 UTC) under the base Betty–Corey DM message of 2022-05-11 about Melissa O. Smith: "closing the loop on our new hire here: he asked when we'd run his report so i kicked it off saturday instead of waiting. came back clean this morning".
2. Two thread replies in the base Betty–Michael F. Henry DM under Betty's 2022-05-23 "invite to stripe sent": Michael says his April background-check link "never went through… the link has expired now", and Betty answers that she'll get Corey to send a new one.
3. Two UPDATEs that turn those two base messages into thread parents (reply counts, latest reply, thread metadata). The cleanup DELETE on line 7 also lists the three new row IDs, so the script can be re-run.

All new IDs are unused. The UPDATE targets resolve to the intended base messages. Timestamps are before the cutoff and after their parents. The new content fits the base and the earlier injected records. No defect found.

## Lint flags and resolutions

| Check | Count | Resolution |
|---|---|---|
| All 14 lint checks (35 statements: BEGIN, 8 DELETE, 23 INSERT, 2 UPDATE, COMMIT) | FAIL 0 / CHECK 0 / INFO 0 | Clean. Checks A–C were still done by hand below |

## Operation ledger (execution order)

Statements 1–20 and 23–35 are identical to the previous revision. Their results come from that review (same base manifest, review version and lint version; see "Stage dependencies"). The new and changed statements are marked **NEW** and were checked in full in this run.

| # | Line | Table | Op | Key / predicate | Result |
|---|---|---|---|---|---|
| 1 | 1 | — | BEGIN | — | OK |
| 2–5 | 3–6 | gsheets.sheets_sheets / sheets_spreadsheets / gdocs.docs_documents / gdrive.drive_files | DELETE | own IDs `f_2f400c2a36d236154f47fc`, `f_20af86c7fa1816e750fa13` | Re-run cleanup; IDs absent from base |
| 6 | 7 | slack.slack_messages | DELETE (**changed**) | own IDs `9157660757…`, `2f81e8ce5c…`, plus **new** `400f01e3a5362cd6b7052becc868cf55`, `6c1b39bbe48576e6c53e843c4d3368ed`, `1aa6a5f4792e8208f9083cdf41670a78` | The 3 new IDs are absent from base (complete Slack scan, 0 hits). No base row is removed |
| 7 | 9 | slack.slack_messages | DELETE | 8 IDs from earlier revisions | Does nothing on a fresh universe (A-1) |
| 8–9 | 10–11 | gmail.gmail_messages / gmail_threads | DELETE | own message and thread IDs | Absent from base |
| 10–15 | 14–181 | gdrive / gdocs / gsheets | INSERT | Doc "Upper90 closing checklist", Sheet "Upper90 closing tracker" (Checklist 14×26, People 6×26) | PASS (previous review) |
| 16 | 183 | slack.slack_messages | INSERT | DM `DU6RY8X4H`, ts `1645214807.367709` (2022-02-18) | PASS (previous review) |
| 17 | 210 | slack.slack_messages | INSERT | DM `DU6RY8X4H`, ts `1653066728.583127` (2022-05-20) | PASS (previous review) |
| 18 | 237 | slack.slack_messages | INSERT **NEW** | `400f01e3…`, DM `DU6RY8X4H`, ts `1653426877.846219` (2022-05-24 21:14:37 UTC), user `UMQQFP6BKKN`, parent `07b29a468c8b18e12a3e8acbb8a144db` / `1652286139.498229` | PASS |
| 19 | 264 | slack.slack_messages | INSERT **NEW** | `6c1b39bb…`, DM `D03CQU0J96G`, ts `1653408192.271539` (2022-05-24 16:03:12 UTC), user `UCW542MJDY0` (Michael F. Henry), parent `e45806fbe01411325f4244cb25ad5889` / `1653328584.039049` | PASS |
| 20 | 291 | slack.slack_messages | INSERT **NEW** | `1aa6a5f4…`, DM `D03CQU0J96G`, ts `1653409245.604118` (2022-05-24 16:20:45 UTC), user `UZ2D7J19ILI` (Betty), same parent | PASS |
| 21 | 319 | slack.slack_messages | UPDATE **NEW** | `WHERE id = '07b29a468c8b18e12a3e8acbb8a144db'`: thread_ts_legacy = own ts, reply_count 1, reply_users_count 1, latest_reply `1653426877.846219`, metadata_json | PASS (target resolves; see A) |
| 22 | 320 | slack.slack_messages | UPDATE **NEW** | `WHERE id = 'e45806fbe01411325f4244cb25ad5889'`: thread_ts_legacy = own ts, reply_count 2, reply_users_count 2, latest_reply `1653409245.604118`, metadata_json | PASS (target resolves; see A) |
| 23–34 | 322–722 | gmail.gmail_threads / gmail_messages | INSERT | 4 threads, 8 messages (Malik R. Donnelly intern thread; Lattice Tooling Retool SOW thread; Betty and Corey copies) | PASS (previous review) |
| 35 | 723 | — | COMMIT | — | OK |

## Check details

**A — Records, references and IDs**
- **Slack row-ID scheme.** The base exports don't store database row IDs. I recomputed them: `sha256("<channel_id>|<ts>")[:32]` reproduces both UPDATE targets. `07b29a468c8b18e12a3e8acbb8a144db` = `DU6RY8X4H|1652286139.498229`, which is `messages/DU6RY8X4H/2022-05.json` `/40`, Corey: "about to meet with Melissa O. Smith…". `e45806fbe01411325f4244cb25ad5889` = `D03CQU0J96G|1653328584.039049`, which is `messages/D03CQU0J96G/2022-05.json` `/148`, Betty: "invite to stripe sent". The same formula reproduces all 5 injected Slack row IDs. So the replies' `thread_parent_id` values and the UPDATE predicates point at the intended base rows.
- **Collisions.** The three new ts values, row IDs and client_msg_ids get 0 hits on complete Slack scans.
- **Channels and authors.** `D03CQU0J96G` is a 2-member IM, Betty `UZ2D7J19ILI` and `UCW542MJDY0` (`channels.json` `/309`, created 2022-04-23). `UCW542MJDY0` is Michael F. Henry in `users.json`, and he posts in that DM through 2022-05-23 17:56 UTC. `DU6RY8X4H` is the Betty–Corey IM.
- **user_profile blocks.** Each injected `user_profile` matches the author's base profile in the same DM. Each `parent_user_id` matches the parent's author: `UMQQFP6BKKN` for thread 1, `UZ2D7J19ILI` for thread 2.
- **Existing replies.** Neither base parent already has replies: each parent ts appears once in a complete scan, and neither parent has thread fields. So setting reply_count to 1 and 2 overwrites no existing thread.

**B — SQL structure and supported schema rules**
- Column and value counts match on all 23 INSERTs (lint). The UPDATEs assign each column once.
- No generated column (`text_fts`) is set.
- On the new rows `metadata_json` is a JSON object, and `reactions_json`, `files_json` and `attachments_json` are `'[]'`.
- The UPDATE metadata keeps every non-column key of the base parent: `blocks` (same block_id `W4DD` / `nTB`), `source_team`, `team`, `user_profile`, `user_team`. It adds the keys that base thread parents carry (`is_locked`, `last_read`, `replies`, `reply_users`, `subscribed`). For comparison, base thread parent `1652288571.061219` and its replies in the same file have the same shape.
- Provisional snapshot comparison: same as the previous review. `slack_messages.attachment_text` and the Drive/Docs columns listed under Evidence limits are NOT COVERED. That is advisory only.

**C — Dates, relationships and consistency**
- **Chronology.** `created_at` equals ts on all three new rows. All three are at or before 2022-05-25 16:35 UTC; the latest is 2022-05-24 21:14:37. Every reply comes after its parent (05-11 16:22 → 05-24 21:14; 05-23 17:56 → 05-24 16:03 → 16:20). The "saturday" in Corey's reply is 2022-05-21, the day after his injected 05-20 "haven't sent his checkr invite yet" message. "This morning" fits a 14:14 PT post.
- **Melissa O. Smith thread.** Melissa O. Smith is the base alias of principal engineer Michelle J. Hansen (C-1). Placing the reply under the 05-11 interview message makes "our new hire" clear. It updates the injected 05-20 DM without contradicting it. The base offer on 05-13 ("start date 2 weeks from now") and the Justworks I-9 on 05-19 are both earlier.
- **Michael F. Henry thread.** Base email thread `betty.hamilton@quillfern.com_1730834995998328431`, msg [4] (2022-04-23): Michael writes "I also have completed Checkr's background check." The injected 05-24 Slack says the link "never went through. I think I missed the last step". The message explains the gap itself (he thought he had finished), so this reads as a realistic in-world mistake, not corruption (Env 6.3, C-5). The authoritative system source agrees with the injected version. Checkr completion notices arrive in `billing@simmonsmartin.com` as "[Checkr] <name> - CLEAR", and the latest is Marissa C. Washington on 2022-02-17. There is no notice for Michael after his April invite, even though that mailbox runs to 2022-05-25 15:35 UTC.
- **Content checks.** No grader-facing text, prompt steering or AI-style prose. Both messages are in the casual DM register of the base. The base itself addresses people by full name ("Good morning Betty R. Hamilton,"). No raw sensitive value appears; "SSN" is only mentioned as a word.

## Advisories for later stages (not defects)

- **A-1** On a universe that still has an earlier revision loaded, the cleanup DELETEs remove that revision's rows. On a fresh universe they do nothing.
- **A-2** Two new `client_msg_id` values are upper-case UUIDs (`4D2A9C1E-…`, `9F3B6E21-…`), but base Slack uses lower case. This is cosmetic and has no ID contract. Lower-casing them would match the base.
- **B-1** `payload_json = ''` on 8 Gmail rows (unchanged). NULL is the safer value.
- **C-1 Pseudonymised aliases** (unchanged). Principal engineer: Michelle J. Hansen / Melissa O. Smith / Steven C. Davis. Summer engineering intern: Christopher D. Wright / Michael F. Henry / Shannon L. Barr / Cynthia J. Roth / Shannon B. Rose (`michael.henry@gmail.com`). Rubric rows that grade a name must accept every alias.
- **C-2 Data-row chain** (unchanged): Malik R. Donnelly email (04-26) → "Retool Expert instead of an intern" (base, 05-12) → Lattice Tooling draft SOW (05-23/24).
- **C-3 Rules stated in the Doc** (unchanged). Key-management definition, Checkr copies for key management, yes/no for everyone else. Whether this gives too much away is for /prompt and /hardness.
- **C-4 Restricted source** (unchanged). The Checkr PDFs in "Team > Employees" are not visible to Betty. Only Corey can supply the reports.
- **C-5 New planted superseding records** (Incomplete-search trap). Engineering: injected 05-20 "haven't sent his checkr invite yet" → **thread reply** 05-24 "came back clean". Intern: base email 04-23 "I also have completed Checkr's background check" → **thread reply in the Stripe DM** 05-24 "never went through… link has expired". Both later records are thread replies under unrelated-looking parents. /prompt and /oe must confirm that the rubric expects the later status (eng = clear; intern = not done, a new link is needed from Corey) and that the OEs show the thread reads.
- **C-6** Corey's "came back clean" for Melissa has no matching Checkr CLEAR notice in `billing@simmonsmartin.com`. That mailbox's notices also don't cover every February re-run, so the gap isn't a contradiction. Don't build a rubric row on that mailbox.

**Known base issues:** none of the 8 cumulative S2 contradictions touches Upper90, hiring, interns, Retool vendors or background checks.

## Results

| Check | Result | Evidence / unresolved required check |
|---|---|---|
| A — Records, references and IDs | PASS | UPDATE targets and thread parents resolve, using the recomputed `sha256(channel\|ts)` row IDs. New IDs, ts and client_msg_ids are unused. Authors are members of their DMs. Unchanged rows as in the previous review |
| B — SQL structure and supported schema rules | PASS | Counts match, no generated columns, JSON shapes match the base thread-parent and reply shapes. NOT COVERED columns and B-1 are advisory |
| C — Dates, relationships and consistency | PASS | All timestamps are before the cutoff and replies come after their parents. The new records update earlier ones with an in-world explanation (C-5), and the Checkr system mail agrees with the intern update |

## Stage dependencies (stage-evidence-v1)

These static facts can be reused while the SQL SHA-256 above and the py9-s2 base are unchanged: ID non-collision (Drive, Docs, Sheets, Slack, Gmail), Slack row-ID derivation and UPDATE target resolution, DM/author resolution, chronology, Gmail threading, the People grid shape, and agreement with the base Upper90 board email, term-sheet CPs, Checkr (including the 04-23 intern email and the billing-mailbox notices), Justworks, offer and Retool facts. Statements unchanged from SHA `3fd636fd…` reuse that review's checks. Not certified: live execution, the live existence of the NOT COVERED columns, the exact live `metadata_json` of the two base parents, and task difficulty.

### FINAL VERDICT: PASS
Execution status: COMPLETE
Next action: Proceed to /prompt
Evidence limits: Static review only. Not certified: live execution, the live existence of columns the snapshot doesn't cover (drive_files.explicitly_trashed/shared_groups_json/drive_id/shared_drive_id, docs_documents.text_style_runs_json, slack_messages.attachment_text), and the exact live metadata_json of the two base parents that the UPDATEs replace. Gmail payload_json '' on 8 rows (B-1)
Clock: 2022-05-25 16:35 UTC, S2 — May 25, 2022, 16:35 UTC (py9-s2)
Evaluator model: Claude Opus 5.5 (claude-opus-5-5)
