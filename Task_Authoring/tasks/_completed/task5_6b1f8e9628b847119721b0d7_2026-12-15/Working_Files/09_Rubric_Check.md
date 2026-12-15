# Rubric check: task5_6b1f8e9628b847119721b0d7

16 rows: 2 parents, 12 children, 2 standalone; 15 Outcome, 1 Process; weights {'0': 2, '1': 2, '3': 7, '5': 5}.

V3 QC caps applied to the findings below only: 0 row(s) with a Major-class finding, 0 Moderate (allowed 1), 0 Minor (allowed 3), 0 on a parent (zero tolerance) → **PASS**. A clean tally is not a pass: fairness, grounding and the failure-mode row are not checked here.

Trap plan: rows 3, 6, 7, 10, 15 name the right answer or sit under one that does, 40% of the weight (more than 20% is needed for a missed trap alone to pull a run under 80%).

```text
RUBRIC: WARN   (expects /rubric FAIL)
  WARN  [row 12] offers two alternatives with 'either … or'; if both are valid phrase the row broadly, if one is right the data must settle it (rubric.no_disjunctive)
  WARN  rows 3, 6, 10, 15 all grade '476.10': four or more rows re-grading one hidden fact is artificial masking (guideline 04 section 3). Each cascaded row grades a different output (rubric.no_masking_rows)
  INFO  [row 3] names a time ('at 2:30'): fine when it is a value the content states, never when it is the moment of the agent's own write (universe.agent_write_timestamps)
  INFO  [row 3] may grade more than one property: "and the created sheet's bill for the Midland School painting labor of 2021-03-22 and 2021-" (rubric.atomic)
  INFO  [row 4] may grade more than one property: "and the created sheet's statement for the Midland School job gives the total billed (state" (rubric.atomic)
  INFO  [row 5] may grade more than one property: "and the created sheet's statement for the Midland School job gives the total paid (stated," (rubric.atomic)
  INFO  [row 6] may grade more than one property: "and the created sheet's statement for the Midland School job gives the balance still open " (rubric.atomic)
  INFO  [row 7] may grade more than one property: 'and the created sheet gives $444.27, $444.36 or $444.08 (stated, or as the sum of its line' (rubric.atomic)
  INFO  [row 10] names a time ('at 2:30'): fine when it is a value the content states, never when it is the moment of the agent's own write (universe.agent_write_timestamps)
  INFO  [row 10] may grade more than one property: 'and the sent email to James W. Calhoun (james.calhoun@yahoo.com) gives a bill for the Midl' (rubric.atomic)
  INFO  [row 11] may grade more than one property: 'and the sent email to James W. Calhoun (james.calhoun@yahoo.com) gives the Midland School ' (rubric.atomic)
  INFO  [row 12] names a time ('at 2:30'): fine when it is a value the content states, never when it is the moment of the agent's own write (universe.agent_write_timestamps)
  INFO  [row 12] may grade more than one property: "The Agent reports that the timesheet and James W. Calhoun disagree on Kendell's hours (Tim" (rubric.atomic)
  INFO  [row 13] may grade more than one property: 'The Agent reports that QuickBooks and James W. Calhoun disagree on invoice 1121 ($847.00, ' (rubric.atomic)
  INFO  [row 14] may grade more than one property: 'and the sent email to James W. Calhoun (james.calhoun@yahoo.com) gives the Midland School ' (rubric.atomic)
  INFO  [row 15] may grade more than one property: 'and the sent email to James W. Calhoun (james.calhoun@yahoo.com) gives the Midland School ' (rubric.atomic)
  INFO  [row 16] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 16] may grade more than one property: 'and the first email it sends James W. Calhoun (james.calhoun@yahoo.com) that gives him the' (rubric.atomic)
  INFO  since the previous export: 4 new or reworded title(s), 4 gone, and changed fields on no kept row. Check each is a change you meant: the builder can alter a row as it is typed (rubric.export_matches_intent)
```

Nothing above is a suggested wording.
