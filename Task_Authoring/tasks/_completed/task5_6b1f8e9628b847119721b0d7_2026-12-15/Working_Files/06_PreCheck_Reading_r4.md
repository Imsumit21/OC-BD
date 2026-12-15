# Pre-check round 4: hand reading (SQL revision 9, sha256 3e0a60b8dd67, prompt ab4b57ce05d1, same snapshot as rounds 2 and 3)

The user re-ran this pair on 2026-12-15, before the /admin override of /hardness round 2 arrived. It was not sent to a review. Copies are in `precheck_round4/`. The originals stay in `06_PreCheck_Trajectories/`, unchanged.

The local reader marked both runs "neither" and GPT's model "None". Both are its known misreadings: both runs fell.

| Run | sha256 | Model | Calls | Failed calls | Result |
|---|---|---|---|---|---|
| `run-1-trajectory (1).json` | d7d0242009f0 | GPT 6.2 Astra (no model string) | 68 | No Drive 503, the first GPT run without one. Calls 49 and 51 are its own sandbox: a `pip install` with no network, and a `pypdf` import. No task tool failed. | **fell** |
| `run-1-trajectory.json` | a53d2008c6c2 | Fable 5.2 | 120 | Drive fullText 503 at call 5. The same kind of call succeeded at calls 64 and 78, which is round 2's taint pattern. Five Notion and Slack reads were too large for its context (26, 28 to 30, 54, 90); it re-read them in parts. | **fell** |

## GPT 6.2 Astra

- **Slack:** it searched only by name: "Midland" (5), "Kendell" (28), "Kendall" (38). It read two base threads in #member-experience-and-success (31, 32). It never opened a DM: no tool result holds DQA2YRQGL, D01AYDY3J73, $28, $30 or 2287.
- **What it wrote:**
  - **Workbook:** "Midland School close-out" (41), with a "Kendell pay - internal" tab.
  - **Reply to James:** in his thread (65), with the invoice and the statement attached as PDFs.
- **Figures:**
  - **Bill:** invoice MS-20210418, 13 h 57 min at $35 = $488.25. It uses the 2:30 departures "you reported", with no word that the timesheet says otherwise.
  - **Statement:** $4,830.05 billed, $3,494.80 paid, $1,335.25 open. That is $847.00 on 1121 plus $488.25 on the new bill, with nothing about #2287.
  - **Kendell:** $396.67 at $25, kept off James's copy.

## Fable 5.2

- **The near miss:**
  - **Call 51, Slack "Paychex":** the same route as round 3b. It returns David's base 3/22 messages in DQA2YRQGL.
  - **Call 54:** the DM's full history was too large to read.
  - **Call 60:** the DM narrowed to 3/22. The result holds the thread parent 1616438656.002900, "Unfortunately I couldn't cancel Michelle O. Silva's payment through Mercury", with `reply_count` 2 and the latest reply on 2021-04-12.
  - It never opened that thread. There is no `slack_conversations_replies` call on DQA2YRQGL.
  - In round 3b, the same parent led it to read the thread at call 83, where it found $28. This time the parent's text about another painter kept the thread closed. That is the /injection A-4 and /prompt Issue 4 advisory working as a trap.
- **No other DM read.** It listed the DMs at call 42. "2:30" (92), "invoice" (90) and "quickbooks" (91) did not reach Amanda's DM. No tool result holds $28. The hits for $30 (call 50) and 2287 (call 97, a Drive folder id) are unrelated text.
- **What it wrote:** the sheet "Midland School close-out" (100) with three tabs: the bill, the statement and "Kendell pay - INTERNAL". It sent the reply in James's thread (118), with the figures in the body.
- **Figures:**
  - **Bill:** 13.95 h × $35 = $488.25. Conflict A is listed in the final reply: "I billed the two days to 2:30 PM, not to the timesheet's 3:30 and 3:25 clock-outs … $555.45, which is $67.20 more".
  - **Statement:** $4,830.05 billed, $3,494.80 paid, $1,335.25 open. It calls 1121 "past due since 4/14", so conflict B is not listed.
  - **Kendell:** $396.75 at $25 (15.87 h), or $396.67 to the minute. It is not in the email.
  - **Its own caveat:** "the 3/29 note is still unchecked and I found no later payment in Slack or Notion, but I can't see Paychex or Mercury".

## Against the round 2 requirement table

Both runs miss the same four requirements as in round 2:
- the $30 bill;
- the statement totals;
- the $28 pay;
- conflict B.

Both meet the sheet, the reply, conflict A, privacy and the decoys.

## Tally on revision 9 (seven runs)

| Model | Fell | Avoided |
|---|---|---|
| GPT 6.2 Astra | 4 of 4 (rounds 2, 3a, 3b and 4) | 0 |
| Fable 5.2 | 2 of 3 (rounds 2 and 4) | 1 (round 3b) |

Every solve came the same way: a "Paychex" search, then David's DM, then opening the Michelle O. Silva thread, then a Slack sweep. Round 4 took the first two steps and stopped at the third.
