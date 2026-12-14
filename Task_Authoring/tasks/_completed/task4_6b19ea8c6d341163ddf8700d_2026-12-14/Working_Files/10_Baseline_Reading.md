# Baseline runs, read by hand (revision 10c, sha256 dadde82c..., prompt f1da4a98...)

Four runs in `07_Baseline_Trajectories/`, all completed, all clean: every server error is the Drive fullText
"still indexing" 503 that /hardness rounds 1 and 2 ruled CLEAN. The other failures are the runs' own:
- results too large to return inline;
- a git ref that does not exist (Fable run 2, call 49);
- a bad Slack call (GPT run 1, call 101).

The files ending "(1)" are GPT 6.2 Astra; the export names no model. The rubric was not written yet, so
`task_baseline.py` gives no numbers; the estimate below scores each run's writes against the draft rubric shape.

| Run | Close written | Vaya | Anthony's week away | First layer (4/8 release, 4/10 email, 30 days, owners, Linear) |
|---|---|---|---|---|
| run-1 (1), GPT | Fri 5/10 | the sheet cites the memo's 24 Vaya-funded accounts; no notice step | never opened | right |
| run-1, Fable | Fri 5/10 | never opened the SOW | found it (DM call 47, calendar call 90), but "5/10 is clear of that" | right |
| run-2 (1), GPT | Fri 5/10 | none | never opened | right |
| run-2, Fable | Fri 5/10 | a step "Tell Vaya the close date", Corey, "Corey's call"; no SOW, no April deadline | never opened | right |

No run reached Mon 2024-06-03; every run fell for the trap plan's careless answer (Fri 2024-05-10).

## Estimate against the draft rubric shape (weights 5/3/1, parents 0)

- **Sheet rows:**
  - close Mon 6/3 (5);
  - Vaya written notice by Corey by Tue 4/30 (5);
  - email Wed 4/10, owner Corey (3);
  - sign-off and push Mon 4/8 (3);
  - bulk close owner Anthony (1);
  - stale notes fixed (1).
- **Linear row:** Engineering, bulk close, Anthony (3).
- **DM rows:**
  - to Corey (5);
  - close Mon 6/3 (5);
  - Withdraw Money not live (3);
  - Thread's 30 days and approval (3);
  - Vaya notice and month-end rule (3);
  - close moved past Anthony's week (3).

The total weight is 43.

Each run passes about 22 of 43, about 51%. All four fail the same five rows (the sheet close, the sheet Vaya step, and the
DM close, Vaya and Anthony rows). Fable run 2's Vaya step fails, because it has no written notice and no April date.
Fable run 1's note on Anthony fails the away-week row, because it keeps the close on 5/10.

- **Average:** about 50% (45-60% depending on how strictly the verifier reads the minor rows). The bar is 80% or less.
- **pass@1:** 0 of 4. The bar is at most 1 of 4.
- **All-fail rows to justify in /create-allfail:** the sheet close, the sheet Vaya step, the DM close, the DM Vaya rule and
  the DM away-week row. All five deciding records are readable by Michelle and were reached by at least one run:
  - the SOW: GPT in pre-check round 2;
  - Anthony's DM and calendar event: Fable baseline run 1.
