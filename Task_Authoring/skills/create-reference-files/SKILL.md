---
name: create-reference-files
description: "Handle a PY-9 task's optional reference files. Skipped by default: the flow goes from /create-injection straight to /create-prompt-writing, so run /create-reference-files <label> only when the scenario genuinely calls for an attachment. Says where the files go, what must be true of them, and where else they have to be attached."
---

# /create-reference-files <label>

An optional step between `/create-injection` and `/create-prompt-writing` in
`Task_Authoring/Guide/How_To_Author_A_Task.md`. There is no tool behind it.

## Steps

1. **Ask whether the task needs one.** Guideline 02 section 1.4: upload attachments only when the
   scenario genuinely calls for them. A task with none skips this step; say so and stop.
2. **The files go in `tasks/<label>/02_Reference_Files/`**, the same files the user uploads in the
   task builder.
3. **Check each file against the slice** with the user: every fact and date in it holds at the
   slice clock (`Working_Files/00_Task_Context.json`), names and addresses are the slice's own
   (look them up with the local search), and nothing in it states the answer or names the trap.
   PY-9's guidelines say only when a file is allowed and where it is attached; these three checks
   are the earlier project's practice, kept because a wrong date in an attachment fails a review
   the same way a wrong date in a seeded row does.
4. **Remind the user** that the same files must be attached in the Eval Portal for `/prompt` and
   `/oe` (`python3 -I Task_Authoring/tools/register.py show prompt.reference_files_attached`).

## Rules

- **No deciding fact sits only inside a Slack attachment body**: Slack file bytes are not served
  to the agent (`register.py show universe.slack_file_bytes`). The same caution applies to any
  seeded attachment: verify in the Explorer that it loads before a task depends on it.
- The local download holds no raw file bytes (`_files` is not exported): an existing Drive file
  or attachment is known here by its extracted text only.

## What it writes

Nothing.
