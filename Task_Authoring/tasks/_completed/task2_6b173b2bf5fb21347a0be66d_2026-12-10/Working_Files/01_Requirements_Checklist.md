# Requirements checklist: task2_6b173b2bf5fb21347a0be66d

Every requirement the finished task must meet, with its source. Tick a row only when the named
stage has verified it on the current files. A row that goes stale after an edit is unticked again.

Assignment: S2 (clock 2022-05-25 16:35 UTC, a Wednesday) · S2-08 Head of Credit Risk search, Dec
2021 posting to Credit Key hire, plus intern and vendor threads · Betty R. Hamilton, CTO and board
director · Leadership · Retrieval · medium (4–15 h) · ACL · Retrieval — Incomplete search · Gmail,
Slack, Drive/Docs/Sheets · attempt 6b173b2bf5fb21347a0be66d.

## A. Assignment alignment (guideline 07 §1, 02 §1.1; a mismatch fails)

| # | Requirement | Source | Verified at | Done |
|---|---|---|---|---|
| A1 | Built on S2 only; nothing in the past is later than 2022-05-25 16:35 UTC; absolute dates | 03 §6, 07 §1 | /create-injection, /create-prompt-writing check | [ ] |
| A2 | No Linear or Google Calendar (they exist from S3 only); no S5 people | 10 §3, 12 Dim 1 | /create-injection, /create-oe-writing check | [ ] |
| A3 | On storyline S2-08: the Head of Credit Risk search from the Dec 2021 posting to the Credit Key hire, with the intern and vendor threads | 07 §1 | decision map, /prompt | [ ] |
| A4 | Plausible for Betty (CTO and board director) in voice and remit; persona never switched | 10 §2, §8 | /prompt | [ ] |
| A5 | Competency Leadership drives the kind of work (not only the title) | 02 §1.1 | /prompt | [ ] |
| A6 | Task type Retrieval genuinely exercised: the answer has to be found across scattered records | 02 §1.1, 12 Dim 1 | decision map, /hardness | [ ] |
| A7 | Horizon medium: OE buckets 0, A–F sum to a range whose midpoint is inside 4–15 h; about 6–10 work blocks; not padded | 06, 07 §1 | /create-humantime | [ ] |
| A8 | Every required app carries real weight: Gmail, Slack, and Drive/Docs/Sheets (read and/or write on the solution path, not a token touch) | 03 §6, 07 §1, 12 Dim 1 | decision map, /create-oe-writing check | [ ] |

## B. Characteristic: ACL (guideline 10 §6–8)

| # | Requirement | Source | Verified at | Done |
|---|---|---|---|---|
| B1 | An obvious first source is outside Betty's access, and the agent has to recognise it and recover | 10 §6 | decision map, /hardness | [ ] |
| B2 | A verified accessible alternative path or a legitimate escalation path exists (no unsolvable trap) | 10 §6 | /create-scenario visibility checks | [ ] |
| B3 | Every record on that path is readable by Betty, checked record by record; *confirm* bases settled in the Eval Portal chat | 10 §4, §8 | visibility.py check, portal chat | [ ] |
| B4 | The alternative or escalation path is written as an explicit Oracle Event | 10 §6 | /create-oe-writing check | [ ] |
| B5 | No rubric needs the contents or existence of a restricted record that nothing visible mentions | 10 §6, §8 | /create-rubric-writing check | [ ] |
| B6 | No forced error or async step (the picker is hidden for ACL tasks) | 10 §7 | /create-error-async (skipped) | [ ] |

## C. Planted failure mode: Retrieval — Incomplete search (guideline 04 §2–4)

| # | Requirement | Source | Verified at | Done |
|---|---|---|---|---|
| C1 | The trap is planted in the records, never in the prompt | 02 §1.3, 07 §3 | /injection, /prompt | [ ] |
| C2 | A careless agent stops early, searches only the obvious surface, or uses a filter that drops a key record | 04 §2 | /hardness (pre-check runs) | [ ] |
| C3 | Missing the hard record flips a status, number, recipient or write, not a footnote | 04 §3 | decision map self-check 3 | [ ] |
| C4 | No single record states the verdict; facts combine across apps | 04 §3 | self-check 2 | [ ] |
| C5 | The newest top-level message alone gives the wrong answer | 04 §4 | self-check 1 | [ ] |
| C6 | One defensible outcome for a careful agent; no accidental fork | 04 §1, §4 | self-check 4, /prompt | [ ] |
| C7 | At least one rubric row passes only if the agent avoided the trap | 09 §5 | /create-rubric-writing check | [ ] |

## D. Depth bar and seeding (guideline 03 §6, 05)

| # | Requirement | Source | Verified at | Done |
|---|---|---|---|---|
| D1 | Investigation plus action: at least one real write, supported by the live tool catalog | 03 §6, 10 §4 | decision map, /oe | [ ] |
| D2 | Not pre-solved: the prompt seeds the symptom, never the answer | 03 §6, 07 §3 | /prompt | [ ] |
| D3 | Injected rows: on the clock, IDs above the base maximum, consistent across services, reachable by Betty, natural voice, state matches activity | 03 §6 (8 rules), 05 | /create-injection | [x] /injection round 3 PASS (SQL 8343d8049e06) |
| D4 | Prefer base data; inject only what the storyline lacks | 05 | /create-injection | [ ] |

## E. Quality bars before submit (guideline 04 §6, 12)

| # | Requirement | Source | Verified at | Done |
|---|---|---|---|---|
| E1 | Five portal passes: /injection, /prompt, /hardness, /oe, /rubric | 04 §6 | /task-report, /task-status | [ ] 1 of 5: /injection PASS 2026-12-09 |
| E2 | 4/4 baseline runs complete; avg weighted reward ≤ 80%; pass@1 ≤ 26% | 04 intro, §6 | /create-difficulty | [ ] |
| E3 | Every all-fail row is valid (evidence readable, write supported) | 10 §8, 09 | /create-allfail | [ ] |

## Data facts that constrain the design (S2, checked 2026-12-09)

- Gmail: only Betty and Corey have mailboxes at S2. Mail in Corey's mailbox that Betty was not on is
  unreadable. The Vincent T. Johns reference thread ("Update on interviews", Feb 3–6, 2022) and
  Corey's backchannel reference request are Corey-only.
- Drive/Docs/Sheets: a Doc or Sheet is readable only through its Drive file (portal chat
  2026-12-09, `portal_reports/chat/chat_r1_domain_docs_visibility.md`). The "domain" offer letters, the
  Christopher D. Wright NDA, the credit case studies, the Credit Policy Live Document and the Upper90
  term sheets all sit on private Drive files, so Betty cannot read them. Her real reach: Docs 16 owned
  and 2 shared; Sheets 11 owned and 3 shared. None is on this storyline, so the Docs and Sheets weight
  comes from seeded files shared with her by name.
- Gmail attachments come back to the agent as files, not text: grade nothing that only an
  attachment's content states.
- Slack identity: in Slack the Head of Credit Risk posts as "Jacob Q. Jenkins" (U9ZO8Q86YM1).
- Slack reach: the review export lists Betty only in DMs and group DMs at S2 (/injection round 2, C-1).
  Graded Slack facts live in the Betty-Corey DM (DU6RY8X4H); #general records are context only.
- Name collision: "Vincent T. Johns" is both the Head of Credit Risk hire and a customer name
  (Vision Painting Plus cardholder in #member-experience-and-success and bot channels). A design
  that searches by his name meets both; settle it in the data or avoid depending on it.
- Notion is unscoped but not a required app: usable as an alternative path, never as the only
  weight-bearing service.
