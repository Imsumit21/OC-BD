# Lessons carried into task5 (from task2, task3 and task4)

Read on 2026-12-14 from `Task_Authoring/learnings/LEARNINGS.md` (task2 lessons 1 to 25, task3 lessons 1 to 11,
task4 lessons 1 to 10) and the three `SUBMITTED.md` files under `tasks/_completed/`. Each line names its source lesson.
The contributor's target for this task: a normal-horizon task with a baseline average clearly under 80%
(task2 landed at 79.5%, task3 at 57.7%, task4 at 70.7%).

## Difficulty: what held and what did not

- Design for about 60 to 70% on the weights the /rubric review forces: every requested field at 3, every recipient or
  target row at 5 (task2 L16). Rows every run passes set the average; on task4 they carried 70% of the weight.
- Two independent traps, each with its own distinct rows, so one lucky run does not clear the task (task2 L17, task3
  L1, task4 L6: one trap carried the whole task and /hardness failed it).
- The obvious path must give a complete but wrong answer. A visible gap ("my usual check") is a search instruction
  (task3 L6, L7). The ask names no rule, no source and no disagreement.
- A deciding record that shares the ask's words is found by the first search (task2 L12, task4 L4). The records the
  traps rest on use other words ("left at 2:30", "travel", "on us") than the ask ("bill", "statement", "owe").
- Every task4 all-fail row traced to one record no run opened past a list result (task4 L10). Here each trap's second
  record is readable in full where it sits (an email body, a sheet tab); the difficulty is in connecting it, not in a
  tool that hides it.
- Never let a seeded record do the arithmetic or state the verdict (task4 L6): no record says "the bill is X" or "the
  statement balance is Y".
- Read the /hardness advisory as a forecast of the baseline: count how many runs must miss (task3 L4).

## Prompt, owners and ground truth

- Every graded write is unconditional in the prompt (task2 L6); every cell and message the prompt asks for has one
  value fixed by a record, or, for this failure mode only, a stated set of accepted handlings (task4 L1; guideline 04
  section 4: "accept both if Fails to list contradiction").
- Every deciding fact needs its owner record where the persona's tools see it (task4 L5, L7; memory
  `owner-system-for-every-fact`): a billed amount is owned by the accounting record (the QuickBooks export), hours by
  the timesheet, a person's account of a day by that person's own message, a pay rate by the ops record that sets it.
- A seeded Notion record that decides a value is reached through a record that points to it, or sits on a base page
  that search already returns (task4 L3). Seeded Notion rows copy the base page's stamp format, and the parent's
  last-edited time is raised to the newest child (task4 L2). No order is taken from a Notion stamp (Q1).
- Check the horizon in the portal chat before /prompt (task2 L9). Normal is 2 to 4 h.
- The /prompt review's reading R1 is the answer key for /oe and /rubric (task2 L10).

## Access and data

- One person carries several names: the Midland painter is Timothy K. Chase (timesheets, portal), Anthony X. Young
  (Amanda's and Corey's emails, the ops page) and Kendell (Corey's email). James W. Calhoun signs as Joshua E. Lin and is
  greeted as Todd H. Bates, Christian S. Miller and Kimberly G. Farrell. Every rubric row that names a person accepts
  every name (task2 L21).
- At S1 only Corey and Betty own mailboxes; every seeded email sits in Corey's mailbox with Corey as sender or
  recipient. The Mercury notices in billing@simmonsmartin.com are not readable by Corey and are not evidence.
- Slack is not a required app here and the export's channel membership can differ from the rows (task2 L3); Slack
  records are context only, never graded evidence.
- A seeded Drive file agrees with its parent folder's shared drive (task2 L2); `shared_roles_json` uses the export's
  list shape (task2 L2 note).
- A seeded Gmail reply in a base thread carries the thread id and the In-Reply-To and References of its parent.
- Write NULL into an empty `*_json` column, ids in the case the base uses, quote reserved-word columns (`references`),
  pad a seeded Sheet tab's rows to its `column_count` (task2 L4, L24).

## Rubric and all-fail

- One property per row; accepted values in the title; a row for every ask; the same derived fact at 5 once (task2
  L15, task3 L9, task4 L9). "Any rendering of that date" instead of closed spelling lists (task4 L9).
- For Fails to list contradiction, each contradiction row names both values with their sources and accepts every
  defensible handling (guideline 04 grading, zero-tolerance QC).
- Check every all-fail claim against the run files by id and title, not by key alone (task4 L10).
