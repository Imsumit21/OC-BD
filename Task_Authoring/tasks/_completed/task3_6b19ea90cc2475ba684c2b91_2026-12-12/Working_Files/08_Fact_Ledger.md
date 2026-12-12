# Fact ledger: task3_6b19ea90cc2475ba684c2b91

Verified facts to write the Oracle Events from. Every value below was read from the slice database or from your injection SQL; nothing is recalled. It holds no Oracle Event text: those are typed by you.

Slice S5, clock 2025-07-14 14:21 UTC, persona John C. Morrow (john.morrow@quillfern.com).

## `slack.slack_messages` `b217380f92cab799d096531dcf82ca6b` — base, #engineering 2025-07-11, Christine's three steps to production

- Source: base
- Persona: **yes** — UAGTKFR96GP is in members_json of engineering
- `channel_id`: C03DACRMACU
- `user_id`: UIYNWXB6SJ9
- `ts`: 1752197772.641079
- `created_at`: 2025-07-11T01:36:12+00:00

```text
Hi <@UAGTKFR96GP> to bring the Shopify models to production:

1. Have the Shopify raw data in the Production BigQuery account
2. Bring your Shopify dbt models you have on the `staging` dbt into the `production` branch 
3. Raise a PR and merge. This will trigger the production build and bring the production model data into the production BQ
```

## `slack.slack_messages` `2e3d4bb1c5043f94ef7b12b69f4d60d8` — base, #prod 2025-07-11, bot error for the draft orders feed (one of six)

- Source: base
- Persona: **yes** — UAGTKFR96GP is in members_json of prod
- `channel_id`: C08H0EN29D3
- `user_id`: UBDI63EKX3N
- `ts`: 1752238580.118169
- `created_at`: 2025-07-11T12:56:20+00:00

```text
[python-fastapi] Kafka error on topic SHOPIFY.DRAFT_ORDERS on partition [0]: KafkaError{code=UNKNOWN_TOPIC_OR_PART,val=3,str="Subscribed topic not available: SHOPIFY.DRAFT_ORDERS: Broker: Unknown topic or partition"}
```

## `slack.slack_messages` `597fb277d93e68505ce4015f616507b7` — base, DM John-Anthony 2025-07-02, John triggers the sync by hand

- Source: base
- Persona: **yes** — UAGTKFR96GP is in members_json of D082XJJM4BA
- `channel_id`: D082XJJM4BA
- `user_id`: UAGTKFR96GP
- `ts`: 1751450255.943369
- `created_at`: 2025-07-02T09:57:35+00:00

```text
no, I trigger via
`<https://app.quillfern.ai/settings/data/shopify>`
```

## `slack.slack_messages` `99a9787a3f23edc7f88d050e8a8a4f47` — base, DM John-Michelle 2025-07-11, production BigQuery billing blocker

- Source: base
- Persona: **yes** — UAGTKFR96GP is in members_json of D0825V3NMAR
- `channel_id`: D0825V3NMAR
- `user_id`: UAGTKFR96GP
- `ts`: 1752249385.160089
- `created_at`: 2025-07-11T15:56:25+00:00

```text
Could you please enable billing on the production big query project?
<https://console.cloud.google.com/billing/projects?inv=1&amp;invt=Ab2evA&amp;organizationId=97250000738>

Blocker for adding more data
```

## `github.github_pull_requests` `Quillfern Systems/tallowin-dbt#35` — base, the production pull request, target of the note

- Source: base
- Persona: **yes** — GitHub is readable by every persona
- Known data issue Q4: this record is a pull request with 3 linked commit(s) in the local export, which is not what the agent's tools are known to serve: build on its title, body, state and reviews; a commit or a diff needs its own check first
- `created_at`: 2025-07-11T16:06:25+00:00
- `title`: ENG-4299: Shopify flooret prod.
- `number`: 35
- `state`: closed
- `author_login`: johnmorrow

## `github.github_pull_requests` `Quillfern Systems/tallowin-dbt#30` — base, the Shopify models pull request, carries the seeded review

- Source: base
- Persona: **yes** — GitHub is readable by every persona
- Known data issue Q4: this record is a pull request with 11 linked commit(s) in the local export, which is not what the agent's tools are known to serve: build on its title, body, state and reviews; a commit or a diff needs its own check first
- `created_at`: 2025-07-08T18:17:46+00:00
- `title`: ENG-4195: Shopify models.
- `number`: 30
- `state`: closed
- `author_login`: johnmorrow

```text
[ENG-4195 Shopify Models](https://linear.app/Quillfern%20Systems/issue/ENG-4195/shopify-models)
```

## `linear.linear_issues` `5bf093c5-fe2d-42ef-b737-4008b0301eb3` — base, ENG-4292, Flooret's three questions

- Source: base
- Persona: **yes** — Linear is readable by every persona
- `created_at`: 2025-07-10T19:06:41Z
- `title`: Update Tallowin suggested questions for Flooret
- `number`: 4292

```text
'@corey_combs to pass ticket to Erica N. Leach once question is formed

1. Where do you recommend I cut costs based on my last 12 months?
2. Can you analyze my inventory levels based on order and draft order data for the past 6 weeks?
3. Can you analyze my online sales data for the past 6 months?
```

## `linear.linear_issues` `16d813da-39ac-42d1-8f96-b21da98d7eb2` — base, ENG-4304, the open cleanup ticket

- Source: base
- Persona: **yes** — Linear is readable by every persona
- `created_at`: 2025-07-11T21:34:33Z
- `title`: shopify - distinguish between samples and sales
- `number`: 4304

```text
Blackproject needs to distinguish between samples and sales

for context:

This code comes from the orders and product tables in shopify. Most of the cleanup is handled at the line-item (ie. Basket) level, so I can get a dataset with item level granularity. I also create an aggregated data table at the order level which makes some of the final reporting easy to see.

 

**Order Level Coding:**

 

*Main idea*

* *Is this a sample order or a product order?*

 

*Both product quantity and sample quantity are calculated from the line-item table’s cleanup*

*The net sales > 250 is a catch-all to remove both small orders (people realize they need a few replacement) and mixed accessory orders.*

 

case when product_quantity > 0 and net_sales > 250 then 1 else 0 end as product_order,

case when sample_quantity > 0 and product_quantity = 0 then 1 else 0 end as sample_order,

 

 

**Item Level Coding:**

 

*Main idea*

1. *Identify item type – sample, product, accessories ✅*
   1. *Subtype – sample cut (small) and sample plank (board) ✅*
2. *Extract color and quantity in the basket*
3. *Identify if this person is new (sample) or new (product) orderer.*
4. *Identify product-line (Signature, Base, Craftsman, Hardwood) ✅*

 

***Start with fields from the orders and products tables and clean them up to get derived fields. Some require multiple steps***

 

*Line_items.values.{field} (DIRECT FROM ORDERS TABLE) -> sample_vs_product_text -> sample/product/accessory quantities -> first orders, category_shopify -> product_category*

 

*Title (DIRECT FROM ORDERS TABLE) -> color*

 

*Product_type (DIRECT FROM PRODUCT TABLE) -> category_shopify*

 

***Code snippets***

case

    when line_items.value.title like "%Cut%" or line_items.value.title like "%Sample%" or line_items.value.title like "%Plank%" or line_items.value.sku like "%CUT%" or line_items.value.sku like "%FULL%" then "Sample"

    when line_items.value.price > 55 and line_items.value.title not like "%Nosing%" then "Product"

    else "Accessories/Other"

end as sample_vs_product_text,

 

case

    when line_items.value.title like "%Cut%" or line_items.value.sku like "%CUT%" or line_items.value.title like "%Sample%" then "Sample - Cut"

    when line_items.value.title like "%Plank%" or line_items.value.sku like "%FULL%" then "Sample - Plank"

    when line_items.value.price > 55 and line_items.value.title not like "%Nosing%" then "Product"

    else "Accessories/Other"

end as cut_vs_plank_vs_product_text,

…
```

## `linear.linear_issues` `6ace0ecf-2414-407b-bdc9-7435af0077f4` — base, ENG-4299, Product Sign Off

- Source: base
- Persona: **yes** — Linear is readable by every persona
- `created_at`: 2025-07-11T12:10:09Z
- `title`: Get latest shopify data for flooret in Prod BQ
- `number`: 4299

## `gmail.gmail_messages` `john.morrow@quillfern.com/<CACX=charlesmeyers@yahoo.com>` — base, the Fivetran rep's mail of 2025-07-14 13:52

- Source: base
- Persona: **yes** — the message is in john.morrow@quillfern.com's mailbox
- `user_email`: john.morrow@quillfern.com
- `from_email`: jaime.a.cook@yahoo.com
- `to_json`: [{"email": "amanda.johnson@quillfern.com"}, {"email": "anthony.tran+sign11@quillfern.com"}, {"email": "michelle.hansen@quillfern.com"}, {"email": "john.morrow@quillfern.com"}, {"email": "team@allison.com"}]
- `date`: 2025-07-14T13:52:35+00:00
- `subject`: Lets connect - Confirmation on contact details

```text
Hi Team,

I noticed you have *one day remaining* on your Fivetran trial, and I wanted
to reach out to connect before it ends.

Could you please let me know *who manages the account* on your side? I’d
love to speak with the appropriate contact to better understand your use
case and discuss potential next steps.

If you're open to a quick chat, let me know your availability — I’d be
happy to walk through any questions you might have before moving forward
with Fivetran.

Looking forward to hearing from you!

Best regards,
Alexis P. Bullock
-- 
Jaime A. Cook

Product Success Manager

Fivetran
299-638-0782
jaime.a.cook@yahoo.com
fivetran.com <//fivetran.com>
The Lennox Building 747 Williams Coves
<http://www.fivetran.com>
[image: youtube] <https://www.youtube.com/c/Fivetran> [image: twitter]
<https://twitter.com/fivetran?ref_src=twsrc%5Egoogle%7Ctwcamp%5Eserp%7Ctwgr%5Eauthor>
[image:
linkedin] <https://www.linkedin.com/company/fivetran>
```

## `slack.slack_messages` `4bab9f994754a0b22248038aa70106a6` — seed, DM Corey to John 2025-07-14 13:31, the ask

- Source: seeded by your SQL
- Persona: **yes** — UAGTKFR96GP is in members_json of D08226JQE1L
- `channel_id`: D08226JQE1L
- `user_id`: UMQQFP6BKKN
- `ts`: 1752499886.480319
- `created_at`: 2025-07-14 13:31:26+00

```text
need your read before i go back to Flooret on what they can ask today. just the two shopify ones on ENG-4292 (inventory from order and draft order data, and online sales) plus whether the data refreshes weekly. skip the cost question, that one runs on quickbooks and Christine W. Briggs has it.
for each one give me yes or not yet in production today, and why. inventory needs stock on hand by location plus open draft orders, and if a piece hasn't made it to prod it's a not yet, so tell me which piece and what it still needs.
sales, same bar as i set on friday.
then one line i can send them on what they can ask today.
also put a note on your ENG-4299 PR saying which shopify feeds made it to prod and which didn't, and where inventory and sales landed, so it's written down somewhere other than slack.
last thing, Michelle J. Hansen owns the fivetran account and the plan decision. if their rep chases you, point them to her
```

## `slack.slack_messages` `a66db996692726ead4b431f9a6a8eea9` — seed, DM Corey to John 2025-07-11 15:48, the bar for a yes on sales, every month within half a percent

- Source: seeded by your SQL
- Persona: **yes** — UAGTKFR96GP is in members_json of D08226JQE1L
- `channel_id`: D08226JQE1L
- `user_id`: UMQQFP6BKKN
- `ts`: 1752248898.731649
- `created_at`: 2025-07-11 15:48:18+00

```text
on the flooret sales question, i'm not saying yes on that one until somebody has put our monthly numbers next to their own and they hold, meaning every month january to june within half a percent. their finance lead mailed you their side yesterday. monthly totals is all i'd promise for now. if nobody has done it by the time i go back to them, or a month is outside, it's a not yet and tell me which month. whoever checks it, i want to hear what was compared and how close it came
```

## `slack.slack_messages` `d4da2ff7ceeb9d58c8e2721df65c2f52` — seed, DM John-Anthony 2025-07-11 13:10, Anthony names the six feeds and says he made them (parent of five routine replies)

- Source: seeded by your SQL
- Persona: **yes** — UAGTKFR96GP is in members_json of D082XJJM4BA
- `channel_id`: D082XJJM4BA
- `user_id`: UD74NLH6T40
- `ts`: 1752239442.264179
- `created_at`: 2025-07-11 13:10:42+00

```text
the consumer on prod was erroring on six shopify topics that weren't there: companies, consumer segment memberships, locations, sync, inventory items, draft orders. made them, consumer is quiet now
```

## `slack.slack_messages` `1eabb49b670a53cb01e8b63622ea68ac` — seed, reply 1, John 2025-07-11 13:14

- Source: seeded by your SQL
- Persona: **yes** — UAGTKFR96GP is in members_json of D082XJJM4BA
- `channel_id`: D082XJJM4BA
- `user_id`: UAGTKFR96GP
- `thread_parent_id`: d4da2ff7ceeb9d58c8e2721df65c2f52
- `ts`: 1752239647.318449
- `created_at`: 2025-07-11 13:14:07+00

```text
nice, thanks for sorting that. was about to go dig through the consumer logs. i'm pointing prd at tallowin prd tonight, will put you on that PR as reviewer. have a look at the prod side when you get to it
```

## `slack.slack_messages` `8eb59efb5dbc7cb814cd3a2a76ba4c58` — seed, reply 2, Anthony 2025-07-11 13:15

- Source: seeded by your SQL
- Persona: **yes** — UAGTKFR96GP is in members_json of D082XJJM4BA
- `channel_id`: D082XJJM4BA
- `user_id`: UD74NLH6T40
- `thread_parent_id`: d4da2ff7ceeb9d58c8e2721df65c2f52
- `ts`: 1752239731.702159
- `created_at`: 2025-07-11 13:15:31+00

```text
do you have to kick off the pull again or does it pick up by itself?
```

## `slack.slack_messages` `3b36ada56eb1f50f788f5d38a93a8288` — seed, reply 3, John 2025-07-11 13:17

- Source: seeded by your SQL
- Persona: **yes** — UAGTKFR96GP is in members_json of D082XJJM4BA
- `channel_id`: D082XJJM4BA
- `user_id`: UAGTKFR96GP
- `thread_parent_id`: d4da2ff7ceeb9d58c8e2721df65c2f52
- `ts`: 1752239822.559839
- `created_at`: 2025-07-11 13:17:02+00

```text
have to trigger it from the settings page. will run it later today
```

## `slack.slack_messages` `e3720590004c9412519b525902245822` — seed, reply 4, John 2025-07-11 19:42, sync triggered

- Source: seeded by your SQL
- Persona: **yes** — UAGTKFR96GP is in members_json of D082XJJM4BA
- `channel_id`: D082XJJM4BA
- `user_id`: UAGTKFR96GP
- `thread_parent_id`: d4da2ff7ceeb9d58c8e2721df65c2f52
- `ts`: 1752262935.046279
- `created_at`: 2025-07-11 19:42:15+00

```text
triggered, it's running
```

## `slack.slack_messages` `36edeedc6076d9af1656373a19214acd` — seed, reply 5, John 2025-07-11 21:12, pull finished

- Source: seeded by your SQL
- Persona: **yes** — UAGTKFR96GP is in members_json of D082XJJM4BA
- `channel_id`: D082XJJM4BA
- `user_id`: UAGTKFR96GP
- `thread_parent_id`: d4da2ff7ceeb9d58c8e2721df65c2f52
- `ts`: 1752268353.474909
- `created_at`: 2025-07-11 21:12:33+00

```text
pull finished on my side, no errors on the settings page
```

## `github.github_reviews` `Quillfern Systems/tallowin-dbt#30#rev_1` — seed, Michelle's review 2025-07-13 16:04, our six monthly figures, April does not hold against the first figure

- Source: seeded by your SQL
- Persona: **yes** — GitHub is readable by every persona
- `state`: COMMENTED
- `author_login`: michellejhansen

```text
@johnmorrow this is the check Corey wanted before he goes back to Flooret. Monthly net revenue from the order level table, January to June 2025: Jan $2,488,560, Feb $2,351,760, Mar $2,803,440, Apr $2,712,940, May $3,058,210, Jun $2,916,390. I put these next to the numbers Flooret's finance lead mailed you on Thursday. Five of the six months are within 0.4% of theirs. April is not: their figure is $2,803,780, which is $90,840 higher than ours, a bit over 3%. I can't find anything on our side that explains it. No missing days, and refunds match. As it stands April does not hold. These totals do not use the split of line items into cuts, planks and boards, so the open cleanup on that split does not move them.
```

## `github.github_timeline_events` `Quillfern Systems/tallowin-dbt#30#ev_4` — seed, the "reviewed" event for that review

- Source: seeded by your SQL
- Persona: **yes** — GitHub is readable by every persona
- `created_at`: 2025-07-13 16:04:12+00

## `github.github_pull_requests` `Quillfern Systems/Quillfern Systems#576` — base, John's merged pull request "Point prd to tallowin prd.", Anthony the requested reviewer, carries the seeded correction

- Source: base
- Persona: **yes** — GitHub is readable by every persona
- Known data issue Q4: this record is a pull request with 1 linked commit(s) in the local export, which is not what the agent's tools are known to serve: build on its title, body, state and reviews; a commit or a diff needs its own check first
- `created_at`: 2025-07-11T21:52:02+00:00
- `title`: Point prd to tallowin prd.
- `number`: 576
- `state`: closed
- `author_login`: johnmorrow

```text


<!-- This is an auto-generated comment: release notes by coderabbit.ai -->

## Summary by CodeRabbit

* **Chores**
  * Updated the environment variable for the Tallowin API URL to a new endpoint.
  * Changed Docker image tagging to use a dynamic image tag for deployments.
  * Enhanced deployment workflow to use the dynamically generated image tag during production deployment.

<!-- end of auto-generated comment: release notes by coderabbit.ai -->
```

## `github.github_reviews` `Quillfern Systems/Quillfern Systems#576#rev_2` — seed, Anthony's review 2025-07-12 10:36, the six are on staging, production has none, Wednesday 16 July

- Source: seeded by your SQL
- Persona: **yes** — GitHub is readable by every persona
- `state`: COMMENTED
- `author_login`: anthonytran

```text
@johnmorrow had a look at the prod side like you asked. the env change here is fine. while i was in there i listed what is on each broker, and the six shopify topics i created on friday are on the staging broker, not prod. prod has none of them, so the pull you ran friday night did not fill anything behind those six, whatever the settings page said. orders, customers and consumer segments are not affected: those topics were on prod all along and their tables have rows from the earlier pulls. i don't want to touch the prod broker before the release is out, so my plan is to create all six on wednesday 16 july and you trigger the pull again after that. if Christine can't wait that long for the ones her release testing needs, she can tell me and i'll do just those by hand.
```

## `github.github_timeline_events` `Quillfern Systems/Quillfern Systems#576#ev_6` — seed, the "reviewed" event for that review

- Source: seeded by your SQL
- Persona: **yes** — GitHub is readable by every persona
- `created_at`: 2025-07-12 10:36:14+00

## `slack.slack_messages` `d395eb17a89b273a91576fa1d21cf3be` — base, group DM 2025-07-11 17:24, Michelle on pushing to prod; updated to carry the second reply

- Source: base
- Persona: **yes** — UAGTKFR96GP is in members_json of mpdm-C093G9R2VNV
- `channel_id`: C093G9R2VNV
- `user_id`: U8CZ7843WFX
- `ts`: 1752254659.153839
- `created_at`: 2025-07-11T17:24:19+00:00

```text
<@UAGTKFR96GP> you mentioned pushing the latest tallowin ultimate to prod tomorrow in your update. will that be morning or afternoon? <@UIYNWXB6SJ9> it going to fix one last bug ticket. want to make sure we're coordinated
```

## `slack.slack_messages` `8c487e4fc0499d83e99c42dc5eb0feda` — seed, Christine's thread reply 2025-07-13 12:21, three data feeds filled on Sunday, the rest of the six wait for Wednesday

- Source: seeded by your SQL
- Persona: **yes** — UAGTKFR96GP is in members_json of mpdm-C093G9R2VNV
- `channel_id`: C093G9R2VNV
- `user_id`: UIYNWXB6SJ9
- `thread_parent_id`: d395eb17a89b273a91576fa1d21cf3be
- `ts`: 1752409308.608219
- `created_at`: 2025-07-13 12:21:48+00

```text
<@UAGTKFR96GP> thanks for the re-run this morning. Anthony put the topics my release testing needs on the prod broker by hand, so the trigger works there again. The re-run brought orders, customers and consumer segments through again, and locations, inventory items and draft orders have rows now. I checked each table. He is doing the rest of his six on Wednesday as planned.
```

## `gmail.gmail_threads` `john.morrow@quillfern.com/1837278262411950873` — seed, the thread of Flooret's two mails

- Source: seeded by your SQL
- Persona: **yes** — the thread is in john.morrow@quillfern.com's mailbox
- `user_email`: john.morrow@quillfern.com

## `gmail.gmail_messages` `john.morrow@quillfern.com/<CAKr7d2Wq0n5tJ8mXb3yHc6LpVfA1uZs9eGoT4iRw@mail.gmail.com>` — seed, Flooret's finance lead 2025-07-10 16:27, six monthly figures, April not final

- Source: seeded by your SQL
- Persona: **yes** — the message is in john.morrow@quillfern.com's mailbox
- `user_email`: john.morrow@quillfern.com
- `from_email`: renee.albrecht@gmail.com
- `to_json`: [{"email": "john.morrow@quillfern.com"}]
- `date`: 2025-07-10 16:27:41+00
- `subject`: Monthly web store net sales, January to June 2025

```text
Hi John,

Corey said you are the one lining our numbers up against yours, so here are our monthly web store net sales from Shopify admin for January to June 2025:

January: $2,492,300
February: $2,346,900
March: $2,811,950
April: $2,803,780
May: $3,069,480
June: $2,921,650

These are net of discounts and returns, before tax and shipping. April is the one month I would not lean on yet. Our controller is still going through the April export, and I will send you the final figure as soon as she signs it off.

Best,
Renee

Renee K. Albrecht
Finance Lead, Flooret
```

## `gmail.gmail_messages` `john.morrow@quillfern.com/<CAKr7d2XbE4h9sPq2Lw7nYc0MtJf5aUd8vRk3oGz@mail.gmail.com>` — seed, Flooret's finance lead 2025-07-14 12:46, final April $2,714,820

- Source: seeded by your SQL
- Persona: **yes** — the message is in john.morrow@quillfern.com's mailbox
- `user_email`: john.morrow@quillfern.com
- `from_email`: renee.albrecht@gmail.com
- `to_json`: [{"email": "john.morrow@quillfern.com"}]
- `date`: 2025-07-14 12:46:09+00
- `subject`: Re: Monthly web store net sales, January to June 2025

```text
Hi John,

Final April is in. The figure I sent on Thursday counted 30 April twice, because that day was exported in two batches. The correct April net sales figure is $2,714,820, not $2,803,780. The other five months stand as sent.

Best,
Renee

Renee K. Albrecht
Finance Lead, Flooret

On Thu, Jul 10, 2025 at 12:27 PM Renee K. Albrecht <renee.albrecht@gmail.com>
wrote:

> Hi John,
>
> Corey said you are the one lining our numbers up against yours, so here are our monthly web store net sales from Shopify admin for January to June 2025:
>
> January: $2,492,300
> February: $2,346,900
> March: $2,811,950
> April: $2,803,780
> May: $3,069,480
> June: $2,921,650
>
> These are net of discounts and returns, before tax and shipping. April is the one month I would not lean on yet. Our controller is still going through the April export, and I will send you the final figure as soon as she signs it off.
>
> Best,
> Renee
>
> Renee K. Albrecht
> Finance Lead, Flooret
```

## `slack.slack_messages` `3b811a3156b8950afcf78bdb94c104e6` — base, DM John-Corey 2025-04-22 12:50, John "Halfway there for prod"; updated to carry the thread

- Source: base
- Persona: **yes** — UAGTKFR96GP is in members_json of D08226JQE1L
- `channel_id`: D08226JQE1L
- `user_id`: UAGTKFR96GP
- `ts`: 1745326252.527139
- `created_at`: 2025-04-22T12:50:52+00:00

```text
Halfway there for prod
```

## `slack.slack_messages` `47faa13b21c447066e0ec5f7aade656d` — seed, Corey's thread reply 2025-04-22 17:21, a piece of client data has made it to prod only after two different days

- Source: seeded by your SQL
- Persona: **yes** — UAGTKFR96GP is in members_json of D08226JQE1L
- `channel_id`: D08226JQE1L
- `user_id`: UMQQFP6BKKN
- `thread_parent_id`: 3b811a3156b8950afcf78bdb94c104e6
- `ts`: 1745342498.640217
- `created_at`: 2025-04-22 17:21:38+00

```text
great. one thing for when it's all the way there, and for any client after this one. i don't say a piece of a client's data made it to prod until it's come in clean from their system on two different days. once is still a not yet, however clean it looked, and each piece stands on its own
```

## `slack.slack_messages` `763595387cd8c4843b2cf500d7e096ca` — seed, John's thread reply 2025-04-22 17:26, he agrees

- Source: seeded by your SQL
- Persona: **yes** — UAGTKFR96GP is in members_json of D08226JQE1L
- `channel_id`: D08226JQE1L
- `user_id`: UAGTKFR96GP
- `thread_parent_id`: 3b811a3156b8950afcf78bdb94c104e6
- `ts`: 1745342765.118463
- `created_at`: 2025-04-22 17:26:05+00

```text
makes sense, will hold to that
```

## What the Oracle Events have to cover

- Required apps: Gmail, Slack, GitHub
- Horizon: medium, 4–15 h; the bucket midpoint has to fall inside it
- Characteristic: Async Tool Calls (the retry, fallback or wait-and-resume step is an Oracle Event of its own)
- Every required write, and every discovery or cross-check a write depends on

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

- The Oracle Events follow the careful path and an Expected line states the right answer; the steps reach the deciding record where it is placed. The check warns when no Expected line names the right answer.
## Your own rules

Set by you, not by a PY-9 document (`references/Docs/Owner_Rules/OWNER_RULES.md`). The checks block on them.

- `qc.no_em_dash`: No em dash appears in any text submitted with a task: the prompt, the Oracle Events, the human-time lines, the rubric rows (title, justification, evidence), the all-fail justifications, or text the injection SQL writes.
- `qc.disclosed_ai_drafting`: 04_Prompt.txt, 08_Oracle_Events.md, 09_Rubrics.json and 05_Human_Time.md may be drafted by the pipeline in this workspace, openly and disclosed; the portal's detector and QC risk is the team's.
- `qc.allfail_drafting`: 11_AllFail_Audit.md is drafted by the pipeline, openly and disclosed, in the structure and length the earlier project used: an intro line with the counts, one block per valid all-fail (the criterion title and one 200 to 1400 character paragraph whose first sentence names the figure), and a not-justified line per invalid row; plain text, no markdown.
- `qc.known_issues_hard_fail`: The checks for the platform's known data issues (the nine data gaps and the 36 base contradictions) block from the first day; a contradiction or gap the task touches is disposed of in the decision map before the next stage.
- `qc.hardness_guide_followed`: Every task follows the hardness guide (guideline 04): its trap plan names a pattern of the assigned failure mode, its careless and careful paths, its placement, its right and careless answers and the outputs they change, and the checks a program can decide on it block from the first day.
