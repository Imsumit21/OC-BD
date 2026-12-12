---
name: create-oe-writing
description: "Prepare for, draft and check a PY-9 task's Oracle Events. Default (/create-oe-writing <label>): a verified fact ledger for every decision-map record (where it is, who wrote it, when, whether the persona can read it, its exact text). 'draft' (/create-oe-writing <label> draft): writes 08_Oracle_Events.md openly from the ledger and the decision map, with no disguise (owner rule O02). With 'check' (/create-oe-writing <label> check): a lint of 08_Oracle_Events.md that mirrors /oe (the task builder's exact line formats, required apps, non-actions, hedges, hidden tools, cited ids, the error or async step)."
---

# /create-oe-writing <label> [check]

Step 6 of `Task_Authoring/Guide/How_To_Author_A_Task.md`, done while the four baseline runs
execute. **`08_Oracle_Events.md` is typed by the user, or drafted openly by the `draft` form**
(owner rule O02). The task builder still blocks pasting into the Oracle Events field, so a draft
is retyped there by the contributor. This skill supplies verified facts, drafts on request, and
checks what was written. The time buckets are `/create-humantime`.

| You type | What happens |
|---|---|
| `/create-oe-writing <label>` | The fact ledger: `Working_Files/08_Fact_Ledger.md` |
| `/create-oe-writing <label> draft` | Writes `08_Oracle_Events.md` from the ledger and the decision map. Disclosed and undisguised (O02); the builder's paste block still means the contributor retypes it there |
| `/create-oe-writing <label> check` | The check of `08_Oracle_Events.md`: `Working_Files/08_OE_Check.md` |

## Steps

1. **Before the user types** (default), write the fact ledger:

   ```sh
   python3 -I Task_Authoring/tools/oe_check.py <label> --ledger
   ```

   `Working_Files/08_Fact_Ledger.md` holds, for each record under `## Records` in the decision map:
   where it is, who wrote it and when, whether the persona can read it, and its exact text, read
   from the slice database or from the injection SQL. Nothing in it is recalled, and it holds no
   Oracle Event text. Under a base record it also says which known data issue the record brings
   (`Known data issue Q6: this record is posted under the CEO's Slack user id …`), and it ends
   with `## Known data issues`: the contradictions the design touches and the decision map's line
   for each.
2. **To draft it** (`draft`), write `08_Oracle_Events.md` from the ledger and the decision map: one
   OE per step in the builder's exact format, every `Expected:` value copied from the ledger, no
   non-actions, no final-response text, no em dashes. No `Expected:` line states one value over a
   base contradiction unless the decision map settles it; where the map says `lists the
   contradiction`, the expected finding is both sides with their records. No step rests on a
   Notion stamp, a Slack file's bytes, an unchecked commit or diff, a value behind a
   `<REDACTED_…>` marker, or the time of the agent's own write. Say that it is drafted. Then run
   `check` on it and go through the findings.
3. **After the file is written** (`check`), check it:

   ```sh
   python3 -I Task_Authoring/tools/oe_check.py <label>
   ```

4. **Go through the findings with the user**, quoting the line and naming the rule. The user
   retypes, or the draft is fixed in the `draft` form. The exact form the task builder parses is:

   ```text
   OE <n> <what the step does and where>
   Expected: <exact values>
   Time: Bucket <A–F>[, grouped with OE <a>-<b>]
   ```

5. **Then review what a program cannot see**: is the path complete from the prompt to every
   required write; is each `Expected:` value the value in the ledger; would a careful agent follow
   it without the trap being named. Verify each cited value against the ledger or the slice.
   Report discrepancies with the record id; a drafted file is fixed in the `draft` form.
6. Run `/create-humantime <label>` for the buckets and the two totals, then `/oe` in the portal,
   and `/task-report` for its report.
7. **Certify and attest** once the check passes and before the portal round:
   `python3 -I Task_Authoring/tools/stage_gate.py <label> oe --paste`, then
   `stage_evidence.py <label> oe make` and `stage_evidence.py <label> oe role-review --reviewer "<who reviewed it>"`.

## Rules

- **Draft openly or not at all.** The `draft` form composes Oracle Events and Expected lines from
  the ledger and says it is drafted. Never disguise the output. Every cited value still has to be
  the ledger's.
- **The builder blocks pasting.** A drafted file is retyped into the Oracle Events field by the
  contributor; the check runs on the same text.
- **No em dashes.** The owner's own rule (`register.py show qc.no_em_dash`): no `—` anywhere in `08_Oracle_Events.md`. The check blocks on
  one and quotes the words around it; the user retypes the line. The en dash is not an em dash.
- No non-actions ("does not give up") and no final-response text: those are graded in the rubric.
- **The careful path of the trap plan** (owner rule O05, the hardness guide). The ledger carries
  the decision map's trap plan. The Oracle Events follow its careful path to the deciding record
  where the plan places it, and an Expected line states the right answer; the check warns when no
  Expected line names it. The careless answer never appears as an expected value.
- **Known data issues block** (owner rule O04). A step that touches a base contradiction, a
  Notion time or order, a Slack attachment, a commit or diff, or a redacted value blocks until
  the decision map has its line under `## Known data issues`; `anthonyntran` and the CEO address
  of another slice block outright. A message under the CEO's Slack user id (S1 to S4) is
  attributed only as the decision map's Q6 line says. Never reword a step to dodge the search
  terms.
- On an Error Recovery or Async Tool Calls task the retry, fallback or wait-and-resume path is an
  Oracle Event of its own.
- An edit to the Oracle Events after `/oe` passed reopens `/oe`. `/rubric` is run again only if
  the rubric changed too (guideline 11 section 6).

## What it writes

`Working_Files/08_Fact_Ledger.md`, `Working_Files/08_OE_Check.md`, `Working_Files/checks/oe.json`
and a history line; the `draft` form also writes `08_Oracle_Events.md`.
