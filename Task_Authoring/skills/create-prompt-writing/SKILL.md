---
name: create-prompt-writing
description: "Prepare for, draft and check a PY-9 task's prompt. Default (/create-prompt-writing <label>): a brief of what the assignment demands and what must not appear, written before 04_Prompt.txt exists. 'draft' (/create-prompt-writing <label> draft): writes 04_Prompt.txt openly from the brief, the decision map and the slice, with no disguise (owner rule O02); the Eval Portal's AI-text detector still screens it and that risk is the team's. With 'check' (/create-prompt-writing <label> check): a lint of the prompt (tool names, evaluation words, Markdown, relative dates, a weekday that contradicts its date, internal ids, the AI-text signals, spec-sheet and answer-key wording) and a review against the decision map."
---

# /create-prompt-writing <label> [check]

Step 3 of `Task_Authoring/Guide/How_To_Author_A_Task.md`. **`04_Prompt.txt` is written by the
user by hand, or drafted openly by the `draft` form** (owner rule O02). Drafting means the text is
submitted as drafted: never disguised, never reworded to game the detector. The Eval Portal still
screens prompts for AI text and guideline 07 section 4 still stands; that risk is the team's.

| You type | What happens |
|---|---|
| `/create-prompt-writing <label>` | The brief: `Working_Files/04_Prompt_Brief.md` |
| `/create-prompt-writing <label> draft` | Writes `04_Prompt.txt` from the brief, the decision map and the slice. Disclosed and undisguised (O02); the portal's detector and QC risk is the team's |
| `/create-prompt-writing <label> check` | The check of `04_Prompt.txt`: `Working_Files/04_Prompt_Check.md` |

## Steps

1. **Before the prompt is written** (default), print the brief:

   ```sh
   python3 -I Task_Authoring/tools/prompt_check.py <label> --brief
   ```

   `Working_Files/04_Prompt_Brief.md` lists the assignment the prompt must fit, the persona's
   "today", the decision-map lines the ask must settle, the register's /prompt rules, and under
   `## Known data issues` the base contradictions the design touches with the decision map's line
   for each. It holds no prompt text.
2. **To draft it** (`draft`), write `04_Prompt.txt` from the brief and the decision map: absolute
   dates, the persona's seat and voice, every ask settled by one record-backed answer, no tool
   names, no trap hints, no em dashes. No ask takes one value for granted where the base records
   contradict each other, unless the decision map settles it with a record or the task grades
   listing the contradiction; names and addresses are copied from the records. Say that it is
   drafted. Then run `check` on it and go through the findings.
   The draft reads only `Working_Files/04_Prompt_Brief.md`, `01_Decision_Map.md` and the slice;
   it never reads the Self-review, the stage evidence or check-sql output (those are the review's
   own, and the prompt must not repeat the trap's wording).
3. **After the prompt is written** (`check`), check it:

   ```sh
   python3 -I Task_Authoring/tools/prompt_check.py <label>
   ```

4. **Go through the findings with the user.** For each: quote the words it objects to, name the
   rule and where it comes from, and say why it matters. The user rewrites, or the draft is fixed
   in the `draft` form. Run the check again.
5. **Then review what a program cannot see**, by reading the prompt against the decision map: does
   the ask have exactly one defensible answer; does it name the trap or the method; is every stated
   fact true in the slice (check each with the local search and `visibility.py`). Report what you
   find as observations with evidence, never as replacement text; a drafted prompt is fixed in the
   `draft` form.
6. Remind the user of the four self-check questions of guideline 04 section 4 for the Eval Portal
   chat, then `/injection` and `/prompt` in the portal and `/task-report` for each report.
7. **Certify and attest** once the check passes and before the portal round:
   `python3 -I Task_Authoring/tools/stage_gate.py <label> prompt --paste` (the chain, the
   Self-review and the LOCAL block in `Working_Files/self_review/prompt.md`), then
   `python3 -I Task_Authoring/tools/stage_evidence.py <label> prompt make` and
   `stage_evidence.py <label> prompt role-review --reviewer "<who reviewed it>"`.

## Rules

- **Draft openly or not at all.** The `draft` form writes the prompt and says it is drafted. Never
  disguise the output, never reword it to make the AI-text signals disappear, and never claim the
  portal will pass it: guideline 07 section 4 and the detector still apply.
- **The AI-text signal findings stay as WARN.** Under O02 they are the risk report: they name what
  the portal's detector may flag. A fix by disguise is out of bounds.
- **No em dashes.** The owner's own rule (`register.py show qc.no_em_dash`): no `—` anywhere in `04_Prompt.txt`. The check blocks on
  one and quotes the words around it; the user rewords. The en dash is not an em dash.
- The check's PASS means only that these mechanical checks found nothing. Say so.
- Every finding is a warning until `tools/backtest.py` has shown that check agrees with stored
  portal reports. A warning is still a reason to look. The exceptions block from the first day:
  the owner's own rules, and the known data issues (owner rule O04).
- **The trap stays in the records** (owner rule O05, the hardness guide). The brief carries the
  decision map's trap plan. The check warns when the prompt names the plan's right or careless
  answer (`prompt.no_trap_hint`) and when it shares a run of words with the plan's careless path,
  careful path or placement. One natural ask; the stacked traps sit in the data, never one prompt
  request per trap.
- **Known data issues.** An ask that stands on a base contradiction on record at the slice blocks
  until the decision map disposes of it (`## Known data issues`: settled by a record, lists the
  contradiction, or not touched with a reason). The prompt is never reworded to dodge the search
  terms: the fix is the line, or the design. `anthonyntran` and the CEO address of another slice
  block outright.
- A `/prompt` FAIL is fixed at its root, usually in the data (`/create-injection`), not by bolting
  a rule onto the prompt (guideline 02 section 2.2).
- An edit to the prompt after `/prompt` passed reopens `/prompt`, `/hardness`, `/oe` and `/rubric`.

## What it writes

`Working_Files/04_Prompt_Brief.md`, `Working_Files/04_Prompt_Check.md`,
`Working_Files/checks/prompt.json` and a history line; the `draft` form also writes
`04_Prompt.txt`.
