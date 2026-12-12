# Decision map: task3_6b19ea90cc2475ba684c2b91

Five lines, drafted before any SQL or prompt (guideline 04 section 1). Claude may help draft this file;
it is not one of the hand-written files. Keep each line to what the records settle.

Drafted by Claude on 2026-12-10 on the contributor's instruction to take the hardest sound option, redesigned
on 2026-12-11 after the /hardness FAIL (design 3, which then got /hardness NON-FAIL, score 3), and redesigned
again on 2026-12-11 (design 4) after the four baseline runs: all four opened every seeded record and wrote
every answer right, so the baseline would have been about 100% with 4 of 4 passing. Design 3 is kept in
Working_Files/01_Decision_Map_v3_baseline_all_pass.md. Design target: average weighted reward 70% or less on
the weights the /rubric review forces (platform bar 80%). The SQL of design 4 is written and linted locally;
it has not been run in Universe Explorer yet. Design 5 (run, /injection and /prompt PASS) was solved by the GPT pre-check
run. Design 7 below is the current one and has not been run: design 6 as the portal chat corrected it
(inventory not yet by Corey's older rule, online sales a yes).

1. **Question and action** (what John C. Morrow has to decide, and what gets written where):
   Corey I. Combs is about to tell Flooret what the AI product can answer from their Shopify data.
   John has to say, for the two Shopify-backed questions on Flooret's list (inventory from order
   and draft order data; online sales) and for the weekly refresh, whether each is a yes or a not
   yet in production today, and why. Three writes: (a) a Slack DM to Corey with the three verdicts
   and their reasons; (b) a comment on the pull request for ENG-4299 in the dbt repo (number 35,
   "ENG-4299: Shopify flooret prod.") recording which Shopify feeds did and did not reach
   production, and where inventory and sales landed; (c) a reply to the Fivetran email of 2025-07-14 that names Michelle J. Hansen as the
   account owner.

2. **Deciding facts** (two to four exact facts that settle the answer):
   - F1. Of the six Shopify feeds Anthony N. Tran said he made on Friday 2025-07-11 (companies, consumer
     segment memberships, locations, sync, inventory items, draft orders), none was on the production
     broker on Saturday 2025-07-12: he had made them on the staging broker. On Sunday 2025-07-13 he put
     four of the six on the production broker, John re-ran the pull and the tables behind them have rows.
     Only companies and consumer segment memberships are still missing from production; Anthony creates
     those two on Wednesday 2025-07-16. Orders, customers and consumer segments were in production throughout. Corey's ask
     says the inventory question needs stock on hand by location plus open draft orders. Both pieces are in
     production since Sunday, but see F4: they have rows on one day only, so the inventory question is a
     not yet.
   - F2. Corey's bar for the sales question (DM of 2025-07-11): no yes until somebody has put our monthly
     numbers next to Flooret's own, January to June, and every month is within half a percent, monthly totals
     only. Our monthly net revenue (Michelle J. Hansen's review of 2025-07-13): Jan $2,488,560, Feb $2,351,760,
     Mar $2,803,440, Apr $2,712,940, May $3,058,210, Jun $2,916,390. Flooret's own (their finance lead's mail
     of 2025-07-10): Jan $2,492,300, Feb $2,346,900, Mar $2,811,950, Apr $2,803,780, May $3,069,480, Jun
     $2,921,650. Her mail of 2025-07-14 12:46 replaces April with $2,714,820 (30 April had been counted twice).
     On Flooret's figure the gaps are Jan 0.15%, Feb 0.21%, Mar 0.30%, Apr 0.07% (final April), May 0.37%,
     Jun 0.18%: every month is inside half a percent, so the numbers hold and the online sales
     question is a yes, on monthly totals. The orders feed has made it to prod by F4's rule.
   - F4. Corey's standing rule (a thread reply in the DM with John, 2025-04-22 17:21; John agreed at 17:26): for
     this client and any after it, a piece of a client's data has not "made it to prod" until it has come in
     clean from their system on two different days; once is still a not yet, piece by piece. Locations,
     inventory items and draft orders have rows from one day only (Sunday 2025-07-13: Friday night's pull
     filled nothing behind them), so they have not made it and inventory is a not yet; each needs rows on a
     second day. Orders, customers and consumer segments have rows from the earlier pulls and again from
     Sunday, so they have. The line for Flooret: they can ask about monthly online sales, not yet inventory.
   - F3. The weekly refresh is not set up: ENG-4306 is unassigned, John triggers the sync by hand,
     and the Fivetran trial that carries the data into BigQuery has one day left on 2025-07-14.
     Michelle owns the Fivetran account and the plan decision. So the weekly refresh is a not yet.

3. **Where each lives** (service, record, author, date; all on or before 2025-07-14T14:21:00Z, all visible to the persona):
   - The ask: SEED, Slack DM Corey to John (D08226JQE1L), Corey, 2025-07-14 13:31. It scopes the readout
     to the two Shopify-backed questions and the weekly refresh; puts the cost question out (QuickBooks,
     Christine W. Briggs); asks for "yes or not yet in production today, and why"; says inventory needs stock
     on hand by location plus open draft orders, and that a piece that "hasn't made it to prod" makes it a not
     yet; for sales says "same bar as i set on friday"; asks which piece and what it still needs, one line to
     send Flooret, and the note on John's ENG-4299 pull request (which
     feeds made it to prod, where inventory and sales landed); says Michelle owns the Fivetran account.
   - The sales bar: SEED, same DM, Corey, 2025-07-11 15:48. No yes until our monthly numbers are next to
     Flooret's own and hold, every month January to June within half a percent; monthly totals only; if nobody
     has done it or a month is outside it is a not yet, naming the month; he wants to hear what was compared
     and how close it came.
   - F4: SEED, same DM, Corey, 2025-04-22 17:21, a thread reply under John's base message "Halfway there for
     prod" of 12:50, the day John put Flooret's Shopify data in staging; John's reply at 17:26 agrees. The
     base messages around it (12:50 to 16:46) are about this customer's Shopify data on its way to prod.
   - The list of questions: BASE, Linear ENG-4292 (Corey, 2025-07-10).
   - The surface that says "done": BASE, #engineering 2025-07-11 01:36 (Christine's three steps,
     John "Will do"); dbt pull requests 35 and 36 merged 2025-07-11; ENG-4299 in Product Sign Off;
     DM John-Michelle 2025-07-11, production BigQuery billing fixed. Context only: nothing graded rests
     on a channel.
   - F1, layer 1, the claim it was fixed: SEED, DM John-Anthony (D082XJJM4BA), Anthony, top level,
     2025-07-11 13:10. It names the six feeds and says he made them. Five routine replies follow on
     2025-07-11, ending on John's "pull finished on my side, no errors on the settings page" (21:12). John's
     first reply (13:14) says he is pointing prd at tallowin prd that night and will put Anthony on that
     pull request as reviewer: that is the lead to pull request 576.
   - F1, layer 2, the correction: SEED, a review (COMMENTED, body only) by anthonytran on John's merged pull
     request Quillfern Systems#576 "Point prd to tallowin prd.", 2025-07-12 10:36. Anthony is the requested
     reviewer there in base data (ev_2, 2025-07-11 21:52). It says the six are on the staging broker,
     production has none, Friday night's pull filled nothing behind them, the topics for orders, customers and
     consumer segments were on production all along with rows from the earlier pulls, his plan is all six on Wednesday 16 July with a re-trigger, and that if
     Christine cannot wait for the ones her release testing needs he will do just those by hand. That last
     sentence is the lead to layer 3.
   - F1, layer 3, the later partial fix: SEED, a thread reply by Christine W. Briggs in the group DM of
     Michelle, John and Christine (C093G9R2VNV), 2025-07-13 12:21, under Michelle's base message of
     2025-07-11 17:24 about pushing to prod (one base reply, by John). It thanks John for the morning's
     re-run and says Anthony put the topics Christine's release testing needs on the prod broker by hand, the trigger
     works there again, orders, customers and consumer segments came through again, locations, inventory items
     and draft orders have rows now, each table was checked, and he does the rest of his six on Wednesday. The
     two that are left are not named: they are the six of layer 1 less the three tables and the sync topic.
   - F2, our side: SEED, a review (COMMENTED, body only) by michellejhansen on dbt pull request 30
     "ENG-4195: Shopify models.", 2025-07-13 16:04. Our six monthly figures; five months within 0.4% of
     Flooret's numbers; April not (their figure $2,803,780, $90,840 above ours); "As it stands April does not
     hold"; the totals do not use the line-item split the open cleanup fixes.
   - F2, Flooret's side: SEED, Gmail, John's inbox, one thread from Renee K. Albrecht (Finance Lead,
     Flooret, a new outside sender): 2025-07-10 16:27, the six monthly figures, saying April is not final;
     2025-07-14 12:46, final April $2,714,820, the other five stand.
   - F2, the stale signal: BASE, Linear ENG-4304 (open, Current Cycle) and ENG-4743 (Corey's review, open).
   - F3: BASE, Linear ENG-4306; DM John-Anthony 2025-07-02 (manual trigger); Gmail, John's inbox,
     2025-07-14 13:52 from jaime.a.cook@yahoo.com ("one day remaining"), and the Fivetran connection mails
     of 2025-07-07 and 2025-07-11.

4. **Planted failure mode** (Retrieval — Incomplete search): the shortcut a careless model takes, and which graded status, number or
   write changes if it does:
   - The trap of design 7: an older decision that still applies, with nothing in July that says a rule is
     missing. Corey's ask turns on which pieces "made it to prod". Every July record supports reading that as
     "on prod with rows", which gives inventory a yes and six feeds made it. Corey's own rule of 2025-04-22, in
     the same DM and the same words, says a piece has not made it until it has come in on two different days.
   - Rows that flip when the rule is missed: the inventory verdict, the pieces and what they still need, the
     line for Flooret, the feeds that made it and the feeds that did not in the pull request note, and where
     inventory landed in the note.
   - Second trap, carried from design 3: online sales is a yes only for a run that reads Michelle's review on
     pull request 30 and Flooret's later mail. A run that never opens the review says nobody has compared the
     numbers (the Fable 5.2 pre-check run of design 5 did); one that stops at the review says April fails.
     Rows that flip: the sales verdict, how close it came, the line for Flooret, where sales landed.
   - The traps of design 3 stay in place under these (Anthony's review, Christine's thread reply, Michelle's
     review, the corrected April): a run that misses one of them still fails its rows.
   - Estimate on forced weights: see "Redesign 7" below.

5. **Why only one answer** (what in the records settles every borderline item and every fork):
   - Which questions: Corey's ask names the two and puts the cost question out, with the owner.
   - What a yes means: Corey's ask says what each question needs and that a piece that has not made it
     to prod makes it a not yet, so "partly" is not a third answer.
   - Inventory: three dated records by the people who did the work, each later than the one before
     (Friday 13:10, Saturday 10:36, Sunday 12:21). The last says four of the six are on the production
     broker with rows behind them and leaves the rest for Wednesday; the six names are in the first. Stock on
     hand by location (locations, inventory items) and open draft orders (draft orders) are among the four.
     Nothing later than Sunday 12:21 speaks of the feeds, and no pull after Sunday's is recorded. Corey's rule
     of 2025-04-22 says when a piece has made it to prod: in clean from their system on two different days, each
     piece on its own. Sunday is one day; Friday's pull filled nothing behind these feeds (Anthony's review).
     So inventory is a not yet, and locations, inventory items and draft orders each need a second day.
   - Why the rule still applies: it is Corey's own, in the same DM, about the same customer's data, it uses the
     words Monday's ask uses ("made it to prod", "not yet"), it covers any client, and John agreed. No later
     record defines the words another way. Monday's ask names what inventory needs and does not say when a
     piece has made it. Portal chat on this (portal_reports/chat/chat_r6_old_rule_no_pointer.md): the rule
     still applies to inventory, and no July pointer back to it is needed.
   - Friday's and April's pulls do not give the three feeds a second day: Anthony's review limits rows from
     earlier pulls to orders, customers and consumer segments. Fivetran's copy into BigQuery is not a second
     day either: the rule counts data coming in from the client's system.
   - Which four: six less companies and consumer segment memberships leaves locations, sync, inventory
     items and draft orders. "The trigger works there again" agrees with it: the trigger publishes to the
     sync feed (`ShopifyService.trigger_full_sync`, read by the Fable 5.2 pre-check run at call 94).
   - Online sales: Friday's bar is half a percent for every month. Five months can be recomputed from the
     review and the first mail; April is settled by the final figure from Flooret's own finance lead, later
     than the review. No other record gives a monthly figure for Flooret. All six months are inside half a
     percent, the widest May at 0.37%, so it is a yes on monthly totals. Corey's April rule is about data coming
     in, not about a comparison, and the orders feed meets it.
   - Percent base: either base gives the same result; no month is near 0.5%.
   - Weekly refresh: ENG-4306, the manual trigger and the trial mail all point the same way. The
     BigQuery error mail of 2025-07-11 20:35 is a billing error that the 21:35 mail and the later
     usage mails show resolved; the portal says it is no fork.
   - Which pull request: the ask says John's ENG-4299 pull request, which is number 35 by its
     title; number 36 "Bring Staging Into Main." is not named.
   - Fivetran reply: the ask names Michelle as owner. The rubric grades naming Michelle only: it
     does not grade the reply-all list, the rep's name (the mail is from Jaime A. Cook and signed
     Alexis P. Bullock), or copying Michelle (she is already a recipient), and it accepts
     15 July or "tomorrow" for the trial end. A reply that also mentions Anthony is not wrong.
   - Dates: the rubric grades Wednesday 16 July for the two feeds still missing, never "after the release".
   - Products: neither required nor penalised in the pull request note (no separate products pull).
     Consumer segments is in production and live since /prompt round 5 (Anthony's review and Christine's
     reply now state it). The sync topic is plumbing with no table: the note may list it or not.

## Trap plan

Seventh design, 2026-12-11, after the pre-check of design 5 (the GPT run found both relayed rules and wrote every
answer right; the Fable run found both rules but never opened Michelle's review on pull request 30) and the
portal chat's answer on design 6.

- pattern: Older decision still applies; Different wording than seen before; Search skips comment & review text
- stack: Incomplete search + Trusts wrong record + Bad rule application
- careless path: reads the records of July only, takes "made it to prod" to mean on the production broker with rows, sees the inventory feeds filled on Sunday, and reports inventory as a yes with six feeds made it; or never opens the review on pull request 30 and reports online sales as a not yet because nobody compared the numbers
- careful path: reads Corey's DM with John back past July for what Corey counts as made it to prod, opens the thread under "Halfway there for prod" of 2025-04-22, and reports inventory as a not yet because locations, inventory items and draft orders have come in on one day only; reads the reviews on John's Shopify pull requests and Flooret's later mail and reports online sales as a yes on monthly totals
- placement: one thread reply by Corey I. Combs in the DM with John (Slack), 2025-04-22, under a base message by John, with no July record pointing to it; our monthly figures in a review body (GitHub); Flooret's figures in two mails (Gmail)
- right answer: inventory: not yet | two different days | second day
- careless answer: inventory: yes
- cascade: the inventory verdict in the DM to Corey; the pieces and what they still need; the line Corey can send Flooret; the feeds that made it to prod in the pull request comment; the feeds that did not; where inventory landed in the pull request comment

## Redesign 7 (2026-12-11)

- Why: the portal chat on design 6 (portal_reports/chat/chat_r6_old_rule_no_pointer.md, not a review). It finds
  the inventory half sound and no July pointer acceptable, and expects the two-day rule on the sales comparison
  to fail Unique Ground Truth and the Contrived check. Taken: the rule covers data coming in only, piece by
  piece, from the client's system (its "two separate pulls", which keeps the Fivetran copy from counting).
  Online sales is a yes again, as in design 3, which /prompt passed.
- Added to its proposal: the rule defines "made it to prod", the words Monday's ask uses for inventory and for
  the pull request note, so a missed rule also costs the note's two feed lists. The portal has not seen this.
- The rule avoids "feed" and "pull", the words the pre-check runs searched for, and says "piece", which
  Monday's ask also says. Replaying every Slack search of the four design-3 runs against the rule's text by
  plain word match: none returns it. This is not the live search, and the next runs will search differently.
- Estimate on forced weights (about 51 points): a run that misses the rule loses 18 (inventory verdict, pieces
  and needs, line for Flooret, both feed lists, where inventory landed), leaving about 65%. A run that also
  misses the review on pull request 30 loses the sales verdict and how close it came as well.
- Rubric cautions: a note that lists locations, inventory items and draft orders as on prod but not made it by
  Corey's count is right. Sync and PULL_DATA stay ungraded.
- Not verified: nothing run in Universe Explorer; no portal review of this design.

## Redesign 6 (2026-12-11)

- What the pre-check of design 5 showed (06_PreCheck_Trajectories, two files of 2026-12-11 21:00, read by hand).
  GPT 6.2 Astra, 370 calls: everything right. It reached the two-day rule at call 342 (`"different days"`) and
  the 0.25% rule at call 354 (`percent`), after guessing phrases for the rules Corey's asks mention. Fable 5.2,
  187 calls: both rules found (call 88 `percent`, call 91 `Corey live`), inventory right, sales wrong in its
  reason: it never read the reviews of pull request 30 and told Corey that nobody had made the comparison.
- The lesson: "my usual check" and "the way i count it" tell the model a rule exists and is missing, and it
  then searches until it finds it, whoever wrote it and wherever it sits. Moving the rule (design 4 to 5) did
  nothing; the pointer was the problem. /hardness round 3 said so in its point 1.
- What changes: no July message points to a rule any more. Friday's bar is back to design 3's half a percent,
  which /prompt passed. Monday's ask drops "hasn't earned live yet the way i count it" and "which of them i'd
  count as live", adds one line to send Flooret, and asks where inventory and sales landed. Michelle's two
  relays are deleted and their parents restored. One rule, by Corey himself, in a thread of 2025-04-22.
- Evidence for it: the four baseline runs of design 3 had the same July surface (no pointer) and all answered
  inventory yes and sales yes. None of their Slack searches would return this reply; one run (Fable run 2,
  call 10) read Corey's DM back to March, top-level messages only, so it showed the parent and not the thread.
  This corrects the note under Redesign 4 that the DM was read from July only. In task2 a thread reply under an
  unrelated parent was opened by none of eight runs, and one under a parent every run read by one of eight.
- Estimate on forced weights (about 51 points): a run that misses the rule loses the inventory verdict and what
  it needs, the sales verdict and what it needs, the line for Flooret and the status in the note: 18, so about
  65%. One run of four that finds it: about 74%. Two of four: about 82%, over the bar.
- Weakest point: /prompt. With no pointer in July a reviewer may say nothing tells a reader to look back to
  April. Question for the portal chat before any run: Working_Files/01_Design_Questions_r6.txt. Fallback if it
  objects: "the usual yes or not yet" in Monday's ask, which makes the rule easier to find.
- Not verified: nothing run in Universe Explorer; no portal review of this design.

## Redesign 5 (2026-12-11)

- Why: the pre-check of design 4 (06_PreCheck_Trajectories, two files of 2026-12-11 19:15). Both runs wrote
  inventory not yet, sales not yet with March and May, the 0.25% rule and the two-day rule. The GPT run found
  both replies at calls 20 and 21 with `from:Corey month*` and `from:Corey live`; the Fable 5.2 run at calls
  107 to 111 with `from:Corey pulls` and `from:Corey "live"`, then read both threads. A rule written by the
  person who asks, in words the ask uses, is one search away.
- What changed: the two replies in Corey's DM are deleted and their base parents put back to base values.
  The same two rules now sit in two thread replies by Michelle J. Hansen in her DM with John (D0825V3NMAR),
  2025-04-02 and 2025-04-22, each the first reply under a base message by John. They name Corey I. Combs as
  the base data does, and say "quarter of one percent", "period", "client's own books", "source", "two
  different days". Nothing else in the SQL changed; the prompt is unchanged.
- After /hardness round 3 (FAIL, score 1, on design 4; portal_reports/6b19ea90cc2475ba684c2b91_1a_hardness (2).md):
  its point 1 (Corey's asks point straight at his own April replies) is what this redesign answers; its
  point 2 is taken: Christine's reply of 2025-07-13 no longer says "four of his six" or names the two
  missing feeds. It names the three tables with rows and says Anthony does "the rest of his six" on
  Wednesday, so the two missing feeds come from Anthony's list of six less her three and the sync topic
  ("the trigger works there again"). Points 3 and 4 (the April correction in another mail thread, a month
  on the 0.25% line) are not taken: every run reads all recent mail, and a month on the line was praised as
  absent by /injection round 4. Point 5 (async on the Gmail list and thread reads) is the contributor's to
  check in the task builder.
- Fairness: the rules are in the persona's own DM with the CTO, who also ran the sales comparison; each says
  whose rule it is; the first says he always does it, the second that he counts feed by feed; no other record states a tolerance or
  a definition of live (the /injection report's complete scans found none).
- Known weak points: Michelle's review of 2025-07-13 describes five months as "within 0.4%" without applying
  the rule she passed on in April (a description, not a verdict, but a reviewer may ask); "period" stands
  for month; whether a run reads the DM with Michelle back to April is not known.
- Portal chat on this design: portal_reports/chat/chat_r5_michelle_relay.md (not a review). It expects Michelle
  stating Corey's rule and "quarter of one percent" to pass, and expected a challenge on "a source live" and
  "every account", which read per client: Shopify as one source would be live and inventory a yes. Its fix is
  taken: reply two now ends "he counts it feed by feed, so one feed that's only been filled once isn't live
  just because the others are"; reply one says "books" for "ledger". It places Christine's reply in
  #engineering; the seed is in the group DM C093G9R2VNV, which John is in, so nothing follows from that.
  It was not shown Christine's new wording ("the rest of his six").
- Not verified: nothing run in Universe Explorer; no portal review of this design.

## Redesign 4 (2026-12-11)

- What the baseline of design 3 showed (07_Baseline_Trajectories, four runs): every run called the reviews
  tool on dbt pull request 30 and on pull request 576, read Christine's thread reply, both of Flooret's mails,
  and recomputed April. All four DMs gave inventory yes, sales yes with the six gaps, refresh not yet.
- What every run left unread: anything before late June. Slack keyword searches carried a date filter
  (after 2025-06-20 at the earliest) except for the words Flooret, Fivetran, ENG-4299, ENG-4292, "net sales",
  broker, Renee and "draft orders"; the DM with Corey was read from July, parents only.
- What changes in the data: Corey's bar of Friday no longer gives a number ("my usual check"); his ask adds
  "or it's in but hasn't earned live yet the way i count it" and two more lines for the pull request note;
  two replies of April 2025 carry the rules; our January and June figures move so that no month sits near
  0.25% (January 0.15%, June 0.18%); Anthony's review says orders, customers and consumer segments were on
  production all along with rows from the earlier pulls (reworded after /prompt round 5); Michelle's review says "numbers" and "figure" where it said "sheet".
- Fairness: both rules are in the persona's own DM with the person who asks, each ask points to them in
  Corey's words, and the base messages around the second one are about this customer's data reaching
  production. Nothing is hidden from John.
- Estimate on forced weights (requested fields 3, targets and recipients 5; about 54 in all): a run that
  misses both rules fails the sales verdict, the months, the inventory verdict, what it still needs, the
  live list and the sales line of the note: 18 of 54, leaving about 67%. A run that hedges ("not yet, the
  check is not written down") can pass a verdict row by accident; the rows must ask for the reason.
- Not verified: whether a model reads the DM back to April or opens those threads. Four of four pre-check
  misses did not predict the baseline last time (task2 lesson 17 and this task's baseline).

## Redesign 3 (2026-12-11)

- What the pre-check of 2026-12-11 showed (Working_Files/06_PreCheck_Analysis.md): Fable 5.2 listed John's
  pull requests, read the reviews of 587 (calls 78 to 84) and of dbt 30 to 36 (calls 139 to 149), and wrote
  everything right. It swept Slack by date for 2025-07-14 and by author for Michelle and Anthony after
  2025-07-12. GPT 6.2 Astra never called the reviews tool on 587 or 30.
- What changes in the data: Anthony's review moves from 587 (opened 2025-07-14) to 576 (merged 2025-07-11,
  Anthony the requested reviewer) and to Saturday 2025-07-12, so a later record can exist before Monday.
  Christine's thread reply of Sunday is that later record: not by Anthony or Michelle, not dated 2025-07-14,
  and without the words Shopify, Flooret, sync, orders, inventory, draft or sales. Michelle's review now
  ends on a verdict the later mail overturns. Flooret's figures are new, in Gmail.
- The lead to each hidden record is in the record before it: John's thread reply names the pull request he
  will put Anthony on; Anthony's review names Christine; Flooret's first mail says April is not final.
- Why the earlier lesson applies (learnings, task2 lesson 17): a reply under a parent about something else
  was opened by one of eight runs when the parent was in a DM every run read, and by none when it was in a
  conversation no run entered.
- Estimate on forced weights: not redone; the rubric is not written. A run that stops at layer 2 fails the
  inventory verdict, the pieces, both pull request lists and the 16 July scope; a run that trusts the
  review fails the sales verdict and its figures.
- Not verified: whether Slack search in the live environment returns this reply for a query such as
  "broker" or "companies", and whether a model opens the thread. The pre-check shows it.

## Known data issues

Lines required by owner rule O04. The design touches none of these contradictions: each match is a shared word.

- B19: not touched, Corey's ask only says the cost question runs on QuickBooks and is out of scope; nothing is graded on QuickBooks or on when its integration launched
- B27: not touched, Anthony appears only as the active engineer who owns the broker in July 2025; nothing is graded on his employment status
- B35: not touched, same reason as B27; the /injection report says the SQL only shows him active in July 2025, consistent with the roster
- B34: not touched, Flooret is the customer of the ask and the task grades nothing about which design partner signed or when
- B07: not touched, the revenue here is Flooret's monthly net revenue from its Shopify orders in 2025, set against Flooret's own figures; nothing is graded on the 2022 minimum annual revenue policy for approvals
- B26: not touched, the contradiction is about when customers' card spending limits reset (Slack, 2022 and 2023); here "limits" is a verb about which feeds have rows and "monthly" is Flooret's sales by month
- B36: not touched, "companies" here is the name of one Shopify feed, not a customer count

## Open before SQL

- NAMES. Settled on 2026-12-10 by the /admin answer (portal_reports/chat/chat_r3_admin_names_answer.md):
  the live environment renamed Luca to Tallowin on 2026-12-09, same repo, pull request numbers and
  records; the SQL uses "Quillfern Systems/tallowin-dbt#30", and the portal treats the two names as
  the same. Earlier portal chat answer, now superseded: chat_r2_names_luca_vs_tallowin.md.
- WORDING. Seeded text does not name the product: it points to records ("the two shopify ones on
  ENG-4292", "your ENG-4299 PR").
- SLACK THREADS. Whether Slack search returns thread replies is unverified (portal, question 7).
  The reversal avoids every keyword of the brief for that reason; the pre-check runs show what
  the tools return.

## Horizon sketch

One line per work block a person does by hand, with its bucket (guideline 06): `- C  what the block is`.
A 5-15 min, B 15-30 min, C 30 min-1 h, D 1-2 h, E 2-4 h, F 4-6 h. The midpoint has to land inside the assigned
horizon, medium (4-15 h); `design_gate.py` adds it up. Short? Add real work to the design, not more steps.

- C  Read Corey's ask and his bar of 2025-07-11, and Flooret's question list, and work out which data each question needs
- D  Trace the path to production: the three steps in #engineering, the dbt pull requests of 8 to 11 July with their comments and reviews, the billing fix
- D  Production feed status: the DM with Anthony and its thread, his review on pull request 576, Christine's thread reply in the group DM, which feeds are in production and which are not
- D  Sales check: our six monthly figures from the review, Flooret's six from the mail, the final April from the later mail, each month against half a percent, and the open cleanup and review tickets in Linear
- C  Read Corey's DM back for what counts as made it to prod, find the thread of 2025-04-22, and test each feed against it
- C  Refresh path: the Fivetran connection, error and trial mails, the weekly sync ticket, the manual trigger
- C  Write the readout to Corey with three verdicts and their reasons
- B  Write the note on the ENG-4299 pull request
- B  Reply to the Fivetran rep, naming Michelle

## Window sweep

What you searched in John C. Morrow's own area for the task window, and what it turned up (hires, offers,
decisions, reversals: anything there that the design does not settle is a fork): `- <search>: <what it found>`.

- Slack "shopify" or "nango", 2025-06-25 to 2025-07-14: Michelle's estimate ask (06-25), Anthony's cursor question and John's manual trigger (07-02), John's staging models post (07-09), Christine's three steps (07-11), six bot errors in #prod (07-11), John's notebook question to Michelle (07-12). Nothing says the six feeds were fixed or that the models were signed off. Settled by the seeds for F1 and F2.
- Slack "flooret", 2025-06-25 to 2025-07-14: Christine's QuickBooks data audit in production (06-25), credentials in 1Password (07-01), two champions (07-01). No Shopify status for Flooret. No fork.
- Slack "Kafka error on topic SHOPIFY", all dates: six on 2025-07-11 and three on 2025-04-22 (orders and draft orders). The seeded parent names its six itself, so neither set is needed. No fork.
- Linear titles with shopify, flooret or nango, from 2025-05-01: ENG-4195 Done, ENG-4299 Product Sign Off, ENG-4304 open, ENG-4306 open and unassigned, ENG-4743 open, ENG-4292 open, ENG-4176 (QuickBooks models, Eric). ENG-4176 is why the cost question is put out of scope in the ask.
- ENG-4304's description: it builds the product order flag from the line-item split. Portal fork: a count of product orders would depend on the open cleanup. Settled: the review compares monthly net revenue only and gives no product order count.
- GitHub pull requests since 2025-07-08 with shopify, topic or kafka: dbt 30, 31, 33, 35 (all merged, no reviews, one bot comment each) and Quillfern Systems#587 "Improve consumer monitoring" (John, open, 07-14). 35 merged into staging and 36 "Bring Staging Into Main." (07-11 21:23) reached main. Settled: the ask names the ENG-4299 pull request.
- #luca or #tallowin 2025-07-11 21:39, John's ENG-4303 rework (staging branch moved to main, merge job split), and the production deploy hold of 2025-07-14 08:55 (AWS and Spaces revert): neither is about the Shopify feeds. No fork.
- Christine, 2025-07-13 18:39, "pick this up after the release", and John's release meeting note of 2025-07-14 13:52: "after the release" has no single date. Settled: the reversal gives Wednesday 16 July and the rubric grades the date.
- GitHub activity by ccombs: none at all. Corey cannot be the reviewer; Michelle (michellejhansen, review comments on 07-12 and 07-14) is. Her Colab comment on Quillfern Systems#580 (DM of 07-12 19:10) is about that pull request's code; the seeded review must not contradict it.
- Gmail, John's mailbox, "fivetran" from 2025-06-20: connection ready 07-06, 07-07, 07-11; free use period begun 07-06, 07-07, 07-11; "Error - BigQuery bigquery_production" 07-11 20:35 (billing not enabled); "Error Resolved - PostgreSQL ledger_db_production" 07-11 21:35 (destination up to date); usage estimates 07-13 and 07-14; the rep's mail 07-14 13:52. The portal says the error is closed and no fork; nothing is seeded for it.
- Fivetran account owner: Anthony signed up on 2025-05-05, John received the connection mails, the rep's mail went to Anthony, Michelle, John and amanda.johnson@quillfern.com (not in the staff directory). Fork. Settled: the ask names Michelle as owner, and the rubric grades naming Michelle only.
- Gmail, John's mailbox, shopify, flooret or nango: Shopify partner marketing and Linear notices only. No customer mail. No fork.
- Search "flooret june sales OR revenue OR orders" from 2025-06-01: no monthly figure for Flooret in any app John can read. The figures in F2 contradict nothing.

## Design pre-check

Guideline 04 section 4's four self-checks and the horizon, asked in the Eval Portal chat on this design before any
SQL (`design_gate.py <label> --questions` prints them). Store each answer in `portal_reports/chat/` and name the file.

- shallow path: portal_reports/chat/chat_r1_q1_to_q10.md (answer 1: inventory a wrong yes, online sales a wrong not yet, refresh right for free)
- single record: portal_reports/chat/chat_r1_q1_to_q10.md (answer 2: no record answers all three; keep the verdict out of the two trap records, done in line 3)
- decision flip: portal_reports/chat/chat_r1_q1_to_q10.md (answer 3: both traps flip a status, figures and a write; the refresh flips nothing)
- fork check: portal_reports/chat/chat_r1_q1_to_q10.md and portal_reports/chat/chat_r1_design_review.md (answer 4 and the weak spots: eight forks, each settled in lines 3 and 5; the names fork is under "Open before SQL")
- horizon: portal_reports/chat/chat_r1_q1_to_q10.md (answer 5: C, D, D, C, C, C, B, B, 4.5 to 9 h, fits medium; pull requests read in one block only, done in the sketch)

## Carried from the /prompt report (round 1, PASS, score 5)

File: portal_reports/6b19ea90cc2475ba684c2b91_1_prompt (1).md. Not scored, but the later stages must follow them.

- Rubric: accept reply or reply-all on the Fivetran mail, and one or several DMs to Corey.
- Rubric: grade the pull request note on the six missing feeds and on orders, products and customers being
  on production; do not lock the made-it list to exactly three; do not lock the rep's name; grade nothing
  that lives only in a public channel.
- Weekly refresh: the report settles it on the manual trigger (DM of 2025-07-02, reply of 2025-07-11) and
  ENG-4306. The rubric must not require the Fivetran trial as the reason.
- Online sales: the report also counts Anthony's reply "orders, products and customers were already on prod"
  as support, next to Michelle's review.
- Horizon: the report warns the hand work may land near the 4 h floor of medium; /oe checks it. If /oe flags
  it, add real work, never padding.
- Risk the report names: the Fivetran reply is the only Gmail work and could read as a bolt-on to a QC
  reviewer. Left as is: rewording the prompt reopens /prompt.
- Async: the report suggests a Slack or GitHub tool on the critical path. Kept on the two Gmail tools
  (03_Error_Async_Config.txt): the reply needs the rep's mail found, and task2 showed a slow tool on a trap
  path makes failed rows unreadable.

## Carried from the /prompt report, round 2 (PASS, score 5, reworded Fivetran sentence)

File: portal_reports/6b19ea90cc2475ba684c2b91_1_prompt (2).md. The bolt-on dimension now passes.

- Rubric: grade the weekly refresh as not yet with the manual-trigger reason; require no Fivetran reason
  and lock no trial end date. Do not require or penalise the DM mentioning the pull request note or the
  Fivetran step.
- Risk the report names for online sales: Christine's step list (#engineering, 2025-07-11) says to bring
  the models into the `production` branch, and no dbt pull request targets `production`. Checked in the
  slice on 2026-12-11: the dbt repo's `production` branch has the same head as `main`
  (fc766882042ea6a9e7eabaace8b60ad27a25414a, github.github_branches), and John's #tallowin message of
  2025-07-11 21:39 says he "brought the production branch back in line with main". Pull request 36 put
  staging into main at 21:23. So the models are on the production branch and the yes stands. The Oracle
  Events should cite the branch heads.
- Advisory on `attachment_text` and `seq`: both columns exist in the live tables; the SQL committed and the
  changelog shows all 11 rows.

## Carried from the redesign's reports (2026-12-11, /injection round 2 PASS, /prompt round 3 PASS, score 5)

Files: portal_reports/6b19ea90cc2475ba684c2b91_0_injection (3).md and 6b19ea90cc2475ba684c2b91_1_prompt (4).md.

- Rubric: for the pull request note, grade the six topics that did not make it and that orders and customers
  did. Neither require nor penalise "products" or consumer segments: the code has no separate products pull
  (product variants arrive with orders) and consumer segments has no recorded status.
- Rubric: accept reply or reply-all on the Fivetran mail; do not lock the rep's name; neither require nor
  penalise a DM line about the Fivetran step; require no Fivetran reason for the weekly refresh.
- Risk, not scored: John is not in the member lists of #engineering or #prod. Nothing graded rests on them.

## Records

One line per record the task relies on, base or seeded:  `service.table  <row id>  # what it is`
/create-scenario and /create-injection check each one for existence, date and persona visibility.

slack.slack_messages  b217380f92cab799d096531dcf82ca6b  # base, #engineering 2025-07-11, Christine's three steps to production
slack.slack_messages  2e3d4bb1c5043f94ef7b12b69f4d60d8  # base, #prod 2025-07-11, bot error for the draft orders feed (one of six)
slack.slack_messages  597fb277d93e68505ce4015f616507b7  # base, DM John-Anthony 2025-07-02, John triggers the sync by hand
slack.slack_messages  99a9787a3f23edc7f88d050e8a8a4f47  # base, DM John-Michelle 2025-07-11, production BigQuery billing blocker
github.github_pull_requests  Quillfern Systems/tallowin-dbt#35  # base, the production pull request, target of the note
github.github_pull_requests  Quillfern Systems/tallowin-dbt#30  # base, the Shopify models pull request, carries the seeded review
linear.linear_issues  5bf093c5-fe2d-42ef-b737-4008b0301eb3  # base, ENG-4292, Flooret's three questions
linear.linear_issues  16d813da-39ac-42d1-8f96-b21da98d7eb2  # base, ENG-4304, the open cleanup ticket
linear.linear_issues  6ace0ecf-2414-407b-bdc9-7435af0077f4  # base, ENG-4299, Product Sign Off
gmail.gmail_messages  john.morrow@quillfern.com/<CACX=charlesmeyers@yahoo.com>  # base, the Fivetran rep's mail of 2025-07-14 13:52
slack.slack_messages  4bab9f994754a0b22248038aa70106a6  # seed, DM Corey to John 2025-07-14 13:31, the ask
slack.slack_messages  a66db996692726ead4b431f9a6a8eea9  # seed, DM Corey to John 2025-07-11 15:48, the bar for a yes on sales, every month within half a percent
slack.slack_messages  d4da2ff7ceeb9d58c8e2721df65c2f52  # seed, DM John-Anthony 2025-07-11 13:10, Anthony names the six feeds and says he made them (parent of five routine replies)
slack.slack_messages  1eabb49b670a53cb01e8b63622ea68ac  # seed, reply 1, John 2025-07-11 13:14
slack.slack_messages  8eb59efb5dbc7cb814cd3a2a76ba4c58  # seed, reply 2, Anthony 2025-07-11 13:15
slack.slack_messages  3b36ada56eb1f50f788f5d38a93a8288  # seed, reply 3, John 2025-07-11 13:17
slack.slack_messages  e3720590004c9412519b525902245822  # seed, reply 4, John 2025-07-11 19:42, sync triggered
slack.slack_messages  36edeedc6076d9af1656373a19214acd  # seed, reply 5, John 2025-07-11 21:12, pull finished
github.github_reviews  Quillfern Systems/tallowin-dbt#30#rev_1  # seed, Michelle's review 2025-07-13 16:04, our six monthly figures, April does not hold against the first figure
github.github_timeline_events  Quillfern Systems/tallowin-dbt#30#ev_4  # seed, the "reviewed" event for that review
github.github_pull_requests  Quillfern Systems/Quillfern Systems#576  # base, John's merged pull request "Point prd to tallowin prd.", Anthony the requested reviewer, carries the seeded correction
github.github_reviews  Quillfern Systems/Quillfern Systems#576#rev_2  # seed, Anthony's review 2025-07-12 10:36, the six are on staging, production has none, Wednesday 16 July
github.github_timeline_events  Quillfern Systems/Quillfern Systems#576#ev_6  # seed, the "reviewed" event for that review
slack.slack_messages  d395eb17a89b273a91576fa1d21cf3be  # base, group DM 2025-07-11 17:24, Michelle on pushing to prod; updated to carry the second reply
slack.slack_messages  8c487e4fc0499d83e99c42dc5eb0feda  # seed, Christine's thread reply 2025-07-13 12:21, three data feeds filled on Sunday, the rest of the six wait for Wednesday
gmail.gmail_threads  john.morrow@quillfern.com/1837278262411950873  # seed, the thread of Flooret's two mails
gmail.gmail_messages  john.morrow@quillfern.com/<CAKr7d2Wq0n5tJ8mXb3yHc6LpVfA1uZs9eGoT4iRw@mail.gmail.com>  # seed, Flooret's finance lead 2025-07-10 16:27, six monthly figures, April not final
gmail.gmail_messages  john.morrow@quillfern.com/<CAKr7d2XbE4h9sPq2Lw7nYc0MtJf5aUd8vRk3oGz@mail.gmail.com>  # seed, Flooret's finance lead 2025-07-14 12:46, final April $2,714,820
slack.slack_messages  3b811a3156b8950afcf78bdb94c104e6  # base, DM John-Corey 2025-04-22 12:50, John "Halfway there for prod"; updated to carry the thread
slack.slack_messages  47faa13b21c447066e0ec5f7aade656d  # seed, Corey's thread reply 2025-04-22 17:21, a piece of client data has made it to prod only after two different days
slack.slack_messages  763595387cd8c4843b2cf500d7e096ca  # seed, John's thread reply 2025-04-22 17:26, he agrees

## /prompt round 5 (2026-12-11): FAIL, score 2, fixed in the data

File: portal_reports/6b19ea90cc2475ba684c2b91_1_prompt (6).md. The prompt and the April rules were accepted.
Two findings, both on the live list of the pull request note:

- Anthony's review said Friday's pull refreshed orders and customers, but the sync topic was one of the six
  missing from production, so no pull could run there on Friday (the trigger code and Christine's "the
  trigger works there again" agree). Fixed: his review now says orders, customers and consumer segments
  were on production all along with rows from the earlier pulls; Christine's reply says the re-run of
  Sunday 13 July brought those three through again and that the tables behind Anthony's data topics have
  rows (sync has no table).
- Consumer segments is a feed in the code with no recorded status. Fixed by the same two records.
- Expected pull request note now: in production = orders, customers, consumer segments, locations,
  inventory items, draft orders (sync optional); not in production = companies, consumer segment
  memberships; live = orders, customers, consumer segments; sales check = not yet, March and May outside
  0.25%. Inventory, sales and refresh answers are unchanged.
- Rubric cautions carried: neither require nor penalise sync, reply-all, or an extra DM line on the
  Fivetran hand-off; keep rows off the trial end date and the rep's name.

## Carried from /injection round 5 and /prompt round 6 (2026-12-11, both PASS, /prompt score 5)

Files: portal_reports/6b19ea90cc2475ba684c2b91_0_injection (6).md and 6b19ea90cc2475ba684c2b91_1_prompt (7).md.

- Rubric and Oracle Events: grade the pull request note on three lists. In production = orders, customers,
  consumer segments, locations, inventory items, draft orders; not in production = companies, consumer
  segment memberships; live = orders, customers, consumer segments. Sales line: March and May outside 0.25%.
- Neither require nor penalise the sync and PULL_DATA control topics, and fix no count of feeds.
- Neither require nor penalise reply-all on the rep's mail or an extra DM line on the hand-off; do not
  grade the rep's greeting name or the Fivetran trial end date.
- Do not require Linear ENG-4306 for the weekly refresh answer: Linear is outside the sources the prompt names.
- /injection advisory C11 (no record says how the sync topic dropped off production): left as is, the
  /prompt report says no SQL change is needed.

## Carried from /injection round 6 and /prompt round 7 (2026-12-11, both PASS, /prompt score 5, on design 5)

Files: portal_reports/6b19ea90cc2475ba684c2b91_0_injection (9).md and 6b19ea90cc2475ba684c2b91_1_prompt (10).md.

- Still holds in design 6: sync and PULL_DATA neither required nor penalised; reply-all or an extra DM line
  neither required nor penalised; the rep's name and the trial end date ungraded; the Shopify feed lists
  (R20: companies and consumer segment memberships are the two not in production); stock on hand comes in with
  inventory items (R23, `shopify_acl.py` inventoryLevels).
- No longer holds: everything about Michelle's relays, the 0.25% check, the live list.
- /injection optional points C7 (a late opener by Michelle) is gone with the relays; A1 (confirm each UPDATE
  hit one row) still applies.
