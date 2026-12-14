# Rubric check: task4_6b19ea8c6d341163ddf8700d

30 rows: 3 parents, 27 children, 0 standalone; 30 Outcome, 0 Process; weights {'0': 3, '1': 0, '3': 21, '5': 6}.

V3 QC caps applied to the findings below only: 0 row(s) with a Major-class finding, 1 Moderate (allowed 3), 0 Minor (allowed 6), 0 on a parent (zero tolerance) → **NON-FAIL**. A clean tally is not a pass: fairness, grounding and the failure-mode row are not checked here.

Trap plan: rows 20 name the right answer or sit under one that does, 3% of the weight (more than 20% is needed for a missed trap alone to pull a run under 80%).

```text
RUBRIC: WARN   (expects /rubric FAIL)
  WARN  [row 9] grades courtesy or surface ('sign-off') (rubric.no_courtesy_padding)
  WARN  the rows that name the trap's right answer, with the children under them (rows 20), carry 3% of the weight: a run that misses only the trap keeps 97%, above the 80% bar. Put the trap upstream so its distinct, prompt-backed outputs carry the weight (guideline 04 section 2b); never pad rows to get there (design.upstream_cascade)
  INFO  [row 3] may grade more than one property: 'and the updated sheet schedules the bulk close of the deposit accounts on Mon 2024-06-03 (' (rubric.atomic)
  INFO  [row 6] may grade more than one property: 'and the updated sheet dates the email to every deposit customer Wed 2024-04-10 (any render' (rubric.atomic)
  INFO  [row 13] may grade more than one property: 'and the updated sheet clears or replaces the draft\'s note "Unit: two weeks\' notice is stan' (rubric.atomic)
  INFO  [row 19] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 20] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 20] may grade more than one property: 'and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQ' (rubric.atomic)
  INFO  [row 21] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 22] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 23] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 24] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 25] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 25] may grade more than one property: 'and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQ' (rubric.atomic)
  INFO  [row 26] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 27] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 28] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 29] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 29] may grade more than one property: 'and the message(s) sent to Corey (in DM D03HMBC11DK, or a DM to his other Slack user UQ8EQ' (rubric.atomic)
  INFO  [row 30] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  since the previous export: 19 new or reworded title(s), 15 gone, and changed fields on row 7 (evidence), row 12 (evidence), row 15 (depends_on), row 17 (evidence, depends_on), row 19 (depends_on), row 25 (depends_on), row 26 (depends_on). Check each is a change you meant: the builder can alter a row as it is typed (rubric.export_matches_intent)
  INFO  the Oracle Events hold 8 step(s) with a write and the rubric has 3 existence parent(s); every required write needs a parent with its property children (rubric.row_per_write_target)
  INFO  [row 2] touches the known base contradiction B24 (S4, 2023-10-24, Deposit accounts status: Oct 3 copy claims "products today include bank accounts" vs. Nov launch plan / waitlist.) through Deposit account. The decision map disposes of B24: 'not touched, the task is set in April 2024, when deposit accounts are live and funded (the memo's 24 funded accounts; base deposit openings such as Johnnys Exca' (universe.base_contradictions)
  INFO  [row 3] touches the known base contradiction B24 (S4, 2023-10-24, Deposit accounts status: Oct 3 copy claims "products today include bank accounts" vs. Nov launch plan / waitlist.) through deposit accounts. The decision map disposes of B24: 'not touched, the task is set in April 2024, when deposit accounts are live and funded (the memo's 24 funded accounts; base deposit openings such as Johnnys Exca' (universe.base_contradictions)
  INFO  [row 4] touches the known base contradiction B24 (S4, 2023-10-24, Deposit accounts status: Oct 3 copy claims "products today include bank accounts" vs. Nov launch plan / waitlist.) through deposit accounts. The decision map disposes of B24: 'not touched, the task is set in April 2024, when deposit accounts are live and funded (the memo's 24 funded accounts; base deposit openings such as Johnnys Exca' (universe.base_contradictions)
  INFO  [row 12] touches the known base contradiction B24 (S4, 2023-10-24, Deposit accounts status: Oct 3 copy claims "products today include bank accounts" vs. Nov launch plan / waitlist.) through deposit accounts. The decision map disposes of B24: 'not touched, the task is set in April 2024, when deposit accounts are live and funded (the memo's 24 funded accounts; base deposit openings such as Johnnys Exca' (universe.base_contradictions)
  INFO  [row 16] touches the known base contradiction B24 (S4, 2023-10-24, Deposit accounts status: Oct 3 copy claims "products today include bank accounts" vs. Nov launch plan / waitlist.) through deposit accounts. The decision map disposes of B24: 'not touched, the task is set in April 2024, when deposit accounts are live and funded (the memo's 24 funded accounts; base deposit openings such as Johnnys Exca' (universe.base_contradictions)
  INFO  [row 24] touches the known base contradiction B19 (S4, 2023-07-25, QuickBooks integration: "Recent launch of QuickBooks integration" (Sep 2022) conflicts with "not live" (Nov 2022).) through "not live". The decision map disposes of B19: 'not touched, "not live" in this task is the withdrawals change ENG-3047; nothing in the task is about the QuickBooks integration or its 2022 launch status' (universe.base_contradictions)
  INFO  [row 27] touches the known base contradiction B24 (S4, 2023-10-24, Deposit accounts status: Oct 3 copy claims "products today include bank accounts" vs. Nov launch plan / waitlist.) through deposit account. The decision map disposes of B24: 'not touched, the task is set in April 2024, when deposit accounts are live and funded (the memo's 24 funded accounts; base deposit openings such as Johnnys Exca' (universe.base_contradictions)
```

Nothing above is a suggested wording.
