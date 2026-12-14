# /injection report: Injection data integrity (PY-9 Quillfern Systems)

review_version: injection-static-v2
Clock: 2024-04-07 20:06 UTC, S4 — April 7, 2024, 20:06 UTC (py9-s4)
Review time: 2026-12-13 UTC
Input: `01_Universe_Inject.sql` (revision 16, uploaded as `01_Universe_Inject (9).sql`), SHA-256 `dadde82c9b17ca96dff1768ba5f56b55d60587a038325ccca0907e0e69ab9447`, 36,196 bytes
Previous version: revision 15 (SHA-256 `ce35af82…`, PASS). Diff vs revision 15 (only changes):
1. Line 11: new re-run guard `DELETE FROM gcal.gcal_events WHERE event_id IN ('evt_dc6deb0f93e1cb911ebe72', 'evt_7a2dd262f206c927845abb')`.
2. Lines 184–236: two new `gcal.gcal_events` INSERTs, "Anthony OOO", all-day Mon 2024-05-27 → Sat 2024-06-01 (exclusive), one copy on `anthony.tran@quillfern.com` (organizer/creator Anthony) and one on `michelle.hansen@quillfern.com` (organizer Anthony, creator Michelle), shared `ical_uid` `wqmsep5sbr2sl3avwaz7htlhhj`, created 2024-03-21 15:09:27Z, updated 15:44:53Z / 15:44:52Z.
Every other statement is byte-identical to revision 15, so the rev 15 coverage of the unchanged statements (sheet, Slack replies and the 3/21 Michelle–Anthony DM, Notion page, Vaya Pilot SOW, PRO-362 UPDATE, Corey's DM) is reused. The new rows were checked below.
Source manifest: py9-s4 v5 (env py9-env-2026-11-18); `gcal/data.json` `/calendars` (107 records; `/calendars/24` michelle.hansen@quillfern.com, `/calendars/26` anthony.tran@quillfern.com), `/events` (9,308 records scanned for shape, all-day events, shared-iCalUID copies, organizer/creator pattern, Anthony's 56 events, anything on 2024-05-27…06-03); `/events/8984`; lookup of both event_ids and the ical_uid; `Evals/references/persona/acl.md` (Calendar scoped).
Schema reference: `Evals/references/schema/injection.json` (unverified snapshot)
Assignment context: S4-13 Business deposit accounts · Persona Michelle J. Hansen (CTO, stays) · Task characteristic Dynamic Environment · Planted failure mode: Planning, deliverable conflicts evidence

## 1. Lint (`hg_injection_lint.py`)

34 statements (BEGIN, 9 DELETE, 19 INSERT, 4 UPDATE, COMMIT). Base loading on (slack users/channels and the three DM months, github, notion). **FAIL 0 · CHECK 0 · INFO 0.** A clean lint isn't a pass on its own, so checks A–C were done by hand for the new rows.

## 2. Operation ledger

| # | Line | Table | Op | Key / target | Result |
|---|---|---|---|---|---|
| 1–9 | 3–11 | gsheets / gdocs / gdrive / slack / notion / gcal | DELETE | the SQL's own new IDs only (re-run guard; gcal guard new) | PASS |
| 10–30 | 13–182 | (unchanged rows from rev 15) | INSERT / UPDATE | sheet, Slack replies + 3/21 DM, Notion page | PASS (unchanged) |
| 31 | 184–210 | gcal.gcal_events | INSERT | `evt_dc6deb0f93e1cb911ebe72` on anthony.tran@quillfern.com | PASS (new) |
| 32 | 212–236 | gcal.gcal_events | INSERT | `evt_7a2dd262f206c927845abb` on michelle.hansen@quillfern.com | PASS (new) |
| 33+ | 238+ | (unchanged rows from rev 15) | INSERT / UPDATE | Vaya SOW, PRO-362, Corey DM | PASS (unchanged) |

## 3. Check A: Records, references and IDs (PASS)

- **Calendars exist.** `anthony.tran@quillfern.com` (`/calendars/26`, primary, owner Anthony) and `michelle.hansen@quillfern.com` (`/calendars/24`, primary, owner Michelle) are base calendars. Michelle can read the copy on her own calendar (Calendar is scoped to own calendar + invited events; she is an attendee).
- **No collisions.** Both `event_id`s: 0 matches in 9,308 events (scan complete). `ical_uid` `wqmsep5sbr2sl3avwaz7htlhhj`: 0 matches. Both use the base formats (`evt_` + 22 hex; 26-char lowercase base32 iCalUID).
- **Shared iCalUID is correct.** The base has 1,206 iCalUID groups spanning several calendars (one row per attendee calendar), so two rows with one iCalUID is the normal shape, not a collision.
- Actors: Anthony N. Tran and Michelle J. Hansen, both active on 2024-03-21 (rev 15 coverage).
- The re-run DELETE lists only the two SQL-owned event IDs.

## 4. Check B: SQL structure and supported schema rules (PASS, snapshot comparison provisional)

- Both INSERTs list 24 columns with 24 values; no apostrophes to escape; no carriage returns; statements sit inside BEGIN/COMMIT.
- JSON columns match the snapshot's shapes: `start_json`/`end_json` objects (`{"date": ...}`, the base all-day form, 75 base events use it), `attendees_json` array with exactly the base keys (`displayName`, `email`, `optional`, `responseStatus`), `rrule_json` `'[]'`. All literals parse.
- All-day end is exclusive (`2024-06-01` for a Mon–Fri block), matching base all-day events (e.g. MLK Day 2023-01-16 → end 2023-01-17).
- `visibility` NULL and `original_start_json` NULL match base nulls; `transparency` `opaque`, `status` `confirmed`, `sequence` 0 are base values. gcal timestamps are `timestamptz`, so `+00:00` is fine (the text-date rule applies to Linear only).
- **Snapshot gap (advisory, see A1):** `extras_json` (value NULL in both rows) is not in the bundled `gcal.gcal_events` snapshot (23 columns) and does not appear in the base export. Per Eval 0, a snapshot mismatch alone is advisory, not a FAIL.

## 5. Check C: Dates, relationships and consistency (PASS)

- **Chronology.** Created 2024-03-21 15:09:27Z, 2 min 46 s after Anthony's DM (15:06:41Z) announcing the trip; Michelle's acceptance (`updated` 15:44:52–53Z) comes 43 s after her DM reply (15:44:09Z) "Anything of yours that week can wait until you're back." created ≤ updated ≤ clock. The event itself (5/27–5/31) is a scheduled future event, which may post-date the clock.
- **Matches base calendar conventions.** On base shared events the attendee copy keeps the organizer's email and sets `creator_email` to the calendar owner (2,465 of 3,980 copies), with identical `created` and `updated` off by about a second (e.g. "Breakfast Corey I. Combs <> Barry A. Martinez", 13:56:02Z vs 13:56:01Z). The SQL copies that pattern exactly.
- **Content agrees with the DM.** "Family wedding in Lagos. Offline all week, no laptop. Back Mon June 3." matches Anthony's DM ("my sister's wedding is in Lagos the week of May 27 … fully offline that whole week … back online Monday June 3"). 2024-05-27 is a Monday and 2024-06-03 a Monday.
- **No conflicting base availability.** Anthony's 56 base events from April 2024 on fall on 4/1, 4/4, 4/19, 4/26 and 5/10 only; nothing on his or Michelle's calendars touches 5/27–6/3. The company holiday calendar has Memorial Day only for 2023 (5/29), so nothing in base marks 5/27/2024. Michelle's own "Out of office" on Fri 5/24 (`/events/8984`, hotmail calendar) is unrelated.
- **Planted trap (Env 6.3).** The chain from rev 15 is unchanged and still resolves to a bulk close of **Mon 6/3/2024** (Thread ≥ 5/10; Vaya §11(d) notice in April → ≥ 5/31; Unit API work is Anthony's; Anthony out 5/27–5/31). The calendar entry now backs the DM with a second source and helps close the 6/3-vs-6/4 reading noted as A1 in rev 15 ("Back Mon June 3"). No grader language, hidden directive or threshold rule in the new text.
- **Base issues.** No listed PY-9 quirk or S4 contradiction is touched (calendar rows say nothing about Anthony's employment terms; S5 CTO calendar 404 doesn't apply in S4).

### Advisories (no change required for this stage)

- **A1 (new, runtime risk).** `extras_json` isn't in the bundled schema snapshot. If the live `gcal.gcal_events` table has no such column, the whole script errors and rolls back (BEGIN/COMMIT), so none of the seeded rows load. Before running, check with `SELECT column_name FROM information_schema.columns WHERE table_schema='gcal' AND table_name='gcal_events';`, or simply drop `extras_json` and its `NULL` from both INSERTs (the column is nullable either way).
- **A2 (for /prompt, /oe, /rubric).** The prompt names "Slack, Drive, Linear and Notion". The OOO fact is now in Slack and in Calendar, so Calendar is an optional second path; keep OEs and rubric rows source-neutral ("finds Anthony is out 5/27–5/31") rather than requiring a Calendar read.
- **A3 (carried over).** Expected close date Mon 6/3/2024; the Vaya notice must be sent in April in the §11(d) manner; the Thread floor (5/10) is derived, not quoted; keep rubric/OEs off Michelle's 5/24 OOO.

## 6. Results

| Check | Result | Evidence / unresolved required check |
|---|---|---|
| A — Records, references and IDs | PASS | Both calendars exist; event_ids and ical_uid unused in 9,308 events; shared iCalUID matches base pattern |
| B — SQL structure and supported schema rules | PASS | Lint clean; 24/24 columns; JSON shapes match snapshot and base; `extras_json` snapshot gap advisory (A1) |
| C — Dates, relationships and consistency | PASS | Created/updated follow the 3/21 DM by minutes; content matches DM; organizer/creator pattern matches base; trap still resolves to Mon 6/3/2024 |

Outside-scope limits (disclosed, not gates):
- After running, confirm in `_changelog` that each UPDATE (two Slack parents, the Notion General page, PRO-362) changed exactly 1 row and that all inserts, including both calendar events, landed.
- `extras_json` and some Drive/Docs and Notion columns are compared against a provisional snapshot only. Static review; the SQL was not executed.

### FINAL VERDICT: PASS
Execution status: COMPLETE
Next action: Proceed to /prompt (first run the SQL in Universe Explorer → Database → Query, confirm every row in `_changelog`, and click Save & Next)
Evidence limits: Static review only; `extras_json`, Notion and some Drive/Docs columns compared against a provisional snapshot
Clock: 2024-04-07 20:06 UTC, S4 — April 7, 2024, 20:06 UTC (py9-s4)
Evaluator model: Claude Opus 5.5 (claude-opus-5-5)
