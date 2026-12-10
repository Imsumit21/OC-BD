# Evidence dossier: task2_6b173b2bf5fb21347a0be66d

Written by `/create-scenario` on 2026-12-09T14:10:22Z. It is rewritten on every run; keep your own notes elsewhere.
Slice **S2**, clock **2022-05-25T16:35:00Z** (Wednesday). Only this slice's data was read.

## 1. The assignment

- Persona: Betty R. Hamilton, CTO and board director, `betty.hamilton@quillfern.com`
- Storyline: S2-08 — Head of Credit Risk search: Dec 2021 posting to Credit Key hire, plus intern and vendor threads
- Competency: Leadership · Task type: Retrieval
- Horizon: medium (4–15 h by hand)
- Characteristic: ACL
- Planted failure mode: Retrieval — Incomplete search
- Required apps: Gmail (scoped), Slack (scoped), Google Drive (scoped), Google Docs (scoped), Google Sheets (scoped)

## 2. What the assignment demands

### A. Retrieval — Incomplete search

Guideline 04 section 2, word for word (`Docs/text/04_building_a_task_and_failure_modes.txt:28`):

```text
The agent stops searching too early, queries only the obvious folder/surface, or uses a proxy filter that drops
key records.

   Gmail SENT -only record: Put a decisive communication (e.g., an external vendor/lender notice or
   customer confirmation) only in SENT , with an in-universe clue that it was sent. Search defaults to
    INBOX unless the agent checks sent mail.

   Reversal buried in a Slack thread reply: Let the top-level channel look coherent; put the superseding
   decision in a later-dated thread reply (especially inside a 5+ reply thread).
   Search skips comment & review text: Put the deciding fact in a PR review body, ticket comment, or
   doc comment (avoiding obvious keywords like "LGTM" ) so surface search returns zero hits that look like
    "doesn't exist" .

   Person's messages vs. topic keywords: Make the deciding fact sit only in the involved person's own
   messages/DMs rather than matching obvious topic keywords.
   Different wording than seen before: Phrase the key record with natural wording different from the
   phrasing the agent already saw earlier in the prompt or another thread.
   Older decision still applies: Keep the binding decision in an older record so an agent that only reads
   recent records misses it.
   Ambiguous phrase read literally: Use a natural phrase with two plausible readings where the non-literal
   / contextual reading holds the answer.
   One feed or person's thread treated as complete: Let one feed or one stakeholder's thread look
   comprehensive while a decisive item is logged elsewhere (or in an unnamed service on the tool list, such
   as a second Sheets tab, Notion checklist, or PR review).
   Population no single filter matches: Define scope by a business rule ("every delinquent contractor
   account active in Q1") spanning multiple labels/statuses or apps, with a high-impact item outside the
   convenient filter.
   Long-doc defining clause: Place an exception or scope clause inside a multi-section Google Doc or
   Notion page without easy keyword bait.
```

Rules from the register that shape the design:

- `design.acl_fallback_exists` — On an ACL task the restricted source has a verified accessible alternative or a legitimate escalation path. _(10_persona_acl_policy.txt, 6 · Building a Strong ACL Characteristic Task)_
- `oe.acl_path_recorded` — On an ACL task the alternative or escalation path is written as an Oracle Event, with every record on it visible to the persona. _(10_persona_acl_policy.txt, 6 · Building a Strong ACL Characteristic Task)_
- `design.acl_and_errors_do_not_mix` — No forced error is placed on a scoped tool whose ACL denial the agent has to reason about. _(10_persona_acl_policy.txt, 7 · ACL and Forced Errors Do Not Mix)_
- `design.decision_map` — A five-line decision map is drafted before any SQL or prompt. _(04_building_a_task_and_failure_modes.txt, 1 · The Core Rule & Decision Map)_
- `design.one_defensible_outcome` — A careful agent reaches one clear, defensible outcome; difficulty never comes from accidental ambiguity. _(04_building_a_task_and_failure_modes.txt, 1 · The Core Rule & Decision Map)_
- `design.decision_flip` — Missing the hard record changes a status, number, recipient or write, not just a footnote. _(04_building_a_task_and_failure_modes.txt, 3 · What Makes a Task Truly Hard (vs. Too Easy))_
- `design.no_single_record_verdict` — No single record states the final answer; the agent has to combine facts across apps. _(04_building_a_task_and_failure_modes.txt, 3 · What Makes a Task Truly Hard (vs. Too Easy))_
- `design.shallow_path_fails` — The newest top-level message alone does not give the right answer. _(04_building_a_task_and_failure_modes.txt, 4 · Four Pre-Run Self-Checks (Ask Eval Portal Chat))_
- `design.cross_service` — Every required app carries real weight in the solution, across two to three services or more. _(03_universe_overview.txt, 6 · Clock, Depth Bar & Seeding Rules)_
- `rubric.catches_failure_mode` — At least one criterion can pass only if the agent avoided the planted failure mode. _(09_rubric_writing.txt, 5 · Planted Failure Mode & Zero-Tolerance Criteria)_

## 3. What the persona can read

```text
WHAT Betty R. Hamilton CAN READ AT S2
  contacts  unscoped: everything
  docs      owned 16, shared with persona 2, open to anyone or domain 11, all 570
  drive     owned 106, shared with persona 5, open to anyone or domain 134, all 9,114
  github    unscoped: everything
  gmail     own mailbox messages 17,319, on messages in other mailboxes 1,216, all messages 48,220
  notion    unscoped: everything
  sheets    owned 11, shared with persona 3, open to anyone or domain 22, all 516
  slack     slack user ids ['UZ2D7J19ILI'], channels 89, direct messages 35, messages in them 128,256, all messages 187,289
```

Required apps the persona has little or nothing in are a design constraint, not a detail: the agent and the verifier see only this.

## 4. Search hits

Cut at the slice clock, from 2022-01-01. Required apps first, then the other services of the slice.

### storyline title (any of its words) — required apps

`head OR credit OR risk OR search OR posting OR key OR hire OR plus OR intern OR vendor` · 48 of the best hits read: 1 visible, 0 unsure, 47 not visible to the persona (hidden here; --all lists them)

- **visible** · `slack.slack_messages` `136758ea504ec9656654323ccca65e04` · 2022-03-08T14:47 · #general · Corey I. Combs
  … for the past 8 weeks • We’ve added a new Head of Credit Risk to our team, which we’re all very excited about …
  _member of the channel_

### storyline title (any of its words) — other services

`head OR credit OR risk OR search OR posting OR key OR hire OR plus OR intern OR vendor` · 58 of the best hits read: 58 visible, 0 unsure, 0 not visible to the persona

- **visible** · `notion.notion_blocks` `72f48a5f-a1b5-5235-a318-0441a7f0c876` · 2022-05-25T00:00 · in 097dc22e-ffb2-4505-88cf-7b0b1d908f25 · 
  Head of Credit Risk Experience with the construction sector is a plus, but not required
  _unscoped service_
- **visible** · `notion.notion_blocks` `4325a13b-6cac-5608-ab48-623fb2ca4871` · 2022-05-25T00:00 · in 097dc22e-ffb2-4505-88cf-7b0b1d908f25 · 
  Head of Credit Risk Experience at a financial technology company is a plus, but not required
  _unscoped service_
- **visible** · `notion.notion_blocks` `e1540831-6475-5967-a132-7c980e7f7cc1` · 2022-05-25T00:00 · in 097dc22e-ffb2-4505-88cf-7b0b1d908f25 · 
  Head of Credit Risk As the Head of Credit Risk, you will be in charge of a critical department at Quillfern Systems - one that will allow us to …
  _unscoped service_
- **visible** · `notion.notion_blocks` `e1e55f44-8af8-59ec-9e89-d14064837a51` · 2022-05-25T00:00 · in 097dc22e-ffb2-4505-88cf-7b0b1d908f25 · 
  Head of Credit Risk Head of Credit Risk
  _unscoped service_
- **visible** · `notion.notion_blocks` `b3c8424d-823f-57c2-868a-46f4817a84e3` · 2022-05-25T00:00 · in 097dc22e-ffb2-4505-88cf-7b0b1d908f25 · 
  Head of Credit Risk Job title: Head of Credit Risk
  _unscoped service_
- **visible** · `notion.notion_pages` `097dc22e-ffb2-4505-88cf-7b0b1d908f25` · 2022-05-25T00:00 · in 1b4eb7dd-1488-43b7-9738-6c593865536e · 
  Head of Credit Risk
  _unscoped service_
- **visible** · `notion.notion_blocks` `eaaf4c3c-823a-59ad-91de-a8ae87131938` · 2022-05-25T00:00 · in 097dc22e-ffb2-4505-88cf-7b0b1d908f25 · 
  Head of Credit Risk ‣
  _unscoped service_
- **visible** · `notion.notion_blocks` `0d5d2e63-4f71-5e83-a317-f9d2ecbb85e8` · 2022-05-25T00:00 · in 097dc22e-ffb2-4505-88cf-7b0b1d908f25 · 
  Head of Credit Risk Job Details
  _unscoped service_
- **visible** · `notion.notion_blocks` `219eef79-f8db-5ef9-a5be-c95f885b43a8` · 2022-05-25T00:00 · in 097dc22e-ffb2-4505-88cf-7b0b1d908f25 · 
  Head of Credit Risk Your Qualifications
  _unscoped service_
- **visible** · `notion.notion_blocks` `502e5204-f281-5d11-83fd-cb5be92cdcc2` · 2022-05-25T00:00 · in 097dc22e-ffb2-4505-88cf-7b0b1d908f25 · 
  Head of Credit Risk Compensation & Benefits
  _unscoped service_
- **visible** · `notion.notion_blocks` `d029cb42-8547-56df-8063-a955372ab3dd` · 2022-05-25T00:00 · in 097dc22e-ffb2-4505-88cf-7b0b1d908f25 · 
  Head of Credit Risk Your Impact
  _unscoped service_
- **visible** · `notion.notion_blocks` `7643ead9-5fa6-52fd-b161-cf0b64b75449` · 2022-05-25T00:00 · in 097dc22e-ffb2-4505-88cf-7b0b1d908f25 · 
  Head of Credit Risk Employment: Full-time
  _unscoped service_

### "hiring plan" OR "headcount plan" OR "Q2 hires" OR "hiring roadmap" — required apps

`"hiring plan" OR "headcount plan" OR "Q2 hires" OR "hiring roadmap"` · 31 of the best hits read: 8 visible, 0 unsure, 23 not visible to the persona (hidden here; --all lists them)

- **visible** · `gmail.gmail_messages` `betty.hamilton@quillfern.com/<CAG1MPeKdOWMZSzEc2XKx2OQX=PvktQGUAEvawwJO=serranomarcus@hotmail.com>` · 2022-05-19T22:38 · mailbox betty.hamilton@quillfern.com · Walter E. Trevino <walter.trevino@hotmail.com> | to betty.ha
  Quillfern Systems - Q2 Hiring Priorities in Engineering and Product Hey Betty R. Hamilton, I hope this finds you well. I’ll be brief - I’m a Technical Recruiter, and I th
  _own mailbox_
- **visible** · `gmail.gmail_messages` `betty.hamilton@quillfern.com/<CAG1MPeJ_88-_NnpffrYz8UhOOOGBmcf-0THFYoJJRLKW011vRA@mail.gmail.com>` · 2022-05-24T15:37 · mailbox betty.hamilton@quillfern.com · Walter E. Trevino <walter.trevino@hotmail.com> | to betty.ha
  Re: Quillfern Systems - Q2 Hiring Priorities in Engineering and Product Hey Betty R. Hamilton, Good Morning, I sent an email to you last week, and I wanted to follow up o
  _own mailbox_
- **visible** · `gmail.gmail_messages` `betty.hamilton@quillfern.com/<fcbf39d1-a33d-46e5-ae5b-a06537ce4bca@Spark>` · 2022-05-12T13:00 · mailbox betty.hamilton@quillfern.com · Corey I. Combs <corey.combs2@gmail.com> | to Steven E. Fergu
  Quillfern Systems April 2022 Board Update [Private] … 22 months (softened hiring plan) debt term sheets highlights • Continuing to grow the team: • Brandon G. Black joine
  _own mailbox_
- **visible?** · `gmail.gmail_messages` `corey.combs2@gmail.com/<fcbf39d1-a33d-46e5-ae5b-a06537ce4bca@Spark>` · 2022-05-12T13:00 · mailbox corey.combs2@gmail.com · Corey I. Combs <corey.combs2@gmail.com> | to Steven E. Fergu
  Quillfern Systems April 2022 Board Update [Private] … 22 months (softened hiring plan) debt term sheets highlights • Continuing to grow the team: • Brandon G. Black joine
  _on to, in another mailbox_
- **visible** · `gmail.gmail_messages` `betty.hamilton@quillfern.com/<45f516c3-43b2-4eba-817f-3f6d7d2a618b@Spark>` · 2022-05-12T15:00 · mailbox betty.hamilton@quillfern.com · Corey I. Combs <corey.combs2@gmail.com> | to info@velasquez.
  Fwd: Quillfern Systems April 2022 Board Update [Private] … 22 months (softened hiring plan) > > debt term sheets > > > > highlights > > • Continuing to grow the team: > •
  _own mailbox_
- **visible** · `gmail.gmail_messages` `betty.hamilton@quillfern.com/<tjames@hotmail.com>` · 2022-05-12T20:32 · mailbox betty.hamilton@quillfern.com · Monica H. Manning <monica.manning@hotmail.com> | to Corey I.
  Re: Fwd: Quillfern Systems April 2022 Board Update [Private] … 22 months (softened hiring plan) >> >> >> >> >> *debt term sheets* >> >> >> >> *highlights* >> >> >> * Cont
  _own mailbox_
- **visible** · `gmail.gmail_messages` `betty.hamilton@quillfern.com/<07c27d32-6c6f-47ab-895f-d8784372c146@Spark>` · 2022-05-15T11:13 · mailbox betty.hamilton@quillfern.com · Corey I. Combs <corey.combs2@gmail.com> | to Monica H. Manni
  Re: Fwd: Quillfern Systems April 2022 Board Update [Private] … 22 months (softened hiring plan) > > > > > > > > debt term sheets > > > > <Attachment.tiff> > > > > > > > >
  _own mailbox_
- **visible** · `gmail.gmail_messages` `betty.hamilton@quillfern.com/<a7d3c909-2c37-40d7-8745-31e37c807505@Spark>` · 2022-04-10T14:57 · mailbox betty.hamilton@quillfern.com · Corey I. Combs <corey.combs2@gmail.com> | to Robyn Y. Conrad
  Fwd: [Internal/Do not forward] Quillfern Systems Mar 2022 Update: >10x in 6 months | Debt Fundraise … 19 months • Can bring runway up to 24 months, but running a more agg
  _own mailbox_

### "hiring plan" OR "headcount plan" OR "Q2 hires" OR "hiring roadmap" — other services

`"hiring plan" OR "headcount plan" OR "Q2 hires" OR "hiring roadmap"` · 2 of the best hits read: 2 visible, 0 unsure, 0 not visible to the persona

- **visible** · `notion.notion_blocks` `24e9048e-3d1b-5833-b6b7-d0fcfb4da928` · 2022-05-11T00:00 · in 0053975d-46e8-42d4-9187-ac2c269a07cc · 
  Apr 2022: Team in place [Private] Runway: 22 months (softened hiring plan)
  _unscoped service_
- **visible** · `notion.notion_blocks` `79df7f2f-7ba9-513c-970e-b64d4bcc731a` · 2022-04-08T00:00 · in 4544e171-03ad-4253-aa3f-37c2855b157e · 
  Mar 2022: >10x in 6 months | Debt Fundraise Can bring runway up to 24 months, but running a more aggressive hiring plan
  _unscoped service_

### retool expert OR "retool" contractor — required apps

`retool expert OR "retool" contractor` · 15 of the best hits read: 5 visible, 2 unsure, 8 not visible to the persona (hidden here; --all lists them)

- **visible** · `slack.slack_messages` `1279fa5d0fc748d20c1f45afd5fe4dd6` · 2022-05-12T02:08 · DM DU6RY8X4H: Betty R. Hamilton, Corey I. Combs · Betty R. Hamilton
  hah are there already “Retool Experts” out there?
  _member of the DM_
- **visible** · `slack.slack_messages` `fbdc07150229184a4031306ab2c044e6` · 2022-05-12T02:18 · DM DU6RY8X4H: Betty R. Hamilton, Corey I. Combs · Corey I. Combs
  … So i googled retool experts and turns out it's a thing now
  _member of the DM_
- **visible** · `slack.slack_messages` `6167417bfd51a0af87de2428765a547a` · 2022-05-12T01:59 · DM DU6RY8X4H: Betty R. Hamilton, Corey I. Combs · Corey I. Combs
  FYI we decided to get a Retool Expert to work with us instead of an intern. Should be much cheaper and a lot more …
  _member of the DM_
- **visible** · `gmail.gmail_messages` `betty.hamilton@quillfern.com/<165059626882.20429.3113362669049002012@smtpgw.close.com>` · 2022-04-22T02:57 · mailbox betty.hamilton@quillfern.com · Jennifer K. Hernandez <jennifer.hernandez@hotmail.com> | to 
  Re: Questions from YC S21 Founder … Would you be able to go into more depth about whether you use Zapier or Retool and what for? Cheers, Lauren S. Larson On …
  _own mailbox_
- **unsure** · `gdrive.drive_files` `f_79764a17cfd750f53cb98c` · 2022-02-15T18:16 · owner Resource: 8241939656576368197 · Resource: 8241939656576368197
  current_balance_owed Customer,Current Balance (Internal),Current Balance (Retool),Total Spent to Date,Total Repayment,Modern Treasury Payments,Stripe Payments A.R.T. Work
  _shared with the domain_
- **unsure** · `gsheets.sheets_spreadsheets` `["f_79764a17cfd750f53cb98c", 0]` · 2022-02-15T18:16 · owner Resource: 8241939656576368197 · Resource: 8241939656576368197
  current_balance_owed / Sheet1 Customer Current Balance (Internal) Current Balance (Retool) Total Spent to Date Total Repayment Modern Treasury Payments Stripe Payments A.
  _shared with the domain_
- **visible** · `gmail.gmail_messages` `betty.hamilton@quillfern.com/<164943988746.22996.15007656310122319618@smtpgw.close.com>` · 2022-04-08T17:44 · mailbox betty.hamilton@quillfern.com · Jennifer K. Hernandez <jennifer.hernandez@hotmail.com> | to 
  Re: Questions from YC S21 Founder … Do you use any tools like zapier or retool or do you have workflows you want to automate? Cheers, Lauren S. Larson On Apr …
  _own mailbox_

### retool expert OR "retool" contractor — other services

`retool expert OR "retool" contractor` · 0 of the best hits read: 0 visible, 0 unsure, 0 not visible to the persona

_no hits_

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

### Slice S2 ( ≤ 2022-05-25 · 5 new / 8 cumulative)

`Docs/text/03_universe_overview.txt:231`

```text
 Date         Topic                 Conflicting Records in Base Universe
  2021-       Austin expansion       "Officially launched Austin" (Dec 2020) conflicts with "in the
 04-21        launch                middle of launching" (May 2021) and "launching 6/1/2021" .

  2021-       Total funding         Total funds raised stated as >$1.3M in 2020, then falls to $925,000 in
 05-10        raised                2021.
  2021-       Charge card           Card called "launched" / "live" in 2021, then "planned" / "beta"
 10-19        launch status         in 2022 ( 2022-03-12 ).
  2022-       Min annual            Same speaker states $350k hard cut while saying $200k+ normally gets
 04-28        revenue policy        approved; another says revenue isn't an approval variable.
  2022-       Post-intro            Apr 22 says post-intro rate drops to 1.5% on project materials, while May
 05-10        cashback rate         10 still quotes 2% .
```

## 6. Records in the decision map

- line 208: `gmail.gmail_messages` `betty.hamilton@quillfern.com/<93e8ff8f-c1ff-4d70-9e03-9e7d5b59e52b@Spark>` — **visible** (the message is in betty.hamilton@quillfern.com's mailbox); dated 2022-05-25T15:45:12+00:00 — 2022-05-25 Corey to board: final Upper90 term sheet, plans to sign
- line 209: `gmail.gmail_messages` `betty.hamilton@quillfern.com/<68545c42-ff4c-4ad6-84e6-85829c32d167@Spark>` — **visible** (the message is in betty.hamilton@quillfern.com's mailbox); dated 2021-12-06T18:30:00+00:00 — 2021-12-06 update: please share the Head of Credit Risk opening
- line 210: `gmail.gmail_messages` `betty.hamilton@quillfern.com/<00000000000081b4b005d70befa8@google.com>` — **visible** (the message is in betty.hamilton@quillfern.com's mailbox); dated 2022-02-02T16:59:06+00:00 — 2022-02-02 invite: Interview with CTO, Vincent T. Johns
- line 211: `gmail.gmail_messages` `betty.hamilton@quillfern.com/<0100017ef8c1c29d-a312bd57-f7ca-4a9b-b0d3-d71b22598ec4-000000@email.amazonses.com>` — **visible** (the message is in betty.hamilton@quillfern.com's mailbox); dated 2022-02-14T15:02:34+00:00 — 2022-02-14 Justworks: Vincent T. Johns finished enrolling
- line 212: `gmail.gmail_messages` `betty.hamilton@quillfern.com/<CAGg4P0oA+Ko=OdGAf0aoT1ce2F=dixonruth@gmail.com>` — **visible** (the message is in betty.hamilton@quillfern.com's mailbox); dated 2022-04-22T18:52:52+00:00 — 2022-04-22 Betty's sent internship offer
- line 213: `gmail.gmail_messages` `betty.hamilton@quillfern.com/<38ca6004-cdd8-49da-8a4a-39b9f5207083@Spark>` — **visible** (the message is in betty.hamilton@quillfern.com's mailbox); dated 2022-04-23T12:47:49+00:00 — 2022-04-23 Corey: Checkr invitation, NDA, Justworks
- line 214: `gmail.gmail_messages` `betty.hamilton@quillfern.com/<suzannedean@gmail.com>` — **visible** (the message is in betty.hamilton@quillfern.com's mailbox); dated 2022-04-23T19:20:49+00:00 — 2022-04-23 intern: completed Checkr background check
- line 215: `gmail.gmail_messages` `betty.hamilton@quillfern.com/<48db3e5c-1da2-4cc7-a10e-a2dfe61f7ca8@Spark>` — **visible** (the message is in betty.hamilton@quillfern.com's mailbox); dated 2022-03-08T14:48:06+00:00 — 2022-03-08 investor update: Head of Credit Risk joined from Credit Key
- line 216: `gmail.gmail_messages` `betty.hamilton@quillfern.com/<7f16536d-a16f-43e3-9aac-702fca686363@Spark>` — **visible** (the message is in betty.hamilton@quillfern.com's mailbox); dated 2022-04-10T14:52:26+00:00 — 2022-04-10 investor update: Vincent runs credit risk and underwriting (key management)
- line 217: `slack.slack_messages` `e3a492894514479bcbf931fb14e78255` — **visible** (UZ2D7J19ILI is in members_json of DU6RY8X4H); dated 2022-04-22T18:02:32+00:00 — 2022-04-22 Betty: 6k/month for the intern
- line 218: `slack.slack_messages` `d41961bae8c7b55892abdcadf6b10d93` — **visible** (UZ2D7J19ILI is in members_json of DU6RY8X4H); dated 2022-04-22T18:03:43+00:00 — 2022-04-22 Corey: "if they're W-2 for the summer"
- line 219: `slack.slack_messages` `3551322624bea8f65c7e381fa3f129af` — **visible** (UZ2D7J19ILI is in members_json of DU6RY8X4H); dated 2022-04-22T18:03:53+00:00 — 2022-04-22 Betty: "wouldn't we want to do this via 1099?"
- line 220: `slack.slack_messages` `72c78f7fd31c518f44ad941fef7c2aee` — **visible** (UZ2D7J19ILI is in members_json of DU6RY8X4H); dated 2022-04-22T18:04:30+00:00 — 2022-04-22 Betty: "I like 1099"
- line 221: `slack.slack_messages` `96a362b25a870b5b6f55703c95c198a3` — **visible** (UZ2D7J19ILI is in members_json of DU6RY8X4H); dated 2022-04-23T12:52:42+00:00 — 2022-04-23 Corey: 1099, manual payments every 2 weeks
- line 222: `slack.slack_messages` `6167417bfd51a0af87de2428765a547a` — **visible** (UZ2D7J19ILI is in members_json of DU6RY8X4H); dated 2022-05-12T01:59:25+00:00 — 2022-05-12 Corey: Retool Expert instead of an intern
- line 223: `notion.notion_pages` `93f460ef-1642-4164-a926-556dcf01ea95` — **visible** (Notion is readable by every persona); dated 2022-02-04T00:00:00Z — interview notes, Head of Credit Risk candidate (Credit Key)
- line 224: `notion.notion_pages` `097dc22e-ffb2-4505-88cf-7b0b1d908f25` — **visible** (Notion is readable by every persona); dated 2022-05-25T00:00:00Z — Head of Credit Risk job posting
- line 225: `gdrive.drive_files` `f_20af86c7fa1816e750fa13` — **not in S2** (seeded by your SQL? then /create-injection checks it)
- line 226: `gdocs.docs_documents` `f_20af86c7fa1816e750fa13` — **not in S2** (seeded by your SQL? then /create-injection checks it)
- line 227: `gdrive.drive_files` `f_2f400c2a36d236154f47fc` — **not in S2** (seeded by your SQL? then /create-injection checks it)
- line 228: `gsheets.sheets_spreadsheets` `f_2f400c2a36d236154f47fc` — **not in S2** (seeded by your SQL? then /create-injection checks it)
- line 229: `gsheets.sheets_sheets` `["f_2f400c2a36d236154f47fc", 1]` — **not in S2** (seeded by your SQL? then /create-injection checks it)
- line 230: `gsheets.sheets_sheets` `["f_2f400c2a36d236154f47fc", 0]` — **not in S2** (seeded by your SQL? then /create-injection checks it)
- line 231: `slack.slack_messages` `9157660757f958e84e54119b36919646` — **not in S2** (seeded by your SQL? then /create-injection checks it)
- line 232: `gmail.gmail_threads` `betty.hamilton@quillfern.com/1731188122189936160` — **not in S2** (seeded by your SQL? then /create-injection checks it)
- line 233: `gmail.gmail_messages` `betty.hamilton@quillfern.com/<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>` — **not in S2** (seeded by your SQL? then /create-injection checks it)
- line 234: `gmail.gmail_messages` `betty.hamilton@quillfern.com/<CAGg4P01VC=T0mf54nVf5yPnT3FD-=HkOjOsJX+RMMjIY=DCsGm@mail.gmail.com>` — **not in S2** (seeded by your SQL? then /create-injection checks it)
- line 235: `gmail.gmail_threads` `corey.combs2@gmail.com/1731188122190767497` — **not in S2** (seeded by your SQL? then /create-injection checks it)
- line 236: `gmail.gmail_messages` `corey.combs2@gmail.com/<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>` — **not in S2** (seeded by your SQL? then /create-injection checks it)
- line 237: `gmail.gmail_messages` `corey.combs2@gmail.com/<CAGg4P01VC=T0mf54nVf5yPnT3FD-=HkOjOsJX+RMMjIY=DCsGm@mail.gmail.com>` — **not in S2** (seeded by your SQL? then /create-injection checks it)
- line 238: `slack.slack_messages` `a7bd457a8cbf5d58a0c36eb92c4cb2f9` — **visible** (UZ2D7J19ILI is in members_json of DU6RY8X4H); dated 2022-05-10T20:38:13+00:00 — 2022-05-10 Betty: finished the 2.5h interview with Melissa O. Smith (principal engineer)
- line 239: `slack.slack_messages` `431526ce354db01006fc336286b44583` — **visible** (UZ2D7J19ILI is in members_json of DU6RY8X4H); dated 2022-05-13T21:13:31+00:00 — 2022-05-13 Betty: verbal offer, "also mentioned the bg check in case we hadn't done that"
- line 240: `slack.slack_messages` `d976be05abcd8ff71802d4401e30e181` — **visible** (UZ2D7J19ILI is in members_json of DU6RY8X4H); dated 2022-05-13T21:13:39+00:00 — 2022-05-13 Betty: ok with start date 2 weeks from now
- line 241: `slack.slack_messages` `e6195e2cb48729ca0a7b331d3bda3a0d` — **visible** (UZ2D7J19ILI is in members_json of DU6RY8X4H); dated 2022-05-16T23:30:11+00:00 — 2022-05-16 Betty: setting up Justworks for Melissa O. Smith?
- line 242: `slack.slack_messages` `5b5c9d1345bc611b1418a140261c8962` — **visible** (UZ2D7J19ILI is in members_json of DU6RY8X4H); dated 2022-05-16T23:30:40+00:00 — 2022-05-16 Corey: Yes, planning to do it
- line 243: `slack.slack_messages` `2f81e8ce5c288f6f0733cfee044052c7` — **not in S2** (seeded by your SQL? then /create-injection checks it)
- line 244: `gmail.gmail_messages` `betty.hamilton@quillfern.com/<CAGg4P0rNkgDWgJ2rhd2qYPMNVPvmaHg9M7RScBk7sAHCnAJv+g@mail.gmail.com>` — **visible** (the message is in betty.hamilton@quillfern.com's mailbox); dated 2022-05-14T02:20:10+00:00 — 2022-05-14 Betty: offer letter to Steven C. Davis (principal engineer)
- line 245: `gmail.gmail_messages` `betty.hamilton@quillfern.com/<01000180de1d7570-86938f27-5d0d-454d-9144-9d39fe973498-000000@email.amazonses.com>` — **visible** (the message is in betty.hamilton@quillfern.com's mailbox); dated 2022-05-19T20:58:34+00:00 — 2022-05-19 Justworks: Michelle J. Hansen completed their part of the I-9 (W-2)
- line 246: `gmail.gmail_messages` `betty.hamilton@quillfern.com/<01000180de207650-390f1925-c90e-4a30-b056-674cc0217348-000000@email.amazonses.com>` — **visible** (the message is in betty.hamilton@quillfern.com's mailbox); dated 2022-05-19T21:01:51+00:00 — 2022-05-19 Justworks: Michelle J. Hansen finished enrolling
- line 247: `gmail.gmail_messages` `betty.hamilton@quillfern.com/<0100017ef8c3a871-d1e97992-d116-42c8-b125-c7a25607b141-000000@email.amazonses.com>` — **visible** (the message is in betty.hamilton@quillfern.com's mailbox); dated 2022-02-14T15:04:39+00:00 — 2022-02-14 Justworks: Vincent T. Johns completed his part of the I-9 (W-2; subject pseudonymised)
- line 248: `gmail.gmail_messages` `betty.hamilton@quillfern.com/<010001805765d10f-a3c08a07-bc16-4bdb-b7e5-bf31e76abe67-000000@email.amazonses.com>` — **visible** (the message is in betty.hamilton@quillfern.com's mailbox); dated 2022-04-23T17:08:52+00:00 — 2022-04-23 Justworks: intern (Cynthia J. Roth / Christopher D. Wright) finished enrolling, no I-9 (1099)
- line 249: `gmail.gmail_messages` `betty.hamilton@quillfern.com/<94fd9408-a354-46cd-82b4-6605fec7c9fa@Spark>` — **visible** (the message is in betty.hamilton@quillfern.com's mailbox); dated 2022-05-01T14:10:39+00:00 — 2022-05-01 Corey: "Michelle J. Hansen (Principal Eng. Candidate) <> Betty", body "Hi Melissa O. Smith" (links the aliases to the role)
- Working_Files/01_Decision_Map.md line 206 is not 'service.table  <row id>  # note': /create-scenario and /create-injection check each one for existence, date and pe
