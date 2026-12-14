# Submitted task: task4_6b19ea8c6d341163ddf8700d

Submitted on 2026-12-14 (confirmed by the contributor). Slice S4 (2024-04-07 20:06 UTC), persona
Michelle J. Hansen (CTO, stays), horizon normal, failure mode Planning: Deliverable conflicts
evidence, characteristic Dynamic Environment, required apps Slack, Drive/Docs/Sheets, Linear and
Notion.

Moved here by hand. `task_archive.py` refused, because `pass_screens/` holds no pass screen; the
contributor submitted without saving them here and asked for the archive anyway. Every review's
pass is filed in `portal_reports/` and recorded in `Working_Files/portal_reports.json`.

## Final state

| Review | Portal result | Rounds |
|---|---|---|
| /injection | PASS (round 2 FAIL) | 9 |
| /prompt | PASS, score 5 (rounds 1, 2, 4 and 6 FAIL) | 7 |
| /hardness | NON-FAIL, score 3 (round 1 FAIL, score 1) | 2 |
| /oe | PASS, score 5 | 1 |
| /rubric | PASS, score 5 (round 1 FAIL, score 2) | 2 |

Rubric: 30 rows (3 parents, 27 children), weight 93. Baseline on it: average weighted reward
70.7% (bar 80%; runs 73.1%, 69.9%, 69.9%, 69.9%), pass@1 0 of 4, all-fail rows 3, 4, 20, 23, 27,
28 and 30 (27% of the weight), all seven valid (`11_AllFail_Audit.md`). The failure-mode row (20,
the close on Mon 2024-06-03 in the DM to Corey) failed in all four runs. Human time 2.5 to 5 h
(midpoint 3.75 h).

## What to carry into the next task

The lessons are sections 1 to 10 under this task's heading in
`Task_Authoring/learnings/LEARNINGS.md`. The ones that cost the most rounds:

- Lessons 5 and 7: every new deciding fact needs its own owner record (the executed contract, a
  calendar event) on the surface the agent's own calls list; /prompt's owner check failed twice
  on this.
- Lesson 4: thread replies that use the task's own words are found by search; both pre-check runs
  solved revision 7.
- Lesson 3: a seeded Notion page needs a link by id in the ask, because the /prompt review cannot
  see its title.
- Lesson 9: one property per rubric row, and "any rendering of that date" in place of a closed
  list of spellings.
- Lesson 10: check every all-fail claim against the run files by id and title, not only by key.

## Known loose ends

- Pass screens: none saved in `pass_screens/`.
- The local rubric check reads WARN on the submitted rubric, which the portal passed: row 9's
  "sign-off" matched the courtesy-padding pattern, and the trap-weight count found only row 20.
  The local /injection and /hardness checks also read WARN on files the portal passed.
- /rubric round 2 left one optional Minor finding: row 12 still says "through the Unit API". It
  was not applied, since an edit would have reopened /rubric.
- Every baseline and pre-check run hit Drive's "still indexing" 503 on fullText search; the
  /hardness review judged it a capability rejection, not a taint, since name search and listing
  worked.
- The two GPT 6.2 Astra baseline run files name no model.
- The QC result of the seven all-fail ratings is not known yet.
