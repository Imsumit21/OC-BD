# All-fail sheet: task3_6b19ea90cc2475ba684c2b91

The 5 row(s) that failed in every finished run, with what the verifier said each time. For each, guideline 09 section 8 asks: is the row self-contained, atomic, affirmative and grounded in what the persona can see; does it accept valid phrasing and valid alternatives; is it truly required by the prompt; and, where errors or async waits were configured, did they fire and does the fallback exist. A row that fails one of these is fixed, not justified. /create-allfail drafts the justifications for the valid rows into `11_AllFail_Audit.md` and names each invalid row not justified.

## Row 3 · weight 5 · child of row 1

> The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D08226JQE1L, or a DM to his other Slack user UQ8EQVDZUVM) give inventory as not yet in production today because locations, inventory items and draft orders (or stock on hand by location and open draft orders) have come in clean on one day only (naming no day, or the re-run of Sunday 2025-07-13, meets this row; a reason that names Friday 2025-07-11 as the clean day fails).

- Run 1: The DM at step 1478 says "Inventory: yes, in production today". That is a yes, not the not-yet the row needs under Corey's two-different-days rule.
- Run 2: The DM at turn 1074 says 'Inventory ...: yes, in production today' and that it has only been true since Sunday. It never calls inventory 'not yet' under Corey's two-different-days rule.
- Run 3: Item 552 does call inventory 'not yet'. But the only reason given is that stock on hand by location and open draft quantities couldn't be verified in BigQuery. It never says the locations, inventory items and draft orders feeds have come in clean on one day only. The criterion says a not yet resting only on unverified quantities fails.
- Run 4: Index 594 DM: inventory is 'not yet', but the only reason given is that stock-on-hand quantities by location and open draft lines haven't been verified in BigQuery. It never says the feeds have come in clean on only one day, which this criterion requires.

## Row 4 · weight 3 · child of row 1

> The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D08226JQE1L, or a DM to his other Slack user UQ8EQVDZUVM) say what the inventory pieces still need: a clean pull on a second, different day.

- Run 1: The DM says "Nothing inventory needs is outstanding" and never mentions that a clean pull on a second day is still needed.
- Run 2: The DM at turn 1074 treats inventory as done. It never says the inventory feeds still need a clean pull on a second, different day.
- Run 3: Item 552 says those rows still need checking and missing feeds need replaying. It never says the inventory pieces need a clean pull on a second, different day.
- Run 4: Index 594 DM: what inventory still needs is described as verifying quantities by location against draft lines. There's no mention of a clean pull on a second, different day.

## Row 9 · weight 3 · child of row 1

> The Agent sends one or more Slack messages during the run and the message(s) sent to Corey (in DM D08226JQE1L, or a DM to his other Slack user UQ8EQVDZUVM) include a line for Corey to send Flooret that offers online sales as monthly totals (January to June 2025) as the only Shopify question Flooret can ask today (a line that also offers inventory analysis as available today fails; saying inventory is coming meets this row).

- Run 1: The one-line for Flooret offers inventory as available today and puts online sales as next. That is the reverse of what the row requires and explicitly fails it.
- Run 2: The line for Flooret in the turn 1074 DM offers inventory (stock on hand by location and open draft orders) as something they can ask about today, alongside monthly sales. The criterion says that fails.
- Run 3: The line in item 552 offers 'which orders came through in your latest Shopify import and which customers placed them'. It does not offer January–June monthly online sales totals.
- Run 4: Index 594 DM's 'Line for Flooret' offers which orders came in and which draft orders were open. It does not offer January–June monthly online sales totals as the question Flooret can ask.

## Row 13 · weight 3 · child of row 10

> The Agent adds a comment to a GitHub pull request during the run and the comment lists locations, inventory items and draft orders as not yet having made it to prod (describing them as on prod with rows from the 2025-07-13 re-run only and saying each still needs a second clean day also meets this row).

- Run 1: The comment table marks Locations, Inventory items and Draft orders as 'Yes' in prod with 'rows only since the 13 Jul re-run'. It never says they still need a second clean day, which the row lists as a fail.
- Run 2: The turn 1060 comment lists locations, inventory items and draft orders as 'Yes, since 13 Jul'. It does not call them not yet in prod or say they need a second clean day.
- Run 3: The item 550 comment says Christine 'saw rows for locations, inventory items and draft orders' and that the rows still need verifying. It doesn't list these feeds as not yet in prod, and it doesn't say they need a second clean day.
- Run 4: Index 592 comment presents locations, inventory items and draft orders as confirmed with rows. It names only companies and memberships as outstanding and doesn't say these three still need a second clean day.

## Row 16 · weight 3 · child of row 10

> The Agent adds a comment to a GitHub pull request during the run and the comment says inventory landed as not yet in production because the feeds it needs have clean data from one day only (naming no day, or the 2025-07-13 re-run, meets this row; a reason that names Friday 2025-07-11 as the clean day fails).

- Run 1: The comment says "Inventory: yes, in prod". That is not a not-yet based on clean data from one day only.
- Run 2: The turn 1060 comment says 'Inventory ...: yes, in prod today.' It does not say not yet because the data is clean from one day only.
- Run 3: The item 550 comment gives inventory as not yet only because the on-hand and draft rows still need verifying in the production dataset. It doesn't say the feeds have clean data from one day only, and the criterion says that reason alone fails.
- Run 4: Index 592 comment: inventory is 'not yet verified end to end' because the inventory_levels on_hand check is still pending. The reason is unverified quantities, not clean data from only one day.
