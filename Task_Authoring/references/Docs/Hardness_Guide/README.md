# The hardness guide

The owner's hardness guide (owner rule O05, `../Owner_Rules/OWNER_RULES.md`) arrived on 2026-12-10 as ten screenshots in
`Hardness-guide/` at the workspace root. It is guideline 04, "Building a Task That Passes & Failure Modes Guide", word for
word, so this folder holds no copy of it: the pipeline reads `../text/04_building_a_task_and_failure_modes.txt`, through
`tools/hardness.py`, on every run.

## How the screenshots were compared (2026-12-11)

Each screenshot was read and set against the guideline text. Nothing in them is missing from the text, and nothing differs
in substance; the only differences are layout (the PDF's page numbers and a space the PDF puts in "SENT -only").

| Screenshot | sha256 (first 12) | Guideline 04, `../text/04_building_a_task_and_failure_modes.txt` |
|---|---|---|
| 2026-12-10 at 11.54.13 PM | ab371b0d441d | Opening paragraph; 1 · The Core Rule & Decision Map; 2 · the nine failure modes, start of A |
| 2026-12-10 at 11.55.02 PM | 79d01a06460e | A. Incomplete search patterns; B. Trusts wrong record, first patterns |
| 2026-12-10 at 11.55.14 PM | b76f66894e3b | B. rest; C. Fails to list contradiction; D. Mis-scopes task, first pattern |
| 2026-12-10 at 11.55.27 PM | 35da694fcf8e | D. rest; E. Analysis error; F. Bad rule application, heading |
| 2026-12-10 at 11.55.48 PM | 1eebf6a8bc71 | F. patterns and grading; G. Deliverable conflicts evidence; H. Misrepresentation, start |
| 2026-12-10 at 11.56.02 PM | c425c837be4f | H. rest; I. Leaves bad info; 2b · stacks, part 1 (one natural ask) |
| 2026-12-10 at 11.56.21 PM | 030265d82886 | 2b · part 2 (upstream cascade, masking); part 3 (the ten stacks) |
| 2026-12-10 at 11.56.31 PM | c7141c59add2 | 3 · What Makes a Task Truly Hard; 4 · Four Pre-Run Self-Checks, rows 1-2 |
| 2026-12-10 at 11.56.44 PM | 1046ada7ee7a | 4 · rows 3-4; 5 · Reading a FAIL Report; the re-run table; 6 · checklist, start |
| 2026-12-10 at 11.56.51 PM | b76b1749add4 | 6 · One-Page Quick Checklist, rest |

## What the pipeline takes from it

`python3 -I Task_Authoring/tools/hardness.py --validate` reads it and says what it found: the nine sub-types with their
named patterns (47 in all), each sub-type's grading rule, the ten suggested stacks, section 3's five "do these" and four
"avoid these", and section 4's four self-checks. If the guideline text changes its layout, that command and every stage
that uses it stop with a reference problem rather than read something else.

If a later copy of the guide differs from guideline 04, write the difference here with the date and the screenshot, and
change `tools/hardness.py` to read it; do not type the guide into a second file.
