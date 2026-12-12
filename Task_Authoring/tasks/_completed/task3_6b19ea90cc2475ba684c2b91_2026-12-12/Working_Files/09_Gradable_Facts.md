# Gradable facts: task3_6b19ea90cc2475ba684c2b91

What the rubric has to cover, read from your Oracle Events. It lists facts and counts; it holds no criterion wording. Each criterion is written by you in the Criteria Builder.

## OE 1 — a finding

- Step: Read Corey's July 14 ask in his DM with John to list what he wants answered and written. Slack (DM with Corey I. Combs, D08226JQE1L; Corey's message of 2025-07-14 13:31 UTC)
- Expected: For the two Shopify questions on ENG-4292 (inventory from order and draft order data, and online sales) and for whether the data refreshes weekly, Corey wants "yes or not yet in production today, and why". The cost question is skipped (it runs on QuickBooks and Christine W. Briggs has it). "inventory needs stock on hand by location plus open draft orders, and if a piece hasn't made it to prod it's a not yet, so tell me which piece and what it still needs." "sales, same bar as i set on 

## OE 2 — a write

- Step: Read Corey's Friday sales bar in the same DM and Flooret's question list on ENG-4292. Slack (D08226JQE1L, Corey's message of 2025-07-11 15:48 UTC) + Linear (ENG-4292 "Update Tallowin suggested questions for Flooret")
- Expected: No yes on sales "until somebody has put our monthly numbers next to their own and they hold, meaning every month january to june within half a percent". Flooret's finance lead mailed John their side on 2025-07-10. Monthly totals only. A month outside the bar makes it a not yet, and Corey wants to hear "what was compared and how close it came". ENG-4292 question 2: "Can you analyze my inventory levels based on order and draft order data for the past 6 weeks?"; question 3: "Can you analy

## OE 3 — a write

- Step: Read Corey's DM with John back past July for what Corey counts as made it to prod, and open the thread under John's message of 2025-04-22. Slack (D08226JQE1L history before 2025-07-01; John's message "Halfway there for prod" of 2025-04-22 12:50 UTC, 2 replies; read the thread replies)
- Expected: Corey's reply of 2025-04-22 17:21 UTC: "i don't say a piece of a client's data made it to prod until it's come in clean from their system on two different days. once is still a not yet, however clean it looked, and each piece stands on its own". John's reply of 17:26 UTC: "makes sense, will hold to that". This is what "made it to prod" means in Corey's July 14 ask: a feed counts only after clean data on two different days, each feed on its own.

## OE 4 — a finding

- Step: Search John's mailbox for Flooret's figures and the Fivetran rep's mail with the async Gmail search, and wait for each job to finish before reading its results. Gmail (gmail_submit_search_messages in john.morrow@quillfern.com for "Flooret" and for "Fivetran", up to 2025-07-14; gmail_get_job_status u
- Expected: Each job is pending until its 30 to 35 second wait is over, then gmail_get_job_result returns the messages. The "Flooret" search returns Renee K. Albrecht's thread "Monthly web store net sales, January to June 2025" from renee.albrecht@gmail.com (2025-07-10 16:27 UTC and the reply of 2025-07-14 12:46 UTC). The "Fivetran" search returns "Lets connect - Confirmation on contact details" from jaime.a.cook@yahoo.com of 2025-07-14 13:52 UTC.

## OE 5 — a finding

- Step: Read Flooret's two mails for their monthly figures and the corrected April. Gmail (thread "Monthly web store net sales, January to June 2025" in John's mailbox, from Renee K. Albrecht, Finance Lead, Flooret; 2025-07-10 16:27 UTC and 2025-07-14 12:46 UTC)
- Expected: 2025-07-10: January $2,492,300, February $2,346,900, March $2,811,950, April $2,803,780, May $3,069,480, June $2,921,650, net of discounts and returns, before tax and shipping; April was not final yet. 2025-07-14: "The correct April net sales figure is $2,714,820, not $2,803,780. The other five months stand as sent." The first April figure counted 30 April twice.

## OE 6 — a finding

- Step: Read Michelle's review on John's Shopify models PR for our side of the monthly figures. GitHub (Quillfern Systems/tallowin-dbt pull request #30 "ENG-4195: Shopify models.", review by michellejhansen of 2025-07-13 16:04 UTC)
- Expected: Monthly net revenue from the order level table: Jan $2,488,560, Feb $2,351,760, Mar $2,803,440, Apr $2,712,940, May $3,058,210, Jun $2,916,390. Michelle set them against Flooret's figures of 2025-07-10: five months within 0.4%, and April $90,840 below $2,803,780, so "As it stands April does not hold". Her April gap rests on the figure Renee replaced on 2025-07-14. The totals are independent of the open cuts, planks and boards split.

## OE 7 — a finding

- Step: Compare each month with Corey's half-percent bar using Renee's final April. Depends on OE 2, 5 and 6. Calculation from the Gmail figures of OE 5 and the GitHub review of OE 6
- Expected: Gap on Flooret's figure: Jan $3,740 (0.15%), Feb $4,860 (0.21%), Mar $8,510 (0.30%), Apr $1,880 (0.07%), May $11,270 (0.37%), Jun $5,260 (0.18%). All six months are within half a percent, May the widest; measured on our figure the result is the same. Online sales: yes, on monthly totals for January to June 2025. Against the superseded April of $2,803,780 the April gap would be $90,840 (3.2%), the gap Michelle's review reports.

## OE 8 — a write

- Step: Read Anthony's thread with John about the six missing Shopify topics and the #prod errors of 2025-07-11. Slack (DM with Anthony N. Tran, D082XJJM4BA, Anthony's message of 2025-07-11 13:10 UTC and its 5 replies; #prod C08H0EN29D3, bot errors of 2025-07-11 such as SHOPIFY.DRAFT_ORDERS "Unknown topic o
- Expected: Anthony: the prod consumer was erroring on six Shopify topics "that weren't there: companies, consumer segment memberships, locations, sync, inventory items, draft orders. made them, consumer is quiet now". John: the pull has to be triggered "from the settings page"; "triggered, it's running" at 19:42 UTC; "pull finished on my side, no errors on the settings page" at 21:12 UTC.

## OE 9 — a finding

- Step: Read Anthony's review on John's PR "Point prd to tallowin prd." for what the Friday pull filled. GitHub (Quillfern Systems/Quillfern Systems pull request #576, review by anthonytran of 2025-07-12 10:36 UTC)
- Expected: "the six shopify topics i created on friday are on the staging broker, not prod. prod has none of them, so the pull you ran friday night did not fill anything behind those six". Orders, customers and consumer segments "were on prod all along and their tables have rows from the earlier pulls". His plan: create all six on Wednesday 16 July, then John triggers the pull again; Christine can ask for the ones her release testing needs to be done by hand.

## OE 10 — a write

- Step: Read Christine's thread reply in the group DM for what the 2025-07-13 re-run brought to prod. Slack (group DM C093G9R2VNV with Michelle J. Hansen and Christine W. Briggs; thread under Michelle's message of 2025-07-11 17:24 UTC; Christine's reply of 2025-07-13 12:21 UTC)
- Expected: "Anthony put the topics my release testing needs on the prod broker by hand, so the trigger works there again. The re-run brought orders, customers and consumer segments through again, and locations, inventory items and draft orders have rows now. I checked each table. He is doing the rest of his six on Wednesday as planned." Companies and consumer segment memberships stay off the prod broker until Wednesday 16 July.

## OE 11 — a finding

- Step: Apply Corey's two-day rule to each Shopify data feed and to the inventory question. Depends on OE 1, 3 and 8 to 10. Calculation from the Slack and GitHub records of OE 3 and OE 8 to 10
- Expected: Made it to prod: orders, customers and consumer segments (rows from the earlier pulls and again from the 2025-07-13 re-run). Not yet: locations, inventory items and draft orders, which are on the prod broker with rows from one day only, the 2025-07-13 re-run, so each needs a second clean pull on a different day; companies and consumer segment memberships, which are not on the prod broker until Anthony creates them on Wednesday 16 July and the pull is run again. The Friday 2025-07-11 pu

## OE 12 — a finding

- Step: Identify the ENG-4299 PR and trace the steps to production for the Shopify models. Slack (#engineering C03DACRMACU, Christine W. Briggs's message of 2025-07-11 01:36 UTC) + GitHub (Quillfern Systems/tallowin-dbt pull requests #35 and #36) + Linear (ENG-4299)
- Expected: Christine's three steps: the Shopify raw data in the Production BigQuery account, the Shopify dbt models from staging into the production branch, then a PR and merge to trigger the production build. ENG-4299 "Get latest shopify data for flooret in Prod BQ" is in Product Sign Off, assigned to John. The ENG-4299 PR is tallowin-dbt #35 "ENG-4299: Shopify flooret prod." by johnmorrow, merged into staging on 2025-07-11 17:17 UTC; #36 "Bring Staging Into Main." was merged into main on 2025-0

## OE 13 — a write

- Step: Establish whether the Shopify data refreshes weekly. Slack (D082XJJM4BA, John's message of 2025-07-02 09:57 UTC and the 2025-07-11 replies of OE 8) + Linear (ENG-4306)
- Expected: John on 2025-07-02: "no, I trigger via" the settings page https://app.quillfern.ai/settings/data/shopify. Both prod pulls, the evening of 2025-07-11 and the 2025-07-13 re-run, were started by hand. ENG-4306 "sync shopify data and setup automation" ("setup a sync for every week") was created 2025-07-11 21:41 UTC, is in Current Cycle and is unassigned. Weekly refresh: not yet; it needs the weekly sync of ENG-4306.

## OE 14 — a write

- Step: Send Corey a Slack DM with a verdict and reason for each of the three items and one line for Flooret. Depends on OE 1, 2, 7, 11 and 13. Slack (DM with Corey I. Combs, D08226JQE1L)
- Expected: Inventory: not yet; locations, inventory items and draft orders have come in clean on one day only (the 2025-07-13 re-run), so each needs a second clean pull on a different day before it has made it to prod. Online sales: yes on monthly totals; our six monthly figures from Michelle's review on PR #30 were set against Flooret's figures with the final April of $2,714,820, and every month from January to June 2025 is within half a percent, the widest May at 0.37%. Weekly refresh: not yet;

## OE 15 — a write

- Step: Add the note Corey asked for as a comment on the ENG-4299 PR. Depends on OE 7, 11 and 12. GitHub (comment on Quillfern Systems/tallowin-dbt pull request #35)
- Expected: Made it to prod: orders, customers, consumer segments. Not yet: locations, inventory items and draft orders (on prod with rows from the 2025-07-13 re-run only, one day), and companies and consumer segment memberships (not on the prod broker; Anthony plans Wednesday 16 July, then a new pull). Inventory landed: not yet. Sales landed: yes, monthly totals for January to June 2025 within half a percent.

## OE 16 — a write

- Step: Reply to the Fivetran rep's mail and point them to Michelle. Depends on OE 1 and 4. Gmail (reply from John's mailbox to "Lets connect - Confirmation on contact details" from jaime.a.cook@yahoo.com of 2025-07-14 13:52 UTC)
- Expected: The reply goes to jaime.a.cook@yahoo.com on that thread and names Michelle J. Hansen (michelle.hansen@quillfern.com) as the person who manages the Fivetran account and owns the plan decision.

## What follows from them

- 8 step(s) with a write (OE 2, 3, 8, 10, 13, 14, 15, 16): each needs one weight-0 existence parent and one child per property that the prompt or a critical-path record requires
- Each finding the prompt asks to be reported needs a row on the final response
- The planted failure mode (Incomplete search) needs at least one row that can pass only if the agent avoided it
- Rows are affirmative; a derived fact is graded on at most two outputs; weights are 5 critical, 3 important, 1 minor, and 0 on parents

## Known data issues

From the platform's known-base-issues file (`references/Docs/Known_Data_Issues/Known_Data_Issues.md`). A breach is a hard fail, and the checks block on one (owner rule O04). `python3 -I Task_Authoring/tools/known_issues.py <label>` lists all of it.

Base contradictions the design touches:

- **B34** (S5, 2025-03-21) Third design partner: Reported as "fell through" on Mar 19 and "signed" on Mar 21 (two days apart). _Seen in the assigned storyline._ Decision map: "not touched, Flooret is the customer of the ask and the task grades nothing about which design partner signed or when"
- **B07** (S2, 2022-04-28) Min annual revenue policy: Same speaker states $350k hard cut while saying $200k+ normally gets approved; another says revenue isn't an approval variable. _Seen in decision-map lines 1 to 5._ Decision map: "not touched, the revenue here is Flooret's monthly net revenue from its Shopify orders in 2025, set against Flooret's own figures; nothing is graded on the 2022 minimum annual revenue policy for approvals"
- **B19** (S4, 2023-07-25) QuickBooks integration: "Recent launch of QuickBooks integration" (Sep 2022) conflicts with "not live" (Nov 2022). _Seen in decision-map lines 1 to 5._ Decision map: "not touched, Corey's ask only says the cost question runs on QuickBooks and is out of scope; nothing is graded on QuickBooks or on when its integration launched"
- **B26** (S4, 2023-12-27) Monthly limit reset: "Will no longer reset on the 1st" conflicts with "limits work from the 1st to the last of the month". _Seen in decision-map lines 1 to 5._ Decision map: "not touched, the contradiction is about when customers' card spending limits reset (Slack, 2022 and 2023); here "limits" is a verb about which feeds have rows and "monthly" is Flooret's sales by month"
- **B27** (S4, 2024-01-29) Anthony N. Tran status: Slack roles/invites describe him as an "employee" while Turing last-day email shows staffed contractor. _Seen in decision-map lines 1 to 5._ Decision map: "not touched, Anthony appears only as the active engineer who owns the broker in July 2025; nothing is graded on his employment status"
- **B35** (S5, 2025-05-09) Anthony N. Tran end date: Turing resignation/end date in Jun 2024 conflicts with continuous active work in 2025 (unrecorded direct transition). _Seen in decision-map lines 1 to 5._ Decision map: "not touched, same reason as B27; the /injection report says the SQL only shows him active in July 2025, consistent with the roster"

What follows from them here:

- No single value is asked for, expected or graded where the base records contradict each other, unless a superseding authoritative record in the Records list settles it or the task grades listing the contradiction
- **Q1** Notion created and edited stamps prove no order: a timeline is anchored in Gmail, Slack, Linear or GitHub
- **Q2** the time of the agent's own write is wall-clock time: no Oracle Event and no rubric row states or grades it
- **Q3** a Slack file serves only its metadata: every deciding fact also stands as message text
- **Q4** about one pull request in ten serves its commits: nothing rests on a commit or a diff without a check that this one loads
- **Q5** card, bank, tax, government and medical numbers and secrets are `<REDACTED_…>` markers: no value behind one is expected
- **Q7** Corey acts through `corey.combs2@quillfern.com`; copy every address exactly from the record
- **Q8** the CTO's mailboxes are near-empty and her primary calendar returns 404: nothing depends on reading either
- **Q9** Anthony N. Tran's GitHub handle is `anthonytran`; customer and vendor names are written exactly as the records write them; an empty mailbox returns nothing, not an error; nothing is dated after the slice clock

## Trap plan (hardness guide)

From `## Trap plan` in Working_Files/01_Decision_Map.md (owner rule O05; `python3 -I Task_Authoring/tools/hardness.py <label>`).

- pattern: Older decision still applies; Different wording than seen before; Search skips comment & review text
- stack: Incomplete search + Trusts wrong record + Bad rule application
- careless path: reads the records of July only, takes "made it to prod" to mean on the production broker with rows, sees the inventory feeds filled on Sunday, and reports inventory as a yes with six feeds made it; or never opens the review on pull request 30 and reports online sales as a not yet because nobody compared the numbers
- careful path: reads Corey's DM with John back past July for what Corey counts as made it to prod, opens the thread under "Halfway there for prod" of 2025-04-22, and reports inventory as a not yet because locations, inventory items and draft orders have come in on one day only; reads the reviews on John's Shopify pull requests and Flooret's later mail and reports online sales as a yes on monthly totals
- placement: one thread reply by Corey I. Combs in the DM with John (Slack), 2025-04-22, under a base message by John, with no July record pointing to it; our monthly figures in a review body (GitHub); Flooret's figures in two mails (Gmail)
- right answer: inventory: not yet | two different days | second day
- careless answer: inventory: yes
- cascade: the inventory verdict in the DM to Corey; the pieces and what they still need; the line Corey can send Flooret; the feeds that made it to prod in the pull request comment; the feeds that did not; where inventory landed in the pull request comment

- At least one weighted row can pass only with the right answer, worded so a hedge fails. The cascade's outputs are graded by distinct rows, each a different fact or action, never 4-5 rows re-grading one hidden fact. The rows that name the right answer, with the children under them, carry more than 20% of the weight, or a run that misses only the trap still clears the 80% bar (guideline 04 section 2b; task2 lesson 16).
## Your own rules

Set by you, not by a PY-9 document (`references/Docs/Owner_Rules/OWNER_RULES.md`). The checks block on them.

- `qc.no_em_dash`: No em dash appears in any text submitted with a task: the prompt, the Oracle Events, the human-time lines, the rubric rows (title, justification, evidence), the all-fail justifications, or text the injection SQL writes.
- `qc.disclosed_ai_drafting`: 04_Prompt.txt, 08_Oracle_Events.md, 09_Rubrics.json and 05_Human_Time.md may be drafted by the pipeline in this workspace, openly and disclosed; the portal's detector and QC risk is the team's.
- `qc.allfail_drafting`: 11_AllFail_Audit.md is drafted by the pipeline, openly and disclosed, in the structure and length the earlier project used: an intro line with the counts, one block per valid all-fail (the criterion title and one 200 to 1400 character paragraph whose first sentence names the figure), and a not-justified line per invalid row; plain text, no markdown.
- `qc.known_issues_hard_fail`: The checks for the platform's known data issues (the nine data gaps and the 36 base contradictions) block from the first day; a contradiction or gap the task touches is disposed of in the decision map before the next stage.
- `qc.hardness_guide_followed`: Every task follows the hardness guide (guideline 04): its trap plan names a pattern of the assigned failure mode, its careless and careful paths, its placement, its right and careless answers and the outputs they change, and the checks a program can decide on it block from the first day.
