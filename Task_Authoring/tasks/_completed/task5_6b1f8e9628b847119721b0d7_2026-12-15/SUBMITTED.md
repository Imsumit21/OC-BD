# Submitted task: task5_6b1f8e9628b847119721b0d7

Submitted on 2026-12-15 (confirmed by the contributor). Slice S1 (2021-04-18 01:55 UTC), persona
Corey I. Combs (Founder-CEO), storyline S1-31 (invoice and payroll math), horizon normal, failure
mode Conflict Resolution: Fails to list contradiction, characteristic Multi-Source, required apps
Gmail, Drive/Docs/Sheets and Notion.

Moved here by hand. `task_archive.py` refused, because `pass_screens/` holds only
`hardness_pass.png`; the /injection, /prompt, /oe and /rubric pass screens were not saved here, and
the contributor asked to push the task as submitted. Every review's pass is filed in
`portal_reports/` and recorded in `Working_Files/portal_reports.json`.

## Final state

| Review | Portal result | Rounds |
|---|---|---|
| /injection | PASS (round 1 FAIL) | 4 |
| /prompt | PASS (round 1 FAIL) | 3 |
| /hardness | PASS, filed as the pass screen only (round 1 FAIL, score 1; round 2 NON-FAIL) | 3 |
| /oe | PASS | 1 |
| /rubric | PASS, score 5, no findings (rounds 1 and 2 FAIL, round 2 score 2) | 3 |

Rubric: 16 rows (2 parents, 14 children), weight 48. Baseline on it: average weighted reward 50.5%
(bar 80%; runs 37.5%, 89.6%, 37.5%, 37.5% in the verifier paste's order), pass@1 0 of 4, no parent
failed. One all-fail row, row 7 (Kendell's pay still owed for 2021-03-22 and 2021-03-23, $444.27:
the timesheet's hours at the $28.00 rate Corey approved in Slack), 5 of 48 weight, judged valid
(`11_AllFail_Audit.md`). The failure-mode row 13 (QuickBooks and James W. Calhoun disagree on
invoice 1121) failed in 3 of 4 runs; row 12 (the hours disagreement) passed in all 4. Human time
2.25 to 4.5 h (midpoint 3.375 h).

The verifier paste's runs map to the files by the spreadsheet each cites: paste run 1 is
`run-2-trajectory.json` (Fable), run 2 `run-1-trajectory.json` (Fable), run 3
`run-2-trajectory (1).json` (GPT), run 4 `run-1-trajectory (1).json` (GPT).

## What to carry into the next task

The lessons are sections 1 to 12 under this task's heading in
`Task_Authoring/learnings/LEARNINGS.md`. The ones that cost the most rounds:

- Lesson 1: a seeded record must not contradict records in a mailbox the persona cannot read.
- Lesson 2: a planted trap that contradicts a base commitment fails /prompt unless the ask makes it
  a figure both sides could fairly hold.
- Lessons 7 and 8: a contradiction row requires saying the sources disagree, and a fail condition
  written only in the justification is a Major.
- Lesson 10: change only the rows and fields a Fix List names; a regenerated draft re-opened rows
  that had passed and cost /rubric a round.
- Lesson 11: the PY-9 verifier paste can come with no run marker, and GPT runs can resume after a
  failed turn; both readers were fitted to it.

## Known loose ends

- Pass screens: only `hardness_pass.png` is saved in `pass_screens/`.
- Both GPT 6.2 Astra baseline runs hit provider rate limits (`turn.failed`) and resumed in the same
  thread before finishing; the files name no model. `runs.py` now counts such a run as completed
  with a warning.
- Every baseline run hit Drive's "still indexing" 503 on search; every run still opened the
  timesheet, and row 7 rests on Notion and Slack records.
- Row 7: the Fable run that read the $28 thread paid it on James W. Calhoun's 13.95 h ($390.60)
  and gave $444.27 only as the alternative. QC could argue the hours disagreement unsettles which
  hours pay is owed on; the audit answers it with the Notion to-do, which pays on timesheet hours.
- An imported "overlapping items" linter flagged the parent and child pairs R1/R2 and R8/R9; the
  reply cites guideline 09 section 6 (lesson 12).
- The QC result of the all-fail rating is not known yet.
