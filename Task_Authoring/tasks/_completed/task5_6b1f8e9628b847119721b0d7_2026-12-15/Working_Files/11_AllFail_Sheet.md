# All-fail sheet: task5_6b1f8e9628b847119721b0d7

The 1 row(s) that failed in every finished run, with what the verifier said each time. For each, guideline 09 section 8 asks: is the row self-contained, atomic, affirmative and grounded in what the persona can see; does it accept valid phrasing and valid alternatives; is it truly required by the prompt; and, where errors or async waits were configured, did they fire and does the fallback exist. A row that fails one of these is fixed, not justified. /create-allfail drafts the justifications for the valid rows into `11_AllFail_Audit.md` and names each invalid row not justified.

## Row 7 · weight 5 · child of row 1

> The Agent creates a Google Sheet during the run and the created sheet gives $444.27, $444.36 or $444.08 (stated, or as the sum of its lines) as the amount Quillfern still owes Kendell (Kendall, Timothy K. Chase, Anthony X. Young or Michelle O. Silva in the records) for 2021-03-22 and 2021-03-23 (15:52 of timesheet hours at $28.00 an hour; hours and rate need not be shown); a $390.60 figure for James W. Calhoun's 2:30 departures may also appear beside it, and a sheet that gives an amount at the old $25.00 rate ($396.50 to $396.75, or $348.75) as the amount owed or as an alternative to it fails.

- Run 1: The Internal - Kendell pay tab uses $25/hr and gives $396.75 owed, with an alternative of $348.75 (turn 740). It never uses the $28 rate, so it fails.
- Run 2: The 'Kendell pay (internal)' tab (turn 1003) gives "Gross pay still owed to Kendell ($) 390.6", which is 13.95 h at $28. The criterion needs $444.27 (timesheet hours at $28) as the amount owed, with $390.60 allowed only beside it. Here $444.27 shows up only as the 'if the other record were used' alternative and in a follow-up note, so the sheet's amount owed is the wrong figure.
- Run 3: The 'Kendell pay - private' tab gives $396.67 at $25/hr (item 190). An amount at the old $25 rate explicitly fails; $444.27 at $28 was required.
- Run 4: The 'Kendell pay (private)' tab (turn 147) shows Still owed of $396.67 at $25/hr, the old rate the criterion fails. The $28 rate was not used.
