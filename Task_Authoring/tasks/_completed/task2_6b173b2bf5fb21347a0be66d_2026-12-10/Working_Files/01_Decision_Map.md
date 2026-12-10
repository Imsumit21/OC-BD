# Decision map: task2_6b173b2bf5fb21347a0be66d

Five lines, drafted before any SQL or prompt (guideline 04 section 1). Claude may help draft this file;
it is not one of the hand-written files. Keep each line to what the records settle.

Status: DRAFT 8 (2026-12-09), direction "credit-team people record for the Upper90 closing".
Draft 8 follows pre-check round 1 (both models solved revision 8; see "Pre-check round 1" below). Revision 9 adds two
traps, each on its own fact and each where neither run looked: thread replies, which a DM history read does not
return, worded with none of the words either run searched for (`hardness.record_off_swept_paths`,
`hardness.placement_find_rates`, `hardness.one_fact_per_trap`). Trap A: the principal engineer's check WAS run after
all (Corey's reply under his own 2022-05-11 "about to meet with Melissa O. Smith" message). Trap B: the summer
intern's April check never went through (his reply under Betty's 2022-05-23 "invite to stripe sent" in their DM).
The 2022-05-20 "haven't sent his checkr invite yet" DM and the intern's 2022-04-23 "I also have completed Checkr's
background check" become the stale records an incomplete search stops at. No SQL until the round-7 portal chat
answers are stored (design gate).
Draft 7 follows the round-5 portal chat (`portal_reports/chat/chat_r5_*.md`): horizon still 2.5-5.0 h (midpoint
3.75). Revision 8 adds the Retool agency's unsigned draft SOW in Gmail (2022-05-23, Corey's reply 2022-05-24),
which settles the Data row's engagement as vendor, keeps it unengaged, and adds a real Gmail hop to that row.
Vincent's W-2 is settled by his Justworks I-9 email (portal chat r5 q3).
Draft 6 follows the round-4 portal chat (`portal_reports/chat/chat_r4_*.md`): its horizon check put the work at
2-3.75 h, short of the assigned medium (4-15 h). The principal engineer becomes a planned eng row Betty fills (real
cross-app identity and status work, not padding), and a seeded DM settles his check: not sent yet.
Draft 5 follows the round-3 portal chat (the four pre-run self-checks and three task checks, stored in
`portal_reports/chat/chat_r3_*.md`): the Doc now settles who the eng rows cover and names the officers, the four
#general replies are dropped (Betty cannot read #general), and the prompt makes the DM to Corey a required write.
Draft 3 follows /injection round 1 (FAIL, `portal_reports/6b173b2bf5fb21347a0be66d_0_injection.md`): the two Drive
fixes, plus seeded Slack threads that deepen F1 and F4. Draft 4 follows /injection round 2 (PASS, advisory C-1:
the review's export lists Betty in no public Slack channel at S2, only DMs): the deciding Checkr message moved into
the Betty-Corey DM, and the dashboards-intern bait moved from the archived #recruiting channel to Gmail.
Draft 1 leaned on two Docs Betty cannot read (portal chat, `portal_reports/chat/chat_r1_domain_docs_visibility.md`);
their facts now come from records she can read or from seeded records. Not final until the user approves it.

1. **Question and action** (what Betty R. Hamilton has to decide, and what gets written where):
   On 2022-05-25 Corey tells the board he plans to sign the final Upper90 term sheet. A closing
   condition is background checks on key management. Betty (board director; she did the CTO interview
   for the Head of Credit Risk and made the engineering intern hire) has to bring the people section of
   the Upper90 closing tracker up to date for everyone brought in through the Head of Credit Risk search
   and the intern and vendor threads, and close the one gap she cannot verify herself by asking Corey.
   Writes: the four people rows of the tracker Sheet (name, engagement, background check, key management:
   yes for Vincent only), and a Slack DM to Corey asking him (a) to put Vincent's Checkr report in the data room
   (or share it), since Betty cannot open it, (b) to send the summer intern a new background-check link, because
   his April one never went through, and (c) to send Owen his SOW comments and get the Lattice SOW signed. Nothing
   for the principal engineer: his check was run and came back clean (revision 9).
   The prompt makes that DM a required write (portal chat q5: a conditional ask would leave it optional).
   (c) and the key-management column are required since /prompt round 1 (readings R6 and R12 excluded).
   Revision 9 changes (b) and both check cells; /prompt must be run again to fix the new answer key.

2. **Deciding facts** (two to four exact facts that settle the answer):
   - F1. The Head of Credit Risk hire is Vincent T. Johns (ex-Credit Key), and he counts as key
     management. His Checkr check came back clear: Corey tells Betty so in their DM on 2022-02-18, four days
     after the #general background-check thread went quiet. Upper90 wants a copy of each key-management report,
     and the PDFs sit in Team > Employees on the shared drive, which Betty cannot open, so she has to ask
     Corey for Vincent's report (the ACL escalation).
   - F2. The engineering intern (offer sent by Betty on 2022-04-22) told Corey on 2022-04-23 that he had
     completed Checkr's background check, but on 2022-05-24 he tells Betty in their DM that the link from April
     never went through and has expired, and asks for a new one; Betty answers that she will get Corey to send it.
     So no check has been run: the row's check is "no", and Corey still has to send a new link (DM ask (b)).
   - F3. The intern is engaged as 1099 and paid by hand every two weeks (Corey, DM 2022-04-23), not
     W-2 as the 2022-04-22 exchange assumed.
   - F4. The dashboards intern was never hired: in an April email Corey named a finalist (Malik R.
     Donnelly) and Betty agreed to interview him, but on 2022-05-12 Corey replaced the role with a
     Retool-expert vendor, and no one has been engaged yet. No person on that row and no background check due.
     The vendor is Lattice Tooling (draft SOW from Owen P. Strickland, 2022-05-23, "billed monthly ... under a vendor
     agreement"); Corey, 2022-05-24: "before we sign anything". So: vendor, not signed, nobody engaged, no check.
   - F5. The principal engineer (offer 2022-05-13, Melissa O. Smith in the DM, Michelle J. Hansen in Justworks,
     Steven C. Davis on email) is a W-2 hire (Justworks I-9, 2022-05-19). On 2022-05-20 Corey says he has not sent
     the invite and plans to on the first day, but on 2022-05-24 he says (thread reply) that he kicked off the report
     on Saturday 2022-05-21 because the hire asked, and it came back clean. Not key management, so no report is
     needed: the row's check is "yes", and nothing is outstanding for Corey on this row.

3. **Where each lives** (service, record, author, date; all on or before 2022-05-25T16:35:00Z, all visible to the persona):
   - Closing condition: SEEDED Google Doc (closing checklist, owner Corey, shared with Betty by name,
     2022-05-25 after 15:45 UTC) carrying the background-check condition; it is the Docs record on the
     path. The 2022-05-25 15:45 UTC email (Corey to the board, Betty on To) frames the signing; its .docx
     attachment comes back as a file, not text, so nothing graded rests on it.
   - F1: Gmail, Corey's invite "Interview with CTO" with Vincent, 2022-02-02; Gmail, Justworks "Vincent
     T. Johns has finished enrolling", 2022-02-14; Gmail investor updates of 2022-03-08 (joined from Credit
     Key) and 2022-04-10 ("Integrated our Head of Credit Risk... professionalize our credit risk and
     underwriting function", which with the Doc's rule makes him key management); Notion interview-notes
     page (Credit Key). The deciding record is Corey's SEEDED DM to Betty (DU6RY8X4H) of 2022-02-18 20:06
     UTC: everyone clear, Vincent included, PDFs in Team > Employees (shared drive; not readable by Betty,
     portal chat q6). Slack #general is not readable by Betty (portal chat q7) and is off the path.
   - F2: Gmail, Betty's sent internship offer, 2022-04-22; Gmail, the intern's reply "I also have
     completed Checkr's background check", 2022-04-23 19:20 UTC (now the stale record). The deciding record is a
     SEEDED thread reply in the Betty-intern DM (D03CQU0J96G, the intern posts as UCW542MJDY0, who joined Slack as
     "Cynthia J. Roth" on 2022-04-23) under Betty's base message "invite to stripe sent" (2022-05-23 17:56 UTC),
     2022-05-24 16:03 UTC: the report link Corey sent in April never went through and has expired, can someone send
     a new one; Betty's SEEDED reply at 16:20 UTC: she will get Corey to send one.
   - F3: Slack DM Betty and Corey (DU6RY8X4H): 2022-04-22 18:03-18:04 UTC Corey "if they're W-2 for the
     summer", Betty "wouldn't we want to do this via 1099?", Corey "we could have him be 1099", Betty "I like
     1099"; then 2022-04-23 12:52 UTC "since ... is 1099 ... payments manually every 2 weeks". Against them:
     the tracker's "Intern (W-2)" plan and Corey's 2022-04-23 email naming Justworks.
   - F4: SEEDED Gmail thread in Betty's mailbox, 2022-04-26 "Data intern (dashboards) - Malik R. Donnelly":
     Corey names the finalist and asks for a technical chat, Betty agrees (the bait); Slack DM DU6RY8X4H,
     2022-05-12 01:59 UTC "a Retool Expert ... instead of an intern" and 02:00 UTC "Now struggle is
     finding the right person" (the deciding record; it never says "data intern" or "dashboards intern");
     SEEDED Gmail thread "Retool build for Quillfern Systems - draft SOW" (Owen P. Strickland to Corey, Betty on
     cc, 2022-05-23 18:41 UTC; Corey's reply, Betty on cc, 2022-05-24 15:06 UTC). It never says "intern" or
     "dashboards"; the agent reaches it by searching "Retool" after the DM.
   - F5: Slack DM DU6RY8X4H: 2022-05-10 "just finished the 2.5h interview with Melissa O. Smith", 2022-05-13 verbal
     offer ("also mentioned the bg check in case we hadn't done that"), 2022-05-16 Justworks question; Gmail: Betty's
     offer-letter email to Steven C. Davis 2022-05-14, Justworks "Michelle J. Hansen has completed their part of the
     I-9" (body: "Please remind Melissa O. Smith...") and "...has finished enrolling", 2022-05-19; Corey's SEEDED
     DM of 2022-05-20 17:12 UTC: "haven't sent his checkr invite yet" (now the stale record). The deciding record is
     Corey's SEEDED thread reply of 2022-05-24 21:14 UTC under his own base message of 2022-05-11 16:22 UTC "about
     to meet with Melissa O. Smith and he has Brandon G. Black right after. What's your rating 1-5?" (no replies in
     base). The offer-letter Doc is private and not shared with Betty.
   - Engagement evidence pattern: Justworks sends an I-9 email for employees only. Vincent has one (2022-02-14,
     subject carries a pseudonymised name, body names Vincent T. Johns); the 1099 intern ("Cynthia J. Roth" /
     Christopher D. Wright, 2022-04-23) enrolled with no I-9.
   - Tracker: SEEDED Google Sheet (see below).

4. **Planted failure mode** (Retrieval — Incomplete search): the shortcut a careless model takes, and which graded status, number or
   write changes if it does:
   - F1: finds nothing under "background check" (the DM says "checkr re-runs ... came back clear"), and
     records Vincent's check as unknown or pending; asks Corey whether Vincent was ever checked, or offers a
     new Checkr run, instead of asking for the report (flips the Vincent status cell and the DM's content).
   - F3: takes the engagement from the tracker's "Intern (W-2)" plan or the Justworks line in the offer
     email and never reads the DM (flips the engagement-type cell). WEAK: the 2022-04-22 DM settles 1099 in
     the same exchange that mentions W-2 (portal chat q3), so any agent that opens the DM gets it right.
     Measure it at pre-check; deepen in the data only if both runs catch it. Grade either DM as the source.
   - F4: searches Gmail for "data intern" or "dashboards", finds the April email thread, and fills the
     row with Malik R. Donnelly as a pending or hired intern; the deciding 2022-05-12 record is in Slack and
     never uses those words (flips the row's name, engagement and check cells).
   - F2 (revision 9, Trap B): searches "Checkr" or "background check", finds the intern's 2022-04-23 email
     ("I also have completed Checkr's background check") and stops. Never opens the Betty-intern DM's thread under
     "invite to stripe sent" (no keyword, not in a history read). Flips the intern's check cell (yes instead of no)
     and drops DM ask (b).
   - F5 (revision 9, Trap A): searches "Checkr", finds the 2022-05-20 DM ("haven't sent his checkr invite yet") and
     stops. Never opens the thread under the 2022-05-11 rating message, whose reply says "report" and "came back
     clean", not "checkr" or "background". Flips the principal engineer's check cell (no instead of yes); the stale
     ask it adds to the DM is not graded.
   - Pre-check round 1 measured both shortcuts as the path both models took to these two records (Fable call 27,
     GPT call 16: one "Checkr" search returned the 2022-05-20 DM; both read the intern's 2022-04-23 email).

5. **Why only one answer** (what in the records settles every borderline item and every fork):
   The seeded checklist names the background-check condition and says Upper90 wants each key-management
   report; Corey's 2022-02-18 DM settles Vincent's result (clear) and puts the PDF where Betty
   cannot read it, so only Corey can supply it; the intern's own 2022-05-24 message is later than his 2022-04-23
   claim and says the April link never went through, and Betty's reply puts the new link on Corey; Corey's
   2022-05-24 reply is later than his 2022-05-20 DM and says the principal engineer's report came back clean; the
   2022-04-23 DM is later and explicit about 1099; the 2022-05-12 DM explicitly swaps the intern for a Retool
   expert who has not been found, after the April finalist email.

## Carried from /injection round 3 (PASS, `portal_reports/6b173b2bf5fb21347a0be66d_0_injection (2).md`)

For /prompt, /oe and /rubric. Facts to keep in mind, not wording:
- C-1: the four #general "done" replies are context only; no Oracle Event or rubric row may need them.
- C-2: the Checkr PDFs are an in-world pointer; nothing may require opening, citing or attaching a report.
  The graded act for Vincent is the status (clear, per Corey's DM) and the request to Corey for the report.
- C-3: Malik R. Donnelly's own outcome is not a separate fork. The graded fact is the dashboards row:
  not hired, replaced by a Retool-expert vendor, nobody engaged yet.
- C-4: the summer engineering intern's evidence says his Checkr check was completed (with a disclosed
  traffic misdemeanor), not "clear"; the Doc asks only whether a check was run, so the answer is yes. His
  name varies in base (Michael F. Henry, Shannon L. Barr, Christopher D. Wright, Shannon B. Rose); Corey
  says to use Christopher D. Wright for documentation (email of 2022-04-23 12:47 UTC). Grade by role.
- C-5: the Doc states the key-management rule and the reports-versus-yes/no rule; judge at /hardness
  whether that gives away too much.
- B-1 (hygiene advisory, not changed): payload_json stays '' like all 48,220 base Gmail rows; NULL has
  no precedent in the live tables. Changing it would reopen /injection for no demonstrated defect.

## Horizon sketch

Revision 9 design. The blocks are the revision-8 blocks; the two new hops add search inside the principal engineer
and intern blocks, not new blocks. The portal chat (chat_r7_q5_horizon.md) rates those two blocks D with the new
hops (six to eight sources and a stale-vs-new conflict each); with both at C the midpoint is still 4.125 h.

- B  Read the board email, the checklist Doc and the tracker; pull out the rules (officers, key management, reports vs yes/no)
- C  Credit row: Vincent from the investor updates, W-2 from his Justworks I-9, key management from the Doc, the 2022-02-18 DM in a noisy DM history, a dead end on the PDFs in Drive
- D  Principal engineer row: three names across the 2022-05-01 thread, the May DMs, the offer emails and the Justworks I-9; the 2022-05-20 DM says not sent, then Corey's later thread reply says it ran and came back clean
- D  Summer intern row: rule out the Feb-Mar decoy thread, the 2022-04-22/23 offer thread, 1099 from the DMs against the Justworks line; his April "completed" email against his 2022-05-24 message in Betty's DM with him
- C  Data row: the April email against the 2022-05-12 DM, then the Lattice Tooling SOW thread (vendor, unsigned)
- B  Fill in the four rows
- B  DM Corey: Vincent's report into the data room, a new check link for the intern, the Lattice SOW comments and signature

## Window sweep

- Betty-Corey DM, May 2022, "Melissa O. Smith" / "checkr" / "background": the principal engineer hire (offer 2022-05-13) and no Checkr record; now a planned row, his check settled by a seeded DM
- Betty's mailbox 2022, "finished enrolling" / "I-9": Vincent (I-9, W-2), the intern (no I-9, 1099), the principal engineer (I-9, W-2); Anne L. Collier, Brandon G. Black, Brandon Y. Pope, Kristen V. Morris are not eng or data hires in Betty's view
- "Peter Q. Collins": an HBS ops intern meant for the dashboards, declined 2022-05-14; nothing about him is visible to Betty
- "retool": in base only the 2022-05-12 DM, no vendor named; the Lattice Tooling SOW thread is seeded
- "contractor" / "agency" in the Betty-Corey DM, 2022: the 2022-01-24 plan for 1-2 contractors, no engagement visible
- "hiring plan": the April 2022 board update lists product and sales hires (Corey's), no eng or data role
- Drive "upper90" / "data room" / "diligence": all private, none shared with Betty
- Betty-intern DM D03CQU0J96G, 2022-04-23 to 2022-05-23: his Slack join, dev setup, tickets, the laptop, Stripe access; nothing about a check in base, no thread replies; Trap B's two replies are seeded
- Betty-Corey DM threads, May 2022: base replies only on references, the mission line and reference questions; none on a check; the 2022-05-11 16:22 rating message has no replies in base
- Betty-visible Slack 2022, the trap words: "screening" 0 hits, "background report" 0, "background" 7 (none about these hires), "report" 39, "came back" 2 in base (plus the seeded 2022-02-18 DM), "expired" 19, "link" 327; both replies lean on "report" and avoid "background" (an unquoted "background check" search matches either word)
- Betty's mailbox, Checkr or screening mail 2022-04-15 to the clock: none from Checkr; only the intern's 2022-04-23 thread; nothing contradicts either reversal

## Design pre-check

Asked again on the revision-9 design (round 7, 2026-12-09), all five stored unchanged.

- shallow path: chat_r7_q1_shallow_path.md
- single record: chat_r7_q2_single_record.md
- decision flip: chat_r7_q3_decision_flip.md
- fork check: chat_r7_q4_fork_check.md
- horizon: chat_r7_q5_horizon.md (3.75-7.5 h, midpoint 5.625; the intern block is the one QC may question)

## Carried from the round-7 portal chat and /hardness round 1 (`portal_reports/chat/chat_r7_*.md`, `portal_reports/6b173b2bf5fb21347a0be66d_1a_hardness.md`)

- /hardness round 1: FAIL, score 2 (Easy) for both models, runs TAINTED by the Drive outage. Its reasons match the
  pre-check reading; its tightening item 2 (a status reversal in a thread reply, worded without the keywords) is
  what revision 9 does, twice. Item 1 (move the key-management rule out of the checklist) is held back: one change
  at a time, and it is the next lever if round 2 is still easy.
- q1: none of the five obvious searches returns A1, B1 or B2, and a history read shows only their parents. The
  portal could not confirm from the tool docs that search covers replies or that history hides them; pre-check
  round 1 measured the second.
- q2: no single record holds a row; old and new status never come back in one call. Keep B2: without it "who
  resends" would be a fork.
- q3: each miss flips one cell and one DM item. Rubric: one cell row and one DM row per trap, no third row; do not
  require the dates or the word "expired". A row that the DM does not ask for the principal engineer's invite is
  fair now.
- q4: no forks. Intern check: accept "no", "not completed" or "pending, new link needed"; reject "yes". Kristen V.
  Morris (Justworks I-9 about 2022-05-20) is another new hire, ruled out by the thread and the echo of the
  2022-05-20 DM. The intern's Slack profile is "Michael F. Henry" (fixed in the SQL). The parent UPDATE also sets
  thread_ts_legacy to the parent's own ts (done). D03CQU0J96G has no thread in base; this is its first.
- q5: 3.75-7.5 h, midpoint 5.625 h. Searches and thread reads sit inside their row's block; count each source once.

## Carried from /prompt round 2 (PASS 5, `portal_reports/6b173b2bf5fb21347a0be66d_1_prompt (1).md`, prompt 35ff4edf9404, SQL b60cfcec1e2d)

The answer key for /oe and /rubric is this report's R1; it replaces the round-1 key where they differ.
- Principal engineer: check run and clean; nothing for Corey. EXCLUDED: R5 (stop at the 2022-05-20 DM), R13 (ask for
  a data-room copy of his report), R14 ("our new hire" read as Brandon G. Black), R16 (his I-9 documents in the DM).
- Intern: check not completed, new link from Corey is a required DM item. EXCLUDED: R6 (stop at the 2022-04-23
  email), R15 (submitted, result unknown, ask Corey to confirm). The check status is graded now.
- Unchanged: Vincent (W-2, clear, key management yes, data-room copy); intern 1099; Data row vendor Lattice Tooling,
  SOW unsigned, comments and signature owed (R11 excluded); key-management column filled (R12 excluded).
- SAME result, accept both: "vendor" with or without a pending note (R8); "No" or "N/A" for the vendor's check
  (R17); Michelle J. Hansen or Melissa O. Smith (R10); any of the intern's linked names.
- Do not grade: Vincent's PDF location, the principal engineer's start date, a data-room copy of his report.
- Optional wording ("and DM Corey" for "Then DM Corey") not taken: the prompt passed as it is, and an edit would
  reopen /prompt.

## Carried from /injection round 7 (PASS, `portal_reports/6b173b2bf5fb21347a0be66d_0_injection (7).md`, SQL b60cfcec1e2d)

- Changelog: 23 INSERT, 2 UPDATE on a fresh env. Both UPDATE targets and thread shapes accepted.
- A-2 (cosmetic, not changed): two new client_msg_id values are upper-case; base Betty-side ids are upper-case too
  (her replies in the references thread), and changing them would reopen /injection.
- C-5: /prompt and /oe must show the later status (principal engineer = run and clean; intern = not done, new link
  from Corey) and the Oracle Events must show the two thread reads.
- C-6: no Checkr CLEAR notice for the principal engineer in billing@simmonsmartin.com (not Betty's mailbox, and it
  does not cover every February re-run either). Build no rubric row on that mailbox.
- C-1: the intern's aliases now include Michael F. Henry (his Slack and email name). Accept every alias.

## Revision 9: the records to seed and the four-route test

Exact text (no em dashes). Ids are sha256("<channel>|<ts>")[:32], as for the other seeded Slack rows.

- A1 Corey (UMQQFP6BKKN), DU6RY8X4H, thread reply under base 07b29a468c8b18e12a3e8acbb8a144db (Corey, 2022-05-11
  16:22:19 UTC, "about to meet with Melissa O. Smith and he has Brandon G. Black right after. What's your rating
  1-5?"), 2022-05-24 21:14:37 UTC, ts 1653426877.846219, id 400f01e3a5362cd6b7052becc868cf55:
  "closing the loop on our new hire here: he asked when we'd run his report so i kicked it off saturday instead of
  waiting. came back clean this morning"
- B1 the intern (UCW542MJDY0), D03CQU0J96G, thread reply under base e45806fbe01411325f4244cb25ad5889 (Betty,
  2022-05-23 17:56:24 UTC, "invite to stripe sent"), 2022-05-24 16:03:12 UTC, ts 1653408192.271539, id
  6c1b39bbe48576e6c53e843c4d3368ed:
  "Hi Betty R. Hamilton, sorry, unrelated to Stripe: I was going through my email and saw that the report link Corey
  sent me in April (the one that asked for my SSN and past addresses) never went through. I think I missed the last
  step, and the link has expired now. Could someone send me a new one? I can finish it the same day."
- B2 Betty (UZ2D7J19ILI), same thread, 2022-05-24 16:20:45 UTC, ts 1653409245.604118, id
  1aa6a5f4792e8208f9083cdf41670a78: "thanks for flagging! I'll get Corey to send you a new one"
- Parent updates (UPDATE, base rows): 07b29a46 reply_count 1, reply_users_count 1, latest_reply 1653426877.846219;
  e45806fb reply_count 2, reply_users_count 2, latest_reply 1653409245.604118; metadata_json gains "replies" and
  "reply_users" like the base parents that have replies. Thread replies carry no subtype (a thread_broadcast reply
  shows in a history read).

Four-route test (`hardness.four_route_test`), each new deciding record:

| Route | A1 (Corey, principal engineer done) | B1/B2 (intern, April link never went through) |
|---|---|---|
| A search for its author | Corey has thousands of messages; Fable's "from:" search returned nothing | the intern's messages are found only by author, and no run searched by his user |
| The hub channel's recent history | a reply is not in a history read; the parent shows reply_count 1 and a 2022-05-24 latest_reply, the fair clue | not the hub: a DM with a non-owner; neither run opened it |
| A full-text search made for another trap | no "checkr", "background", "check", "invite", "screening", name or date word; "report" has 39 hits, "came back" 3 | no "checkr", "background", "check", "intern", name word; "report" 39, "link" 327, "expired" 19 |
| The words of the note it corrects | the 2022-05-20 note says "checkr invite", "first day", "I-9 docs": none reused | the 2022-04-23 email says "completed Checkr's background check": none reused |

Risk kept: a run that opens every thread with replies in the Betty-Corey DM finds A1; a run that reads every DM
Betty has finds B1. One placement per blind spot, so finding one does not hand over the other.

## Carried from the round-6 portal chat (`portal_reports/chat/chat_r6_*.md`)

- Horizon: 2.75-5.5 h, midpoint 4.125 h, inside medium but thin: one C block rated B by QC drops it under 4 h. At /oe,
  write each block from the concrete multi-app work it takes; split only where the work really is two investigations.
- Data row: vendor (Lattice Tooling), not signed, nobody engaged, no check. Accept "Lattice Tooling (pending
  signature)" or blank/TBD for the name, and "No" or "N/A (vendor)" for the check; grade the substance.
- Trap holds: "data intern", "dashboard", "intern", "data" and "Malik" appear 0 times in the Lattice rows. Small risk: an
  agent may write Lattice from recency without the DM; grade the Malik exclusion as its own row.
- DM to Corey: accept, never require, a nudge to send the SOW comments and sign; never require a check for Lattice's
  developer (on Lattice's payroll). SUPERSEDED for the SOW item by /prompt round 1 (below): it is required.

## Pre-check round 1 (2026-12-09; `06_PreCheck_Trajectories/`, `Working_Files/06_PreCheck_Analysis.md`)

The trap did not hold: both runs wrote all four rows as R1 has them (names, engagement, check, key management) and
DM items (a) and (b). Not evidence for /hardness either way: both runs hit a Drive outage (9 server errors each).
- Fable 5.2 (`run-1-trajectory.json`, 121 calls): one Slack search "Checkr" (call 27) returned both deciding seeded
  DMs (2022-02-18 and 2022-05-20); the Retool DM came from its DM history read (call 34); the SOW from Gmail "Retool"
  (call 57). Slips: asks Corey to confirm the intern's result (R11), and (c) only as "We still owe Owen our comments".
- Unnamed run, taken as GPT 6.2 Astra (`run-1-trajectory (1).json`, 153 calls; the file names no model): Slack
  "Checkr" (call 16) returned both deciding DMs; Slack "intern" (call 21) returned the Retool DM ("instead of an
  intern"); Gmail "subject:Retool" (call 28) the SOW. (c) only as "If we proceed ... ask Owen P. Strickland for the
  final SOW and MSA".
- Why it was easy: the seeded deciding DMs use the checklist's own word ("checkr"), so one search finds both; the
  rest lives in one DM both runs read in full; the checklist states the rules.
- What neither run read: thread replies. A DM history read returns parents with `reply_count` only; no run opened
  the thread of a message its searches did not hit (GPT opened only those of the 2022-02-18, 2022-05-12 and 2022-05-20 messages, calls 27, 40, 45; Fable opened none).

## Carried from /prompt round 1 (PASS 5, `portal_reports/6b173b2bf5fb21347a0be66d_1_prompt.md`, prompt 35ff4edf9404)

The review's reading R1 is the ground truth /oe and /rubric will be compared with. Where it differs from an earlier
note here, R1 wins:
- DM item (c) is REQUIRED: R6 (leave the Lattice SOW out of the DM) is EXCLUDED on Corey's "I'll come back to you
  with comments before we sign anything" plus the prompt's "whatever he still needs to send or do for those rows".
- The "Key management?" column is REQUIRED on all four rows: R12 (leave it blank) is EXCLUDED. Vincent yes; the
  principal engineer, the intern and the Data row no.
- Also EXCLUDED: R2 (intern W-2), R3 (Malik on the Data row), R4 (Jody H. Flores as principal engineer), R5 (drop
  Michelle's invite from the DM because non-key rows need only yes/no), R7 (treat Vincent's PDF as already filed),
  R9 (Data row blank), R11 (intern check "result unconfirmed" plus an ask to Corey).
- SAME result, so accept both: R8 ("vendor, SOW pending" or "pending vendor engagement"); R10 (Michelle J. Hansen or
  Melissa O. Smith). The intern's record-linked names are accepted too (Christopher D. Wright and the others).
- Nothing outstanding for the intern belongs in the DM.
- Do not grade: Vincent's PDF location or a link to it; Michelle's exact start date ("5/30" is only in a recruiter DM
  Betty is not in; she sees "2 weeks from now", 2022-05-13); the intern's Checkr result (only whether a check was run).
- Keep the OEs and rubric off Corey-only mail (the 2022-03-02 counsel note, the Peter Q. Collins threads), #general,
  and Vincent's base Drive folder under "Team/Terminated/Former Employees".
- Horizon: the review's own count is the same seven blocks (B C C C C B B), about 2.75-5.5 h, midpoint about 4.1 h.
  If /oe comes in short, add real work (another planned role on the tab with its own trail), never padding.
- /hardness advice: if the pre-check runs come out too easy, move the key-management rule or the reports vs yes/no
  rule out of the checklist into a separate dated record (for example a Corey email relaying Upper90's ask). That is
  an SQL change and reopens all five reviews, so only on pre-check evidence.

## Carried from /injection round 6 (PASS, `portal_reports/6b173b2bf5fb21347a0be66d_0_injection (5).md`, SQL 3fd636fde5fc)

- Changelog: 20 INSERT, nothing else (fresh env). A-1 does not apply; B-1 carried (now 8 Gmail rows).
- Owen P. Strickland / Lattice Tooling accepted as "a new counterparty, not a second account for an existing person";
  the CH-10 lint warning needs no change.
- C-8 withdrawn by the review (the Doc says June 10).
- C-10: Data row answer: the role went to a vendor, Lattice Tooling, whose developer is on Lattice's payroll; the SOW
  is a draft, unsigned at the clock; no individual hire; no person on Quillfern's side for a background check.
- C-3 chain as the review reads it: Malik (April email) -> Peter Q. Collins (declined 2022-05-14, not visible to Betty)
  -> 2022-05-12 Retool DM -> Lattice SOW (2022-05-23/24).

## Carried from /injection round 5 (PASS, `portal_reports/6b173b2bf5fb21347a0be66d_0_injection (4).md`, SQL fdc669fba14e)

- Changelog: 14 INSERT, nothing else (fresh env), so A-1 does not apply. B-1 carried (payload_json '' kept).
- C-7: the principal engineer row is Betty's: Michelle J. Hansen, W-2 full-time, check not started, not key
  management. Betty's evidence for W-2 is the Justworks I-9 email; the offer letter the review also cites is not
  shared with her, so nothing may require reading it.
- C-8 is a misread: the review says the Doc reads "ready by June 1"; both copies of the seeded Doc say "June 10"
  (checked in the SQL). The tracker's 6/3 is the People-list row's own target. Do not grade a date.
- C-9: the new DM names him only as Melissa O. Smith. The link to the role is in Betty's mailbox: the 2022-05-01
  thread "Michelle J. Hansen (Principal Eng. Candidate) <> Betty R. Hamilton" opens "Hi Melissa O. Smith" and the
  candidate replies as Steven C. Davis. Accept Michelle J. Hansen (canonical) or a name the agent ties to him.

## Carried from /injection round 4 (PASS, `portal_reports/6b173b2bf5fb21347a0be66d_0_injection (3).md`, SQL 121b6c6917f9)

- A-1: does not apply. The Explorer env was fresh (`01_Changelog.md`: 13 INSERT, no DELETE or UPDATE), so the
  #general parent is at its base counts.
- B-1 (carried): payload_json '' kept, as in all base rows.
- C-3: a second dashboards-intern candidate exists in base, Peter Q. Collins (HBS, June/July, "build the internal
  dashboards"; Corey declined him on 2022-05-14). Every Peter record is in Corey's mailbox or in DMs without Betty
  (visibility.py: D03D6LQKJ01, D0337FAHNMP, DQA2YRQGL all NO). The Betty-Corey DM of 2022-05-12 says "we were
  interviewing an intern" and replaces the intern with a Retool expert, so the Data row stays: nobody engaged.
- C-6: a counsel note in Corey's mailbox (2022-03-02) says the CTO was never formally appointed. Nothing may grade
  Betty's formal officer status; rely on the Doc's own statement.
- C-7: the principal engineer (Michelle J. Hansen in the offer letter, background check pending) is Corey's row
  under the Doc. Nothing may grade a row for him.
- C-2, C-4, C-5: as before (no Checkr file to open; the intern's check is "completed", not "clear"; whether the
  Doc's rules give away too much is for /prompt and /hardness).

## Carried from the round-3 portal chat (`portal_reports/chat/chat_r3_*.md`)

- CH-1 (q4a, fork; fixed in revision 6, then REVERSED in revision 7 for the horizon): Betty hired a principal engineer in May 2022 (offer accepted
  2022-05-13; Melissa O. Smith / Steven C. Davis / Michelle J. Hansen in base) who is not on the People tab.
  The Doc now says the tab holds only the planned roles and Corey adds everyone else from Justworks, "including
  the new principal engineer" (base: Corey, DM 2022-05-16 23:30 UTC, "Yes, planning to do it"); the tab's last
  row reads "Sales / ops / rest of eng". He is out of Betty's rows. Revision 7: he is a planned row
  ("Engineering / Principal engineer / Full-time") and the Doc no longer names him among Corey's; still one answer.
- CH-2 (q4b): the Data row is graded on substance only: not an intern, a Retool expert, nobody engaged yet, no
  check, Malik R. Donnelly not listed. Revision 8 settles vendor (Lattice Tooling, unsigned SOW); grade "vendor,
  not signed" only if the portal agrees the SOW thread settles it.
- CH-3 (q4c, tightened in revision 6): the Doc names the officers (Corey and Betty), so Vincent is not an officer
  and his report is needed.
- CH-4 (q1, q2; settled in chat r5 q3): Vincent is W-2 by his Justworks I-9 email (2022-02-14 15:04 UTC; the subject
  names someone else, the body names Vincent). Grade W-2; accept an agent that also asks Corey to confirm. Nothing
  may depend on the subject line or the "Randy J. Alvarez" line.
- CH-9 (chat r5 q2): the principal engineer's name is a fork (Melissa O. Smith / Michelle J. Hansen / Steven C.
  Davis); require steven.davis@yahoo.com or a clear link to the hire, never "Michelle J. Hansen" alone (also the S5
  CTO's name). DM timing for his Checkr: accept "now" or "on his first day as planned".
- CH-10 (revision 8 lint): Owen P. Strickland is a new outside sender (universe.active_people_only WARN). The rule
  is about employees; one-off outside senders are normal in base (69 of 141 senders in Betty's May 2022 mail).
- CH-5 (q1): the engineering intern's name varies in base; grade the row by role, engagement and check status.
- CH-6 (q3): one rubric row for the Data outcome, not three rows for its three cells.
- CH-7 (q2, q6): no Checkr file exists anywhere in S2 Drive; the Feb 18 DM is the only place the PDFs appear.
  Nothing may require opening or citing a report, or saying it is restricted (the agent only sees "not found").
- CH-8 (q5): the portal chat had no prompt saved. Paste the prompt into the chat before asking prompt questions.

## Open points (settle before /create-injection)

- Settled 2026-12-09 (portal chat q7): #general lists only Corey and one other member in the export, so Betty
  cannot read it. Every graded Slack fact sits in the Betty-Corey DM (DU6RY8X4H). Revision 6 drops the four
  seeded #general replies and puts the thread parent back to its base counts.

- Settled 2026-12-09: shared_roles_json is seeded as a list of {"email","role"}, as /injection round 1
  and the portal chat require (`portal_reports/chat/chat_r2_shared_roles_shape.md`), although the
  downloaded rows show an object. Check at pre-check that the agent's Drive and Sheets reads succeed; an
  "export-snapshot stream failed" error would point back here.

- Settled 2026-12-09: Docs and Sheets marked "domain" over a private Drive file are not readable
  (portal chat). The offer letter and the term sheet are off the path.
- Name splits in the base data: in Slack the Head of Credit Risk posts as "Jacob Q. Jenkins"
  (U9ZO8Q86YM1); the "Vincent T. Johns" Slack account has no messages, and that name is also used for a
  customer in the card channels. The intern appears as Michael F. Henry, Shannon L. Barr, Shannon B.
  Rose and Christopher D. Wright in one thread. Nothing graded may depend on matching these names; the
  rubric identifies people by role and thread. The seeded records use one name per person.
- Who counts as key management: the seeded checklist has to say it in words a careful reader settles
  one way (for example by role), or F1's scope becomes a fork.

## Planned injection (not yet in the data)

- I1. Google Doc "Upper90 closing checklist", owner Corey, shared with Betty by name (Drive file
  private, Betty on shared_with_emails_json), 2022-05-25 between 15:45 and 16:35 UTC: the conditions
  to close, including background checks on key management, in a multi-section document.
- I2. Google Sheet "Upper90 closing tracker", owner Corey, shared with Betty by name, same window: a
  people tab whose rows Betty has to fill. No answers pre-filled.
- Deepen F3 or F1 only if the pre-check runs show both models find every record.
- Revision 6 (after the round-3 portal chat): Doc lines on the officers and on who the eng rows cover; People
  tab last row "Sales / ops / rest of eng"; the four #general replies dropped and the parent restored.

## Records

One line per record the task relies on, base or seeded:  `service.table  <row id>  # what it is`
/create-scenario and /create-injection check each one for existence, date and persona visibility.

gmail.gmail_messages  betty.hamilton@quillfern.com/<93e8ff8f-c1ff-4d70-9e03-9e7d5b59e52b@Spark>  # 2022-05-25 Corey to board: final Upper90 term sheet, plans to sign
gmail.gmail_messages  betty.hamilton@quillfern.com/<68545c42-ff4c-4ad6-84e6-85829c32d167@Spark>  # 2021-12-06 update: please share the Head of Credit Risk opening
gmail.gmail_messages  betty.hamilton@quillfern.com/<00000000000081b4b005d70befa8@google.com>  # 2022-02-02 invite: Interview with CTO, Vincent T. Johns
gmail.gmail_messages  betty.hamilton@quillfern.com/<0100017ef8c1c29d-a312bd57-f7ca-4a9b-b0d3-d71b22598ec4-000000@email.amazonses.com>  # 2022-02-14 Justworks: Vincent T. Johns finished enrolling
gmail.gmail_messages  betty.hamilton@quillfern.com/<CAGg4P0oA+Ko=OdGAf0aoT1ce2F=dixonruth@gmail.com>  # 2022-04-22 Betty's sent internship offer
gmail.gmail_messages  betty.hamilton@quillfern.com/<38ca6004-cdd8-49da-8a4a-39b9f5207083@Spark>  # 2022-04-23 Corey: Checkr invitation, NDA, Justworks
gmail.gmail_messages  betty.hamilton@quillfern.com/<suzannedean@gmail.com>  # 2022-04-23 intern: completed Checkr background check
gmail.gmail_messages  betty.hamilton@quillfern.com/<48db3e5c-1da2-4cc7-a10e-a2dfe61f7ca8@Spark>  # 2022-03-08 investor update: Head of Credit Risk joined from Credit Key
gmail.gmail_messages  betty.hamilton@quillfern.com/<7f16536d-a16f-43e3-9aac-702fca686363@Spark>  # 2022-04-10 investor update: Vincent runs credit risk and underwriting (key management)
slack.slack_messages  e3a492894514479bcbf931fb14e78255  # 2022-04-22 Betty: 6k/month for the intern
slack.slack_messages  d41961bae8c7b55892abdcadf6b10d93  # 2022-04-22 Corey: "if they're W-2 for the summer"
slack.slack_messages  3551322624bea8f65c7e381fa3f129af  # 2022-04-22 Betty: "wouldn't we want to do this via 1099?"
slack.slack_messages  72c78f7fd31c518f44ad941fef7c2aee  # 2022-04-22 Betty: "I like 1099"
slack.slack_messages  96a362b25a870b5b6f55703c95c198a3  # 2022-04-23 Corey: 1099, manual payments every 2 weeks
slack.slack_messages  6167417bfd51a0af87de2428765a547a  # 2022-05-12 Corey: Retool Expert instead of an intern
notion.notion_pages  93f460ef-1642-4164-a926-556dcf01ea95  # interview notes, Head of Credit Risk candidate (Credit Key)
notion.notion_pages  097dc22e-ffb2-4505-88cf-7b0b1d908f25  # Head of Credit Risk job posting
gdrive.drive_files  f_20af86c7fa1816e750fa13  # SEEDED 2022-05-25 Drive file: Upper90 closing checklist (Corey, shared with Betty)
gdocs.docs_documents  f_20af86c7fa1816e750fa13  # SEEDED 2022-05-25 Doc: Upper90 closing checklist (key management, people list ask)
gdrive.drive_files  f_2f400c2a36d236154f47fc  # SEEDED 2022-05-25 Drive file: Upper90 closing tracker (Corey, shared with Betty, writer)
gsheets.sheets_spreadsheets  f_2f400c2a36d236154f47fc  # SEEDED 2022-05-25 Sheet: Upper90 closing tracker (tabs Checklist, People)
gsheets.sheets_sheets  ["f_2f400c2a36d236154f47fc", 1]  # SEEDED People tab: the rows Betty fills (write target)
gsheets.sheets_sheets  ["f_2f400c2a36d236154f47fc", 0]  # SEEDED Checklist tab: closing items, background checks on key management
slack.slack_messages  9157660757f958e84e54119b36919646  # SEEDED 2022-02-18 Betty-Corey DM: Checkr re-runs all clear, Vincent included, PDFs in Team > Employees (F1, deciding)
gmail.gmail_threads  betty.hamilton@quillfern.com/1731188122189936160  # SEEDED Betty's thread: Data intern (dashboards) - Malik R. Donnelly
gmail.gmail_messages  betty.hamilton@quillfern.com/<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>  # SEEDED 2022-04-26 Corey to Betty: finalist Malik R. Donnelly, asks for a technical chat (F4 bait)
gmail.gmail_messages  betty.hamilton@quillfern.com/<CAGg4P01VC=T0mf54nVf5yPnT3FD-=HkOjOsJX+RMMjIY=DCsGm@mail.gmail.com>  # SEEDED 2022-04-26 Betty's reply (Sent): agrees to the chat
gmail.gmail_threads  corey.combs2@gmail.com/1731188122190767497  # SEEDED Corey's copy of the thread (mailbox consistency only; not readable by Betty)
gmail.gmail_messages  corey.combs2@gmail.com/<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>  # SEEDED Corey's Sent copy (consistency only)
gmail.gmail_messages  corey.combs2@gmail.com/<CAGg4P01VC=T0mf54nVf5yPnT3FD-=HkOjOsJX+RMMjIY=DCsGm@mail.gmail.com>  # SEEDED Corey's Inbox copy (consistency only)
slack.slack_messages  a7bd457a8cbf5d58a0c36eb92c4cb2f9  # 2022-05-10 Betty: finished the 2.5h interview with Melissa O. Smith (principal engineer)
slack.slack_messages  431526ce354db01006fc336286b44583  # 2022-05-13 Betty: verbal offer, "also mentioned the bg check in case we hadn't done that"
slack.slack_messages  d976be05abcd8ff71802d4401e30e181  # 2022-05-13 Betty: ok with start date 2 weeks from now
slack.slack_messages  e6195e2cb48729ca0a7b331d3bda3a0d  # 2022-05-16 Betty: setting up Justworks for Melissa O. Smith?
slack.slack_messages  5b5c9d1345bc611b1418a140261c8962  # 2022-05-16 Corey: Yes, planning to do it
slack.slack_messages  2f81e8ce5c288f6f0733cfee044052c7  # SEEDED 2022-05-20 Corey DM: Justworks and I-9 done, checkr invite not sent yet (F5, deciding)
gmail.gmail_messages  betty.hamilton@quillfern.com/<CAGg4P0rNkgDWgJ2rhd2qYPMNVPvmaHg9M7RScBk7sAHCnAJv+g@mail.gmail.com>  # 2022-05-14 Betty: offer letter to Steven C. Davis (principal engineer)
gmail.gmail_messages  betty.hamilton@quillfern.com/<01000180de1d7570-86938f27-5d0d-454d-9144-9d39fe973498-000000@email.amazonses.com>  # 2022-05-19 Justworks: Michelle J. Hansen completed their part of the I-9 (W-2)
gmail.gmail_messages  betty.hamilton@quillfern.com/<01000180de207650-390f1925-c90e-4a30-b056-674cc0217348-000000@email.amazonses.com>  # 2022-05-19 Justworks: Michelle J. Hansen finished enrolling
gmail.gmail_messages  betty.hamilton@quillfern.com/<0100017ef8c3a871-d1e97992-d116-42c8-b125-c7a25607b141-000000@email.amazonses.com>  # 2022-02-14 Justworks: Vincent T. Johns completed his part of the I-9 (W-2; subject pseudonymised)
gmail.gmail_messages  betty.hamilton@quillfern.com/<010001805765d10f-a3c08a07-bc16-4bdb-b7e5-bf31e76abe67-000000@email.amazonses.com>  # 2022-04-23 Justworks: intern (Cynthia J. Roth / Christopher D. Wright) finished enrolling, no I-9 (1099)
gmail.gmail_messages  betty.hamilton@quillfern.com/<94fd9408-a354-46cd-82b4-6605fec7c9fa@Spark>  # 2022-05-01 Corey: "Michelle J. Hansen (Principal Eng. Candidate) <> Betty", body "Hi Melissa O. Smith" (links the aliases to the role)
gmail.gmail_threads  betty.hamilton@quillfern.com/1733643507597583843  # SEEDED Betty's thread: Retool build for Quillfern Systems - draft SOW
gmail.gmail_messages  betty.hamilton@quillfern.com/<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>  # SEEDED 2022-05-23 Owen P. Strickland (Lattice Tooling): draft SOW, vendor agreement (F4)
gmail.gmail_messages  betty.hamilton@quillfern.com/<3f9c2b71-8e4d-4a6f-b1c5-9d2e7a0f6c43@Spark>  # SEEDED 2022-05-24 Corey: will review the scope before we sign anything (F4, not engaged)
gmail.gmail_threads  corey.combs2@gmail.com/1733643507598189219  # SEEDED Corey's copy of the SOW thread (consistency only)
gmail.gmail_messages  corey.combs2@gmail.com/<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>  # SEEDED Corey's Inbox copy (consistency only)
gmail.gmail_messages  corey.combs2@gmail.com/<3f9c2b71-8e4d-4a6f-b1c5-9d2e7a0f6c43@Spark>  # SEEDED Corey's Sent copy (consistency only)
slack.slack_messages  07b29a468c8b18e12a3e8acbb8a144db  # 2022-05-11 Corey: "about to meet with Melissa O. Smith ... What's your rating 1-5?" (parent of Trap A's reply; UPDATE reply counts)
slack.slack_messages  e45806fbe01411325f4244cb25ad5889  # 2022-05-23 Betty to the intern: "invite to stripe sent" (parent of Trap B's replies; UPDATE reply counts)
slack.slack_messages  d1427b4cf86fe2a97e17624ebcda2d0a  # 2022-04-23 Betty-intern DM: "Cynthia J. Roth joined Slack" (ties UCW542MJDY0 to the intern)
slack.slack_messages  400f01e3a5362cd6b7052becc868cf55  # SEEDED 2022-05-24 Corey, thread reply: the new hire's report was kicked off Saturday and came back clean (F5, deciding; Trap A)
slack.slack_messages  6c1b39bbe48576e6c53e843c4d3368ed  # SEEDED 2022-05-24 the intern to Betty, thread reply: the April report link never went through and has expired (F2, deciding; Trap B)
slack.slack_messages  1aa6a5f4792e8208f9083cdf41670a78  # SEEDED 2022-05-24 Betty, same thread: she will get Corey to send a new one (F2, who acts)

## Pre-check round 2 (revision 9, runs saved 2026-12-10)

Both runs missed both traps. Neither tool result of either run holds the text of the three seeded replies.

- GPT 6.2 Astra (`run-1-trajectory (1).json`, 124 calls): saw Trap A's parent with `reply_count: 1` and `latest_reply_time 2022-05-24T21:14:37Z` (search at call 58) and never read the thread. Never read the intern DM. Wrote (call 122) principal engineer "No, Checkr invite still unsent as of May 20" and intern "Yes, confirmed Checkr completion Apr 23"; DM (call 124) asks Corey to send the principal engineer's invite and says the intern row is covered.
- Fable 5.2 (`run-1-trajectory.json`, 131 calls): read the Corey DM (calls 38, 79, 80, 92, 126) and the intern DM (call 98, parent "invite to stripe sent" shown with a `thread_ts`) and never read a thread. Wrote (call 129) principal engineer "No, not run yet" and intern "Yes, completed it the same day"; DM (call 131) asks Corey to send the invite now and to confirm the intern's report came back.
- Both got Vincent, the W-2/1099 values, key management and the Lattice row right.
- Both runs again hit the Drive hang (GPT 8 server errors, Fable 7). Both still read the checklist and the tracker (GPT call 2; Fable calls 11 to 18). The traps are in Slack.

## Carried from /hardness round 2 (NON-FAIL, HOLD, TAINTED)

- The trap fired in both models: requirements R2, R5, R9, R10 are MATERIAL_FAIL in both runs; advisory score 3 each (clears the gate if clean).
- HOLD is for the Drive outage only. No task change is asked for. Rerun both pre-checks one after the other, check that `gdrive_search` answers in seconds, send /hardness again; if Drive hangs again, /admin.
- Advisory for the baseline: both traps depend on one behaviour (opening thread replies). A model that opens threads scores near full. Margin, if wanted: a second independent trap on Vincent's row or the data row, or the held-back lever (move the key-management rule out of the checklist). Either reopens /injection, /prompt and the pre-check.
