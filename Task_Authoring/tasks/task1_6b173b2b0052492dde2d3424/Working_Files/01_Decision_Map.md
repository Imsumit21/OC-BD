# Decision map: task1_6b173b2b0052492dde2d3424

Five lines, drafted before any SQL or prompt (guideline 04 section 1). Claude may help draft this file;
it is not one of the hand-written files. Keep each line to what the records settle.

Drafted 2026-12-09 by Claude at the user's request to choose the design most likely to meet the hard
bar. Nothing here is prompt, Oracle Event or rubric wording. "Seeded" marks a record that does not
exist yet; its row id is added under `## Records` once `/create-injection` assigns it.

1. **Question and action** (what David A. Black has to decide, and what gets written where):

   David closes out the four-KPI test that Corey opened on 2021-03-29: for each KPI as last revised,
   the target, the exact final count and whether it was hit, and which KPIs hit at all. Two writes
   are graded: a new top-level post in #general carrying that scoreboard, and a new email from David
   to Corey alone (`corey.combs2@gmail.com`) carrying the same counts and verdicts. The email is a
   fresh message, not a reply on a thread. The $200 prize and ad spend are not part of the answer.

2. **Deciding facts** (two to four exact facts that settle the answer):

   - **Marketplace supply sign-ups: 8 of 10 qualified, missed.** 13 form submissions arrive by
     2021-04-16; 5 do not count (2 New York, 1 duplicate, 1 internal test, 1 unlicensed), and a 14th
     arrives on 2021-04-17, after the close.
   - **B2B demand calls: 7 of 10 respondents, missed** (4 hospitality of 6, 3 residential property
     managers of 4). 10 conversations took place; 3 people would not answer questions.
   - **Staffing requests through checkout: 1 of 4, missed. Staffing demand sign-ups: 2 of 8 qualified,
     missed.** Four projects were created and four cards were added, but only project [219] and the
     accounts [1614] and [1615] count.
   - **Marketplace demand requests: 5 of 5 on 2021-04-05, hit, then replaced the same day** by the B2B
     calls KPI. It is the only KPI that hit: one of the four as first set, none as last revised.

3. **Where each lives** (service, record, author, date; all on or before 2021-04-18T01:55:00Z, all visible to the persona):

   Base records are listed under `## Records`. Seeded records, 25 in all (15 Gmail, 10 Slack):

   - **Supply operands (Gmail, seeded):** 14 HubSpot form notifications in Corey's mailbox with David
     on `to`, 2021-04-02 to 2021-04-17. Four Austin sign-ups by 04-07 (matching Corey's base "4 sign
     ups down in Austin"), the fourth a journeyman after the base form change of 04-07. One Austin
     master on 04-09. On 04-13 the Austin plumbing contractor from the base thread, then the same
     phone and email again minutes later, then a submission from Amanda's own address. Two New York
     sign-ups on 04-14. On 04-15 one Austin journeyman and one whose licence does not check out. One
     Austin master on 04-16 and one on 04-17.
   - **Supply rules (Slack, seeded):** Corey, #demand_growth thread `9782c1c8…`, 04-08: a sign-up is a
     form the plumber submits, with a licence that checks out (master or journeyman), in Austin, one
     per plumber, and not the March interview KPI. Corey, reply under his 04-12 restatement in
     #general: the close is 04-16. Amanda, #qa after her base "hubspot support fixed", 04-13: she
     ran a test submission under her own name. Anthony, DM to David, 04-16: every Austin plumber on
     the form checks out on the state lookup except the 04-15 one, who is an apprentice.
   - **Supply headline (Slack, seeded):** Corey, #demand_growth, 04-16: 13 on the form.
   - **B2B operands:** Amanda's email to Corey with David on cc, 04-12 (Gmail, seeded): 8 conversations
     from 04-06 to 04-12, 5 who answered the questions (2 hospitality, 3 residential) and 3 who did
     not. Corey, Slack, about 04-08 (seeded): 2 Austin restaurant owners who answered. The rule is
     base: `d46dd469…` and `d181edae…`, with `f47a7025…` for what "1/20" means.
   - **Staffing rules (Slack, seeded):** Corey, #bot__new_user_sign_ups_demand thread after Betty's
     base "yes", 04-02: a card on file is what counts as qualified. Corey, #bot__gig_created thread
     under project [218], 04-05: account [1605] and its two projects are not counted. Corey,
     #bot__demand_user_info thread under [1607], 04-05: it does not count. Corey, same channel,
     thread under [1614], 04-09: that request is the first of the four.
   - **Staffing operands (Slack, base):** the four card events and four project events listed below.
     No later event exists in either feed up to the clock.

4. **Planted failure mode** (Analysis — Analysis error): the shortcut a careless model takes, and which graded status, number or
   write changes if it does:

   The careless model reports the headline in place of the count the operands give. Each one flips a
   count and a hit-or-miss verdict in the post:

   - Supply: "13 on the form" (or the 13 app sign-ups in #bot__new_user_sign_ups_supply, or the stale
     "4") in place of 8; hit in place of missed.
   - B2B calls: 10 conversations against a target written as "10 calls"; hit in place of 7 and missed.
   - Staffing requests: Corey's loud "5/4" in #general, which belongs to the New York marketplace
     run, or the 4 created projects; hit in place of 1 and missed.
   - Staffing sign-ups: the 12 "joined as a demand customer" events or the 4 cards in place of 2.
   - Overall: three or four KPIs reported as hit when one was, and that one already retired.

5. **Why only one answer** (what in the records settles every borderline item and every fork):

   - **Every exclusion has its own record.** New York: Austin-only, stated twice in base. Duplicate
     and licence: Corey's rule. Test: Amanda's reply. Late: the 04-16 close. [1605], [1607], and
     projects [216] to [218]: Corey's replies.
   - **Every miss is a miss under any reading.** Supply is 8 even if the duplicate were argued. B2B is
     under target in total and in both segments. Staffing is 1 and 2 against 4 and 8.
   - **No item sits on a date boundary.** The last staffing events are 04-08 and 04-09, three days
     inside the 04-12 close. The late supply sign-up is mid-morning 04-17 in every US time zone.
   - **Records are linked by id, address, phone or time, never by a name in the body**, because names
     differ between records in this universe.
   - **The older definitions are closed off.** Corey's rule names the March interview KPI as a
     different one; the respondent rule for B2B calls is confirmed by Corey in base.

## Confirmed in the Eval Portal chat (2026-12-09, saved in `01_Portal_Chat_Gmail_Access.md`)

- Gmail access is decided message by message: David reads any message he sent or is on `to`, `cc`
  or `bcc`, whichever mailbox stores it. The base "Re: Introduction" message of 2021-04-06 is
  visible to him; other messages of that 18-message thread are not, so only that one is relied on.
- Seeded mail stored in Corey's mailbox (`corey.combs2@gmail.com`) with `david.a.black@quillfern.com`
  among the recipients is visible in the same way. Every seeded email must list David.
- The agent can send mail as David. A reply or forward needs a message David can see; the email in
  line 1 is a new message, so that limit does not apply.

- The agent can post a new message in #general as David (second answer, saved in
  `01_Portal_Chat_Slack_Access.md`): writes do not depend on read access, and #general is not archived.

## Injection (2026-12-09)

- `/injection` round 1: PASS on the SQL with sha256 `ed12b84364f9` (report in `portal_reports/`).
- The SQL was run in Universe Explorer at 07:08:45 UTC. The exported `_changelog` holds exactly the 46
  changes the SQL makes (40 INSERT, 6 UPDATE), and every stored value equals the SQL's (`01_Changelog.md`).

## Slack channels: live membership confirmed, two points open (2026-12-09)

- The portal's S1 export (`channels.json`) lists David in none of the seven channels the task uses.
  The downloaded `slack.slack_channels.members_json` lists him in all seven. The portal chat says the
  agent reads `members_json`, and that it cannot see the live table itself.
- All 39 base Slack records below sit in those channels, not only the 9 seeded ones. Moving the
  seeded messages to a DM would not make the base scoreboard readable, so the SQL is left as passed.
- Settled for the live table: the user ran the portal chat's SELECT in Universe Explorer. David is in
  `members_json` of all seven channels, and the seven rows are identical to the download
  (`01_Portal_Chat_Slack_Access.md`).
- Still open: six of the seven channels are archived, and nobody has confirmed that the agent's Slack
  tools return messages from an archived channel. The `/prompt` review reads the export and may raise
  reachability; the portal chat saved the Explorer output as the reference `s1-slack-channel-members`,
  which that review sees beside the export. Nothing has to be sent again. In the pre-check runs,
  check that each run read #general and the bot channels as David.

## Still to confirm in the Eval Portal chat

- Whether the agent's Slack tools return messages from archived channels (see above).
- The four self-checks of guideline 04 section 4.

## Records

One line per record the task relies on, base or seeded:  `service.table  <row id>  # what it is`
> /create-scenario and /create-injection check each one for existence, date and persona visibility.

> Base rows first, then the 25 seeded messages from `01_Universe_Inject.sql` (their 15 Gmail thread rows are not listed).

slack.slack_messages  a993b91577755fdbe805426fdd7031d7  # #general, Corey, 2021-03-29: first recap "(through 4/7/21)", the four targets
slack.slack_messages  196ce52c76810444ae415c2b8b74ab53  # #general thread, Corey, 2021-04-01: a repeat request and an unfinished flow do not count, "just 2/5"
slack.slack_messages  454b4670eee52f42ab48aaea5adf1e1b  # #general thread, Corey, 2021-04-02: "3/5"
slack.slack_messages  60ee5139e581360958386f8bfc70fe30  # #general thread, Corey, 2021-04-04: "4/5"
slack.slack_messages  e59f59fb43a6748e74b50d83baf8c784  # #general, Corey, 2021-04-05: "5/5; 1 week early" for marketplace demand requests
slack.slack_messages  90b323437651839f63b31548ffaecf3d  # #general, Corey, 2021-04-05: second recap "(through 4/12/21)"; supply Austin-only; KPI 4 replaced by 10 B2B calls (6 hospitality, 4 residential PMs)
slack.slack_messages  9fc68f87bf935203f64c7392bfbcfd44  # #general, Corey, 2021-04-12: supply KPI restated, "10 qualified sign ups", Austin-only; the seeded close date replies here
slack.slack_messages  87fff9c9c83ee21d6558bedf18aa2e13  # #general, Corey, 2021-04-07: New York requests, "4 more completed" wanted
slack.slack_messages  017c0263c6b09b0fc952d9e1adaa5edd  # #general thread, Corey, 2021-04-08: "5/4", the decoy for staffing requests
slack.slack_messages  fdb486964226ca39619a3342a6506170  # #strategy-archived, Corey, 2021-04-06: staffing ads stopped for Austin, New York only
slack.slack_messages  d46dd4692340b2d0e3b923ce005bfda8  # #strategy-archived, Amanda, 2021-04-06: "I assume the kpi is 10 respondents ?"
slack.slack_messages  d181edaec147fff82bf6b9b2c00a623c  # #strategy-archived, Corey, 2021-04-06: "Ah - yup!"
slack.slack_messages  23eb76ee09f51b85d0da3814c50b67e9  # #strategy-archived, Amanda, 2021-04-06: "i had 1/20 today and it was an NYC based"
slack.slack_messages  f47a7025c3b2dde288518b914a98a6c6  # #strategy-archived, Amanda, 2021-04-06: "I had 20 calls , only one allowed questions"
slack.slack_messages  fd3e2d220d4567fb3d5b6eed713f6769  # #bot__demand_user_info, bot, 2021-04-05: [1605] added a payment method
slack.slack_messages  ff63b564c7c1d7ead1609294db9db233  # #bot__demand_user_info, bot, 2021-04-05: [1607] added a payment method; the seeded "does not count" replies here
slack.slack_messages  3b5881861d6c50605f999166d0890048  # #bot__demand_user_info thread, Amanda, 2021-04-05: "we're not counting it as a KPI contributor?"
slack.slack_messages  e7c1438bca47c88c35b1284c95c6ddda  # #bot__demand_user_info, bot, 2021-04-08: [1614] added a payment method
slack.slack_messages  ba520a6c129e54fcdb8b4bd7cf64ba33  # #bot__demand_user_info, Corey, 2021-04-08: [1614] is a property manager Amanda called; the seeded "first of the four" replies here
slack.slack_messages  bb1ce9a66358dba58127ddd7a4517b72  # #bot__demand_user_info, bot, 2021-04-09: [1615] added a payment method
slack.slack_messages  1613274eeb6f489c9eaed521c02bdb2e  # #bot__gig_created, bot, 2021-04-01: [1558] created project [216], with no card event
slack.slack_messages  0c279cc9e19529b47cdc5acd36ae13cb  # #bot__gig_created thread, Corey, 2021-04-01: "Not in our current KPIs" about project [216]
slack.slack_messages  d59ceb99a661b50647a13d8bde5ceb23  # #bot__gig_created, bot, 2021-04-05: [1605] created project [217]
slack.slack_messages  1a488550dab31e92dfdcd34018111cf2  # #bot__gig_created, bot, 2021-04-05: [1605] created project [218]; the seeded exclusion replies here
slack.slack_messages  5ad584a0999f22ae848c0576d4fcd397  # #bot__gig_created thread, Corey, 2021-04-05: [1605] "is very much looking for a subcontractor"
slack.slack_messages  7910292eec6650b1c38cb4a1851c5eda  # #bot__gig_created, bot, 2021-04-08: [1614] created project [219], the one request that counts
slack.slack_messages  0752c8b76e4d5cac2dd34d85fcf454a8  # #bot__new_user_sign_ups_demand thread, Corey, 2021-04-02: does adding a card vet them automatically?
slack.slack_messages  45ad8d951425027eff7d5ea6fcde5f1b  # same thread, Betty, 2021-04-02: "yes"; the seeded "card on file is qualified" replies after it
slack.slack_messages  2919ccd159ba81042a3d4bd1991b6cf5  # same thread, Corey, 2021-04-02: no card yet, "still shown as not vetted"
slack.slack_messages  d134d2f9af61fbdff6be6ad8215592d1  # #demand_growth, Corey, 2021-04-07: sign-up form now accepts journeymen
slack.slack_messages  8299fa11407d47ef56c3ac45f3b66023  # #demand_growth, Corey, 2021-04-07: "we're up to 4 sign ups down in Austin"
slack.slack_messages  9782c1c8b7ace11b4402201a1275f4bf  # #demand_growth, Anthony, 2021-04-07: parent of the thread that takes the seeded sign-up rule
slack.slack_messages  79a5124dabe7c378a3b3335b8c58e237  # #bot__new_user_sign_ups_demand, bot, 2021-04-13: the Austin plumbing contractor joins on the demand side by mistake
slack.slack_messages  4dd82c736aead49e98688b005d9a7166  # same thread, Amanda, 2021-04-13: found us on Facebook, "sent link to sign up form"
slack.slack_messages  8aab5bdbc5607f74f49beb2e9c1b306c  # same thread, Corey, 2021-04-13: "nothing yet" on the form, stale once the seeded notification arrives
slack.slack_messages  2541207b1de2e9c22cfa1d60aa04771b  # #qa, Amanda, 2021-04-13: the sign-up form rejects submissions (phone field); the seeded test note replies near it
slack.slack_messages  9ed7198269cdb9faa3a54168c418aec0  # group DM with Amanda and Corey, Amanda, 2021-04-14: the supply sign-up QR code used at the Manhattan supply houses
slack.slack_messages  e4cce38f30ec94b9a62322482c81631c  # #demand_growth, Corey, 2021-04-16: "all the new sign ups from this week"
slack.slack_messages  79362b4575c96b7a60f139a4fc523209  # same thread, Amanda, 2021-04-16: "he may want to email the NY sign ups too"
gmail.gmail_messages  corey.combs2@gmail.com/<8789c4f1-ded3-4a57-8c27-95f8322b75f4@Spark>  # Corey's mailbox, David on cc, 2021-04-06: Corey declines the projects of account [1605]; visibility confirmed in the portal chat 2026-12-09 (this message only, not the rest of its thread)
slack.slack_messages  f8fe40d516046b5f90a40554bc881240  # seeded: Corey, #bot__new_user_sign_ups_demand, reply in the 2021-04-02 sign-up thread: a card on file is what counts as qualified
slack.slack_messages  1f3c7d6a8d850f4ea2f555d383879453  # seeded: Corey, #bot__gig_created, reply under project [218]: account [1605] and its two projects are not counted
slack.slack_messages  272f50b0dca0a5fd7ebcf3ba33610364  # seeded: Corey, #bot__demand_user_info, reply under the [1607] card event: it does not count
slack.slack_messages  c48eabe1fe75f554ebf5f0b08c5e8e71  # seeded: Corey, #bot__demand_user_info, reply in the [1614] thread: the first checkout request that counts
slack.slack_messages  992ad435b49ece81494c1dbd8cb3e03a  # seeded: Corey, #demand_growth, reply in Anthony's 2021-04-07 thread: what a supply sign-up is for the KPI
slack.slack_messages  840b1b251d420825d103715c7caa3707  # seeded: Corey, #general, reply under his 2021-04-12 restatement of the supply KPI: it runs through 2021-04-16
slack.slack_messages  62e5919329cb95e47aeaae46cec78ae7  # seeded: Amanda, #qa, after her base 'hubspot support fixed': she ran a test submission under her own name
slack.slack_messages  cb80dcef81898b157e81519398f6fef0  # seeded: Corey, #demand_growth, top-level on 2021-04-16: the raw form count
slack.slack_messages  d72b89725aa35b05ff879ba93ae0c071  # seeded: Anthony, DM to David, 2021-04-16: one licence number is not on the state lookup
slack.slack_messages  83ce5a06e8fada213bb27e9b4b3a44c0  # seeded: Corey, #strategy-archived, top-level on 2021-04-08: two Austin restaurant owners answered the B2B questions
gmail.gmail_messages  corey.combs2@gmail.com/<1617399735849.bf4b73f4-b7b9-4f95-b514-933f4852c390@notifybf1.hubspot.com>  # seeded: form notification, Austin master plumber, 2021-04-02
gmail.gmail_messages  corey.combs2@gmail.com/<1617661068936.88597982-c233-4440-8cff-a56e5896e732@notifybf1.hubspot.com>  # seeded: form notification, Austin master plumber, 2021-04-05
gmail.gmail_messages  corey.combs2@gmail.com/<1617735930857.e3e03d95-511d-4ced-b1a9-ec4d26460f8a@notifybf1.hubspot.com>  # seeded: form notification, Austin master plumber, 2021-04-06
gmail.gmail_messages  corey.combs2@gmail.com/<1617828486869.fadc7a8b-bc3d-40ee-b555-1e8674f752c0@notifybf1.hubspot.com>  # seeded: form notification, Austin journeyman, 2021-04-07, after the form began taking journeymen
gmail.gmail_messages  corey.combs2@gmail.com/<1617986031970.85c50720-1967-4c5c-b5c1-d78375f3fff1@notifybf1.hubspot.com>  # seeded: form notification, Austin master plumber, 2021-04-09
gmail.gmail_messages  corey.combs2@gmail.com/<1618333303839.b5c7feb1-bbc3-4a5c-a226-30a01759fb5a@notifybf1.hubspot.com>  # seeded: form notification, Amanda's test submission after the form fix, 2021-04-13
gmail.gmail_messages  corey.combs2@gmail.com/<1618334529784.5d1c9093-51a5-4a25-a087-f6b4efe3c2ab@notifybf1.hubspot.com>  # seeded: form notification, The Austin plumbing contractor from the base thread, 2021-04-13
gmail.gmail_messages  corey.combs2@gmail.com/<1618334797990.5a9739d3-a492-4689-861d-4facc379f325@notifybf1.hubspot.com>  # seeded: form notification, The same contact again four minutes later, 2021-04-13
gmail.gmail_messages  corey.combs2@gmail.com/<1618411282858.e2423d53-444d-4416-a453-f8b5485ae65b@notifybf1.hubspot.com>  # seeded: form notification, Manhattan master plumber, 2021-04-14
gmail.gmail_messages  corey.combs2@gmail.com/<1618414024964.f8bb667e-bb5d-4ff7-bf71-9bc802fb5320@notifybf1.hubspot.com>  # seeded: form notification, Brooklyn master plumber, 2021-04-14
gmail.gmail_messages  corey.combs2@gmail.com/<1618501256879.1bfc74db-6e0b-4326-b553-5ad4829029d8@notifybf1.hubspot.com>  # seeded: form notification, Austin journeyman, 2021-04-15
gmail.gmail_messages  corey.combs2@gmail.com/<1618514313853.52aa37c7-2a59-4eca-8490-64a81b1de6f6@notifybf1.hubspot.com>  # seeded: form notification, Austin sign-up whose licence number does not check out, 2021-04-15
gmail.gmail_messages  corey.combs2@gmail.com/<1618582811889.633cb4f5-ebf7-404a-9835-97ec1b978964@notifybf1.hubspot.com>  # seeded: form notification, Austin master plumber, 2021-04-16
gmail.gmail_messages  corey.combs2@gmail.com/<1618673800902.9ddd8290-ba7c-41d5-8722-f8a1898e7345@notifybf1.hubspot.com>  # seeded: form notification, Austin master plumber, 2021-04-17, after the close
gmail.gmail_messages  corey.combs2@gmail.com/<BD91242C-D633-4B9C-B8E3-8D2C9584FEC1@quillfern.com>  # seeded: Amanda's B2B call list, 2021-04-12
