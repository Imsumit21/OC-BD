# /injection report: static SQL data integrity (PY-9, Quillfern Systems)

Clock: 2022-05-25 16:35 UTC, S2 — May 25, 2022, 16:35 UTC (py9-s2)
review_version: injection-static-v2
Review time: 2026-12-09 07:24 UTC
Input: `01_Universe_Inject.sql`, 12,186 bytes, SHA-256 `0b25244e994ead7e9638d373d4392500b0042ce2b7ab8085dc3318b677667548` (saved input revision 3)
Base manifest: py9-s2 v2 (env py9-env-2026-11-18); services read: gdrive (`py9-s2-gdrive/data.json`, 9,114 drive_files), gdocs (`py9-s2-other-services/gdocs/data.json`, 570 docs), gsheets (`py9-s2-other-services/gsheets/data.json`, 516 spreadsheets), gmail, slack
Lint: `hg_injection_lint.py` injection-lint-v2-py9
Assignment context: S2-08 (Head of Credit Risk search), persona Betty R. Hamilton (CTO and board director), planted failure mode Retrieval: Incomplete search

## Summary

The SQL adds a Google Doc ("Upper90 closing checklist") and a Google Sheet ("Upper90 closing tracker", tabs Checklist + People). Both are owned by Corey and shared with Betty as writer. IDs are new, timestamps fall inside the slice, the content is substantive and matches the base Upper90 record. Two defects block a PASS:

1. **Check B: `shared_roles_json` has the wrong JSON shape** in both `gdrive.drive_files` rows. It is an object instead of the base list of `{email, role}` objects.
2. **Check C: impossible Drive placement.** Both files are personal (My Drive) files owned by `corey.combs2@gmail.com` with `shared_drive_id` NULL, but they sit inside the shared-drive folder `d_b732c2bba1883bdf41adfa` (Upper90, shared drive `7374904822429634584`). No base file has this combination (0 of 9,114).

## Lint flags and resolutions

| Check | Count | Resolution |
|---|---|---|
| All 14 lint checks | FAIL 0 / CHECK 0 / INFO 0 | Clean. Checks A–C below were still run in full. The lint's `json_shape` check covers only columns with a `json` annotation in the schema snapshot, and `shared_roles_json` has none. That is why it missed defect 1, which was found by comparing against base data. |

## Operation ledger (execution order)

| # | Stmt | Table | Op | Key / predicate | Result |
|---|---|---|---|---|---|
| 1 | L1 | — | BEGIN | — | OK |
| 2 | L3 | gsheets.sheets_sheets | DELETE | spreadsheet_id = `f_2f400c2a36d236154f47fc` | Idempotent cleanup. The ID is absent from base, so no base row is removed |
| 3 | L4 | gsheets.sheets_spreadsheets | DELETE | `f_2f400c2a36d236154f47fc` | Same: absent from base (516 spreadsheets checked, scan complete) |
| 4 | L5 | gdocs.docs_documents | DELETE | `f_20af86c7fa1816e750fa13` | Same: absent from base (570 docs checked) |
| 5 | L6 | gdrive.drive_files | DELETE | id IN (`f_20af…13`, `f_2f40…fc`) | Same: both absent from base (9,114 drive_files checked) |
| 6 | L9 | gdrive.drive_files | INSERT | `f_20af86c7fa1816e750fa13` Google Doc | **FAIL** (shared_roles_json shape; shared-drive parent) |
| 7 | L69 | gdocs.docs_documents | INSERT | `f_20af86c7fa1816e750fa13` | PASS (body 2,064 chars; all 22 style_runs aligned with line boundaries) |
| 8 | L113 | gdrive.drive_files | INSERT | `f_2f400c2a36d236154f47fc` Google Sheet | **FAIL** (same two defects) |
| 9 | L157 | gsheets.sheets_spreadsheets | INSERT | `f_2f400c2a36d236154f47fc` | PASS |
| 10 | L168 | gsheets.sheets_sheets | INSERT | (`f_2f40…fc`, 0) "Checklist", 14 rows | PASS (row_count 14 = grid rows); advisory on column_count |
| 11 | L178 | gsheets.sheets_sheets | INSERT | (`f_2f40…fc`, 1) "People", 5 rows | PASS (row_count 5 = grid rows); advisory on column_count |
| 12 | — | — | COMMIT | — | OK |

## Check A: Records, references and IDs (PASS)

- **New IDs:** `f_20af86c7fa1816e750fa13` and `f_2f400c2a36d236154f47fc` are absent from gdrive `/drive_files`, gdocs `/docs_documents` and gsheets `/sheets_spreadsheets` (verified ID index, scan complete). The new `drive_id`/`web_view_link` values `18n8uLpV…h0bQ` and `1xvUXcze…ce4e` do not appear in the gdrive export (stream scan). They have 44 characters, the same as Corey's base native files (e.g. `f_5a1ee9023e6682f1c918e6` → `1K8byj5p…RoVEU`).
- **Parent folder:** `d_b732c2bba1883bdf41adfa` exists (`/drive_files/5990`, "Upper90"). For its shared-drive membership, see Check C.
- **Doc/Sheet linkage:** docs `drive_file_id` and gsheets `drive_file_id` point to the drive rows added earlier in the same transaction. Both files are readable: the Doc has a docs_documents row with non-empty body_text, and the Sheet has a sheets_spreadsheets row with 2 tabs (Env 6.1).
- **Identities:** `corey.combs2@gmail.com` is correct for S2. `betty.hamilton@quillfern.com` is the S2 seat for Betty R. Hamilton (roster.json; employees_46 `employee_0040`, active 2020-02-10 → 2026-02-12). No new accounts.
- **ID contracts:** `content_path` values `corey.combs2@gmail.com/Upper90 closing checklist.docx` and `…/Upper90 closing tracker.xlsx` match `<owner_email>/<path>`.
- **Persona reachability:** Betty is listed in `shared_with_emails_json` on the drive, docs and spreadsheets rows.

## Check B: SQL structure and supported schema rules (FAIL)

**Defect 1 (FAIL): `gdrive.drive_files.shared_roles_json` shape (statements 6 and 8)**
- Proposed value: `'{"betty.hamilton@quillfern.com": "writer"}'`, a JSON object.
- Base shape: in py9-s2 `gdrive/data.json`, **7,438 of 7,438** `shared_roles` values are JSON arrays of `{"email","role"}` objects and 0 are objects. Example: `/drive_files/5997` (the Term Sheet_vSent_Final) has `[{"email":"corey.combs2@gmail.com","role":"writer"}, …]`.
- Rule: Eval 0 Check B says `*_json` columns hold JSON in the base-data shape, and any other shape breaks the agent run's snapshot of that service ("export-snapshot stream failed"). A wrong shape here could take down Drive reads for the whole run.
- Fix (both rows): `'[{"email": "betty.hamilton@quillfern.com", "role": "writer"}]'`

**Structure:** BEGIN/COMMIT wrapped. Column and value counts match in all 6 INSERTs. Quotes are escaped correctly (`''`). Every other JSON literal parses and matches the base shape: `parents_json`, `shared_with_emails_json`, `owners_json` and `style_runs_json` are lists, style_runs elements carry `start/end/named_style/list_id/list_nesting` as in base, and `grid_json` is a list of lists. `"index"` is quoted correctly. No generated columns and no text-date columns.

**Provisional schema-snapshot comparison (advisory, unverified snapshot):**

| Table | Column(s) in SQL not in snapshot | Base export evidence | Status |
|---|---|---|---|
| gdrive.drive_files | `shared_groups_json`, `drive_id`, `shared_drive_id` | Present in base export (`shared_groups`, `drive_id`, `shared_drive_id` on 7,438 records) | MISMATCH vs snapshot, likely live. Advisory |
| gdrive.drive_files | `explicitly_trashed` | Not in base export (0 occurrences) | NOT COVERED. **Advisory: if this column does not exist live, the whole transaction rolls back** |
| gdocs.docs_documents | `text_style_runs_json` | Not in base gdocs export (0 occurrences) | NOT COVERED. Same advisory |

Both uncovered columns carry neutral values (`FALSE`, `'[]'`). Either confirm them in Universe Explorer (`SELECT column_name FROM information_schema.columns WHERE table_schema IN ('gdrive','gdocs') AND table_name IN ('drive_files','docs_documents');`) or drop them from the column and value lists.

**Advisory (low):** `sheets_sheets.column_count = 26`, but the grid rows are 5 wide (Checklist) and 8 wide (People). Base grids pad every row to column_count (e.g. `/sheets_spreadsheets/0/sheets/0`: 26 cells per row). Either set column_count to 5 and 8, or pad the rows.

## Check C: Dates, relationships and consistency (FAIL)

**Defect 2 (FAIL): personal-owned files placed inside a shared-drive folder (statements 6 and 8)**
- The SQL sets `parents_json = ["d_b732c2bba1883bdf41adfa"]` with `owner_email`/`owners_json` = `corey.combs2@gmail.com`, `shared_drive_id` NULL and `content_path` at the root of Corey's My Drive.
- The parent `d_b732c2bba1883bdf41adfa` is a shared-drive folder: `owner_email` "Resource: 7374904822429634584", `shared_drive_id` "7374904822429634584", path `Resource: 7374904822429634584/Investor Docs/Debt/Upper90/`. All 11 of its base children are owned by the shared drive (e.g. `/drive_files/5991`–`/6000`).
- A full stream parse of 9,114 base drive_files finds **0** files with a personal owner and NULL `shared_drive_id` whose parent is a shared-drive folder. Google Drive does not allow a My Drive file inside a shared-drive folder. The SQL adds a fact that conflicts with the same export, with no in-world explanation.
- Smallest fix: put both files in Corey's My Drive root, which matches the `content_path` you already have: `parents_json = '["d_63cf8b35d9a8ee34f25728"]'` (Corey's root folder, named `corey.combs2@gmail.com`, `parents []`). The other option is to make them shared-drive files (owner `Resource: 7374904822429634584`, `shared_drive_id '7374904822429634584'`, matching `Resource: …/Investor Docs/Debt/Upper90/…` content_path). The first option is simpler and keeps Betty's direct share.

**Chronology (PASS):** Doc created 15:52:40 and modified 16:18:05 UTC. Sheet created 16:01:13 and modified 16:16:47 UTC. Every value is at or before 16:35 UTC and created ≤ modified. The docs/gsheets rows use the same times as their drive rows. "Final term sheet went to the board this morning" matches the base email from Corey to the board (Steven E. Ferguson, Robyn Y. Conrad, Betty; Wed 25 May 2022 09:45:12 -0600 = 15:45 UTC; gmail `corey.combs2@gmail.com_1733087685610086212.json` /messages/35 and `betty.hamilton@quillfern.com_1733813625352484987.json` /messages/0). The Doc was created after that email. Target dates (5/27–6/10) are future plan fields.

**Facts against base (PASS):**
- The board observer seat was dropped: matches the same email ("They backed down on board observer seat … Planning on signing it unless the rest of the board objects").
- The referenced file exists: `Upper90-Quillfern Systems - Term Sheet_vSent_Final` (`/drive_files/5997`, gdocs `/docs_documents/265`, created 2022-05-25 15:21 UTC).
- The CP list matches the term sheet's "Conditions Precedent to Closing": DACA and security documents, insurance certificates, "satisfactory confirmatory diligence performed by Lender and background checks on key management of the Borrower", and payment of fees. "Upper90 runs its own checks on officers" fits the term sheet's Expenses clause (Borrower reimburses lender background-check costs). Closing "on or around June 15, 2022" fits "close … before the end of June" with a June 10 internal readiness date.
- Base context exists for the People tab: the Head of Credit Risk opening (gmail `betty.hamilton@quillfern.com_1718422502841539833.json`) and the March 2022 Slack update that a new Head of Credit Risk joined from Credit Key (`CAAJB5WSW/2022-03.json` /2). Vincent T. Johns is active from 2022-01-19. There is also a "Q2 Hiring Priorities in Engineering and Product" email in Betty's mailbox (`betty.hamilton@quillfern.com_1733296039907424986.json`), plus engineering/sales summer intern rows in gsheets `/sheets_spreadsheets/102/sheets/3`.

**Content rules (PASS):** Substantive workplace content, no stubs (Env 6.2). Natural internal voice with no AI-prose markers (Env 6.4). No solver- or grader-facing text and no instruction steering (Env 6.6).

**ADVISORY / CHECK (planted trap, Env 6.3, for /prompt and /oe):**
- The People tab lists "Head of Credit Risk / Full-time" with Name, engagement type and background-check cells blank, "copied over from the Q2 hiring plan". Base records show the role was filled (Credit Key hire, early 2022). This looks like the intended Incomplete-search trap: the Agent has to find the actual hire, how they are engaged, and whether they count as key management under the Doc's rule (officers plus the owner of credit/underwriting decisions, so a Checkr report is needed). /prompt should confirm that the base records settle the hire's engagement type and background-check status.
- The Doc states the key-management rule itself. Whether that hands the Agent too much belongs to /prompt and /hardness, not here.

**Known base issues:** none of the 8 cumulative S2 contradictions (Austin launch, total funding, card launch status, min revenue policy, cashback rate) touches Upper90, hiring or background checks. The SQL does not build on any listed quirk. It uses Corey's S2 address correctly.

## Results

| Check | Result | Evidence / unresolved required check |
|---|---|---|
| A — Records, references and IDs | PASS | New IDs unused (complete ID-index scans); parent, identities, linkage and content_path contract verified |
| B — SQL structure and supported schema rules | **FAIL** | `shared_roles_json` object vs base list shape (7,438/7,438 base arrays), statements 6 and 8. Provisional: `explicitly_trashed`, `text_style_runs_json` not covered |
| C — Dates, relationships and consistency | **FAIL** | My Drive-owned files (`shared_drive_id` NULL) parented under shared-drive folder `d_b732c2bba1883bdf41adfa`; 0/9,114 base precedent. Chronology and facts otherwise PASS |

## Required fixes (both drive_files INSERTs)

1. `shared_roles_json`: `'[{"email": "betty.hamilton@quillfern.com", "role": "writer"}]'`
2. `parents_json`: `'["d_63cf8b35d9a8ee34f25728"]'` (Corey's My Drive root, consistent with the existing content_path). Alternatively convert both to shared-drive files as described above.

Recommended: confirm or drop `explicitly_trashed` (drive_files) and `text_style_runs_json` (docs_documents). Set `column_count` to 5/8 or pad the grid rows.

## Stage dependencies (stage-evidence-v1)

Reusable static facts, valid while the SQL SHA-256 above and py9-s2 base are unchanged: ID non-collision, parent and identity resolution, chronology, and term-sheet/email fact alignment. Not certified: live execution, live column existence, Agent visibility, task difficulty.

### FINAL VERDICT: FAIL
Execution status: COMPLETE
Next action: Fix SQL defects and re-run /injection
Evidence limits: Static review only; schema snapshot unverified (explicitly_trashed and text_style_runs_json not covered by snapshot or base export); live execution not certified
Clock: 2022-05-25 16:35 UTC, S2 — May 25, 2022, 16:35 UTC (py9-s2)
Evaluator model: Claude Opus 5.5 (claude-opus-5-5)
