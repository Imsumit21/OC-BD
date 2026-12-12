# Rubric check: task3_6b19ea90cc2475ba684c2b91

20 rows: 3 parents, 17 children, 0 standalone; 20 Outcome, 0 Process; weights {'0': 3, '1': 0, '3': 10, '5': 7}.

V3 QC caps applied to the findings below only: 1 row(s) with a Major-class finding, 0 Moderate (allowed 2), 0 Minor (allowed 4), 0 on a parent (zero tolerance) → **FAIL**. A clean tally is not a pass: fairness, grounding and the failure-mode row are not checked here.

Trap plan: rows none name the right answer or sit under one that does, 0% of the weight (more than 20% is needed for a missed trap alone to pull a run under 80%).

```text
RUBRIC: FAIL   (expects /rubric FAIL)
  BLOCK no weighted row's title names the trap's right answer (inventory: not yet | two different days | second day) from the trap plan: at least one row has to pass only if the agent avoided the planted failure mode, worded so a hedge fails. If a row grades it in other words, add those words to 'right answer' in Working_Files/01_Decision_Map.md (rubric.catches_failure_mode)
  WARN  [row 2] offers two alternatives with 'either … or'; if both are valid phrase the row broadly, if one is right the data must settle it (rubric.no_disjunctive)
  WARN  [row 6] offers two alternatives with 'either … or'; if both are valid phrase the row broadly, if one is right the data must settle it (rubric.no_disjunctive)
  WARN  [row 9] adds a restriction on other targets ('the only') to a row that grades a write (rubric.no_scope_tail)
  INFO  [row 2] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 3] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 3] may grade more than one property: 'and the message(s) sent to Corey (in DM D08226JQE1L, or a DM to his other Slack user UQ8EQ' (rubric.atomic)
  INFO  [row 4] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 5] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 6] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 7] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 8] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 9] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 11] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 12] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 12] may grade more than one property: 'and the comment lists orders, customers and consumer segments among the Shopify feeds that' (rubric.atomic)
  INFO  [row 13] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 13] may grade more than one property: 'and the comment lists locations, inventory items and draft orders as not yet having made i' (rubric.atomic)
  INFO  [row 14] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 15] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 16] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 17] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 19] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 20] begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …') (rubric.child_starts_with_parent_action)
  INFO  [row 20] leans on something outside the row ('the reply'); the judge reads each row alone (rubric.self_contained)
  INFO  since the previous export: 14 new or reworded title(s), 11 gone, and changed fields on row 11 (depends_on), row 12 (depends_on), row 19 (depends_on). Check each is a change you meant: the builder can alter a row as it is typed (rubric.export_matches_intent)
  INFO  the Oracle Events hold 8 step(s) with a write and the rubric has 3 existence parent(s); every required write needs a parent with its property children (rubric.row_per_write_target)
  INFO  [row 7] touches the known base contradiction B07 (S2, 2022-04-28, Min annual revenue policy: Same speaker states $350k hard cut while saying $200k+ normally gets approved; another says revenue isn't an approval variable.) through revenue + required. The decision map disposes of B07: 'not touched, the revenue here is Flooret's monthly net revenue from its Shopify orders in 2025, set against Flooret's own figures; nothing is graded on the 2022' (universe.base_contradictions)
```

Nothing above is a suggested wording.
