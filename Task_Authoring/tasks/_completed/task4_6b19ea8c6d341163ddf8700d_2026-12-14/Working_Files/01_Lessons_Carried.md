# Lessons carried into task4 (from task2 and task3)

Read on 2026-12-12 from `Task_Authoring/learnings/LEARNINGS.md` (task2 lessons 1 to 25, task3 lessons 1 to 11)
and the two `SUBMITTED.md` files under `tasks/_completed/`. Each line names its source lesson. The contributor's
target for this task: baseline average clearly under 80% (task2 landed at 79.5%, task3 at 57.7%).

## Difficulty: what held and what did not

- Plan for an average near 60%, not near 80%. Estimate it on the weights the /rubric review forces: every
  requested field at 3, every recipient or target row at 5 (task2 L16). Rows every run passes set the average.
- The trap must cost clearly more than 20% of that weight by itself: one missed record has to flip several
  distinct, prompt-backed outputs (task3 design 7: one missed thread reply failed 5 rows; task2: trap rows were
  only 15% of the weight, so 79.5%).
- Plant two independent traps, each with its own rows, so one lucky run does not clear the task (task2 L17,
  task3 L1 and the /hardness advisories).
- The obvious path must give a complete but wrong answer. A visible gap ("my usual check", "the way i count
  it") is a search instruction: the models search until they find the rule (task3 L6, L7).
- A deciding record that shares the ask's own words is found by the first search (task2 L12). It must differ
  from the ask in author and conversation as well as date (task3 L6).
- Records dated in the week of the ask are swept by date; a whole answer in one record that a sweep reaches is
  found (task3 L1, L4). A later record that restates the whole current state removes the trap before it (L1).
- Thread replies: a history read returns parents only. A reply under a parent in a conversation the run already
  reads is found sometimes; a reply under an unrelated parent, or in a conversation the run never enters, was
  missed by every run (task2 L17, task3 design 7). Never rely on four pre-check misses to predict the baseline.
- Read the /hardness advisory as a forecast of the baseline: count how many runs must miss (task3 L4).

## Access and data

- Graded Slack evidence goes in a DM or group DM the persona is in; the export's channel membership can differ
  from the downloaded rows (task2 L3, L7). Confirm any channel in the portal chat.
- Docs and Sheets take their sharing from the Drive file; "domain" on the Docs copy alone does not count
  (task2 L1). Michelle owns nothing and has nothing shared with her at S4: a seeded Drive file must be shared
  with her explicitly, and must agree with its parent folder's drive (task2 L2).
- One person carries several names: tie each person by email or Slack user id, and let every rubric row that
  names a person accept every name (task2 L21). At S4: Michelle J. Hansen = "Melissa O. Smith" (Unit replies,
  her calendar); David A. Black = "Tara U. Davis" and "Victoria J. Meyers"; Anthony N. Tran = "Brandi D. Larsen"
  (his own calendar; the pivot memo's staying engineer).
- At S1 to S4, Corey's Slack user `UMQQFP6BKKN` also carries the CTO's and engineers' messages (Q6): attribute
  by context.
- A thread reply seeded under a base parent needs the parent's thread fields UPDATEd and the author's profile
  copied from that author's messages in the same conversation (task2 L20).
- A state claim added to a seeded record must agree with every other record on that event and with the code
  (task3 L5).
- Write NULL into an empty `*_json` column, ids in the case the base uses, quote reserved-word columns, pad a
  seeded Sheet tab's rows to its `column_count` (task2 L4, L24).

## Prompt, Oracle Events, rubric

- Every graded write is unconditional in the prompt (task2 L6). A scope line says who is out, not only who is
  in (task2 L5). Settle every fork in a record (task2 L5, L22).
- Check the horizon in the portal chat before /prompt (task2 L9). Normal is 2 to 4 h: do not over-scope.
- The /prompt review's reading R1 is the answer key for /oe and /rubric (task2 L10).
- An Oracle Event's action line, parameters and Expected line say the same thing (task2 L14).
- Rubric: one property per row; accepted values in the title, not only the justification; a row for every ask,
  including asks in the persona's earlier messages; the same derived fact at 5 once, its echo on another
  surface at 3; every name alias accepted (task2 L15, task3 L9). After a /rubric report, change only the rows
  its Fix List names (task2 L15).

## Process

- Read the persona's whole DM with each person the scenario names before asking the portal chat; a chat answer
  is a lead, confirm it in `search.sqlite` (task2 L22).
- Run the two pre-checks one after the other, not at once (task2 L13). Check that Drive search answers before
  the baseline (task2 L19).
- File every portal report with /task-report before editing the reviewed file again.
