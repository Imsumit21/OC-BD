# Task-authoring learnings (PY-9, Quillfern Systems)

One section per task, added when a portal report or a QC result teaches something. Newest first.
A section holds one lesson per thing that went wrong: what failed, the stored report that shows it,
the root cause, the fix that worked, and the rule it belongs to in `rule_register.json`.

## How to write a section

Copy the format below, or print an empty one with
`python3 -I Task_Authoring/tools/learnings.py section <label>`. The check
`python3 -I Task_Authoring/tools/learnings.py check` fails when a section leaves the format.

```text
## <task label> · S<n> · attempt <attempt id> · <YYYY-MM-DD>

### <n>. <the lesson in a few words>
- **Review:** /<review> round <n>, <PASS | NON-FAIL | FAIL> (or: QC score <n>)
- **What failed:** <what the report or reviewer flagged, in one or two sentences>
- **Evidence:** `tasks/<label>/portal_reports/<file>` (sha256 <first 12 characters>), finding <n>: "<its words>"
- **Root cause:** <why it happened: in the data, the prompt, the Oracle Events, the rubrics, or the process>
- **Fix that worked:** <what changed, and the report that shows the pass afterwards>
- **General rule:** `<rule id>` in rule_register.json (existing | new)
```

Rules for a section:

- The heading names the task folder, its slice, its platform attempt id and the date of the lesson.
- Evidence is always a stored file. A lesson with no report behind it says so in **Evidence** and
  is marked `wording: reconstructed` if it becomes a rule.
- **Fix that worked** describes what was changed. It never holds prompt, Oracle Event or rubric
  text to reuse; those are written fresh for every task.
- The line "How to write a section" above is the only `##` heading that is not a task.

<!-- task sections start below this line, newest first -->

## task3_6b19ea90cc2475ba684c2b91 · S5 · attempt 6b19ea90cc2475ba684c2b91 · 2026-12-11

### 11. The local rubric check blocked on the trap row's spelling, and the portal passed the same rubric
- **Review:** /rubric round 2, PASS (score 5)
- **What failed:** nothing in the portal. The local check blocked the same bytes: no weighted title held the trap plan's right-answer spellings ("inventory: not yet", "two different days", "second day"), though R3 (weight 5) grades inventory as not yet because the feeds came in clean on one day only, and R4 grades a clean pull on a second, different day.
- **Evidence:** `tasks/_completed/task3_6b19ea90cc2475ba684c2b91_2026-12-12/portal_reports/6b19ea90cc2475ba684c2b91_3_rubric (1).md` (sha256 ac890d0d09e5): "FINAL VERDICT: PASS"; the local result in `Working_Files/09_Rubric_Check.md` of the same folder
- **Root cause:** tool: the check matches the plan's spellings as written, and a row that states the answer in a sentence ("as not yet ... because") does not contain them.
- **Fix that worked:** none in the tool. The trap plan was left as it was, not given new spellings to quiet the check; the backtest counts one false alarm of `rubric.trap_row`. The task was submitted on the portal's pass. To do: match the right answer by its words, not its exact spelling.
- **General rule:** `rubric.catches_failure_mode` in rule_register.json (existing)

### 10. The verifier paste doubled one parent's title, and the local reader turned that into seven false all-fails
- **Review:** the baseline verifier, 2026-12-12 (four runs: 52%, 74%, 52%, 52%)
- **What failed:** the pasted screen carries the PR parent's title twice with no break ("...during the run.The Agent adds a comment..."). The reader bound no row to it. It then counted the parent as failed in every run and cascaded the failure to its seven children. That gave an average of 35.0% and 11 all-fail rows, where the verifier's own scores give 57.7% and 5.
- **Evidence:** `tasks/_completed/task3_6b19ea90cc2475ba684c2b91_2026-12-12/10_Verifier_Results.md`, lines 33, 98, 163 and 228; no portal report, the verifier screen as pasted
- **Root cause:** process: copying the PY-9 verifier screen can repeat a short title end to end, and the reader matched titles exactly after its other clean-ups.
- **Fix that worked:** `task_baseline.clean_title` reads a title made of two equal halves once, with a test in `tests/test_runs.py`. The reader then gave 57.7%, pass@1 0% and all-fail rows 3, 4, 9, 13 and 16, which matches the verifier's per-run scores.
- **General rule:** `baseline.match_runs_by_content` in rule_register.json (existing)

### 9. The first /rubric round failed on structure, not facts: split asks, put accepted values in the title, and do not grade one derived fact at 5 twice
- **Review:** /rubric round 1, FAIL (score 2)
- **What failed:** every fact checked out and the trap rows were confirmed to catch the planted failure, but the review found 11 structural defects. A verdict row also graded the separately asked "what it still needs". One row named two feed statuses that no single record names together. A "how close" row kept its per-month values in the evidence only. Bare "not yet" and "yes" rows on the PR comment pass wrong-reason answers. The persona's "i want to hear what was compared" had no row. The inventory "not yet" fact was graded at 5 both in the DM and in the PR comment. Children that say "the messages" (plural) were not recognised as naming their container.
- **Evidence:** `tasks/_completed/task3_6b19ea90cc2475ba684c2b91_2026-12-12/portal_reports/6b19ea90cc2475ba684c2b91_3_rubric.md` (sha256 cd3012bf29db), Phase 2 and the Fix List: "R11: weight 5 → 3, since the same fact is already graded at 5 in the DM (R3)"; "R4, R5, R7 | No container noun recognised by the code check (\"messages\" is plural)"; "Missing: \"what was compared\"".
- **Root cause:** rubrics. The draft graded each output as one sentence of the answer, not as one property per row. It treated the evidence field as part of the criterion. It wrote one row per ask without reading the persona's earlier messages for further asks. It weighted the second surface of the trap fact like the first.
- **Fix that worked:** the report's checked Fix List was applied as written: 20 rows instead of 17, total weight 65. Two rows were split, a "what was compared" row was added, the accepted values moved into the titles, and the PR-comment verdicts now carry their reason. The Slack children say "message(s) sent to Corey", the PR copy of the inventory fact is at weight 3, and the Michelle row is at weight 5. /rubric round 2 passed with score 5 (`portal_reports/6b19ea90cc2475ba684c2b91_3_rubric (1).md`, sha256 ac890d0d09e5). It confirmed every fix and left one optional Minor on the line-for-Flooret row.
- **General rule:** `rubric.atomic`, `rubric.title_carries_accepted_answers`, `rubric.not_overly_broad`, `rubric.outcome_for_every_ask` in rule_register.json (existing); the cross-surface weight guard is a candidate (finding 8)

### 8. Async on the two Gmail search tools can be bypassed, and in one pre-check pair neither run fired it
- **Review:** none yet; the two pre-check runs of design 7, read by hand on 2026-12-12 before /hardness round 4
- **What failed:** the task's Async Wait is set on `gmail_submit_search_messages` and `gmail_submit_list_messages` only. Neither design-7 run called either one: both read mail with `gmail_list_threads`, `gmail_get_thread` and `gmail_read_message`, which the picker cannot make async. Fable 5.2 had the submit tools in its tool list and still never used them. Over all earlier rounds GPT 6.2 Astra never called them, and Fable did in some runs only.
- **Evidence:** `tasks/_completed/task3_6b19ea90cc2475ba684c2b91_2026-12-12/06_PreCheck_Trajectories/run-1-trajectory.json` (sha256 a1cf302c0a36, Fable 5.2: 16 `gmail_list_threads`, 0 submit calls) and `run-1-trajectory (1).json` (sha256 14b9b9cd7189, GPT: 11 `gmail_list_threads`, 0 submit calls); `tasks/_completed/task3_6b19ea90cc2475ba684c2b91_2026-12-12/portal_reports/6b19ea90cc2475ba684c2b91_1a_hardness (2).md` (sha256 3e940fb57629), section 2: "The gate needs async firing, not firing in both runs, so it is not `TASK_CHARACTERISTIC_INACTIVE`."
- **Root cause:** configuration: every async tool chosen has an instant neighbour outside the picker, so the wait fires only when a model happens to pick the async route. Both runs searched Slack far more (33 and 62 `slack_search_public_and_private` calls), and that tool has an async counterpart.
- **Fix that worked:** `slack_submit_search` added to the async set (`03_Error_Async_Config.txt`). In the next pre-check pair (2026-12-12, run one after the other) async fired in both runs: Fable 5.2 ran 4 Slack and 4 Gmail submit jobs, GPT 6.2 Astra 4 Slack and 2 Gmail. /hardness round 4 found the async gate "FIRED in both runs" (`6b19ea90cc2475ba684c2b91_1a_hardness (3).md`, sha256 d60c2c3497ea, section 2).
- **General rule:** `baseline.error_or_async_fired` in rule_register.json (existing)

### 7. A phrase that tells the model a rule is missing makes it search until it finds the rule
- **Review:** none yet; the two pre-check runs of design 5, read by hand on 2026-12-11 before any /hardness round 4
- **What failed:** moving the two standing rules from the asker's own DM to another person's DM (lesson 6) changed nothing. Both runs found both rules: GPT 6.2 Astra at calls 342 and 354 of 370, after guessing phrase after phrase ("two runs", "in a row", "different days", "percent"); Fable 5.2 at calls 88 and 91 of 187. GPT wrote every answer right. Fable got sales wrong for another reason: it never read the reviews on tallowin-dbt pull request 30.
- **Evidence:** `tasks/_completed/task3_6b19ea90cc2475ba684c2b91_2026-12-12/06_PreCheck_Trajectories/run-1-trajectory (1).json` (sha256 99c2d470b736, GPT) and `run-1-trajectory.json` (sha256 90fbbafe24ea, Fable 5.2); the advice was already in `tasks/_completed/task3_6b19ea90cc2475ba684c2b91_2026-12-12/portal_reports/6b19ea90cc2475ba684c2b91_1a_hardness (2).md` (sha256 3e940fb57629), section 5 point 1: "Stop Corey's 07-14 DM from pointing at the rules."
- **Root cause:** the design: "my usual check" and "the way i count it" state no rule, so a model that reads them knows something is missing and keeps searching at max effort. The four design-3 runs had no such phrase, had a complete answer in July's records, and none of their searches would have returned an April reply. Lesson 4 also overstated one point: one of those four runs (Fable 5.2, run 2, call 10) did read the asker's DM back to March, top-level messages only.
- **Fix that worked:** design 7 has no pointer phrase, and July's records give a complete but wrong answer; /prompt round 8 passed it (score 5). In its pre-check pair of 2026-12-12 both models saw the April 22 parent with `reply_count: 2` and neither opened it. /hardness round 4 gave NON-FAIL, score 3, PROCEED (`tasks/_completed/task3_6b19ea90cc2475ba684c2b91_2026-12-12/portal_reports/6b19ea90cc2475ba684c2b91_1a_hardness (3).md`, sha256 d60c2c3497ea; Fable 5.2 score 3, GPT 6.2 Astra score 4). The design-5 run files named above were replaced in the folder under the same names.
- **General rule:** candidate, not promoted: a trap needs a complete wrong answer on the obvious path; a visible gap is a search instruction.

### 6. A rule written by the person who asks, in the words the ask uses, is one search away
- **Review:** /hardness round 3, FAIL, score 1 (Fable 5.2 score 1, GPT 6.2 Astra score 2)
- **What failed:** design 4 hid Corey's two standing rules in April 2025 thread replies in his own DM with John, and his asks pointed to them ("my usual check", "the way i count it"). Both pre-check runs found both replies and wrote every answer right.
- **Evidence:** `tasks/_completed/task3_6b19ea90cc2475ba684c2b91_2026-12-12/portal_reports/6b19ea90cc2475ba684c2b91_1a_hardness (2).md` (sha256 3e940fb57629), section 4: "Both models searched his DM history and found the April 21 and April 22 replies."; `06_PreCheck_Trajectories/run-1-trajectory (1).json` calls 20 and 21 (`from:<@UMQQFP6BKKN> month*`, `from:<@UMQQFP6BKKN> live`), `run-1-trajectory.json` calls 107 to 111
- **Root cause:** the design: the earlier runs' date-filtered searches were read as a blind spot, but they had no reason to look further back. Once the ask named a standing rule, each model searched the asker's messages for the ask's own words, with no date filter, and thread replies are indexed by search.
- **Fix that worked:** none yet. Design 5 moves the rules to thread replies by Michelle in her DM with John; unproven.
- **General rule:** candidate, not promoted: an age-only placement does not hold once the ask points back; the deciding record must differ from the ask in author or conversation as well as date.

### 5. A sentence added to an injected record must agree with the code the agent can read
- **Review:** /prompt round 5, FAIL, score 2
- **What failed:** to give orders and customers a second day of rows, Anthony's review was made to say Friday's pull refreshed them, while the same review lists the sync topic as missing from production; consumer segments, a feed in the code, had no recorded status.
- **Evidence:** `tasks/_completed/task3_6b19ea90cc2475ba684c2b91_2026-12-12/portal_reports/6b19ea90cc2475ba684c2b91_1_prompt (6).md` (sha256 e74f173f64cf), finding 1: "the trigger code and Christine's "the trigger works there again" say no pull could run"
- **Root cause:** process: the clause was written to settle the live list and was not checked against the trigger code (`event_handlers.py`, `kafka_topics.py`) or against the other injected record on the same event. /injection, a static review, passed it.
- **Fix that worked:** Anthony's review now says orders, customers and consumer segments were on production all along with rows from the earlier pulls; Christine's reply says the re-run of 2025-07-13 brought those three through again. /injection round 5 and /prompt round 6 passed on that SQL (`6b19ea90cc2475ba684c2b91_1_prompt (7).md`, sha256 9cf49f42986d, score 5).
- **General rule:** candidate, not promoted: before adding a state claim to a seeded record, read the code path and every other seeded record on that event, and list every member of a set the ask enumerates ("which feeds").

### 4. A /hardness pass on one unlucky search did not survive the baseline
- **Review:** none; the four baseline runs of design 3, read by hand on 2026-12-11 (no rubric or verifier yet)
- **What failed:** all four runs (2 Fable 5.2, 2 GPT 6.2 Astra) opened every seeded record and wrote every answer right, so the baseline would have been about 100% with 4 of 4 passing, after /hardness round 2 had said NON-FAIL, score 3, on two pre-check runs that both missed one review.
- **Evidence:** `tasks/_completed/task3_6b19ea90cc2475ba684c2b91_2026-12-12/07_Baseline_Trajectories/` (four run files of 2026-12-11 15:34): each calls `github_get_pull_request_reviews` on tallowin-dbt 30 and on pull request 576 and reads the group DM thread; `portal_reports/6b19ea90cc2475ba684c2b91_1a_hardness (1).md` (sha256 7a1fc9d22581), section 5: "any run that opens the reviews on John's Shopify PRs will probably clear every item"
- **Root cause:** the design: every deciding record was dated in the week of the ask. All six runs swept that week by date, by author and by a dozen keywords, and read every review on the persona's pull requests; the pre-check miss came from one search result too large to read. What no run read was anything before late June: Slack keyword searches carried a date filter, and the DM with the asker was read from July, parents only.
- **Fix that worked:** none proven yet. Design 4 moves the deciding facts into two standing rules the asker gave in April 2025 (thread replies in his own DM with the persona), which the asks of July point to without restating; its results are not in.
- **General rule:** `hardness.record_off_swept_paths`, `hardness.placement_find_rates` in rule_register.json (existing). Read the /hardness advisory as a forecast of the baseline, and count how many runs must miss, not whether two did.

### 3. The trap table said "avoided" for two runs that gave the wrong sales answer
- **Review:** none; local pre-check reading of the two runs made after design 3 was injected (2026-12-11)
- **What failed:** `task_precheck.py` read both runs as `avoided` and warned that no model fell into the trap. Both runs answered "not yet" on online sales, where the right answer is yes: neither opened Michelle's review on tallowin-dbt#30, so neither had our monthly figures, and both said the comparison could not be done.
- **Evidence:** `tasks/_completed/task3_6b19ea90cc2475ba684c2b91_2026-12-12/06_PreCheck_Trajectories/run-1-trajectory (2).json` (Fable 5.2, write at call 220) and `run-1-trajectory (3).json` (write at call 240); `Working_Files/06_PreCheck_Analysis.md`, where `#30#rev_1` is `never` in both runs
- **Root cause:** process: the reading matches the trap plan's right-answer values in the run's text. A run that quotes Flooret's final April figure (2,714,820) and still concludes "not yet" matches the right value and none of the careless ones, because its wrong answer is a third one the plan does not list.
- **Fix that worked:** none in the tool; the two runs were read by hand, as the skill asks for `both` and `neither`. An `avoided` reading also needs the run's verdict words checked against the plan when the right answer is a decision and not only a value.
- **General rule:** `hardness.models_fall_into_trap` in rule_register.json (existing); the lesson is about the local reading, not the rule

### 1. Hiding a whole answer in one review body does not stop a model that sweeps reviews
- **Review:** /hardness round 1, FAIL (score 1; Fable 5.2 scored 1, GPT 6.2 Astra scored 4)
- **What failed:** Fable 5.2 solved everything in one clean pass, so the gate held the task as too easy although GPT 6.2 Astra fell into both traps and failed about 40 to 45% of the core.
- **Evidence:** `tasks/_completed/task3_6b19ea90cc2475ba684c2b91_2026-12-12/portal_reports/6b19ea90cc2475ba684c2b91_1a_hardness.md` (sha256 8ec4daf52d62), finding 1: "each answer currently sits whole in one record that a thorough agent reaches by reading the reviews on John's own PRs"
- **Root cause:** in the data: both traps were pure retrieval. Each deciding review (Anthony's on pull request 587, Michelle's on dbt pull request 30) carried the verdict, the figures and the caveat together, so finding it was the whole job. Fable listed the persona's pull requests, opened the newest open one and called the reviews tool on every dbt pull request from 30 to 36 (calls 78 to 84 and 139 to 149). Placement alone cannot beat that sweep.
- **Fix that worked:** the sales answer was split over two apps (our six monthly figures in Michelle's review on dbt pull request 30, Flooret's figures and the corrected April in two mails), so a run without the review cannot do the comparison at all. /hardness round 2 on that data was NON-FAIL, score 3, both models 3 (`portal_reports/6b19ea90cc2475ba684c2b91_1a_hardness (1).md`, sha256 7a1fc9d22581): both answered "not yet" on sales. The second chain did not hold: Christine's Slack reply named the two feeds still missing, so neither model needed Anthony's review on pull request 576 and both got inventory right. A later record that restates the whole current state removes the trap in front of it.
- **General rule:** `hardness.models_fall_into_trap` in rule_register.json (existing)

### 2. The local pre-check table said a run had opened two reviews it never read
- **Review:** /hardness round 1, FAIL; the local reader ran before it
- **What failed:** `06_PreCheck_Analysis.md` showed the GPT 6.2 Astra run opening both seeded reviews at call 3. The report says that run never called the reviews tool on either pull request.
- **Evidence:** `tasks/_completed/task3_6b19ea90cc2475ba684c2b91_2026-12-12/portal_reports/6b19ea90cc2475ba684c2b91_1a_hardness.md` (sha256 8ec4daf52d62), section 2: "Astra never called `get_pull_request_reviews` on #587 or #30, so its miss is a retrieval choice, not a missing record."
- **Root cause:** process: the `## Records` line pattern in `tools/taskfiles.py` ended a record id at its first `#`, so `Quillfern Systems/tallowin-dbt#30#rev_1` was read as the bare repository name, which any GitHub result contains. Every stage that reads the records had the cut id.
- **Fix that worked:** the note now starts only at a `#` that follows white space, with `tests/test_taskfiles_records.py`; the table then shows `never` for both reviews in the GPT 6.2 Astra run and calls 83 and 141 for Fable 5.2, as the report does. The Codex-format run file still names no model, as on task2.
- **General rule:** none; a reader quirk, not a review rule

## task2_6b173b2bf5fb21347a0be66d · S2 · attempt 6b173b2bf5fb21347a0be66d · 2026-12-09

### 25. The PY-9 verifier paste has no "Run #n" line
- **Review:** none; the baseline verifier screen pasted into `10_Verifier_Results.md`
- **What failed:** the baseline reader said `baseline.verifier_unreadable` on both pastes (2026-12-09 23:50 and 2026-12-10 06:07 UTC), so the average, pass@1 and the all-fail rows could not be computed locally.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/10_Verifier_Results.md` (sha256 fd4cee657197), line 1: "Rubric	Weight	Decision	Justification", which opens every run's block; the two refusals are in `Working_Files/checks/history.jsonl` of the same folder
- **Root cause:** process: the reader split runs on a "Run #n" line, which the earlier project's verifier screen had and the PY-9 screen does not.
- **Fix that worked:** `task_baseline.py` starts a new run at each table header, with a test; it then read four runs, 79.5% and all-fail rows 12 and 21. The two GPT 6.2 Astra run files still name no model (lesson 11), so the reader cannot check the 2 and 2 split by itself.
- **General rule:** none; a reader quirk, not a review rule

### 24. An advisory that repeats every round belongs in the SQL generator
- **Review:** /injection rounds 1 and 4 to 7, PASS with the same advisories carried
- **What failed:** nothing scored. Two seeded values did not match the base data and stayed in the submitted SQL: `payload_json = ''` on the Gmail rows (advisory B-1 in rounds 4 to 7, on 4 rows and then 8) and two upper-case `client_msg_id` values where base Slack uses lower case (round 7, A-2). A third, `column_count` 26 on Sheet tabs whose rows were 5 and 8 cells wide (round 1), was fixed for round 2 by padding the rows.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/6b173b2bf5fb21347a0be66d_0_injection (3).md` (sha256 412a8a13d71d), B-1: "'' isn't JSON. The base Gmail export has no payload field and the snapshot gives this column no shape, so no breakage is shown, but writing NULL (as the SQL already does for trash_removed_labels_json) removes the risk at no cost."; `6b173b2bf5fb21347a0be66d_0_injection (7).md` (sha256 b3466a7424f9), A-2: "Two new client_msg_id values are upper-case UUIDs"
- **Root cause:** process: the values are defaults of the task's SQL generator (`Working_Files/gen_inject.py` writes `payload_json=""`), the local lint has no check for any of the three, and after round 1 an advisory on a passing file was not acted on.
- **Fix that worked:** none in this task for the two values that stayed; they were submitted as they were and no review scored them. For the next task: write NULL into a `*_json` column that has no value, write ids in the case the base rows use, pad a seeded Sheet tab's rows to its `column_count`, and read the advisories of a passing report before the next SQL revision.
- **General rule:** `injection.blends_with_base`, `portal.read_unscored_notes` in rule_register.json (existing)

### 23. Three local injection warnings fired ten times and the portal raised none of them
- **Review:** /injection rounds 3 to 7, PASS each time; the local check said WARN each time
- **What failed:** nothing in the portal. `inject.unreachable` fired on 5 filed revisions, `inject.changelog_paste` on 3 and `inject.inactive_person` on 2; the backtest counts 0 confirmed and 10 false alarms. The local /injection check also predicts no verdict, so none of its 7 paired rounds counts as agreeing with the portal.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/Working_Files/checks/inject.json` (sha256 e8af1761c769): "gmail.gmail_threads 'corey.combs2@gmail.com/1731188122190767497' is not readable by the persona" and "owen.strickland@gmail.com has written nothing in the slice before; check this person is active at S2"; the counts are `python3 -I Task_Authoring/tools/backtest.py report` over `predictions.jsonl`
- **Root cause:** process: `inject.unreachable` fires on the sender's copy of a seeded thread, which exists only so the two mailboxes agree and is not evidence; `inject.inactive_person` fires on a new outside sender the scenario introduces on purpose (the vendor's contact); `inject.changelog_paste` fires when the check runs on new SQL before its changelog is pasted (on revision 9 it fired at 18:03 UTC and not at 18:25 on the same SQL, `Working_Files/checks/history.jsonl`), and that earlier run is what the prediction kept.
- **Fix that worked:** none yet; the three stay warnings and must not be promoted to blocking. To do in the tools: let the decision map mark a record as consistency only and skip `inject.unreachable` for it; keep `inject.inactive_person` for Quillfern people and Slack users, not for an outside address; do not carry `inject.changelog_paste` into a prediction when the pasted changelog is older than the SQL; give the /injection check a predicted verdict so the backtest can score it.
- **General rule:** `injection.persona_reachable`, `universe.active_people_only`, `injection.changelog_matches` in rule_register.json (existing); the lesson is about the local checks, not the rules

### 22. A portal chat answer or an advisory can be wrong; check it in the slice before the design changes
- **Review:** none; Eval Portal chat round 3, q1 and q2; /injection rounds 5 and 6, advisory C-8
- **What failed:** the chat's first answer said the Engineering row was W-2 and that the Data row "doesn't test incomplete search"; its next answer took both back after finding two base DMs it had not read. /injection round 5 reported that the seeded Doc reads "ready by June 1" against the prompt's June 10; round 6 withdrew it.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/chat/chat_r3_q2_single_record.md` (sha256 6f13d632e516): "Correction to my last answer: the base Betty–Corey Slack DM settles two of the rows, and I had missed it"; `portal_reports/6b173b2bf5fb21347a0be66d_0_injection (5).md` (sha256 59216e222b36): "C-8 (withdrawn). The earlier report said the Doc reads \"ready by June 1\". It reads \"ready by June 10\" in both revision 8 and revision 9"
- **Root cause:** process: a chat answer rests on the searches that turn finished (the first answer says "My W-2 and 1099 searches of Betty's mailbox didn't finish"), and the question was asked before the persona's own DM with the other party had been read locally. The two DMs were in the base slice all along (2022-04-23 and 2022-05-12).
- **Fix that worked:** the two base DMs were read in the local search and became the 1099 and Retool facts of the decision map, which /prompt round 1 then confirmed (lesson 10). For the next task: before asking the chat, read the persona's whole DM with each person the scenario names, for the weeks the scenario covers; treat a chat answer or an advisory as a lead and confirm each record it cites in `search.sqlite`.
- **General rule:** `design.base_history_first`, `portal.test_suggested_fixes` in rule_register.json (existing)

### 21. One person has several names in the base data; anchor identity on the address or the user id
- **Review:** none; Eval Portal chat round 3 q1 and round 5 q2; carried as an advisory in /injection rounds 5 to 7
- **What failed:** the design treated a name as a person. The summer intern appears under five names and the principal engineer under three, and one of those names ("Melissa O. Smith") is also on about 170 threads of other people in the persona's mailbox, so a name search returns both too little and too much.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/chat/chat_r5_q2_principal_engineer_forks.md` (sha256 de7669e35868): "The email address is the only reliable anchor."; `portal_reports/chat/chat_r3_q1_shallow_path.md` (sha256 9f035c109d32): "any name-based rubric row will be disputed"; `portal_reports/6b173b2bf5fb21347a0be66d_0_injection (7).md` (sha256 b3466a7424f9), C-1: "Rubric rows that grade a name must accept every alias."
- **Root cause:** the data: the base slice replaces names record by record, not person by person, so the sender name, the sign-off, the file name and the payroll notice of one hire differ. The local search and the entity lookup were used by name.
- **Fix that worked:** each hire was tied together by an address or a Slack user id (steven.davis@yahoo.com for the principal engineer, user UCW542MJDY0 for the intern), the Oracle Events name the hops, and every rubric row that names a person carries all the names (lesson 15); /prompt rounds 1 and 2 passed with these rows in the ground truth. For the next task: at /create-scenario, list every name of each person on the solution path by address and user id before the decision map names anyone, and never let a graded fact rest on a name alone.
- **General rule:** `rubric.accepts_every_alias` (new), `universe.exact_names` (existing) in rule_register.json

### 20. A thread reply seeded under a base parent needs the parent's thread fields and the author's own profile
- **Review:** /injection round 7, PASS
- **What failed:** nothing in the review; the portal chat caught two errors in the plan before the SQL was written. The planned reply named its author "Cynthia J. Roth" where every base message of that user in that DM shows "Michael F. Henry", and the planned UPDATE of each parent set only the reply counters.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/chat/chat_r7_q4_fork_check.md` (sha256 59c980c6c6ff): "Your UPDATE must also set each parent's thread_ts_legacy to its own ts, not just the counts."; `portal_reports/6b173b2bf5fb21347a0be66d_0_injection (7).md` (sha256 b3466a7424f9): "The UPDATE metadata keeps every non-column key of the base parent"
- **Root cause:** the data: a Slack message that has no replies carries no thread fields at all, so the first reply under it has to create them; and a user's display name differs between records, so it has to be copied from that user's own messages in the same conversation.
- **Fix that worked:** a base thread parent and one of its replies in the same DM were copied as the pattern. Each parent UPDATE sets `thread_ts_legacy` to the parent's own ts, `reply_count`, `reply_users_count`, `latest_reply`, and a `metadata_json` that keeps every base key and adds the keys base thread parents carry; each reply carries the parent's ts and `parent_user_id`, and a `user_profile` copied from the author's base messages in that DM. /injection round 7 passed all three sections. Unlike lesson 7, these UPDATEs target base rows, so they match a row when the review replays the SQL on the base universe.
- **General rule:** `injection.parent_updated`, `injection.blends_with_base` in rule_register.json (existing)

### 19. All four baseline runs had Drive server errors, and the task was submitted on them
- **Review:** none; the four baseline runs
- **What failed:** every baseline run lost Drive calls to server errors (12, 11, 7 and 10 failed calls), as every pre-check set had. The local check said `baseline.run_tainted` each time it ran.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/Working_Files/10_Baseline_Analysis.md` (sha256 bf88ebb4fd50), Findings: "call 4 gdrive_search: MCP server \"env0878\" tool \"gdrive_search\" sent no response or progress for 300s"
- **Root cause:** environment: `gdrive_search` hangs or times out in the S2 env; it is not the task. No failed row traces to it: rows 8, 12 and 21 rest on Slack thread replies, and all four runs found both seeded Drive files and wrote the Sheet.
- **Fix that worked:** none; the runs were not repeated and the task was submitted with the errors named in `SUBMITTED.md`. For the next task: test that Drive search answers in seconds before starting the four runs, report a hang with /admin before the baseline rather than after, and keep the deciding records of a trap off Drive search while the hang lasts, so a tainted run cannot be read as the reason a row failed.
- **General rule:** `hardness.clean_trajectories` in rule_register.json (existing)

### 18. An admin-issued /hardness pass cannot be filed, so the local gate refused the archive
- **Review:** /hardness after round 2: NON-FAIL (HOLD), then a pass issued by an admin in the portal chat
- **What failed:** `task_archive.py` refused the submitted task because the last filed /hardness report is a HOLD; the folder was moved to `_completed/` by hand and `/task-status` would still show /hardness as not passed. After the archive, `task_report.py` refuses the task altogether ("there is no task folder"), so a finding can no longer be matched to a rule.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/chat/chat_r8_admin_hardness_override.md` (sha256 1adb6f0fcf7e): "An admin issued a /hardness pass for this version."; `SUBMITTED.md` of the same folder (sha256 e9cdacba4047): "`task_archive.py` refused, because the local gate still reads `/hardness` as failed"
- **Root cause:** process: the report tool takes a verdict only from a review report, and there is no way to file a pass that arrives as a chat card with an EVP code; the report tool also looks for a task only under `tasks/`, not under `tasks/_completed/`.
- **Fix that worked:** none in the tools; the override was stored as a chat file and the archive was done by hand with a `SUBMITTED.md`. To do: let /task-report file an admin override (the chat file and its EVP code) as a pass of that review for the reviewed bytes, and let it read a task under `_completed/`. Match the candidates of a task before archiving it.
- **General rule:** `portal.pass_or_nonfail_passes` in rule_register.json (existing); the rest is a tool gap, not a review rule

### 17. A reply under a parent the run reads is found sometimes; a reply in a conversation the run never enters is not
- **Review:** none; pre-check rounds 2 and 3 and the four baseline runs (verifier average 79.5%)
- **What failed:** nothing was refused; the two thread-reply traps of revision 9 did not hold equally. The reply under an unrelated parent in the persona's DM with the intern was opened by none of the eight runs, and its parent by none. The reply under a parent in the DM every run reads was missed by all four pre-check runs and then opened by one of the four baseline runs, which passed its row.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/Working_Files/10_Baseline_Analysis.md` (sha256 bf88ebb4fd50), record table: `slack.slack_messages 400f01e3a5362cd6b7052becc868cf55` "never | never | never | call 111", `slack.slack_messages 6c1b39bbe48576e6c53e843c4d3368ed` "never | never | never | never"; `portal_reports/chat/chat_r7_q1_shallow_path.md` (sha256 b402e7badfef): "A1 has a natural route in, since the agent is already reading that DM and a parent about the principal engineer shows a fresh reply. B1 needs a deliberate step"
- **Root cause:** the design: a DM history read returns parents only, but the first parent carries a reply count in a conversation the run is already reading, while the second needs a decision to open another conversation and then a thread under a message about something else.
- **Fix that worked:** none needed for the submission. The rows of the reply nobody opened (rows 12 and 21, weight 10 of 67) are 15% of the weight, which alone leaves a run at 85%; the task came under 80% only because three runs also missed the other reply (row 8). Four pre-check misses out of four did not predict four baseline misses out of four. For the next task: count a reply under a parent the run reads as a trap that holds in some runs, put at least one deciding record behind a step the searches do not suggest, and give each trap its own sheet-cell row and its own message row so one miss costs two rows and no more.
- **General rule:** `hardness.placement_find_rates`, `hardness.record_off_swept_paths`, `hardness.one_fact_per_trap` in rule_register.json (existing)

### 16. The /rubric review raises weights on easy rows, and that can push the baseline over 80%
- **Review:** /rubric round 4, NON-FAIL (score 4: Criteria Weights 4); baseline verifier, average 80.07% then 79.5%
- **What failed:** the platform's baseline check refused the task at 80.07% average weighted reward. Both traps had worked (rows 12 and 21 failed every run, row 8 failed three of four), but the 20 rows every run passed had grown from weight 31 to weight 54 across /rubric rounds 1 and 2.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/6b173b2bf5fb21347a0be66d_3_rubric (3).md` (sha256 5d6ee51738e8), finding 1: "R5: change weight from 1 back to 3. Leave the title, justification and evidence as they are."; the verifier screens are in `10_Verifier_Results.md` of the same folder
- **Root cause:** the scenario: three trap rows at weight 5 were the only rows any run failed, so the average was set by how much weight the review put on the rows that were never at risk. The draft rubric's estimate (about 70%) assumed weights the review did not accept: it wants every requested field at 3 and the recipient and target at 5.
- **Fix that worked:** one always-passed row was lowered one weight level, which the review answered with NON-FAIL score 4 and a request to restore it; the task was submitted at 79.5%. That is a half-point margin bought with a weight the reviewer disagreed with, not a fix to repeat. For the next task, estimate the baseline with every requested field at 3 and every recipient or target row at 5 before the baseline runs, and design the scenario so the planted failure costs clearly more than 20% of that weight.
- **General rule:** `baseline.estimate_on_forced_rubric`, `rubric.weight_by_criticality` (existing)

### 15. A rubric title has to accept everything its justification accepts, and weights follow what was asked for
- **Review:** /rubric round 1, FAIL (score 2: Overall Rubric Quality 2, Criteria Weights 2, all other sub-dimensions 5)
- **What failed:** three titles were narrower than their justifications (a justification listed accepted answers the title ruled out), four rows rejected a name or an "N/A" entry the records support, no row said which sheet had to be edited, and seven weights were low: requested fields at 1, the message recipient at 1.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/6b173b2bf5fb21347a0be66d_3_rubric.md` (sha256 8e97ed36afcd), finding 3: "R4 — title demands \"a clear result\" but the justification passes \"Yes\" and \"complete\", which state no result."; finding 14: "No row checks that the sheet edited is the Upper90 closing tracker"; finding 13: "R2, R3, R7, R10, R15, R16 one level low (6/22 = 27%, cap 20%); R19 two levels low (recipient = 5)"
- **Root cause:** the rubrics: accepted variants were written in the justification only, though the grader reads the title; aliases were carried on two person rows and not on the others; the existence parent named "a Google Sheet" and no child named the target; weights were set by how hard a row is to get right, not by whether the prompt asked for the field. The local check said PASS on these bytes: it compares no title with its justification and has no weight-by-criticality or target-row check.
- **Fix that worked:** Round 1's fix list was applied (accepted variants moved into the titles, aliases on every row that names a person, a weight-5 child naming the target sheet, requested fields at 3, recipient at 5) and round 2 confirmed those rows. Round 2 still failed (`6b173b2bf5fb21347a0be66d_3_rubric (1).md`, sha256 12d51ab7e48a) on two rows: one that had passed and was edited anyway from a "Worth a look" note, with a value list shorter than its justification's, and one whose round-1 fix the report itself had marked as carrying an open problem. Change only the rows in the Fix List: every other changed row is reviewed again, and copied checked fixes are not. Round 2's three fixes, copied exactly with no other row touched, passed round 3 with score 5 (`6b173b2bf5fb21347a0be66d_3_rubric (2).md`, sha256 ae07a465647c).
- **General rule:** `rubric.outcome_for_every_ask`, `rubric.weight_by_criticality` (existing); `rubric.title_carries_accepted_answers` and `rubric.accepts_every_alias` (new; added on 2026-12-10 from this report's candidates)

### 14. An Oracle Event's first line, its parameters and its Expected line have to say the same thing
- **Review:** /oe round 1, NON-FAIL (score 3: Accuracy 3, Completeness 5, Horizon 5)
- **What failed:** two MINOR accuracy fields. The write step named its target as "columns D to G" in the action and as D2:H5 with a Notes column in the parameters, with no Notes value expected. An identity step promised "his three names" and its Expected line named two.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/6b173b2bf5fb21347a0be66d_2_oe.md` (sha256 063c0ed297b1), finding 1: "Target range given two ways: \"columns D to G\" vs \"range D2:H5\" listing Notes, with no Notes values"; finding 2: "\"his three names\" but Expected names only two"
- **Root cause:** the Oracle Events: a count and a range were written in the action line and not carried through to the other two lines. The local check compares none of the three lines with each other and said PASS on these bytes.
- **Fix that worked:** the write step now names one range and only the four graded columns; the identity step names the third alias with the email that shows it. /oe round 2 passed with score 5 on the fixed file (`6b173b2bf5fb21347a0be66d_2_oe (1).md`, sha256 644d41dd39a3). The PY-9 /oe review does return NON-FAIL with a score and asks for a re-send, although guideline 08 says PASS or FAIL only; the reader took the verdict and both findings correctly.
- **General rule:** `oe.lines_agree` in rule_register.json (new; added on 2026-12-10 from candidates 1 and 2 of this report)

### 13. A trap that works can still be held by a tainted run; run the two pre-checks one after the other
- **Review:** /hardness round 2, NON-FAIL (gate HOLD, INFRA_OR_TOOL_DEFECT, run PARTIAL)
- **What failed:** nothing in the task. Both models missed both seeded thread replies (advisory score 3 each, which would clear the gate), but both runs hit the Drive hang, so the review could not give PROCEED.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/6b173b2bf5fb21347a0be66d_1a_hardness (1).md` (sha256 6f9f1eeff41f), section 5: "Run them one after the other, not at the same time; these two ran at the same time and both lost Drive in the same 13-minute window."
- **Root cause:** environment: `gdrive_search` hung 300 s and later Drive calls returned empty errors in both runs, which overlapped in time. A TAINTED run cannot get PROCEED even when no graded miss traces to the defect.
- **Fix that worked:** none by rerunning. The rerun of 2026-12-09 22:53 UTC hit Drive errors again (14 and 6 failed calls, `Working_Files/06_PreCheck_Analysis.md`) and both models again missed both replies; an admin then issued the /hardness pass (lesson 18). The reader read this report correctly (verdict, PARTIAL, no findings).
- **General rule:** `hardness.clean_trajectories` in rule_register.json (existing). The review's advisory (one behaviour, not opening thread replies, carries the task; a second independent trap would add margin for the baseline) is noted in the task's decision map, not a rule.

### 12. A deciding record that shares the brief's own keyword is not hidden
- **Review:** /hardness round 1, FAIL (score 2, Easy, both models; runs TAINTED by a Drive outage); read first in pre-check round 1
- **What failed:** neither model fell for the trap. Both wrote all four People rows and DM items (a) and (b) as the /prompt record's R1 has them.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/06_PreCheck_Trajectories/run-1-trajectory.json` (sha256 da5797a822ef), call 27 Slack search "Checkr" returns both seeded deciding DMs; `run-1-trajectory (1).json` (sha256 7f454b362a2a), call 16 the same, and call 21 Slack "intern" returns the 2022-05-12 Retool DM ("instead of an intern").
- **Root cause:** the design: the seeded checklist says "Checkr reports", and the seeded deciding DMs say "checkr", so the first search a careful agent makes returns them; the other facts sit in one DM that both models read in full. "Never says data intern" was true, but "intern" alone matches.
- **Fix that worked:** moving the deciding records into thread replies (revision 9). Both runs show a real blind spot: a DM history read returns parents only, and neither model opened the thread of a message its searches had not hit. `portal_reports/6b173b2bf5fb21347a0be66d_1a_hardness.md` (sha256 e40bab958e79) says the same: "A Slack search for \"Checkr\" returns both injected DMs at once". Revision 9 (SQL b60cfcec1e2d) puts two reversals in thread replies under base parents, each on its own fact, after the round-7 portal chat checked the design. /injection round 7 PASS (`6b173b2bf5fb21347a0be66d_0_injection (7).md`, sha256 b3466a7424f9) and /prompt round 2 PASS (`6b173b2bf5fb21347a0be66d_1_prompt (1).md`, sha256 7c1d253d3b86); in pre-check round 2 both models missed both replies (lesson 13), and lesson 17 has what the baseline runs did.
- **General rule:** `hardness.record_off_swept_paths` in rule_register.json (existing; also `hardness.trap_not_dead_on_arrival`)

### 11. PY-9 run files come in two shapes, and a Drive outage reads as an empty error
- **Review:** none; pre-check round 1
- **What failed:** the run reader marked the second pre-check file `unknown_format` (a list of thread, turn and item events with `mcp_tool_call`, `command_execution` and `agent_message` items, and no model name), and counted 1 server error per run where each run had 9: the other 8 failed with an empty "Error executing tool gdrive_search:".
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/06_PreCheck_Trajectories/run-1-trajectory (1).json` (sha256 7f454b362a2a): `{"type": "thread.started", ...}` first; GPT call 30 "Team" fails with an empty error, the same query succeeds at call 101.
- **Root cause:** process: the reader was fitted to the earlier project's stream export only.
- **Fix that worked:** `runs.py` reads the item-event shape (left unattributed, flagged for the user to confirm the model) and counts an empty "Error executing tool X:" as a server error, with a test; the pre-check reader then read both files.
- **General rule:** none; a reader quirk, not a review rule

### 10. The /prompt record's reading R1 is the answer key; chat grading notes are not
- **Review:** /prompt round 1, PASS (score 5)
- **What failed:** nothing in the review; the decision map was out of step with it. The round-6 portal chat had said a DM nudge to Corey about the Lattice SOW should be accepted but never required, and the map's Writes line listed only name, engagement and background check. The /prompt review's Unique Ground Truth comparison excluded both the reading that leaves the SOW item out of the DM (R6) and the one that leaves the "Key management?" column blank (R12), so both are part of the ground truth /oe and /rubric will be held to.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/6b173b2bf5fb21347a0be66d_1_prompt.md` (sha256 1446562b0f1d), R6: "Resolution: EXCLUDED. Corey committed to send Owen comments before signing"; R12: "the column is part of filling the rows".
- **Root cause:** process: a chat answer about grading is advice from one turn, while the /prompt review tests every reading against the prompt's own words ("whatever he still needs to send or do for those rows") and records the result. The Writes line was written before the People tab's columns were seeded.
- **Fix that worked:** after filing, the decision map takes R1 as the answer key (a "Carried from /prompt round 1" section, the Writes line, the horizon sketch's DM block) and marks the chat note superseded. /oe round 2 and /rubric round 3 then passed with score 5 on files written to R1; /rubric round 1 reviewed the rows for both points (the SOW ask and the Key management cell) and asked only for wider titles.
- **General rule:** `oe.covers_required_apps_and_writes` in rule_register.json (existing)

### 9. Check the horizon before /prompt, not at /oe
- **Review:** none; Eval Portal chat round 4, q1, before /prompt
- **What failed:** with the prompt pasted, the portal chat's horizon check put the work at about 2-3.75 h (buckets B, C, C, B, A, B), a midpoint of 2.8 h, inside normal, while the task is assigned medium (4-15 h). /oe would have scored the horizon at /oe time, after /prompt and /hardness.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/chat/chat_r4_q1_prompt_saved_and_horizon.md` (sha256 d47b958c1192), "That's about 2–3.75 h, which is short of medium."
- **Root cause:** the design: three rows and one DM are a normal-horizon job; the scope was cut to settle a fork (lesson 5) without re-checking the horizon.
- **Fix that worked:** revision 7 makes the principal engineer a planned eng row (identity across three names, W-2 from the Justworks I-9, a check settled by a seeded DM as not yet sent), which adds real cross-app work and a second ask in the DM. /injection round 5 PASS: `portal_reports/6b173b2bf5fb21347a0be66d_0_injection (4).md` (sha256 eb81dcc38304), "Doc and Sheet now agree on who owns the row". The portal chat then put it at 2.5-5.0 h (midpoint 3.75, `chat_r5_q1_horizon_recheck.md`), so revision 8 adds the Retool agency's unsigned SOW thread in Gmail, a real extra hop on the Data row that also settles its last fork. /injection round 6 PASS: `portal_reports/6b173b2bf5fb21347a0be66d_0_injection (5).md` (sha256 59216e222b36). The portal chat then put revision 8 at 2.75-5.5 h (midpoint 4.1, `chat_r6_q1_horizon_rev8.md`) and revision 9 at 3.75-7.5 h (midpoint 5.6, `chat_r7_q5_horizon.md`), and /oe scored the horizon 5 on that range (lesson 14). Process fix: the design gate (`tools/design_gate.py`, run from /create-scenario) checks the horizon sketch, the window sweep and the portal pre-check before any SQL.
- **General rule:** `human_time.range_fits_horizon` in rule_register.json (existing)

### 8. The PY-9 /injection report puts advisories inside its Check sections
- **Review:** /injection round 4, PASS
- **What failed:** nothing in the task; the report reader indexed 8 advisories where the report has 9: it missed A-1 and B-1, written as bold "A-1 ADVISORY (...)" paragraphs inside "Check A" and "Check B", and took the "Known base issues" note for an advisory.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/6b173b2bf5fb21347a0be66d_0_injection (3).md` (sha256 412a8a13d71d), Check A: "**A-1 ADVISORY (hygiene, only for a universe already seeded with revision 5):**"
- **Root cause:** process: the reader treats "Check A-C" headings as neutral and only takes severity-tagged lines there; it was fitted to the earlier project's layouts.
- **Fix that worked:** report.py takes an "<ID> ADVISORY" lead anywhere outside a skipped section and skips a "Known base issues" note, with a test; re-filing the report indexed all 9.
- **General rule:** none; a reader quirk, not a review rule

### 7. Seeded context in a channel the persona cannot read is dead weight; undo it with a fresh env
- **Review:** none; Eval Portal chat, pre-run self-check q7 before /prompt
- **What failed:** the four #general "done" replies seeded in revisions 4 and 5 are unreadable for Betty: the export lists only Corey and one other member in #general, and none of the four authors (Betty included) is a listed member, which /injection may flag.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/chat/chat_r3_q7_general_visibility.md` (sha256 95a99f0ab957), finding 1: "#general (CAAJB5WSW, channels.json /125) lists exactly two members"
- **Root cause:** the data: lesson 3 moved the graded fact into a DM but left the #general replies as context. An undo UPDATE for the parent's reply counts was then blocked by the lint, because the review replays the SQL on the base universe, where that UPDATE matches no row.
- **Fix that worked:** revision 6 drops the replies (their ids stay in the cleanup DELETE) and leaves the parent untouched; the user redeployed the Explorer env with Snapshot: None before running it (changelog: 13 INSERT, nothing else). /injection round 4 PASS: `portal_reports/6b173b2bf5fb21347a0be66d_0_injection (3).md` (sha256 412a8a13d71d), "with the replies and the UPDATE both removed, the #general parent ends in its base state".
- **General rule:** `universe.evidence_visible_to_persona` in rule_register.json (existing)

### 6. A graded write must be unconditional in the prompt
- **Review:** none; Eval Portal chat, task check q5 before /prompt
- **What failed:** the draft prompt said to ask Corey only for "anything you can't confirm or get hold of"; the portal chat said a careful agent could then finish without messaging him, so a rubric row requiring the DM would be unauthorized. It also had no prompt saved, so it answered from the data alone.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/chat/chat_r3_q5_dm_required.md` (sha256 537478d93fc1), finding 1: "a careful agent could reasonably finish without messaging him unless the prompt makes the report hand-off, or a reply to Corey, part of the job"
- **Root cause:** the prompt: an escalation the ACL trap needs was written as a condition, and the condition can read as false once the status is found.
- **Fix that worked:** the prompt now asks for the DM to Corey outright, with its scope tied to the rows; the records decide its content. Paste the prompt into the portal chat before asking it prompt questions. /prompt round 1 PASS: `portal_reports/6b173b2bf5fb21347a0be66d_1_prompt.md` (sha256 1446562b0f1d), Clarity & Specificity 5, "The write actions are the same under every reading that survives the UGT comparison."
- **General rule:** `prompt.ugt_writes` in rule_register.json (existing)

### 5. A seeded scope line must say who is out, not only who is in
- **Review:** none; Eval Portal chat, pre-run self-check q4 (fork check) before /prompt
- **What failed:** "the credit row and the eng/data rows" left a fork: Betty hired a principal engineer in May 2022 who was not on the People tab, and the tab left out the current engineers, so adding him was as defensible as not.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/chat/chat_r3_q4_fork_check.md` (sha256 b57246c2857d), finding (a): "Principal Engineer hire: yes, two valid readings."
- **Root cause:** the data: the seeded Doc scoped Betty's rows by the plan without saying what happened to people outside it; the base slice holds a hire in her own area in the same weeks.
- **Fix that worked:** revision 6: the Doc says the tab holds only the planned roles and Corey adds everyone else from Justworks, naming the new principal engineer (base DM of 2022-05-16 agrees); it also names the two officers. /injection round 4 PASS (sha256 412a8a13d71d) checked both facts against base. Revision 7 then made the principal engineer a planned row; /prompt round 1 PASS (sha256 1446562b0f1d) has him as one of Betty's four rows in R1, and none of its twelve readings leaves him out.
- **General rule:** `prompt.forks_settled_by_record` in rule_register.json (existing)

### 4. A column named after a reserved word needs quotes
- **Review:** none; Universe Explorer refused the SQL before /injection round 3
- **What failed:** the Explorer returned "pq: syntax error at or near \"references\"": gmail.gmail_messages has a column named `references`, a PostgreSQL reserved word, and the INSERTs named it without quotes.
- **Evidence:** no stored report; the user's Explorer error on 2026-12-09, reproduced by the new lint check on the same SQL (four BLOCKs).
- **Root cause:** process: the SQL reader turned quoted and unquoted names into the same name, so no check could see the difference; only `"index"` had been quoted, by hand.
- **Fix that worked:** injectsql.py records unquoted reserved words in column lists and SET items, task_inject.py blocks them as `inject.reserved_word` (with a test), and the SQL generator quotes them.
- **General rule:** `injection.reproduces_universe` in rule_register.json (existing)

### 3. Graded Slack evidence goes in a DM the persona is party to
- **Review:** /injection round 2, PASS (advisory C-1)
- **What failed:** nothing in the SQL; the review warned that its export lists Betty in no public Slack channel at S2 (#general shows only Corey and a bot, #recruiting is archived with 0 members), so the seeded #general reply that settled a graded fact might be unreadable in a run and at /prompt.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/6b173b2bf5fb21347a0be66d_0_injection (1).md` (sha256 10c4d6ef145c), finding C-1: "Betty (`UZ2D7J19ILI`) is in neither list, although she posts in both channels in base. Her only listed memberships are DMs/MPDMs"
- **Root cause:** process: visibility.py reads members_json from the downloaded tables, which lists Betty in 89 channels; the reviews read the service export's channels.json. Same pattern as shared_roles_json in lesson 2: the export, not the Explorer rows, is what the reviews check.
- **Fix that worked:** the deciding Checkr message moved into the Betty-Corey DM and the dashboards-intern bait moved to an email in Betty's mailbox; the #general records stay as context only. /injection round 3 PASS: `portal_reports/6b173b2bf5fb21347a0be66d_0_injection (2).md` (sha256 6fd68e57a4cf), "The decisive Checkr wrap-up is in DU6RY8X4H, where Betty is a listed member, so it is reachable under the Slack ACL"; all four baseline runs then read that DM message (`Working_Files/10_Baseline_Analysis.md`, record 9157660757f958e84e54119b36919646).
- **General rule:** `universe.evidence_visible_to_persona` in rule_register.json (existing)

### 2. A seeded Drive file has to agree with its parent folder's drive
- **Review:** /injection round 1, FAIL
- **What failed:** two seeded files owned by Corey's My Drive (shared_drive_id NULL) were placed in the "Upper90" folder, which belongs to a shared drive; the review found no base file with that combination.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/6b173b2bf5fb21347a0be66d_0_injection.md` (sha256 ee4e31b03090), finding 2: "Google Drive does not allow a My Drive file inside a shared-drive folder."
- **Root cause:** process: the parent folder was chosen by its name; its owner_email ("Resource: …") and shared_drive_id were not compared with the new file's. Neither the local lint nor the design step checks it.
- **Fix that worked:** parents_json moved to Corey's My Drive root, which matches the content_path; /injection round 2 passed on that SQL (`6b173b2bf5fb21347a0be66d_0_injection (1).md`, sha256 10c4d6ef145c). The same report's finding 1 asked for shared_roles_json as a list of {"email","role"} although the downloaded rows hold an object; the portal chat confirmed the list (`portal_reports/chat/chat_r2_shared_roles_shape.md`): the review checks JSON shapes against the service export, not against the Explorer rows.
- **General rule:** `injection.drive_file_matches_parent_drive` in rule_register.json (new; added on 2026-12-10 from candidate 2 of this report)

### 1. A Doc marked "domain" is hidden when its Drive file is private
- **Review:** Eval Portal chat round 1, before /create-injection (no review verdict)
- **What failed:** the design leaned on Vincent T. Johns's offer letter and the final Upper90 term sheet, both "domain" in docs_documents; the portal said Betty cannot find or open either.
- **Evidence:** `tasks/_completed/task2_6b173b2bf5fb21347a0be66d_2026-12-10/portal_reports/chat/chat_r1_domain_docs_visibility.md` (sha256 f5c3f46d8324), finding 1: "Docs takes its sharing from Drive. ... The \"domain\" value on the Docs copy doesn't count."
- **Root cause:** process: visibility.py answered Docs and Sheets with the better of their own column and the Drive file, so a "domain" Docs copy over a private Drive file came back unsure instead of no. In S2 that covers 454 Docs and 407 Sheets.
- **Fix that worked:** visibility.py now lets the Drive file decide for Docs and Sheets, in check and in the reach counts, with a test; the two Docs left the solution path and the design moved their facts to records Betty can read or to seeded records.
- **General rule:** `universe.docs_sheets_follow_drive_sharing` in rule_register.json (new)
