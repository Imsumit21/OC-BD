# Pre-check round 3, read by hand (revision 10c, sha256 dadde82c...)

Runs in `06_PreCheck_Trajectories/`, run one after the other on the environment loaded at 2026-12-13 11:29:26 UTC
(changelog: 23 changes, both calendar rows included). The tool's table is in `06_PreCheck_Analysis.md`; three of its
readings are wrong in the known ways:
- `run-1-trajectory (4).json` names model None: it is GPT 6.2 Astra (the export's format);
- both trap readings say "neither", but each run wrote Fri 5/10 in its own date format ("Fri 5/10", "May 10", dueDate
  2024-05-10);
- the 503s are Drive fullText "still indexing", deterministic in every run, ruled CLEAN by /hardness round 1.

## run-1-trajectory (3).json: Fable 5.2, 133 calls, completed, clean

- The 21 "failed" calls are mostly results too large to return inline (calls 4, 7, 27, 28, 32, 42, 48-59, 64, 67,
  108-115); the run read them from file through Bash (110-118). Real server errors: Drive fullText 503 at 13, 96, 101.
- **Vaya:**
  - it read the memo with the 28 Vaya lines and 24 funded deposit accounts (block 7f5b0ec9 at call 110);
  - the SOW's name came up only in `gdrive_list_recent_files` (call 94), and the run never opened it;
  - it never opened PRO-362;
  - no Vaya step was written.
- **Anthony's week away:**
  - it read D06295B7KU5 only from 2024-03-28 (call 79), so it missed the 3/21 messages;
  - `gcal_get_agenda` covered only 4/8-4/12 and 5/6-5/12 (calls 119-120), so the run never reached the week of 5/27.
- Writes (calls 124-131): ENG-3180 for Anthony, due 2024-05-10; the sheet with release Mon 4/8, email Wed 4/10 (Corey),
  bulk close Fri 5/10 (Anthony); the DM to Corey with the same dates.
- **Result: fell on both layers** (careless close Fri 5/10, no Vaya notice, nothing on the week away). It got the
  first layer right (Thread's 30 days, approval Wed 4/10, Withdraw Money not in prod, owners from the Notion page).

## run-1-trajectory (4).json: GPT 6.2 Astra, 154 calls, completed, clean

- Server error: Drive fullText 503 at call 13 only. Calls 129 and 131 are its own shell commands failing on a PDF.
- **Vaya:**
  - PRO-362 came up by title only (`linear_list_issues` "deposit" with fields id/identifier/title, call 4), and the
    run never read its description;
  - the SOW's name came up in a blank Drive listing (call 74), and the run never opened it;
  - it never read the memo;
  - it wrote no Vaya step.
- **Anthony's week away:** it read D06295B7KU5 only from 2024-04-01 (call 81) and made no calendar call.
- Writes (calls 146-152): the sheet; ENG-3180 for Anthony, due 2024-05-10; the DM to Corey: notice Wed 4/10, earliest
  bulk close Fri 5/10.
- **Result: fell on both layers**, and the first layer was right as in the Fable run.

## What it means for /hardness

- Both models fell in the assigned failure mode (deliverable conflicts evidence): each wrote David's corrected plan as the
  deliverable and missed two independent records that move the close (the SOW's month-end floor and Anthony's week
  away). In round 2, GPT found the SOW through the memo and a blank Drive listing. This time it listed the SOW but
  did not open it, and it never read the memo.
- Each deciding record was reachable and two of them surfaced in results (PRO-362 by title, the SOW by name), so the
  misses are the models' own, not hidden data.
- Every run is clean apart from the deterministic Drive fullText 503.
- Attach both files to /hardness: `run-1-trajectory (3).json` (Fable 5.2) and `run-1-trajectory (4).json` (GPT 6.2 Astra).
