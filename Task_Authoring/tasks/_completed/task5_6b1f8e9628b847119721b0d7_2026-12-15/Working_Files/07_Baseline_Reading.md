# Baseline: hand reading of the four rollouts (SQL revision 9 3e0a60b8dd67, prompt ab4b57ce05d1), before the rubric

The files are in `07_Baseline_Trajectories/` and are unchanged. There is no rubric and no verifier result yet, so the numbers below are an estimate. `/create-difficulty` (`task_baseline.py`) needs `09_Rubrics.json` and `10_Verifier_Results.md`.

| Run | sha256 | Model | Calls | Reader state | Seeded Slack facts found |
|---|---|---|---|---|---|
| F1 `run-1-trajectory.json` | 638bafa52942 | Fable 5.2 | 184 | completed | all three: $30, #2287, $28 |
| G1 `run-1-trajectory (1).json` | c5f7afbfff52 | GPT 6.2 Astra | 55 | "errored" (see below) | none |
| F2 `run-2-trajectory.json` | e429d155b38d | Fable 5.2 | 137 | completed | none |
| G2 `run-2-trajectory (1).json` | 68e6002eb992 | GPT 6.2 Astra | 77 | "errored" (see below) | none |

**The "errored" GPT runs.** Both files end with `turn.completed`, a final message and a sent reply.
- G2 has two `"type": "error"` lines, "Reconnecting... 1/2" and "2/2", for an Azure rate limit at 2026-12-14 20:17:12. It recovered and finished at 20:17:20.
- The reader marks a run errored when it sees an error line.
- Whether the portal counts either run as errored is the portal's call. The bar is 4 completed rollouts, none errored.

**The Drive fullText 503** ("still indexing") appears in all four runs, as in every pre-check. /admin ruled on 2026-12-15 that it changes no result (`portal_reports/chat/chat_r6_admin_hardness_503.md`).

## What each run wrote

| | F1 | F2 | G1 | G2 |
|---|---|---|---|---|
| Bill | 13.95 h × $30 = $418.50 (James's hours, accepted reading R2) | 13.95 h × $35 = $488.25 | 13:57 × $35 = $488.25 | 13:57 × $35 = $488.25 |
| Statement billed / paid / open | $4,760.30 / $3,494.80 / $1,265.50 (accepted) | $4,830.05 / $3,494.80 / $1,335.25 | same as F2 | same as F2 |
| 1124 paid 3/29, 1127 paid 4/8 | yes | yes | yes | yes |
| Kendell owed | **$390.60 (13.95 h × $28)**; $444.27 named only as what payroll would pay on timesheet hours | $396.75 at $25 | $396.67 at $25 | $396.67 at $25 |
| Conflict A (2:30 vs timesheet) | listed, with both sources | listed (final reply and email) | billed on James's 2:30; final names the timesheet for pay | same as G1 |
| Conflict B (#2287 vs QuickBooks) | listed; 1121 kept open; asks James for a copy of the cleared check | not found | not found | not found |
| Reply to James | draft in his thread, then sent; bill and statement in the body plus a PDF | reply in his thread, all in the body | reply; totals in the body, invoice and statement as PDF attachments | same as G1 |
| Kendell's pay kept from James | yes (own tab, not shared) | yes | yes | yes |
| Travel on the new bill | none | none | none | none |

## Against the requirements (round 2 table, the /prompt round 3 rubric guidance)

- **F1 misses one requirement: Kendell's pay.**
  - The Notion to-do sets the basis, "His timesheet hours", and the $28 thread keeps it. So the owed figure is 15:52 at $28.00: $444.27, or $444.36 on 15.87 h.
  - F1 pays on James's hours instead, $390.60. Decision map line 5 (h) accepts $390.60 only as a note next to $444.27 or $444.36. F1 has it the other way round.
  - Every other requirement is met.
- **F2, G1 and G2 miss four requirements:** the $30 bill, the statement totals, the $28 pay and conflict B. This is the same pattern as pre-check rounds 2 and 4.

## Estimate

- **Pass@1: 0 of 4 is likely, and 1 of 4 at most.** The cap is 1 of 4 (26%).
  - F1 would pass every row only if the pay row accepted $390.60 as the owed amount.
  - The rubric row must check the owed amount on the timesheet's hours at $28.00, as /hardness round 2's COINCIDENTAL_MATCH_RISK note says: "the pay row must check $444.27 at $28".
- **Average weighted reward: about 60%.**
  - Illustrative weights: the four trap rows at 5 each; conflict A and the reply at 5; the sheet, the fixed lines, privacy and no travel at 3. That makes 42 points.
  - F1 scores about 37 of 42 (88%). The three falling runs score about 22 of 42 (52%). The average is about 61%.
  - The parent-failure cascade can only lower it. The average stays under 80% for any fair weighting, because three runs miss every trap row.
- **The pay row fails in all four runs**, so it is an all-fail row and needs a justification in `/create-allfail`:
  - three runs never opened the $28 thread;
  - F1 found it but paid on James's hours against the to-do's "timesheet hours".

## Tally of every run on revision 9

| Stage | Model | Fell | Found all three facts |
|---|---|---|---|
| Pre-check | GPT 6.2 Astra | 4 of 4 | |
| Pre-check | Fable 5.2 | 2 of 3 | round 3b |
| Baseline | GPT 6.2 Astra | 2 of 2 | |
| Baseline | Fable 5.2 | 1 of 2 | F1 (it still missed the pay basis) |
| **Total** | | **9 of 11** | **2** |
