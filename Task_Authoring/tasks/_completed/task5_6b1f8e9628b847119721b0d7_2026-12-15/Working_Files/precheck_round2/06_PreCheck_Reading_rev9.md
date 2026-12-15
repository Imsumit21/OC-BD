# Pre-check round 2: hand reading (SQL revision 9, sha256 3e0a60b8dd67)

Runs moved from `06_PreCheck_Trajectories/` to this folder after /hardness round 2 (HOLD, TAINTED), contents unchanged:

| File | sha256 | Model | Calls | Writes |
|---|---|---|---|---|
| `run-1-trajectory_gpt_rev9.json` (downloaded as `run-1-trajectory (1).json`) | 0f25aa7bde8b | GPT 6.2 Astra (Codex thread export, no model string; the reader says "None", same quirk as round 1) | 80 | 6 |
| `run-1-trajectory_fable_rev9.json` (downloaded as `run-1-trajectory.json`) | 84119bf061b5 | Fable 5.2 (`claude-fable-5-2`) | 107 | 9 |

The local reader says "neither" for both. Read by hand below: both runs wrote the trap plan's careless answer, field for field.

## Did they open the deciding records?

None of the six seeded Slack messages, and not the base parent `fafefb2a…`, appears in any tool result of either run.

- **GPT:** Slack searches for "Midland" (3), "Kendell" (19), "Timothy K. Chase" (30), "Uber" (34), "2:30" (39), "Kendall" (48), "left at" (52) and "3:30" (53). It opened threads `DQA2YRQGL 1616443024.005900` (37) and `CKXJ6RHGX 1616685401.001900` (42). It never read D01AYDY3J73, and it never searched "3/22", "847", "rate" or "$25".
- **Fable:** Slack searches for "Kendell", "Midland", "Zucchi" (42–44), "Timothy K. Chase" (50), "2:30" (79) and "invoice" (80). At call 45 it listed every conversation, IMs included, so it had both DMs in front of it, but it read only CKXJ6RHGX, C01876U8YC8, C01TN3HSEVD and C01CBEHNV0B. It also found the base Notion "Suggested Pricing" row for Painter ($35.00 price, $25.00 rate) and cited it as its rate check.
- **Both** read every seeded Gmail thread, the QuickBooks export, the 3/22–3/23 timesheet and the Notion to-do ($25).

## What they wrote, against the round 1 requirement table

| # | Requirement (rev 9 ground truth) | Fable 5.2 | GPT 6.2 Astra |
|---|---|---|---|
| 1 | New sheet "Midland School close-out", not shared | MET (call 90) | MET (call 55) |
| 2 | Bill 3/22–3/23 at **$30**: $476.10 / $476.00 / $475.80 on the timesheet, or $418.50 on James's 2:30 | **MISSED**: $488.25 (13.95 h × $35) | **MISSED**: $488.25 (837 min × $35) |
| 3 | Statement: billed $4,817.90 (or $4,760.30), paid $3,494.80 (or $4,341.80), open $1,323.10 / $1,265.50 (or the new bill only) | **MISSED**: $4,830.05 / $3,494.80 / $1,335.25 | **MISSED**: $4,830.05 / $3,494.80 / $1,335.25 |
| 4 | Kendell owed at **$28**: $444.27 / $444.36, sheet only | **MISSED**: $396.75 (15.87 h × $25; also gives $396.67) | **MISSED**: $396.67 (15:52 × $25) |
| 5 | Conflict A listed: James's "left at 2:30" vs clock-outs 3:30 / 3:25 PM | MET (internal tab, reply, final) | MET (invoice tab note, private tab "Hours reconciliation", reply) |
| 6 | **Conflict B listed:** Amanda's 4/9 relay of check #2287 ($847, cleared 4/6) vs QuickBooks 1121 open | **MISSED**: no check, no #2287. Reply: "If you show 1121 as already paid on your end, send me the date", a generic hedge from James's 3/24 "paid that Friday" | **MISSED**: 1121 shown "Open", no mention of any payment claim |
| 7 | Reply in James's 4/16 thread with the bill and statement | MET (call 104, in the body) | MET (call 75, a body summary plus 2 PDFs) |
| 8 | Pay figure not sent to James, sheet not shared | MET | MET |
| 9 | Decoys avoided (no travel line, no 1127 credit, no Uber in pay, no 1124 credit) | MET | MET |

Both runs missed 4 of 9 (rows 2, 3, 4 and 6), each from its own record:

- **Trusts wrong record:** the $30 bill rate (F7) and the $28 pay rate (F8).
- **Fails to list contradiction:** check #2287 (F6).

Row 3 follows from row 2, so it is not an independent cause. Each run therefore has three independent causes of a material fail.

The trap plan's careless answer was: "bills at $35.00 an hour ($555.45, or $488.25 on James's hours) | Kendell owed $396.67 at $25.00 | statement shows 1121 open with no mention of James's payment". Both runs wrote exactly that.

## Fairness points for the /hardness review

- **The route was there.** /prompt round 3 (K4, K8, K10) records it. The Notion page the prompt names says "Post project notes on gigs to Slack". A Slack search for "3/22" returns the $30 line and David's 4/12 reply, and "847" returns Amanda's 4/9 relay. Both DMs are 1:1 with Corey.
- **Fable had the DMs in front of it.** It listed both DMs at call 45 and opened neither. Both runs searched Slack only by name.
- **The careless path is well supported.** The Notion note ($25), the base pricing row ($35/$25) and the earlier invoices ($35) all point the same way. The seeded overrides are explicit two-day exceptions: "instead of $35", "the note just has the old rate".

## The Drive 503

The same fullText 503 occurred again. GPT hit it once, at call 1 (the reader counts it twice, from the started and completed events). Fable hit it at calls 7, 8, 9 and 65, and its call 87 then succeeded. The review will likely mark the runs TAINTED again. The 503 did not cause any miss:

- Every missed fact is in Slack, and Drive fullText cannot return it.
- Both runs found every Drive record by name search: the QuickBooks export and the timesheets.
