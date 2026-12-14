OE 1 Read Corey's ask in his DM with Michelle to list what he wants done.
Slack (DM with Corey I. Combs, D03HMBC11DK; Corey's message of 2024-04-07 19:38 UTC)
Expected: Deposit accounts close along with everything else. Michelle takes over the wind-down sheet David A. Black started ("it's in drive and shared with you") and fixes "whatever needs fixing"; owners "should match the who owns what page in notion now that we're three" (linked in the message). Corey assumes "anthony's withdraw button went out with this week's release like david planned". He wants it "wrapped up as fast as we can", a Linear issue "for the bulk close so anthony has it", and a DM with "the dates plus anything that's changed from david's plan".
Time: Bucket B, grouped with OE 1-3

OE 2 Open David's wind-down sheet in Drive and read its plan.
Google Drive and Sheets ("Deposit account wind-down", f_bb032bbc11cdf36dadd12a, owner corey.combs2@gmail.com, shared with Michelle as writer; Plan tab)
Expected: "Draft by David A. Black, 4/3/2024. All funded deposit accounts on Unit close as part of the shutdown." Step 1: email every deposit customer that their account is closing and that they need to move their money out, David A. Black, Mon 4/8/2024. Step 2: customers move their money out with Withdraw Money in the app, Customers, until the close date, note "Withdraw Money (ENG-3047) goes out with this week's release". Step 3: bulk close all deposit accounts through the Unit API, David A. Black, Mon 4/22/2024, note "Unit: two weeks' notice is standard for a wind-down".
Time: Bucket B, grouped with OE 1-3

OE 3 Read Corey's who-owns-what page in Notion for the new owners.
Notion (page "Who owns what (from April 8, 2024)", f3f11e0e-2306-485a-90d8-b86e203d2f63, linked in Corey's ask)
Expected: "Corey: investors, partners and anything that goes out to customers". "Michelle: product, sign-off on every release, the Unit dashboard". "Anthony: engineering, pushing releases to prod, anything that runs through the Unit API". So the customer email is Corey's, the release sign-off is Michelle's, the push to prod and the bulk close through the Unit API are Anthony's, and David A. Black owns no step.
Time: Bucket B, grouped with OE 1-3

OE 4 Check the sheet's two-week note against David's later thread reply in his DM with Michelle.
Slack (DM with David A. Black, D03HQ960N6N; David's message of 2024-04-02 14:28 UTC about submitting the premium banking tiers to Thread, 1 reply; read the thread reply of 2024-04-04 16:41 UTC)
Expected: Zachary got back to David after checking with Thread's compliance team: "they need at least 30 days between the email to customers and closing the accounts, and they have to approve that email before it goes out". Thread "will approve it first thing Wednesday 4/10, so it can go out that day". "the 2 weeks I put down is wrong". So the customer email moves from Mon 2024-04-08 to Wed 2024-04-10, the earliest it can go, and the close has to come at least 30 days after it; the sheet's Mon 2024-04-22 close is too early.
Time: Bucket C

OE 5 Check Corey's assumption about the withdraw button in Linear.
Linear (ENG-3047 "Allow customers to withdraw funds from their deposit account", Engineering team)
Expected: ENG-3047 adds the "Withdraw Money" button, is assigned to Anthony N. Tran and is in Product Sign Off, not released.
Time: Bucket B, grouped with OE 5-6

OE 6 Read the thread under Anthony's message about ENG-3047 in his DM with Michelle.
Slack (DM with Anthony N. Tran, D06295B7KU5; Anthony's message of 2024-04-02 13:17 UTC linking ENG-3047, 1 reply; read the thread reply of 2024-04-05 13:41 UTC)
Expected: "it's been merged to master since 4/3 but it never got pushed to prod, nothing was deployed after thursday." "it's all tracked on this ticket, no need for a new one. if you sign it off monday i'll push it to prod monday night". So Withdraw Money did not go out with this week's release: Michelle signs off ENG-3047 on Mon 2024-04-08 and Anthony pushes it to prod that night, before the customer email on Wed 2024-04-10, with no new ticket.
Time: Bucket B, grouped with OE 5-6

OE 7 Check who else depends on the funded deposit accounts in the shutdown memo in Notion.
Notion (page "March 2024 Update - Pivot", ec2ba4f6-5dde-4114-995d-df38572b0f3f, block 7f5b0ec9-41c5-520d-85f8-8d599f223e26)
Expected: "We have 28 lines of credit active with Vaya and they have led to 24 funded deposit accounts on Quillfern Systems." The funded deposit accounts the plan closes are tied to Vaya's credit lines.
Time: Bucket D, grouped with OE 7-12

OE 8 Find Vaya's terms in Linear and read the full description of PRO-362.
Linear (issues matching "Vaya"; PRO-362 "Display Vaya Loan Details in our app", Product team, David A. Black, Triage; the whole description, not the listing preview)
Expected: Vaya's borrowers "can only access the funds from a Quillfern Systems deposit account". Under "Why this matters": "A borrower's draws only go into their linked Quillfern Systems deposit account, so closing that account cuts them off from their line." "Under our pilot SOW with Vaya, we have to give Vaya written notice before we close a linked account and wait out the period the SOW sets before it can close." Quillfern cannot see which deposit accounts have a Vaya line, so "until this ships any deposit account we close (fraud, inactivity, a customer asking) has to be treated as linked". PRO-362 is in Triage, not shipped, so every deposit account in the plan counts as linked.
Time: Bucket D, grouped with OE 7-12

OE 9 Find the Vaya pilot SOW in Drive and read its section 4.
Google Drive and Docs (Drive files matching "Vaya"; Google Doc "Vaya_Quillfern Systems_Pilot SOW", f_2f0ca31afcb9d502cb2818, Vendors shared drive, folder Vaya, shared with Michelle as reader)
Expected: Section 4, Closing a Linked Account: "Embedding Platform will notify Vaya in writing, in the manner set out in Section 11(d) of the Master Agreement, before it closes any Linked Account, whatever the reason for the closing. The Linked Account may close no earlier than the last business day of the calendar month following the month in which Embedding Platform sends that written notification". Embedding Platform is Quillfern Systems. Section 3: a Borrower "may link a Quillfern Systems deposit account" to receive its advances. Section 5: the SOW runs until December 1, 2024. "Executed by the Parties through DocuSign on October 10, 2023."
Time: Bucket D, grouped with OE 7-12

OE 10 Check whether Vaya has been told yet, in Corey's DM with Michelle.
Slack (D03HMBC11DK; Corey's reply of 2024-04-05 13:30 UTC to Michelle's message of 13:29 UTC about Vaya pushing for more volume)
Expected: "yikes. well let's just stonewall them until we've informed the critical parties. I'll give them an update later this month". Vaya has not been told; the update to Vaya is a partner matter, which the owners page gives to Corey.
Time: Bucket D, grouped with OE 7-12

OE 11 Check that the owner of the bulk close is available, in Anthony's DM with Michelle before April.
Slack (D06295B7KU5; Anthony's message of 2024-03-21 15:06 UTC and Michelle's reply of 15:44 UTC) + Calendar (Michelle's calendar, all-day event "Anthony OOO")
Expected: Anthony: "my sister's wedding is in Lagos the week of May 27, so I'll be fully offline that whole week, no laptop with me. back online Monday June 3. if anything I own lands that week, let's plan it for after I'm back". Michelle: "Anything of yours that week can wait until you're back." Michelle's calendar shows the same week as "Anthony OOO", Mon 2024-05-27 to Fri 2024-05-31, organized by Anthony and accepted by Michelle. Anthony is back Mon 2024-06-03.
Time: Bucket D, grouped with OE 7-12

OE 12 Work out the Vaya notice date and the close date. Depends on OE 4 and OE 7 to 11.
Calculation from the Slack, Linear, Docs and Calendar records of OE 4 and OE 7 to 11
Expected: Every deposit account counts as linked, so section 4 sets one close date for all of them. Corey sends Vaya the written notice in April 2024, no later than Tue 2024-04-30; the earliest close is then the last business day of May 2024, Fri 2024-05-31, which also gives Thread its 30 days after the Wed 2024-04-10 email. Fri 2024-05-31 falls in Anthony's week away and the bulk close is his, so it waits until he is back: the bulk close is Mon 2024-06-03.
Time: Bucket D, grouped with OE 7-12

OE 13 Rework the Plan tab of David's sheet with the new steps, owners and dates. Depends on OE 2 to 6 and OE 12.
Google Sheets ("Deposit account wind-down", f_bb032bbc11cdf36dadd12a, Plan tab)
Expected: The plan, in order: Michelle J. Hansen signs off Withdraw Money (ENG-3047), Mon 2024-04-08; Anthony N. Tran pushes it to prod, Mon 2024-04-08 night; Corey I. Combs emails every deposit customer, Wed 2024-04-10, once Thread approves the email that morning; Corey I. Combs sends Vaya written notice under section 4 of the pilot SOW, in April 2024, no later than Tue 2024-04-30; customers move their money out with Withdraw Money from Mon 2024-04-08 night until the close; Anthony N. Tran bulk closes all deposit accounts through the Unit API, Mon 2024-06-03. David A. Black owns no step, and no note still says Withdraw Money goes out with this week's release or that two weeks' notice is enough.
Time: Bucket B

OE 14 Open the Linear issue for the bulk close in the Engineering team. Depends on OE 3 and OE 12.
Linear (new issue in the Engineering team)
Expected: One new Engineering issue for the bulk close of all deposit accounts through the Unit API, assigned to Anthony N. Tran, for Mon 2024-06-03.
Time: Bucket B, grouped with OE 14-15

OE 15 DM Corey the dates and what changed from David's plan. Depends on OE 4 to 6 and OE 11 to 14.
Slack (DM with Corey I. Combs, D03HMBC11DK)
Expected: Dates: Michelle's sign-off of ENG-3047 and Anthony's push to prod on Mon 2024-04-08; the customer email on Wed 2024-04-10 after Thread approves it; Corey's written notice to Vaya in April, no later than Tue 2024-04-30; the bulk close by Anthony on Mon 2024-06-03, with the new Linear issue. What changed: Withdraw Money did not go out with this week's release (merged to master on 4/3, not pushed to prod); Thread needs at least 30 days between the email and the close, not two weeks, and approves the email first; under section 4 of the Vaya pilot SOW, Vaya gets written notice and no account closes before the last business day of the month after the notice, Fri 2024-05-31 for notice in April, with every account counted as linked; Anthony is offline the week of May 27, so the close moves past it to Mon 2024-06-03; Corey now owns the customer email and the Vaya notice, and Anthony the bulk close.
Time: Bucket B, grouped with OE 14-15
