# Owner rules

Rules the task owner set for this workspace that no PY-9 document states. Each has the owner's own
words, the date, and what the checks do with it. They sit in `learnings/rule_register.json` with
`origin: owner`.

An owner rule is not a prediction about the Eval Portal. It is enforced because the owner asked
for it, so its checks block from the first day, are left out of the "expects /review …" prediction,
and are not counted in the backtest against portal verdicts. To switch one off:
`python3 -I Task_Authoring/tools/backtest.py demote <check id> --because "<reason>"`.

### O01 · writing · No em dashes

Said on 2026-12-09:

> i want you to check that there should not be any emdashes in prompt oe rubrics or any other writing fields

- Rule: no em dash (`—`, U+2014) appears in any text submitted with a task.
- Where it is checked: `04_Prompt.txt`, `08_Oracle_Events.md`, `05_Human_Time.md`, every title,
  justification and evidence note in `09_Rubrics.json`, `11_AllFail_Audit.md`, and every text value
  the injection SQL writes (a seeded message or mail is writing too).
- Also caught: the horizontal bar (`―`, U+2015), which looks the same, and the spelled-out forms
  `&mdash;` and `—` in a rubric export.
- Not covered: the en dash (`–`, U+2013). The human-time format itself uses it (`OE 3–6 → Bucket B`),
  and so do ranges such as `4–15 h`.
- Not covered: text the task did not write. A base record that already holds an em dash is the
  universe's own; an SQL value is flagged only where the SQL adds or changes it. The pipeline's own
  pages in `Working_Files/` are not submitted.
- Background: no PY-9 guideline or review skill mentions em dashes. In the earlier project one
  `/prompt` report rejected an em-dash finding, so the portal has not been seen to fail a task for
  one. The rule stands because an em dash is widely read as a mark of model-written text, and the
  prompt is screened for exactly that.

### O02 · writing · Disclosed AI drafting permitted

Said on 2026-12-09:

> project team agrees on this to increase throughput

- Rule: `04_Prompt.txt`, `08_Oracle_Events.md`, `09_Rubrics.json` and `05_Human_Time.md` may be
  drafted by the pipeline in this workspace, openly and with the drafting disclosed. No disguise
  and no detector evasion: the text is submitted as drafted, and the Eval Portal sees it for what
  it is.
- What stays in force: every PY-9 rule the portal enforces. Guideline 07 section 4 and guideline
  12 still stand on the portal side: an AI-generated prompt, Oracle Events or rubric scores 1
  (Full Redo / Reject), and an AI-text detector screens every prompt. O02 is a workspace policy,
  not a prediction about the portal; the team accepts that risk.
- What the checks do with it: the AI-text signal checks (for example `prompt.cluster`) stay on and
  fire as WARN. Under O02 a WARN of that kind is the risk report, not a defect to fix by
  rewording: it names the signals the portal's detector may see. Fixing one by disguise is out of
  bounds.
- Not covered: the rest of O01. The no-em-dash rule still blocks, drafted or hand-written.
- Not covered: the task builder's mechanics. The Oracle Events field still blocks pasting and the
  Criteria Builder still expects typed rows, so a drafted file is retyped there by the
  contributor.
