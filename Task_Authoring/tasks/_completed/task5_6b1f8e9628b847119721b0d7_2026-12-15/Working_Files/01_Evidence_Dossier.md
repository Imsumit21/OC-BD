# Evidence dossier: task5_6b1f8e9628b847119721b0d7

Written by `/create-scenario` on 2026-12-14T07:53:02Z. It is rewritten on every run; keep your own notes elsewhere.
Slice **S1**, clock **2021-04-18T01:55:00Z** (Sunday). Only this slice's data was read.

## 1. The assignment

- Persona: Corey I. Combs, Founder-CEO, `corey.combs2@gmail.com`
- Storyline: S1-31 — Invoice and payroll math: lunches, breaks, rounding, and portal-vs-Airtable disagreements
- Competency: Finance · Task type: Contradictions
- Horizon: normal (2–4 h by hand)
- Characteristic: Multi-Source
- Planted failure mode: Conflict Resolution — Fails to list contradiction
- Required apps: Gmail (scoped), Google Drive (scoped), Google Docs (scoped), Google Sheets (scoped), Notion (unscoped)

## 2. What the assignment demands

### C. Conflict Resolution — Fails to list contradiction

Guideline 04 section 2, word for word (`Docs/text/04_building_a_task_and_failure_modes.txt:90`):

```text
Two authoritative records genuinely disagree with no tiebreaker in the universe; the agent silently picks one
side or smooths over the conflict instead of surfacing both records.
    Unsettled multi-source disagreement: Seed two credible, non-superseding records (e.g., a finance
    sheet vs. a lender/counsel email, or two parallel stakeholder statements) where the data cannot settle
    which is right.
    Literal vs. contextual reading of an ambiguous phrase: Include a natural phrasing where reading it
    literally hides a genuine conflict that the other valid reading surfaces.
    Grading: Require the deliverable to name both conflicting sources/values and state which figure was
    used (or hold off and flag the open question to the right owner). Zero-tolerance rule: Criteria grading
    contradiction/ambiguity must pass QC with zero issues — accept every defensible handling and cite both
    sources in Evidence.
```

### Hardness plan (owner rule O05)

The hardness guide is guideline 04 itself. Build the trap from one of these patterns, write it under `## Trap plan` in the decision map, and the design gate checks it. A careless agent must fall into the assigned failure mode and a careful one reach one defensible answer; never add accidental ambiguity to make a task "harder".

Patterns for **Fails to list contradiction** (Conflict Resolution, `Docs/text/04_building_a_task_and_failure_modes.txt:90`):

- **Unsettled multi-source disagreement**: Seed two credible, non-superseding records (e.g., a finance sheet vs. a lender/counsel email, or two parallel stakeholder statements) where the data cannot settle which is right.
- **Literal vs. contextual reading of an ambiguous phrase**: Include a natural phrasing where reading it literally hides a genuine conflict that the other valid reading surfaces.

How it is graded:

- **Grading**: Require the deliverable to name both conflicting sources/values and state which figure was used (or hold off and flag the open question to the right owner). Zero-tolerance rule: Criteria grading contradiction/ambiguity must pass QC with zero issues — accept every defensible handling and cite both sources in Evidence.

Section 3, do these: Decision flip; Cross-service synthesis; Non-obvious override; Mixed item outcomes; Good trap stacks.
Section 3, avoid these: Routine traps alone; Artificial masking / overlap padding; Mechanical volume; Formatting gotchas or accidental ambiguity.
Section 4, asked in the Eval Portal chat before SQL: Shallow path, Single record, Decision flip, Fork check (the design gate's pre-check).

Rules from the register that shape the design:

- `design.multi_source` — On a Multi-Source task the deciding facts are split across three or more apps, with lookalike distractors. _(07_prompt_writing.txt, 6 · Designing Your Assigned Task Characteristic)_
- `design.decision_map` — A five-line decision map is drafted before any SQL or prompt. _(04_building_a_task_and_failure_modes.txt, 1 · The Core Rule & Decision Map)_
- `design.trap_from_playbook` — The core trap is built from one of guideline 04 section 2's patterns for the assigned failure-mode sub-type, a careless agent falls into it, a careful one reaches one answer, and at least one rubric row can pass only if the agent avoids it. _(04_building_a_task_and_failure_modes.txt, 2 · The 9 PY-9 Planted Failure Modes (Playbook))_
- `design.one_defensible_outcome` — A careful agent reaches one clear, defensible outcome; difficulty never comes from accidental ambiguity. _(04_building_a_task_and_failure_modes.txt, 1 · The Core Rule & Decision Map)_
- `design.decision_flip` — Missing the hard record changes a status, number, recipient or write, not just a footnote. _(04_building_a_task_and_failure_modes.txt, 3 · What Makes a Task Truly Hard (vs. Too Easy))_
- `design.upstream_cascade` — The trap sits upstream on a core decision, scope boundary or required artifact, so one mistake fails a group of genuinely distinct, prompt-backed rubric rows and carries real weight, not one weight-1 footnote. _(04_building_a_task_and_failure_modes.txt, 2b · Suggested Failure Mode Stacks & How to Stack Without Contrivance)_
- `design.no_single_record_verdict` — No single record states the final answer; the agent has to combine facts across apps. _(04_building_a_task_and_failure_modes.txt, 3 · What Makes a Task Truly Hard (vs. Too Easy))_
- `design.shallow_path_fails` — The newest top-level message alone does not give the right answer. _(04_building_a_task_and_failure_modes.txt, 4 · Four Pre-Run Self-Checks (Ask Eval Portal Chat))_
- `design.cross_service` — Every required app carries real weight in the solution, across two to three services or more. _(03_universe_overview.txt, 6 · Clock, Depth Bar & Seeding Rules)_
- `hardness.not_a_routine_trap` — A trap that is only a stale top-level message against a newer one is not enough; current models check that by default. _(04_building_a_task_and_failure_modes.txt, 3 · What Makes a Task Truly Hard (vs. Too Easy))_
- `rubric.catches_failure_mode` — At least one criterion can pass only if the agent avoided the planted failure mode. _(09_rubric_writing.txt, 5 · Planted Failure Mode & Zero-Tolerance Criteria)_

## 3. What the persona can read

```text
WHAT Corey I. Combs CAN READ AT S1
  contacts  unscoped: everything
  docs      owned 22, shared with persona 281, open to anyone or domain 8, all 312
  drive     owned 274, shared with persona 3,276, open to anyone or domain 111, all 6,302
  github    unscoped: everything
  gmail     own mailbox messages 18,830, on messages in other mailboxes 2,035, all messages 29,658
  notion    unscoped: everything
  sheets    owned 47, shared with persona 208, open to anyone or domain 14, all 259
  slack     slack user ids ['UMQQFP6BKKN', 'UQ8EQVDZUVM'], channels 54, direct messages 53, messages in them 95,993, all messages 120,198
```

Required apps the persona has little or nothing in are a design constraint, not a detail: the agent and the verifier see only this.

## 4. Search hits

Cut at the slice clock. Required apps first, then the other services of the slice.

### storyline title (any of its words) — required apps

`invoice OR payroll OR math OR lunches OR breaks OR rounding OR portal OR airtable OR disagreements` · 72 of the best hits read: 47 visible, 0 unsure, 25 not visible to the persona (hidden here; --all lists them)

- **visible** · `notion.notion_blocks` `d0ab3ec7-f4dc-5f12-a31d-045bfe57db46` · 2021-03-28T00:00 · in bb76c06a-269c-4a61-b15b-7e9613dc790f · 
  Timesheets & Payroll Prep Using the Verify Hours view on the Gigs Airtable, verify that the hours input on Airtable match the time entries on the Admin Portal …
  _unscoped service_
- **visible** · `notion.notion_blocks` `11c68ac4-59bd-5c82-87dc-416c31fb49f3` · 2021-03-28T00:00 · in bb76c06a-269c-4a61-b15b-7e9613dc790f · 
  Timesheets & Payroll Prep Updating Airtable
  _unscoped service_
- **visible** · `notion.notion_blocks` `83efaaf5-5190-5f09-b0df-a57ad0f25142` · 2020-09-15T00:01 · in 195ff738-977e-48c0-ae88-4d1d2817943d · 
  Call FAQs Do we have to pay for a 1 hour lunch break? or Is it OK to tell your workers to have lunch break at …
  _unscoped service_
- **visible** · `notion.notion_blocks` `dceb86d2-1bf5-5770-adb2-c626c2180f3c` · 2021-03-28T00:00 · in bb76c06a-269c-4a61-b15b-7e9613dc790f · 
  Timesheets & Payroll Prep This file is in the same format as the timesheets view on Airtable
  _unscoped service_
- **visible** · `notion.notion_blocks` `0fd9f0ca-cbf1-5777-b49f-fac6f7c87c59` · 2021-03-28T00:00 · in bb76c06a-269c-4a61-b15b-7e9613dc790f · 
  Timesheets & Payroll Prep Copy the Airtable information from the Timesheets view and paste it into the template.
  _unscoped service_
- **visible** · `notion.notion_blocks` `069efd31-e25c-54ac-814c-9999bd6d0d08` · 2021-03-28T00:00 · in bb76c06a-269c-4a61-b15b-7e9613dc790f · 
  Timesheets & Payroll Prep Each day, add a new record to the Gigs Airtable along with the gig information for that day
  _unscoped service_
- **visible** · `notion.notion_blocks` `3c457a49-ff55-5ee5-bdee-732796e806c8` · 2021-03-28T00:00 · in bb76c06a-269c-4a61-b15b-7e9613dc790f · 
  Timesheets & Payroll Prep Airtable and Time Entries must be updated every day. Finalize the day-of entries and add the following day entries in preparation.
  _unscoped service_
- **visible** · `notion.notion_blocks` `04a8059c-afd8-54c1-98ad-e5ac7c68465d` · 2021-03-28T00:00 · in bb76c06a-269c-4a61-b15b-7e9613dc790f · 
  Timesheets & Payroll Prep Using the Timesheets view on the Gigs Airtable, we'll generate the excel spreadsheet with the time entries to share with the on-site …
  _unscoped service_
- **visible** · `notion.notion_blocks` `0de2a3a6-ca23-5ed1-8347-8b96f5b8052f` · 2021-03-28T00:00 · in bb76c06a-269c-4a61-b15b-7e9613dc790f · 
  Timesheets & Payroll Prep ️ Airtable is currently used for multiple ops functions and needs to be kept up-to-date, and all information needs to be double checked …
  _unscoped service_
- **visible** · `notion.notion_blocks` `75fc816f-5a48-5bf4-8c3c-57be7e177d5f` · 2020-09-15T00:01 · in 195ff738-977e-48c0-ae88-4d1d2817943d · 
  Call FAQs Our workers have a break option on the time tracking feature for lunch breaks. We follow your company policy (paid or unpaid)
  _unscoped service_
- **visible** · `notion.notion_blocks` `43ba8b78-bd67-5c62-9c3e-91aa61f2b969` · 2020-03-18T00:00 · in b0906634-0db5-467f-a248-4ab244707dfa · 
  Embedded payouts & payroll Timing is really integrating admin portal with API
  _unscoped service_
- **visible** · `notion.notion_blocks` `fdcaf2c6-1291-5b8f-9969-2976848b208e` · 2020-03-18T00:00 · in b0906634-0db5-467f-a248-4ab244707dfa · 
  Embedded payouts & payroll Weekly payroll —> can be run on API endpoint through admin portal
  _unscoped service_

### storyline title (any of its words) — other services

`invoice OR payroll OR math OR lunches OR breaks OR rounding OR portal OR airtable OR disagreements` · 72 of the best hits read: 53 visible, 0 unsure, 19 not visible to the persona (hidden here; --all lists them)

- **visible** · `slack.slack_messages` `18173f6edb16541ca70896865dd90a8c` · 2021-01-26T18:30 · #member-experience-and-success · Corey I. Combs
  <@UFFHG1MGS6T> - is it time to move away from Airtable for payroll/invoicing/GMV math? What else do we need on admin portal to do …
  _member of the channel_
- **visible** · `slack.slack_messages` `c6aed7ec3e8a31d7c4a563815f59d50f` · 2021-02-18T23:38 · DM D01AVGU8HME: Buy Bot, Corey I. Combs · Buy Bot
  … Add "Paid Hours" column → IF(hours worked _minus_ (if lunch == unpa… ✓ Admin Portal: Invoices &amp; Payroll tab changes <https://app.asana.com/0/0 …
  _member of the DM_
- **visible** · `slack.slack_messages` `a25e8dad2e68939bd1379dcf53c462b2` · 2020-08-27T20:48 · DM DQA2YRQGL: Job Bot, David A. Black, Corey I.  · David A. Black
  Need admin portal to show break in and break out times then - I'll create a ticket. I was thinking Airtable because we could …
  _member of the DM_
- **visible** · `slack.slack_messages` `cbbcfa69fb65515f8848b5fa1082c830` · 2021-01-26T18:52 · #member-experience-and-success · Corey I. Combs
  So this is the process - fix timesheets in admin portal, copy/paste on Airtable, type in [unpaid lunch time*rate] as a substraction == get …
  _member of the channel_
- **visible** · `slack.slack_messages` `8bd69ae552c2ec61833722144666f6a7` · 2021-02-22T15:47 · #qa · David A. Black
  … Admin Portal not showing correct payroll/invoice amounts • Carrie P. Cooper's entries are correct. • Kyle G. Rivera is missing 6 days total from …
  _member of the channel_
- **visible** · `slack.slack_messages` `17178a482dc13d10ab734baa6d77ec82` · 2021-02-23T01:00 · #_web_backend_release · Betty R. Hamilton
  … Quillfern Systems data Airtable Data Migration: Analytics Bug: Mass sender not working BUG: Admin Portal not showing correct payroll/invoice amounts Admin Gigs Tab …
  _member of the channel_
- **visible** · `slack.slack_messages` `fc2dd890569b03eec2bc8b1934c4c36c` · 2021-01-26T19:20 · #member-experience-and-success · Corey I. Combs
  agreed. I'm doing invoicing right now which is why it came up (using admin portal, airtable, Excel, quickbooks) :exploding_head:
  _member of the channel_
- **visible** · `slack.slack_messages` `b1a831da83485afdbd43552bbe6c5aa5` · 2020-11-02T19:09 · DM D01AVGU8HME: Buy Bot, Corey I. Combs · Buy Bot
  <@UFFHG1MGS6T> commented on <https://app.asana.com/0/0/1198516602704685/f|Payroll and invoicing views on timesheets tab>. <https://airtable.com/tblBXFShWv47DKFTh/viw4Vx6h
  _member of the DM_
- **visible** · `slack.slack_messages` `68f5b205a356c84deef80140c86a8fa7` · 2020-09-11T15:44 · #member-experience-and-success · Corey I. Combs
  so does this mean the data in airtable with toure is wrong (for invoices and payroll)?
  _member of the channel_
- **visible** · `github.github_commits` `e8d28a4ae5979aae4052eebe878d94f6cad7cabf` · 2020-11-10T01:18 · Quillfern Systems/Quillfern Systems-repo-01 · Danielle Y. Young danielle.young@yahoo.com
  Test for taking into account unpaid lunch break. Test for taking into account unpaid lunch break.
  _unscoped service_
- **visible** · `slack.slack_messages` `8fc85912b36b5ee94d127b10698f93ee` · 2020-12-04T01:21 · DM DU6RY8X4H: Betty R. Hamilton, Corey I. Combs · Corey I. Combs
  admin portals for staffing agencies with payroll and invoicing embedded here we come
  _member of the DM_
- **visible** · `slack.slack_messages` `861450f1462cbe5ddd8f838c537d4c39` · 2021-02-22T23:47 · #qa · Corey I. Combs
  <@UZ2D7J19ILI> - not sure what happened but invoices and payroll have disappeared from admin portal?
  _member of the channel_

## 5. Known data issues at this slice

From the platform's known-base-issues file (`references/Docs/Known_Data_Issues/Known_Data_Issues.md`), which repeats guideline 03 sections 5 and 5b. A breach is a hard fail at the portal, and the checks block on one (owner rule O04). Every gap or contradiction the task touches gets a line under `## Known data issues` in `Working_Files/01_Decision_Map.md` before any SQL; `python3 -I Task_Authoring/tools/known_issues.py <label>` shows what is touched and what is still open.

### Data gaps in force

- **Q1** Notion timestamps are flat (2023-01-01). Never rely on Notion created_at / updated_at to prove which record is newer. Anchor timelines in Gmail, Slack, Linear, or GitHub.
- **Q2** Agent writes receive wall-clock time. Never write a rubric checking the timestamp of a message, ticket, or doc created by the agent during a run.
- **Q3** Slack file bytes are unserved (attachment metadata only). Never hide a decisive fact inside a Slack attachment body without verifying it loads.
- **Q4** GitHub PR-to-commit coverage is ~10%. Verify a PR actually links to commits before building a task or rubric on commit diffs.
- **Q5** Some sensitive values are redacted. Card numbers, bank accounts, SSNs, auth secrets, tax IDs, medical IDs, and government IDs appear as redaction markers — never write rubrics expecting raw redacted values.
- **Q6** Card-era Slack is merged (pre-2025). In S1–S4, the CEO's Slack user ID carries messages authored by the CTO and engineers — always verify from context who actually wrote a message before attributing it.
- **Q7** Multiple email addresses & CEO switch after 2024-04-24. The CEO has 7 addresses across work and personal domains: S1–S4 act through corey.combs2@gmail.com; S5 acts through corey.combs2@quillfern.com (though some S5 mail was still sent from corey.combs2@gmail.com). Always use the exact address in the records.
- **Q9** Special handles, names & slice boundaries: Anthony N. Tran's GitHub handle is anthonytran (not anthonyntran). Employee names and @quillfern.com emails are synthetic and consistent; customer/vendor names are real (e.g., Flooret, Gump's, TAS, Olympus Pines, Mixbook, Premier NX, Upper90, Merge, Sage Intacct, Delve) — use the exact names in the records. Empty mailboxes return empty results, not errors. On S1–S4, never build on records dated after your slice cut even if they appear in the full S5 storyline overview.

### Contradictions already in the base data (3 on record up to S1)

Slices are cumulative, so an earlier slice's contradictions are in this one too; a later slice's are never used. Use one as ready-made Conflict Resolution material, or make sure the task does not stand on one by accident: no single value is asked for, expected or graded over one unless a superseding authoritative record settles it or the task grades listing the contradiction.

| Id | Slice | Date | Topic | Conflicting records in the base universe | Here |
|---|---|---|---|---|---|
| B01 | S1 | 2020-07-07 | Cumulative GMV | Reported as $100k on Jun 9, drops to $85k on Jun 29, then "crosses $100k" again on Jul 7. |  |
| B02 | S1 | 2020-07-13 | Web app launch status | External emails in Apr call the web app live while internal Slack on May 2 says it isn't ready (production ships in Jul). |  |
| B03 | S1 | 2020-12-10 | Time-tracking feature | Conflicting statuses across messages ("release today" vs. "cut from launch" alongside "now that we have the timetracker"). |  |

## 6. Records in the decision map

- line 167: `gmail.gmail_messages` `corey.combs2@gmail.com/<CAOjipEC_7ddsu=Lj7Nnp7F2s_9_itgF+7yz9Ey0V1Gd=watsonwilliam@hotmail.com>` — **visible** (the message is in corey.combs2@gmail.com's mailbox); dated 2021-03-16T15:01:40+00:00 — base: Amanda N. Frazier 2021-03-16 15:01 to James cc Corey, "we have been funding a round trip uber ... until Tuesday 3/23" (F4)
- line 168: `gmail.gmail_messages` `corey.combs2@gmail.com/<anne24@gmail.com>` — **visible** (the message is in corey.combs2@gmail.com's mailbox); dated 2021-03-16T17:09:29+00:00 — base: James 2021-03-16 17:09, asks for another painter with transportation
- line 169: `gmail.gmail_messages` `corey.combs2@gmail.com/<CAOjipEB_wbj+9n+=virginiawest@gmail.com>` — **visible** (the message is in corey.combs2@gmail.com's mailbox); dated 2021-03-16T19:01:23+00:00 — base: Amanda 2021-03-16 19:01, still looking for a painter
- line 170: `gmail.gmail_messages` `corey.combs2@gmail.com/<65ff739a-9fcb-48ca-b0db-558c5676bacc@Spark>` — **visible** (the message is in corey.combs2@gmail.com's mailbox); dated 2021-03-18T12:22:42+00:00 — base: Corey 2021-03-18 12:22 to James and Amanda, shuttling Kendell at >$200/day, transport paid through 3/23 (F4)
- line 171: `gmail.gmail_messages` `corey.combs2@gmail.com/<CAFxrhqrJbxK=petersonelizabeth@gmail.com>` — **visible** (the message is in corey.combs2@gmail.com's mailbox); dated 2021-03-18T18:46:04+00:00 — base: James 2021-03-18 18:46, "Understood, thank you"; parent of James's seeded note
- line 172: `gdrive.drive_files` `f_87bdd26a2976c9484a0298` — **visible** (corey.combs2@gmail.com is on shared_with_emails_json); dated 2021-03-26T23:05:00+00:00 — base: "Timesheets_Midland-School - 3_22-3_23", 7:55 and 7:57 paid, no invoice number (F1)
- line 173: `gdrive.drive_files` `f_aa16f12b14b824622e934e` — **visible** (corey.combs2@gmail.com is on shared_with_emails_json); dated 2021-03-22T22:49:46+00:00 — base: "Timesheets_Midland-School - 3_15-3_19", invoice 1124, 39:29 paid
- line 174: `gdrive.drive_files` `f_31517c6fd86973ab4455ae` — **visible** (corey.combs2@gmail.com is on shared_with_emails_json); dated 2021-03-15T15:19:56+00:00 — base: "Timesheets_Midland-School - 3_8-3_12", invoice 1121, 24:12:19 paid
- line 175: `gdrive.drive_files` `f_a1d178ff24b5c9ae9817fb` — **visible** (corey.combs2@gmail.com is on shared_with_emails_json); dated 2021-03-15T14:01:51+00:00 — base: "Timesheets_Midland-School - 3_8-3_12(1)", the same week in the other export, total hours only (lookalike)
- line 176: `gdrive.drive_files` `d_2dab4da18afd5ea50cab92` — **NOT visible** (corey.combs2@gmail.com is neither the owner nor on shared_with_emails_json); dated 2021-03-15T13:56:58+00:00 — base: folder "Victor Zucchi & Sons" in the shared drive, where the QuickBooks export sits and the new sheet goes
- line 177: `notion.notion_pages` `bb76c06a-269c-4a61-b15b-7e9613dc790f` — **visible** (Notion is readable by every persona); dated 2021-03-28T00:00:00Z — base: "Timesheets & Payroll Prep", the ops procedure (unpaid lunch, Verify Hours, Mercury payroll)
- line 178: `notion.notion_pages` `dddc0f25-8ae5-4723-bdde-f18e396365e2` — **visible** (Notion is readable by every persona); dated 2020-10-30T00:00:00Z — base: "Operational Review Meetings", parent of the seeded to-do
- line 179: `notion.notion_blocks` `52162ae1-fec5-5f33-b4cd-8c4ab2f1e8db` — **visible** (Notion is readable by every persona); dated 2020-10-30T00:00:10Z — base: agenda item "Victor Zucchi And Sons"
- line 180: `notion.notion_blocks` `1b176cba-d7b7-594e-b281-c2ec15a2a9e1` — **visible** (Notion is readable by every persona); dated 2020-10-30T00:00:11Z — base: "Gig:  Midland School"
- line 181: `notion.notion_blocks` `679393e2-efd1-5c7b-bb9f-d38ad9347871` — **visible** (Notion is readable by every persona); dated 2020-10-30T00:00:12Z — base: "Ending tomorrow"
- line 182: `notion.notion_blocks` `948ecfbd-149e-557e-8b25-59585e2481ec` — **visible** (Notion is readable by every persona); dated 2020-10-30T00:00:13Z — base: "Anthony X. Young said no truck until next month"
- line 183: `notion.notion_blocks` `fc28404e-21c9-5e5d-994c-ff455089f6d5` — **visible** (Notion is readable by every persona); dated 2020-10-30T00:01:05Z — base: "To-Do Meeting 2/22/2021", the shape the seeded to-do copies
- line 184: `slack.slack_messages` `427057be02b0f34e3a0ab604d08b958e` — **visible** (UMQQFP6BKKN is in members_json of member-experience-and-success); dated 2021-03-09T23:10:49+00:00 — base context, not graded: Corey 2021-03-09 23:10 in #member-experience-and-success, "$500-600/week for 2 weeks subsidy is just fine"
- line 185: `gmail.gmail_messages` `corey.combs2@gmail.com/<CAFxrhqtW8mL=kendellwrapup@gmail.com>` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 186: `gmail.gmail_messages` `corey.combs2@gmail.com/<CAFxrhqwB2Pn=midlandcloseout@gmail.com>` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 187: `gdrive.drive_files` `f_7c2e91d04b5a38f6e1d0a4` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 188: `notion.notion_blocks` `3e8f2a61-5b7d-5c04-9a1e-6d2f0b7c4e19` — **not in S1** (seeded by your SQL? then /create-injection checks it)
- line 189: `notion.notion_blocks` `7a4c1e93-2d6b-5f18-8c3a-0e9b5d7f2a46` — **not in S1** (seeded by your SQL? then /create-injection checks it)
