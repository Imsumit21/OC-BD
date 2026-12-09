---
name: create-prompt-writing
description: "Prepare for and check a PY-9 task's hand-written prompt. Default (/create-prompt-writing <label>): a brief of what the assignment demands and what must not appear, written before the user writes 04_Prompt.txt. With 'check' (/create-prompt-writing <label> check): a lint of what the user wrote (tool names, evaluation words, Markdown, relative dates, a weekday that contradicts its date, internal ids, the AI-text signals, spec-sheet and answer-key wording) and a review against the decision map. There is no 'draft' in PY-9: it never writes or rewords the prompt."
---

# /create-prompt-writing <label> [check]

Step 3 of `Task_Authoring/Guide/How_To_Author_A_Task.md`. **`04_Prompt.txt` is written by the
user, by hand.** This skill prepares and checks; it never drafts, rewrites, polishes or offers
alternative wording, not even one sentence.

| You type | What happens |
|---|---|
| `/create-prompt-writing <label>` | The brief: `Working_Files/04_Prompt_Brief.md` |
| `/create-prompt-writing <label> check` | The check of `04_Prompt.txt`: `Working_Files/04_Prompt_Check.md` |
| `/create-prompt-writing <label> draft` | Refused. The earlier project allowed a model draft; PY-9 forbids it and screens every prompt for AI text. Say so and offer the brief |

## Steps

1. **Before the user writes** (default), print the brief:

   ```sh
   python3 -I Task_Authoring/tools/prompt_check.py <label> --brief
   ```

   `Working_Files/04_Prompt_Brief.md` lists the assignment the prompt must fit, the persona's
   "today", the decision-map lines the ask must settle, and the register's /prompt rules. It holds
   no prompt text.
2. **After the user has written `04_Prompt.txt`** (`check`), check it:

   ```sh
   python3 -I Task_Authoring/tools/prompt_check.py <label>
   ```

3. **Go through the findings with the user.** For each: quote the words it objects to, name the
   rule and where it comes from, and say why it matters. The user rewords. Run the check again.
4. **Then review what a program cannot see**, by reading the prompt against the decision map: does
   the ask have exactly one defensible answer; does it name the trap or the method; could a
   colleague have typed it; is every stated fact true in the slice (check each with the local
   search and `visibility.py`). Report what you find as observations with evidence, never as
   replacement text.
5. Remind the user of the four self-check questions of guideline 04 section 4 for the Eval Portal
   chat, then `/injection` and `/prompt` in the portal and `/task-report` for each report.

## Rules

- **Never write prompt text.** If asked to "just fix it", say what is wrong and why, and that
  PY-9 screens prompts for AI text and requires them to be the contributor's own words.
- **No em dashes.** The owner's own rule (`register.py show qc.no_em_dash`): no `—` anywhere in `04_Prompt.txt`. The check blocks on
  one and quotes the words around it; the user rewords. The en dash is not an em dash.
- The check's PASS means only that these mechanical checks found nothing. Say so.
- Every finding is a warning until `tools/backtest.py` has shown that check agrees with stored
  portal reports. A warning is still a reason to look.
- A `/prompt` FAIL is fixed at its root, usually in the data (`/create-injection`), not by bolting
  a rule onto the prompt (guideline 02 section 2.2).
- An edit to the prompt after `/prompt` passed reopens `/prompt`, `/hardness`, `/oe` and `/rubric`.

## What it writes

`Working_Files/04_Prompt_Brief.md`, `Working_Files/04_Prompt_Check.md`,
`Working_Files/checks/prompt.json` and a history line. Never `04_Prompt.txt`.
