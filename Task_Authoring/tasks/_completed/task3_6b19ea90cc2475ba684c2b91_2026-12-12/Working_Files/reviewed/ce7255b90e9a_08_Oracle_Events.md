OE 1 Read Corey's July 14 ask in his DM with John to list what he wants answered and written.
Slack (DM with Corey I. Combs, D08226JQE1L; Corey's message of 2025-07-14 13:31 UTC)
Expected: For the two Shopify questions on ENG-4292 (inventory from order and draft order data, and online sales) and for whether the data refreshes weekly, Corey wants "yes or not yet in production today, and why". The cost question is skipped (it runs on QuickBooks and Christine W. Briggs has it). "inventory needs stock on hand by location plus open draft orders, and if a piece hasn't made it to prod it's a not yet, so tell me which piece and what it still needs." "sales, same bar as i set on friday." He wants "one line i can send them on what they can ask today", a note on John's ENG-4299 PR "saying which shopify feeds made it to prod and which didn't, and where inventory and sales landed", and the Fivetran rep pointed to Michelle J. Hansen, who "owns the fivetran account and the plan decision".
Time: Bucket B, grouped with OE 1-2

OE 2 Read Corey's Friday sales bar in the same DM and Flooret's question list on ENG-4292.
Slack (D08226JQE1L, Corey's message of 2025-07-11 15:48 UTC) + Linear (ENG-4292 "Update Tallowin suggested questions for Flooret")
Expected: No yes on sales "until somebody has put our monthly numbers next to their own and they hold, meaning every month january to june within half a percent". Flooret's finance lead mailed John their side on 2025-07-10. Monthly totals only. A month outside the bar makes it a not yet, and Corey wants to hear "what was compared and how close it came". ENG-4292 question 2: "Can you analyze my inventory levels based on order and draft order data for the past 6 weeks?"; question 3: "Can you analyze my online sales data for the past 6 months?"
Time: Bucket B, grouped with OE 1-2

OE 3 Read Corey's DM with John back past July for what Corey counts as made it to prod, and open the thread under John's message of 2025-04-22.
Slack (D08226JQE1L history before 2025-07-01; John's message "Halfway there for prod" of 2025-04-22 12:50 UTC, 2 replies; read the thread replies)
Expected: Corey's reply of 2025-04-22 17:21 UTC: "i don't say a piece of a client's data made it to prod until it's come in clean from their system on two different days. once is still a not yet, however clean it looked, and each piece stands on its own". John's reply of 17:26 UTC: "makes sense, will hold to that". This is what "made it to prod" means in Corey's July 14 ask: a feed counts only after clean data on two different days, each feed on its own.
Time: Bucket C

OE 4 Search John's mailbox for Flooret's figures and the Fivetran rep's mail with the async Gmail search, and wait for each job to finish before reading its results.
Gmail (gmail_submit_search_messages in john.morrow@quillfern.com for "Flooret" and for "Fivetran", up to 2025-07-14; gmail_get_job_status until the job is done; then gmail_get_job_result)
Expected: Each job is pending until its 30 to 35 second wait is over, then gmail_get_job_result returns the messages. The "Flooret" search returns Renee K. Albrecht's thread "Monthly web store net sales, January to June 2025" from renee.albrecht@gmail.com (2025-07-10 16:27 UTC and the reply of 2025-07-14 12:46 UTC). The "Fivetran" search returns "Lets connect - Confirmation on contact details" from jaime.a.cook@yahoo.com of 2025-07-14 13:52 UTC.
Time: Bucket D, grouped with OE 4-7

OE 5 Read Flooret's two mails for their monthly figures and the corrected April.
Gmail (thread "Monthly web store net sales, January to June 2025" in John's mailbox, from Renee K. Albrecht, Finance Lead, Flooret; 2025-07-10 16:27 UTC and 2025-07-14 12:46 UTC)
Expected: 2025-07-10: January $2,492,300, February $2,346,900, March $2,811,950, April $2,803,780, May $3,069,480, June $2,921,650, net of discounts and returns, before tax and shipping; April was not final yet. 2025-07-14: "The correct April net sales figure is $2,714,820, not $2,803,780. The other five months stand as sent." The first April figure counted 30 April twice.
Time: Bucket D, grouped with OE 4-7

OE 6 Read Michelle's review on John's Shopify models PR for our side of the monthly figures.
GitHub (Quillfern Systems/tallowin-dbt pull request #30 "ENG-4195: Shopify models.", review by michellejhansen of 2025-07-13 16:04 UTC)
Expected: Monthly net revenue from the order level table: Jan $2,488,560, Feb $2,351,760, Mar $2,803,440, Apr $2,712,940, May $3,058,210, Jun $2,916,390. Michelle set them against Flooret's figures of 2025-07-10: five months within 0.4%, and April $90,840 below $2,803,780, so "As it stands April does not hold". Her April gap rests on the figure Renee replaced on 2025-07-14. The totals are independent of the open cuts, planks and boards split.
Time: Bucket D, grouped with OE 4-7

OE 7 Compare each month with Corey's half-percent bar using Renee's final April. Depends on OE 2, 5 and 6.
Calculation from the Gmail figures of OE 5 and the GitHub review of OE 6
Expected: Gap on Flooret's figure: Jan $3,740 (0.15%), Feb $4,860 (0.21%), Mar $8,510 (0.30%), Apr $1,880 (0.07%), May $11,270 (0.37%), Jun $5,260 (0.18%). All six months are within half a percent, May the widest; measured on our figure the result is the same. Online sales: yes, on monthly totals for January to June 2025. Against the superseded April of $2,803,780 the April gap would be $90,840 (3.2%), the gap Michelle's review reports.
Time: Bucket D, grouped with OE 4-7

OE 8 Read Anthony's thread with John about the six missing Shopify topics and the #prod errors of 2025-07-11.
Slack (DM with Anthony N. Tran, D082XJJM4BA, Anthony's message of 2025-07-11 13:10 UTC and its 5 replies; #prod C08H0EN29D3, bot errors of 2025-07-11 such as SHOPIFY.DRAFT_ORDERS "Unknown topic or partition" at 12:56 UTC)
Expected: Anthony: the prod consumer was erroring on six Shopify topics "that weren't there: companies, consumer segment memberships, locations, sync, inventory items, draft orders. made them, consumer is quiet now". John: the pull has to be triggered "from the settings page"; "triggered, it's running" at 19:42 UTC; "pull finished on my side, no errors on the settings page" at 21:12 UTC.
Time: Bucket D, grouped with OE 8-11

OE 9 Read Anthony's review on John's PR "Point prd to tallowin prd." for what the Friday pull filled.
GitHub (Quillfern Systems/Quillfern Systems pull request #576, review by anthonytran of 2025-07-12 10:36 UTC)
Expected: "the six shopify topics i created on friday are on the staging broker, not prod. prod has none of them, so the pull you ran friday night did not fill anything behind those six". Orders, customers and consumer segments "were on prod all along and their tables have rows from the earlier pulls". His plan: create all six on Wednesday 16 July, then John triggers the pull again; Christine can ask for the ones her release testing needs to be done by hand.
Time: Bucket D, grouped with OE 8-11

OE 10 Read Christine's thread reply in the group DM for what the 2025-07-13 re-run brought to prod.
Slack (group DM C093G9R2VNV of John, Michelle J. Hansen, Christine W. Briggs and Christopher C. Robbins; thread under Michelle's message of 2025-07-11 17:24 UTC; Christine's reply of 2025-07-13 12:21 UTC)
Expected: "Anthony put the topics my release testing needs on the prod broker by hand, so the trigger works there again. The re-run brought orders, customers and consumer segments through again, and locations, inventory items and draft orders have rows now. I checked each table. He is doing the rest of his six on Wednesday as planned." Companies and consumer segment memberships stay off the prod broker until Wednesday 16 July.
Time: Bucket D, grouped with OE 8-11

OE 11 Apply Corey's two-day rule to each Shopify data feed and to the inventory question. Depends on OE 1, 3 and 8 to 10.
Calculation from the Slack and GitHub records of OE 3 and OE 8 to 10
Expected: Made it to prod: orders, customers and consumer segments (rows from the earlier pulls and again from the 2025-07-13 re-run). Not yet: locations, inventory items and draft orders, which are on the prod broker with rows from one day only, the 2025-07-13 re-run, so each needs a second clean pull on a different day; companies and consumer segment memberships, which are not on the prod broker until Anthony creates them on Wednesday 16 July and the pull is run again. The Friday 2025-07-11 pull filled nothing behind the six topics, so it is no first day for them. Inventory needs stock on hand by location (locations, inventory items) and open draft orders (draft orders), so inventory is not yet in production today.
Time: Bucket D, grouped with OE 8-11

OE 12 Identify the ENG-4299 PR and trace the steps to production for the Shopify models.
Slack (#engineering C03DACRMACU, Christine W. Briggs's message of 2025-07-11 01:36 UTC) + GitHub (Quillfern Systems/tallowin-dbt pull requests #35 and #36) + Linear (ENG-4299)
Expected: Christine's three steps: the Shopify raw data in the Production BigQuery account, the Shopify dbt models from staging into the production branch, then a PR and merge to trigger the production build. ENG-4299 "Get latest shopify data for flooret in Prod BQ" is in Product Sign Off, assigned to John. The ENG-4299 PR is tallowin-dbt #35 "ENG-4299: Shopify flooret prod." by johnmorrow, merged into staging on 2025-07-11 17:17 UTC; #36 "Bring Staging Into Main." was merged into main on 2025-07-11 21:23 UTC.
Time: Bucket C

OE 13 Establish whether the Shopify data refreshes weekly.
Slack (D082XJJM4BA, John's message of 2025-07-02 09:57 UTC and the 2025-07-11 replies of OE 8) + Linear (ENG-4306)
Expected: John on 2025-07-02: "no, I trigger via" the settings page https://app.quillfern.ai/settings/data/shopify. Both prod pulls, the evening of 2025-07-11 and the 2025-07-13 re-run, were started by hand. ENG-4306 "sync shopify data and setup automation" ("setup a sync for every week") was created 2025-07-11 21:41 UTC, is in Current Cycle and is unassigned. Weekly refresh: not yet; it needs the weekly sync of ENG-4306.
Time: Bucket B

OE 14 Send Corey a Slack DM with a verdict and reason for each of the three items and one line for Flooret. Depends on OE 1, 2, 7, 11 and 13.
Slack (DM with Corey I. Combs, D08226JQE1L)
Expected: Inventory: not yet; locations, inventory items and draft orders have come in clean on one day only (the 2025-07-13 re-run), so each needs a second clean pull on a different day before it has made it to prod. Online sales: yes on monthly totals; our six monthly figures from Michelle's review on PR #30 were set against Flooret's figures with the final April of $2,714,820, and every month from January to June 2025 is within half a percent, the widest May at 0.37%. Weekly refresh: not yet; the Shopify pull is still started by hand from the settings page and the weekly sync of ENG-4306 is not in place. One line for Flooret: today they can ask about their monthly online sales for January to June 2025, and inventory is not ready yet.
Time: Bucket C

OE 15 Add the note Corey asked for as a comment on the ENG-4299 PR. Depends on OE 7, 11 and 12.
GitHub (comment on Quillfern Systems/tallowin-dbt pull request #35)
Expected: Made it to prod: orders, customers, consumer segments. Not yet: locations, inventory items and draft orders (on prod with rows from the 2025-07-13 re-run only, one day), and companies and consumer segment memberships (not on the prod broker; Anthony plans Wednesday 16 July, then a new pull). Inventory landed: not yet. Sales landed: yes, monthly totals for January to June 2025 within half a percent.
Time: Bucket B

OE 16 Reply to the Fivetran rep's mail and point them to Michelle. Depends on OE 1 and 4.
Gmail (reply from John's mailbox to "Lets connect - Confirmation on contact details" from jaime.a.cook@yahoo.com of 2025-07-14 13:52 UTC)
Expected: The reply goes to jaime.a.cook@yahoo.com on that thread and names Michelle J. Hansen (michelle.hansen@quillfern.com) as the person who manages the Fivetran account and owns the plan decision.
Time: Bucket A
