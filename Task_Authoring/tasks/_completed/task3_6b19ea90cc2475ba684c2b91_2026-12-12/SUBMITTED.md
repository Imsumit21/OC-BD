# Submitted task: task3_6b19ea90cc2475ba684c2b91

Submitted on 2026-12-12 (confirmed by the contributor). Slice S5, persona John C. Morrow
(Data/integrations engineer), horizon medium, failure mode Retrieval: Incomplete search,
characteristic Async Tool Calls, required apps Gmail, Slack and GitHub.

Moved here by hand. `task_archive.py` refused, because `pass_screens/` holds no pass screen; the
contributor submitted without saving them here and asked for the archive anyway. Every review's
pass is filed in `portal_reports/` and recorded in `Working_Files/portal_reports.json`.

## Final state

| Review | Portal result | Rounds |
|---|---|---|
| /injection | PASS | 7 |
| /prompt | PASS, score 5 (round 5 FAIL) | 8 |
| /hardness | NON-FAIL, score 3 (rounds 1 and 3 FAIL) | 4 |
| /oe | PASS, score 5 | 1 |
| /rubric | PASS, score 5 (round 1 FAIL) | 2 |

Rubric: 20 rows (3 parents, 17 children), weight 65. Baseline on it: average weighted reward
57.7% (bar 80%; runs 52%, 74%, 52%, 52%), pass@1 0 of 4, all-fail rows 3, 4, 9, 13 and 16, all
five valid (`11_AllFail_Audit.md`). Human time 4.25 to 8.75 h.

## What to carry into the next task

The lessons are sections 1 to 11 under this task's heading in
`Task_Authoring/learnings/LEARNINGS.md`. The ones that cost the most rounds:

- Lessons 6 and 7: a rule written by the person who asks, in the words the ask uses, is one search
  away, and a phrase that says a rule is missing makes the model search until it finds it.
- Lesson 4: a /hardness pass on one unlucky search did not survive the baseline; count how many
  runs must miss, not whether two did.
- Lesson 9: the first /rubric round failed on structure: split asks, put accepted values in the
  title, and do not grade one derived fact at 5 twice.
- Lesson 10: the verifier paste can double a short parent title; the reader now handles it.

## Known loose ends

- Pass screens: none saved in `pass_screens/`.
- The local rubric check still reads FAIL on the submitted rubric, which the portal passed
  (lesson 11).
- The local /oe check is of an older file; the portal's /oe PASS stands for the submitted bytes.
- Two of the four baseline run files (the GPT 6.2 Astra runs) name no model, and so does one of the
  two pre-check run files.
