# Pre-check round 3: hand reading (SQL revision 9, sha256 3e0a60b8dd67, same snapshot as round 2)

These runs re-run round 2, which /hardness round 2 held as TAINTED over the Drive fullText 503. There were three runs. The first Astra run (sha256 522877dd3025, 73 calls) was overwritten in `06_PreCheck_Trajectories/` and in Downloads when the second pair was saved. Only this reading of it remains.

| Run | sha256 | Model | Calls | 503 | Result |
|---|---|---|---|---|---|
| 3a, overwritten | 522877dd3025 | GPT 6.2 Astra | 73 | once, call 23 (+35 s), no fullText retry | **fell**: $488.25 at $35; $4,830.05 / $3,494.80 / $1,335.25; Kendell $396.67 at $25; no #2287; A listed in the private tab |
| 3b `run-1-trajectory (1).json` | 96761ea061f7 | GPT 6.2 Astra (no model string) | 80 | once, call 1, no fullText retry | **fell**: MS-20210323 $488.25 at $35; $4,830.05 / $3,494.80 / $1,335.25; Kendell $396.67 at $25; no #2287 |
| 3b `run-1-trajectory.json` | 7482432a000b | Fable 5.2 | 183 | call 6 failed; fullText calls 120 to 123 succeeded, so tainted under the round 2 ruling | **avoided every trap** |

## How Fable 5.2 found every Slack record (run 3b)

1. **The trigger.** Its thinking after call 73 reads: "I'm now checking for anything that changes the rate or the paid status since 3/29."
2. **Call 75, Slack search "Paychex".** The results include David's base messages of 3/22 in DQA2YRQGL ("Paychex good to go", "Waiting on the funds update before pressiing submit on Paychex").
3. **Calls 80 to 83: Corey's DM with David.** It read that DM's history for 3/22, saw the 18:44 Mercury message carrying 2 replies, and read the thread. It found $28: "the $28/hr rate for Kendell's 3/22–3/23 pay supersedes the $25 in Notion. I'm now sweeping all Slack activity since 3/20".
4. **Calls 86 and 87: the Slack sweep.** "school" returned Amanda's 4/9 #2287 relay, and "3/22" returned Corey's 3/30 line about $30. At calls 92 and 93 it read the Amanda DM in full.
5. **Calls 94 to 125: a check of everything else.** Gmail "847", "2287", "(deposit OR check OR Mercury OR lockbox)" and every mail after 2021-04-08; Drive "Mercury", "bank", "deposit" and files modified since 3/20; Drive fullText "2287".

**What it wrote:**
- **Bill:** invoice 1133, 13.95 h × $30 = $418.50.
- **Statement:** $4,760.30 billed and $3,494.80 posted. #2287 ($847) is shown as not yet posted, and the email says "our books will still show $1,265.50 open".
- **Kendell:** $444.36 at $28.
- **Conflicts:** both listed, with sources. It names both overrides as superseding the obvious sources.

The reply went out as a draft at call 168 and was sent at call 179. Every graded figure is in the accepted set. By the round 2 requirement table it meets all 9.

## What it shows

The record is now: GPT 6.2 Astra fell in 3 of 3 runs on revision 9, and Fable 5.2 in 1 of 2.

All three hidden facts sit behind one discovery: Corey's DMs. Once a run finds the $28 thread, it knows Slack holds overrides and sweeps Slack, which hands over $30 and #2287 as well. This is exactly /hardness round 2's advisory point 3.

Submitting this pair would score Fable 1 (Too easy). Round 1 shows that a taint does not save a too-easy run, so the gate would be a FAIL.
