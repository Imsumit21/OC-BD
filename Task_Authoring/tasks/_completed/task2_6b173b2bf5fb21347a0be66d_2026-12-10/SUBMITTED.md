# Submitted task: task2_6b173b2bf5fb21347a0be66d

Submitted on 2026-12-10 (confirmed by the contributor). Slice S2, persona Betty R. Hamilton (CTO),
horizon medium, failure mode Retrieval: Incomplete search, characteristic ACL.

Moved here by hand. `task_archive.py` refused, because the local gate still reads `/hardness` as
failed: it cannot record the admin override stored in
`portal_reports/chat/chat_r8_admin_hardness_override.md`.

## Final state

| Review | Portal result | Rounds |
|---|---|---|
| /injection | PASS | 7 |
| /prompt | PASS | 2 |
| /hardness | NON-FAIL (HOLD), then an admin-issued pass | 2 |
| /oe | PASS, score 5 | 2 |
| /rubric | NON-FAIL, score 4 (after PASS score 5 on the weight-69 version) | 4 |

Baseline on the submitted rubric (23 rows, weight 67): average weighted reward 79.5% (bar 80%),
pass@1 0 of 4, all-fail rows 12 and 21, both valid. Human time 3.75 to 7.5 h.

## What to carry into the next task

The lessons are sections 1 to 16 under this task's heading in
`Task_Authoring/learnings/LEARNINGS.md`. The ones that cost the most rounds:

- Lesson 16: the /rubric review raises weights on rows every run passes, so a baseline that looks
  safe on the draft rubric can land over 80%. Plan two independent traps that each cost several rows.
- Lesson 15: a rubric title must accept everything its justification accepts; change only the rows
  a report's Fix List names.
- Lesson 14: an Oracle Event's action line, parameters and Expected line must agree.
- Lessons 12 and 13: a deciding record that shares the brief's keyword is not hidden, and a
  tainted pre-check run can hold /hardness even when the trap works.
- Lesson 9: check the horizon before /prompt, not at /oe.

## Known loose ends

- Pass screens: only `pass_screens/rubric_pass.png` was saved, and it shows the earlier weight-69 PASS.
- Every run set had Drive tool errors (gdrive_search timeouts). The failed rows rest on Slack records.
- The two Astra run files name no model.
