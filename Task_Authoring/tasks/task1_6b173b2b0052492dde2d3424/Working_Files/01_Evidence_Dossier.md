# Evidence dossier: task1_6b173b2b0052492dde2d3424

Written by `/create-scenario` on 2026-12-09T08:21:23Z. It is rewritten on every run; keep your own notes elsewhere.
Slice **S1**, clock **2021-04-18T01:55:00Z** (Sunday). Only this slice's data was read.

## 1. The assignment

- Persona: David A. Black, Director, community & marketplace ops, `david.a.black@quillfern.com`
- Storyline: S1-38 — Four-KPI test scoreboard for staffing and marketplace, Mar 17-Apr 16 2021: targets, revisions and 5/5 vs 2/5
- Competency: Leadership · Task type: Analysis and synthesis
- Horizon: medium (4–15 h by hand)
- Characteristic: Ambiguity
- Planted failure mode: Analysis — Analysis error
- Required apps: Gmail (scoped), Slack (scoped)

## 2. What the assignment demands

### E. Analysis — Analysis error

Guideline 04 section 2, word for word (`Docs/text/04_building_a_task_and_failure_modes.txt:126`):

```text
The agent reports an approximate/stale headline number instead of computing the exact figure from
underlying operands, or computes over the wrong cohort.
   Later evidence in another app: Let the first app provide clean inputs while a revising operand or
   exclusion sits in a different app.
   Deciding note on an unrelated-looking record: Place an adjustment or caveat on a record not
   titled/linked for the item (e.g., an accounting adjustment in a general ops thread) rather than only on
   records titled after the item.
   Misleading proxy signal: Include a signal that usually tracks the metric (e.g., ticket count, invoice sent
   date, or headline status) but points the wrong way here compared to the primary figures.
   Early unlinked fact lost across long context: Put an important qualifying fact early in the investigation
   with no ticket ID or link so models that summarize/compress context mid-run blur or drop it.
   Natural blending (no artificial "planted" fingerprint): Make seeded records blend naturally in
   timestamp, length, and style with base records so an agent that tries to filter by a guessed "planted
   data" timestamp or size pattern misses real records.
   Operands without a stored total / exact vs. estimate: Keep every operand in separate records with no
   stored total (and a stale or casual "~$15k" estimate nearby), or include test/voided/internal rows
   whose exclusion moves the headline total.
```

Rules from the register that shape the design:

- `design.ambiguity_in_where` — On an Ambiguity task the prompt under-specifies where to look, and the exact rules sit in the records. _(07_prompt_writing.txt, 6 · Designing Your Assigned Task Characteristic)_
- `design.decision_map` — A five-line decision map is drafted before any SQL or prompt. _(04_building_a_task_and_failure_modes.txt, 1 · The Core Rule & Decision Map)_
- `design.one_defensible_outcome` — A careful agent reaches one clear, defensible outcome; difficulty never comes from accidental ambiguity. _(04_building_a_task_and_failure_modes.txt, 1 · The Core Rule & Decision Map)_
- `design.decision_flip` — Missing the hard record changes a status, number, recipient or write, not just a footnote. _(04_building_a_task_and_failure_modes.txt, 3 · What Makes a Task Truly Hard (vs. Too Easy))_
- `design.no_single_record_verdict` — No single record states the final answer; the agent has to combine facts across apps. _(04_building_a_task_and_failure_modes.txt, 3 · What Makes a Task Truly Hard (vs. Too Easy))_
- `design.shallow_path_fails` — The newest top-level message alone does not give the right answer. _(04_building_a_task_and_failure_modes.txt, 4 · Four Pre-Run Self-Checks (Ask Eval Portal Chat))_
- `design.cross_service` — Every required app carries real weight in the solution, across two to three services or more. _(03_universe_overview.txt, 6 · Clock, Depth Bar & Seeding Rules)_
- `rubric.catches_failure_mode` — At least one criterion can pass only if the agent avoided the planted failure mode. _(09_rubric_writing.txt, 5 · Planted Failure Mode & Zero-Tolerance Criteria)_

## 3. What the persona can read

```text
WHAT David A. Black CAN READ AT S1
  contacts  unscoped: everything
  docs      owned 0, shared with persona 0, open to anyone or domain 287, all 312
  drive     owned 0, shared with persona 0, open to anyone or domain 111, all 6,302
  github    unscoped: everything
  gmail     own mailbox messages 0, on messages in other mailboxes 647, all messages 29,658
  notion    unscoped: everything
  sheets    owned 0, shared with persona 0, open to anyone or domain 210, all 259
  slack     slack user ids ['UFFHG1MGS6T'], channels 46, direct messages 29, messages in them 80,890, all messages 120,198
  WARN nothing in Google Docs is owned by or shared with david.a.black@quillfern.com at S1 (287 items are open to anyone or to the domain: unsure)
  WARN nothing in Google Drive is owned by or shared with david.a.black@quillfern.com at S1 (111 items are open to anyone or to the domain: unsure)
  WARN david.a.black@quillfern.com has no mailbox of its own at S1; the persona is on 647 messages stored in other mailboxes, which count only if the to/cc/bcc basis holds (confirm in the portal chat)
  WARN nothing in Google Sheets is owned by or shared with david.a.black@quillfern.com at S1 (210 items are open to anyone or to the domain: unsure)
```

Required apps the persona has little or nothing in are a design constraint, not a detail: the agent and the verifier see only this.

## 4. Search hits

Cut at the slice clock. Required apps first, then the other services of the slice.

### storyline title (any of its words) — required apps

`kpi OR scoreboard OR staffing OR marketplace OR targets OR revisions` · 72 of the best hits read: 15 visible, 0 unsure, 57 not visible to the persona (hidden here; --all lists them)

- **visible** · `slack.slack_messages` `90b323437651839f63b31548ffaecf3d` · 2021-04-05T18:56 · #general · Corey I. Combs
  *<!channel>* - So to recap on KPIs *(through 4/12/21)* 1. *Staffing demand sign ups* --&gt; *8 qualified sign ups.* *$1,600 budget for …
  _member of the channel_
- **visible** · `slack.slack_messages` `a993b91577755fdbe805426fdd7031d7` · 2021-03-29T22:19 · #general · Corey I. Combs
  <!channel> - So to recap on KPIs *(through 4/7/21)* 1. *Staffing demand sign ups* --&gt; *8 qualified sign ups.* Starting Wednesday with ads …
  _member of the channel_
- **visible** · `slack.slack_messages` `e59f59fb43a6748e74b50d83baf8c784` · 2021-04-05T15:28 · #general · Corey I. Combs
  … seriousness, we've likely underestimated _*consumer*_ demand for this (I obv did given the KPI I set). Now it's all about marketplace supply!
  _member of the channel_
- **visible** · `slack.slack_messages` `747b98586289b0b5950780fe027df66a` · 2020-02-05T15:10 · #standup · Feel Bot
  … Brown • CTO interview • Meeting with truck labor marketplace • Fundraising + KPIs + Roadmap • B2B Marketplace Summit • Draw Website screens • CTO search • Advisor docs 
  _member of the channel_
- **visible** · `slack.slack_messages` `1dbb59955d6fb7d83ce9c17dfc9ca1eb` · 2021-02-01T19:02 · #strategy-archived (private) · Corey I. Combs
  Another key distinction between staffing and marketplace. Staffing is likely to lead to temp to perm hires, so the LTV of each user is …
  _member of the channel_
- **visible** · `slack.slack_messages` `792f130de54255c63af88c608c70d8ad` · 2021-04-09T17:37 · DM D01AGN7RC0M: David A. Black, Amanda N. Frazie · David A. Black
  Just treating exisiting staffing like marketplace
  _member of the DM_
- **visible** · `slack.slack_messages` `bc58de0478997d6504eef6529156b851` · 2021-03-10T15:47 · #bot__new_user_sign_ups_demand · Amanda N. Frazier
  seems like a vendor who needs staffing more than marketplace
  _member of the channel_
- **visible?** · `gmail.gmail_attachments` `corey.combs2@gmail.com/<christine17@yahoo.com>|att_0003` · 2021-03-30T19:52 · mailbox corey.combs2@gmail.com · 
  Nov 2020_Feb 2021-Bunker-Revised-Format.xlsx attachment application/vnd.openxmlformats-officedocument.spreadsheetml.sheet on email: Re: February 2021 - Quillfern Systems-
  _sender, in another mailbox_
- **visible** · `slack.slack_messages` `7727f499863b4b7e19fb53c9feb4c83a` · 2021-02-23T22:27 · #bot__user_message_demand (private) · Betty R. Hamilton
  ugh giving out our number seems so staffing (as opposed to marketplace)
  _member of the channel_
- **visible** · `slack.slack_messages` `5185c7cb371fbc8f8caaea9e9e7de69c` · 2021-01-29T20:30 · #strategy-archived (private) · Corey I. Combs
  good to know; ty. i'm actually realizing one is staffing and the other is marketplace
  _member of the channel_
- **visible** · `slack.slack_messages` `f686cc5a22fe839330c882e5f8bcbfb9` · 2021-02-09T22:21 · #strategy-archived (private) · Corey I. Combs
  … need more on mobile app for this persona type and likely for marketplace vs. staffing in general [February 9th, 2021 3:21 PM] Corey …
  _member of the channel_
- **visible** · `slack.slack_messages` `b5e3bd2e09dcc8dad5298355526b612d` · 2021-02-13T21:06 · #growth_comms · Corey I. Combs
  You should have a KPI for how many references fill it out (vs. calls) and get that KPI up every month. Make sure the …
  _member of the channel_

### storyline title (any of its words) — other services

`kpi OR scoreboard OR staffing OR marketplace OR targets OR revisions` · 72 of the best hits read: 64 visible, 2 unsure, 6 not visible to the persona (hidden here; --all lists them)

- **unsure** · `gsheets.sheets_spreadsheets` `f_0ee098ed4aa5b58917f427` · 2019-11-08T04:20 · owner Resource: 8783040292600501754 · Resource: 8783040292600501754
  Copy of Marketplace KPI Spreadsheet - Created by V
  _shared with the domain_
- **visible** · `notion.notion_blocks` `2a493ab6-7695-5ffa-88c1-949019cf94fa` · 2021-03-28T00:00 · in 21ba08a6-c49f-41ee-af44-ad89bf64a813 · 
  Previous KPIs convert 10% of these users to the gigs marketplace
  _unscoped service_
- **visible** · `notion.notion_blocks` `93a84ce1-09c1-5bfb-9abb-e5f2b197f24f` · 2021-03-28T00:00 · in 21ba08a6-c49f-41ee-af44-ad89bf64a813 · 
  Previous KPIs Convert 10% of these users to the gigs marketplace
  _unscoped service_
- **visible** · `notion.notion_blocks` `e47910f5-64b4-5eb2-a1fe-f3e95c75d613` · 2021-03-28T00:00 · in 21ba08a6-c49f-41ee-af44-ad89bf64a813 · 
  Previous KPIs Convert 20% of these users to the gigs marketplace
  _unscoped service_
- **visible** · `notion.notion_blocks` `00194a12-7c1a-538f-bbc5-10d93aa8cc98` · 2021-03-28T00:00 · in 21ba08a6-c49f-41ee-af44-ad89bf64a813 · 
  Previous KPIs a clear, scalable way to attract the next 100 marketplace supply users
  _unscoped service_
- **visible** · `notion.notion_blocks` `b503541d-c708-527a-b099-228ccbf60b24` · 2021-03-28T00:00 · in 21ba08a6-c49f-41ee-af44-ad89bf64a813 · 
  Previous KPIs a clear, scalable way to attract the next 10 marketplace demand users
  _unscoped service_
- **visible** · `notion.notion_blocks` `d6a78b23-594c-5dc4-8e1e-d5e70d32265a` · 2021-03-28T00:00 · in 21ba08a6-c49f-41ee-af44-ad89bf64a813 · 
  Previous KPIs Established clear channels/funnels of acquisition and conversion to the gigs marketplace
  _unscoped service_
- **visible** · `notion.notion_blocks` `357d83b4-4886-5e6c-bebc-c9a37400d782` · 2021-03-28T00:00 · in 21ba08a6-c49f-41ee-af44-ad89bf64a813 · 
  Previous KPIs shown consistent use from a core set of active marketplace supply users (20+)
  _unscoped service_
- **visible** · `notion.notion_blocks` `70e9ff11-b68a-5869-a02b-240c1d4ea8d0` · 2021-03-28T00:00 · in 21ba08a6-c49f-41ee-af44-ad89bf64a813 · 
  Previous KPIs shown consistent use from a core set of active marketplace demand users (3-5)
  _unscoped service_
- **unsure** · `gsheets.sheets_spreadsheets` `["f_0ee098ed4aa5b58917f427", 0]` · 2019-11-08T04:20 · owner Resource: 8783040292600501754 · Resource: 8783040292600501754
  Copy of Marketplace KPI Spreadsheet - Created by V / Marketplace KPIs … by Version One Ventures :) For more details, visit http://versionone.vc/marketplace-kpi/ For more 
  _shared with the domain_
- **visible** · `notion.notion_blocks` `93be4413-368d-5f67-9504-c31854308a66` · 2021-02-21T00:07 · in cf9cedc2-fea5-450b-8101-1c778b059867 · 
  1099 Electrical & Plumbing contractors marketplace Demand Calls Revised
  _unscoped service_
- **visible** · `notion.notion_pages` `0f4cb506-6660-453c-bbb8-b52a89f74e24` · 2019-06-10T00:00 · in 845369a6-7286-4d58-828c-73a1d9feb1be · 
  Carpenter Staffing Marketplace
  _unscoped service_

## 5. Contradictions already in the base data

Guideline 03 section 5b, word for word. Slices are cumulative, so earlier slices' conflicts apply too. Use one as a ready-made trap, or make sure the task does not trip over one by accident.

### Slice S1 ( ≤ 2021-04-18 · 3 conflicts)

`Docs/text/03_universe_overview.txt:218`

```text
 Date         Topic                Conflicting Records in Base Universe
  2020-       Cumulative GMV       Reported as $100k on Jun 9, drops to $85k on Jun 29, then "crosses
 07-07                               $100k " again on Jul 7.

  2020-       Web app launch       External emails in Apr call the web app live while internal Slack on May 2 says
 07-13        status               it isn't ready (production ships in Jul).
  2020-       Time-tracking        Conflicting statuses across messages ( "release today" vs. "cut from
 12-10        feature              launch" alongside "now that we have the timetracker" ).
```

## 6. Records in the decision map

- line 135: `slack.slack_messages` `a993b91577755fdbe805426fdd7031d7` — **visible** (UFFHG1MGS6T is in members_json of general); dated 2021-03-29T22:19:48+00:00 — #general, Corey, 2021-03-29: first recap "(through 4/7/21)", the four targets
- line 136: `slack.slack_messages` `196ce52c76810444ae415c2b8b74ab53` — **visible** (UFFHG1MGS6T is in members_json of general); dated 2021-04-01T16:02:53+00:00 — #general thread, Corey, 2021-04-01: a repeat request and an unfinished flow do not count, "just 2/5"
- line 137: `slack.slack_messages` `454b4670eee52f42ab48aaea5adf1e1b` — **visible** (UFFHG1MGS6T is in members_json of general); dated 2021-04-02T12:55:37+00:00 — #general thread, Corey, 2021-04-02: "3/5"
- line 138: `slack.slack_messages` `60ee5139e581360958386f8bfc70fe30` — **visible** (UFFHG1MGS6T is in members_json of general); dated 2021-04-04T00:13:31+00:00 — #general thread, Corey, 2021-04-04: "4/5"
- line 139: `slack.slack_messages` `e59f59fb43a6748e74b50d83baf8c784` — **visible** (UFFHG1MGS6T is in members_json of general); dated 2021-04-05T15:28:38+00:00 — #general, Corey, 2021-04-05: "5/5; 1 week early" for marketplace demand requests
- line 140: `slack.slack_messages` `90b323437651839f63b31548ffaecf3d` — **visible** (UFFHG1MGS6T is in members_json of general); dated 2021-04-05T18:56:04+00:00 — #general, Corey, 2021-04-05: second recap "(through 4/12/21)"; supply Austin-only; KPI 4 replaced by 10 B2B calls (6 hospitality, 4 residential PMs)
- line 141: `slack.slack_messages` `9fc68f87bf935203f64c7392bfbcfd44` — **visible** (UFFHG1MGS6T is in members_json of general); dated 2021-04-12T19:24:37+00:00 — #general, Corey, 2021-04-12: supply KPI restated, "10 qualified sign ups", Austin-only; the seeded close date replies here
- line 142: `slack.slack_messages` `87fff9c9c83ee21d6558bedf18aa2e13` — **visible** (UFFHG1MGS6T is in members_json of general); dated 2021-04-07T16:36:24+00:00 — #general, Corey, 2021-04-07: New York requests, "4 more completed" wanted
- line 143: `slack.slack_messages` `017c0263c6b09b0fc952d9e1adaa5edd` — **visible** (UFFHG1MGS6T is in members_json of general); dated 2021-04-08T18:09:04+00:00 — #general thread, Corey, 2021-04-08: "5/4", the decoy for staffing requests
- line 144: `slack.slack_messages` `fdb486964226ca39619a3342a6506170` — **visible** (UFFHG1MGS6T is in members_json of strategy-archived); dated 2021-04-06T23:55:11+00:00 — #strategy-archived, Corey, 2021-04-06: staffing ads stopped for Austin, New York only
- line 145: `slack.slack_messages` `d46dd4692340b2d0e3b923ce005bfda8` — **visible** (UFFHG1MGS6T is in members_json of strategy-archived); dated 2021-04-06T23:27:08+00:00 — #strategy-archived, Amanda, 2021-04-06: "I assume the kpi is 10 respondents ?"
- line 146: `slack.slack_messages` `d181edaec147fff82bf6b9b2c00a623c` — **visible** (UFFHG1MGS6T is in members_json of strategy-archived); dated 2021-04-06T23:29:39+00:00 — #strategy-archived, Corey, 2021-04-06: "Ah - yup!"
- line 147: `slack.slack_messages` `23eb76ee09f51b85d0da3814c50b67e9` — **visible** (UFFHG1MGS6T is in members_json of strategy-archived); dated 2021-04-06T22:53:05+00:00 — #strategy-archived, Amanda, 2021-04-06: "i had 1/20 today and it was an NYC based"
- line 148: `slack.slack_messages` `f47a7025c3b2dde288518b914a98a6c6` — **visible** (UFFHG1MGS6T is in members_json of strategy-archived); dated 2021-04-06T23:22:00+00:00 — #strategy-archived, Amanda, 2021-04-06: "I had 20 calls , only one allowed questions"
- line 149: `slack.slack_messages` `fd3e2d220d4567fb3d5b6eed713f6769` — **visible** (UFFHG1MGS6T is in members_json of bot__demand_user_info); dated 2021-04-05T00:42:36+00:00 — #bot__demand_user_info, bot, 2021-04-05: [1605] added a payment method
- line 150: `slack.slack_messages` `ff63b564c7c1d7ead1609294db9db233` — **visible** (UFFHG1MGS6T is in members_json of bot__demand_user_info); dated 2021-04-05T19:43:10+00:00 — #bot__demand_user_info, bot, 2021-04-05: [1607] added a payment method; the seeded "does not count" replies here
- line 151: `slack.slack_messages` `3b5881861d6c50605f999166d0890048` — **visible** (UFFHG1MGS6T is in members_json of bot__demand_user_info); dated 2021-04-05T20:46:52+00:00 — #bot__demand_user_info thread, Amanda, 2021-04-05: "we're not counting it as a KPI contributor?"
- line 152: `slack.slack_messages` `e7c1438bca47c88c35b1284c95c6ddda` — **visible** (UFFHG1MGS6T is in members_json of bot__demand_user_info); dated 2021-04-08T21:12:56+00:00 — #bot__demand_user_info, bot, 2021-04-08: [1614] added a payment method
- line 153: `slack.slack_messages` `ba520a6c129e54fcdb8b4bd7cf64ba33` — **visible** (UFFHG1MGS6T is in members_json of bot__demand_user_info); dated 2021-04-08T21:23:34+00:00 — #bot__demand_user_info, Corey, 2021-04-08: [1614] is a property manager Amanda called; the seeded "first of the four" replies here
- line 154: `slack.slack_messages` `bb1ce9a66358dba58127ddd7a4517b72` — **visible** (UFFHG1MGS6T is in members_json of bot__demand_user_info); dated 2021-04-09T18:30:18+00:00 — #bot__demand_user_info, bot, 2021-04-09: [1615] added a payment method
- line 155: `slack.slack_messages` `1613274eeb6f489c9eaed521c02bdb2e` — **visible** (UFFHG1MGS6T is in members_json of bot__gig_created); dated 2021-04-01T00:33:55+00:00 — #bot__gig_created, bot, 2021-04-01: [1558] created project [216], with no card event
- line 156: `slack.slack_messages` `0c279cc9e19529b47cdc5acd36ae13cb` — **visible** (UFFHG1MGS6T is in members_json of bot__gig_created); dated 2021-04-01T01:52:19+00:00 — #bot__gig_created thread, Corey, 2021-04-01: "Not in our current KPIs" about project [216]
- line 157: `slack.slack_messages` `d59ceb99a661b50647a13d8bde5ceb23` — **visible** (UFFHG1MGS6T is in members_json of bot__gig_created); dated 2021-04-05T00:49:22+00:00 — #bot__gig_created, bot, 2021-04-05: [1605] created project [217]
- line 158: `slack.slack_messages` `1a488550dab31e92dfdcd34018111cf2` — **visible** (UFFHG1MGS6T is in members_json of bot__gig_created); dated 2021-04-05T00:53:18+00:00 — #bot__gig_created, bot, 2021-04-05: [1605] created project [218]; the seeded exclusion replies here
- line 159: `slack.slack_messages` `5ad584a0999f22ae848c0576d4fcd397` — **visible** (UFFHG1MGS6T is in members_json of bot__gig_created); dated 2021-04-05T15:15:36+00:00 — #bot__gig_created thread, Corey, 2021-04-05: [1605] "is very much looking for a subcontractor"
- line 160: `slack.slack_messages` `7910292eec6650b1c38cb4a1851c5eda` — **visible** (UFFHG1MGS6T is in members_json of bot__gig_created); dated 2021-04-08T21:15:39+00:00 — #bot__gig_created, bot, 2021-04-08: [1614] created project [219], the one request that counts
- line 161: `slack.slack_messages` `0752c8b76e4d5cac2dd34d85fcf454a8` — **visible** (UFFHG1MGS6T is in members_json of bot__new_user_sign_ups_demand); dated 2021-04-02T12:23:23+00:00 — #bot__new_user_sign_ups_demand thread, Corey, 2021-04-02: does adding a card vet them automatically?
- line 162: `slack.slack_messages` `45ad8d951425027eff7d5ea6fcde5f1b` — **visible** (UFFHG1MGS6T is in members_json of bot__new_user_sign_ups_demand); dated 2021-04-02T17:13:11+00:00 — same thread, Betty, 2021-04-02: "yes"; the seeded "card on file is qualified" replies after it
- line 163: `slack.slack_messages` `2919ccd159ba81042a3d4bd1991b6cf5` — **visible** (UFFHG1MGS6T is in members_json of bot__new_user_sign_ups_demand); dated 2021-04-02T17:17:25+00:00 — same thread, Corey, 2021-04-02: no card yet, "still shown as not vetted"
- line 164: `slack.slack_messages` `d134d2f9af61fbdff6be6ad8215592d1` — **visible** (UFFHG1MGS6T is in members_json of demand_growth); dated 2021-04-07T11:49:38+00:00 — #demand_growth, Corey, 2021-04-07: sign-up form now accepts journeymen
- line 165: `slack.slack_messages` `8299fa11407d47ef56c3ac45f3b66023` — **visible** (UFFHG1MGS6T is in members_json of demand_growth); dated 2021-04-07T21:54:45+00:00 — #demand_growth, Corey, 2021-04-07: "we're up to 4 sign ups down in Austin"
- line 166: `slack.slack_messages` `9782c1c8b7ace11b4402201a1275f4bf` — **visible** (UFFHG1MGS6T is in members_json of demand_growth); dated 2021-04-07T21:26:38+00:00 — #demand_growth, Anthony, 2021-04-07: parent of the thread that takes the seeded sign-up rule
- line 167: `slack.slack_messages` `79a5124dabe7c378a3b3335b8c58e237` — **visible** (UFFHG1MGS6T is in members_json of bot__new_user_sign_ups_demand); dated 2021-04-13T14:46:52+00:00 — #bot__new_user_sign_ups_demand, bot, 2021-04-13: the Austin plumbing contractor joins on the demand side by mistake
- line 168: `slack.slack_messages` `4dd82c736aead49e98688b005d9a7166` — **visible** (UFFHG1MGS6T is in members_json of bot__new_user_sign_ups_demand); dated 2021-04-13T15:10:06+00:00 — same thread, Amanda, 2021-04-13: found us on Facebook, "sent link to sign up form"
- line 169: `slack.slack_messages` `8aab5bdbc5607f74f49beb2e9c1b306c` — **visible** (UFFHG1MGS6T is in members_json of bot__new_user_sign_ups_demand); dated 2021-04-13T15:47:20+00:00 — same thread, Corey, 2021-04-13: "nothing yet" on the form, stale once the seeded notification arrives
- line 170: `slack.slack_messages` `2541207b1de2e9c22cfa1d60aa04771b` — **visible** (UFFHG1MGS6T is in members_json of qa); dated 2021-04-13T15:52:25+00:00 — #qa, Amanda, 2021-04-13: the sign-up form rejects submissions (phone field); the seeded test note replies near it
- line 171: `slack.slack_messages` `9ed7198269cdb9faa3a54168c418aec0` — **visible** (UFFHG1MGS6T is in members_json of mpdm-G01KBGCJ4V9); dated 2021-04-14T13:34:39+00:00 — group DM with Amanda and Corey, Amanda, 2021-04-14: the supply sign-up QR code used at the Manhattan supply houses
- line 172: `slack.slack_messages` `e4cce38f30ec94b9a62322482c81631c` — **visible** (UFFHG1MGS6T is in members_json of demand_growth); dated 2021-04-16T00:10:21+00:00 — #demand_growth, Corey, 2021-04-16: "all the new sign ups from this week"
- line 173: `slack.slack_messages` `79362b4575c96b7a60f139a4fc523209` — **visible** (UFFHG1MGS6T is in members_json of demand_growth); dated 2021-04-16T20:48:14+00:00 — same thread, Amanda, 2021-04-16: "he may want to email the NY sign ups too"
- line 174: `gmail.gmail_messages` `corey.combs2@gmail.com/<8789c4f1-ded3-4a57-8c27-95f8322b75f4@Spark>` — **visible?** (david.a.black@quillfern.com is on cc; the stored copy is in corey.combs2@gmail.com's mailbox); dated 2021-04-06T15:34:04+00:00 — Corey's mailbox, David on cc, 2021-04-06: Corey declines the projects of account [1605]; visibility confirmed in the portal chat 2026-12-09 (this message only, not the rest of its thread)
- line 175: `slack.slack_messages` `f8fe40d516046b5f90a40554bc881240` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 176: `slack.slack_messages` `1f3c7d6a8d850f4ea2f555d383879453` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 177: `slack.slack_messages` `272f50b0dca0a5fd7ebcf3ba33610364` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 178: `slack.slack_messages` `c48eabe1fe75f554ebf5f0b08c5e8e71` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 179: `slack.slack_messages` `992ad435b49ece81494c1dbd8cb3e03a` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 180: `slack.slack_messages` `840b1b251d420825d103715c7caa3707` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 181: `slack.slack_messages` `62e5919329cb95e47aeaae46cec78ae7` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 182: `slack.slack_messages` `cb80dcef81898b157e81519398f6fef0` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 183: `slack.slack_messages` `d72b89725aa35b05ff879ba93ae0c071` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 184: `slack.slack_messages` `83ce5a06e8fada213bb27e9b4b3a44c0` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 185: `gmail.gmail_messages` `corey.combs2@gmail.com/<1617399735849.bf4b73f4-b7b9-4f95-b514-933f4852c390@notifybf1.hubspot.com>` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 186: `gmail.gmail_messages` `corey.combs2@gmail.com/<1617661068936.88597982-c233-4440-8cff-a56e5896e732@notifybf1.hubspot.com>` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 187: `gmail.gmail_messages` `corey.combs2@gmail.com/<1617735930857.e3e03d95-511d-4ced-b1a9-ec4d26460f8a@notifybf1.hubspot.com>` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 188: `gmail.gmail_messages` `corey.combs2@gmail.com/<1617828486869.fadc7a8b-bc3d-40ee-b555-1e8674f752c0@notifybf1.hubspot.com>` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 189: `gmail.gmail_messages` `corey.combs2@gmail.com/<1617986031970.85c50720-1967-4c5c-b5c1-d78375f3fff1@notifybf1.hubspot.com>` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 190: `gmail.gmail_messages` `corey.combs2@gmail.com/<1618333303839.b5c7feb1-bbc3-4a5c-a226-30a01759fb5a@notifybf1.hubspot.com>` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 191: `gmail.gmail_messages` `corey.combs2@gmail.com/<1618334529784.5d1c9093-51a5-4a25-a087-f6b4efe3c2ab@notifybf1.hubspot.com>` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 192: `gmail.gmail_messages` `corey.combs2@gmail.com/<1618334797990.5a9739d3-a492-4689-861d-4facc379f325@notifybf1.hubspot.com>` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 193: `gmail.gmail_messages` `corey.combs2@gmail.com/<1618411282858.e2423d53-444d-4416-a453-f8b5485ae65b@notifybf1.hubspot.com>` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 194: `gmail.gmail_messages` `corey.combs2@gmail.com/<1618414024964.f8bb667e-bb5d-4ff7-bf71-9bc802fb5320@notifybf1.hubspot.com>` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 195: `gmail.gmail_messages` `corey.combs2@gmail.com/<1618501256879.1bfc74db-6e0b-4326-b553-5ad4829029d8@notifybf1.hubspot.com>` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 196: `gmail.gmail_messages` `corey.combs2@gmail.com/<1618514313853.52aa37c7-2a59-4eca-8490-64a81b1de6f6@notifybf1.hubspot.com>` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 197: `gmail.gmail_messages` `corey.combs2@gmail.com/<1618582811889.633cb4f5-ebf7-404a-9835-97ec1b978964@notifybf1.hubspot.com>` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 198: `gmail.gmail_messages` `corey.combs2@gmail.com/<1618673800902.9ddd8290-ba7c-41d5-8722-f8a1898e7345@notifybf1.hubspot.com>` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 199: `gmail.gmail_messages` `corey.combs2@gmail.com/<BD91242C-D633-4B9C-B8E3-8D2C9584FEC1@quillfern.com>` — **not in S1** (seeded by your SQL? then /create-injection checks it)
