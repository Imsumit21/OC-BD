# Changelog

Expected changes, one line per row the SQL adds or changes: 46 in all. 40 rows are added (10 Slack
messages, 15 Gmail threads, 15 Gmail messages) and 6 Slack thread parents get new reply counters. The
SQL's own DELETE lines remove nothing on a first run. After running the SQL in Universe Explorer, paste
the matching `_changelog` rows under the second heading and compare the two lists.

## Expected

- INSERT slack.slack_messages f8fe40d516046b5f90a40554bc881240  # Corey, #bot__new_user_sign_ups_demand, reply in the 2021-04-02 sign-up thread: a card on file is what counts as qualified
- UPDATE slack.slack_messages 907c96d740da2dfc45ae09b436102ae6  # reply counters of the parent of f8fe40d516046b5f90a40554bc881240
- INSERT slack.slack_messages 1f3c7d6a8d850f4ea2f555d383879453  # Corey, #bot__gig_created, reply under project [218]: account [1605] and its two projects are not counted
- UPDATE slack.slack_messages 1a488550dab31e92dfdcd34018111cf2  # reply counters of the parent of 1f3c7d6a8d850f4ea2f555d383879453
- INSERT slack.slack_messages 272f50b0dca0a5fd7ebcf3ba33610364  # Corey, #bot__demand_user_info, reply under the [1607] card event: it does not count
- UPDATE slack.slack_messages ff63b564c7c1d7ead1609294db9db233  # reply counters of the parent of 272f50b0dca0a5fd7ebcf3ba33610364
- INSERT slack.slack_messages c48eabe1fe75f554ebf5f0b08c5e8e71  # Corey, #bot__demand_user_info, reply in the [1614] thread: the first checkout request that counts
- UPDATE slack.slack_messages ba520a6c129e54fcdb8b4bd7cf64ba33  # reply counters of the parent of c48eabe1fe75f554ebf5f0b08c5e8e71
- INSERT slack.slack_messages 992ad435b49ece81494c1dbd8cb3e03a  # Corey, #demand_growth, reply in Anthony's 2021-04-07 thread: what a supply sign-up is for the KPI
- UPDATE slack.slack_messages 9782c1c8b7ace11b4402201a1275f4bf  # reply counters of the parent of 992ad435b49ece81494c1dbd8cb3e03a
- INSERT slack.slack_messages 840b1b251d420825d103715c7caa3707  # Corey, #general, reply under his 2021-04-12 restatement of the supply KPI: it runs through 2021-04-16
- UPDATE slack.slack_messages 9fc68f87bf935203f64c7392bfbcfd44  # reply counters of the parent of 840b1b251d420825d103715c7caa3707
- INSERT slack.slack_messages 62e5919329cb95e47aeaae46cec78ae7  # Amanda, #qa, after her base 'hubspot support fixed': she ran a test submission under her own name
- INSERT slack.slack_messages cb80dcef81898b157e81519398f6fef0  # Corey, #demand_growth, top-level on 2021-04-16: the raw form count
- INSERT slack.slack_messages d72b89725aa35b05ff879ba93ae0c071  # Anthony, DM to David, 2021-04-16: one licence number is not on the state lookup
- INSERT slack.slack_messages 83ce5a06e8fada213bb27e9b4b3a44c0  # Corey, #strategy-archived, top-level on 2021-04-08: two Austin restaurant owners answered the B2B questions
- INSERT gmail.gmail_threads corey.combs2@gmail.com/1695966547044443171  # thread of the next row
- INSERT gmail.gmail_messages corey.combs2@gmail.com/<1617399735849.bf4b73f4-b7b9-4f95-b514-933f4852c390@notifybf1.hubspot.com>  # form notification: Austin master plumber, 2021-04-02
- INSERT gmail.gmail_threads corey.combs2@gmail.com/1696240574556232686  # thread of the next row
- INSERT gmail.gmail_messages corey.combs2@gmail.com/<1617661068936.88597982-c233-4440-8cff-a56e5896e732@notifybf1.hubspot.com>  # form notification: Austin master plumber, 2021-04-05
- INSERT gmail.gmail_threads corey.combs2@gmail.com/1696319073052644405  # thread of the next row
- INSERT gmail.gmail_messages corey.combs2@gmail.com/<1617735930857.e3e03d95-511d-4ced-b1a9-ec4d26460f8a@notifybf1.hubspot.com>  # form notification: Austin master plumber, 2021-04-06
- INSERT gmail.gmail_threads corey.combs2@gmail.com/1696416125052567976  # thread of the next row
- INSERT gmail.gmail_messages corey.combs2@gmail.com/<1617828486869.fadc7a8b-bc3d-40ee-b555-1e8674f752c0@notifybf1.hubspot.com>  # form notification: Austin journeyman, 2021-04-07, after the form began taking journeymen
- INSERT gmail.gmail_threads corey.combs2@gmail.com/1696581322958520970  # thread of the next row
- INSERT gmail.gmail_messages corey.combs2@gmail.com/<1617986031970.85c50720-1967-4c5c-b5c1-d78375f3fff1@notifybf1.hubspot.com>  # form notification: Austin master plumber, 2021-04-09
- INSERT gmail.gmail_threads corey.combs2@gmail.com/1696945464043552327  # thread of the next row
- INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618333303839.b5c7feb1-bbc3-4a5c-a226-30a01759fb5a@notifybf1.hubspot.com>  # form notification: Amanda's test submission after the form fix, 2021-04-13
- INSERT gmail.gmail_threads corey.combs2@gmail.com/1696946749597999864  # thread of the next row
- INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618334529784.5d1c9093-51a5-4a25-a087-f6b4efe3c2ab@notifybf1.hubspot.com>  # form notification: The Austin plumbing contractor from the base thread, 2021-04-13
- INSERT gmail.gmail_threads corey.combs2@gmail.com/1696947030616125514  # thread of the next row
- INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618334797990.5a9739d3-a492-4689-861d-4facc379f325@notifybf1.hubspot.com>  # form notification: The same contact again four minutes later, 2021-04-13
- INSERT gmail.gmail_threads corey.combs2@gmail.com/1697027230951444240  # thread of the next row
- INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618411282858.e2423d53-444d-4416-a453-f8b5485ae65b@notifybf1.hubspot.com>  # form notification: Manhattan master plumber, 2021-04-14
- INSERT gmail.gmail_threads corey.combs2@gmail.com/1697030106146435881  # thread of the next row
- INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618414024964.f8bb667e-bb5d-4ff7-bf71-9bc802fb5320@notifybf1.hubspot.com>  # form notification: Brooklyn master plumber, 2021-04-14
- INSERT gmail.gmail_threads corey.combs2@gmail.com/1697121575528104870  # thread of the next row
- INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618501256879.1bfc74db-6e0b-4326-b553-5ad4829029d8@notifybf1.hubspot.com>  # form notification: Austin journeyman, 2021-04-15
- INSERT gmail.gmail_threads corey.combs2@gmail.com/1697135266785597427  # thread of the next row
- INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618514313853.52aa37c7-2a59-4eca-8490-64a81b1de6f6@notifybf1.hubspot.com>  # form notification: Austin sign-up whose licence number does not check out, 2021-04-15
- INSERT gmail.gmail_threads corey.combs2@gmail.com/1697207092144360427  # thread of the next row
- INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618582811889.633cb4f5-ebf7-404a-9835-97ec1b978964@notifybf1.hubspot.com>  # form notification: Austin master plumber, 2021-04-16
- INSERT gmail.gmail_threads corey.combs2@gmail.com/1697302501025905238  # thread of the next row
- INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618673800902.9ddd8290-ba7c-41d5-8722-f8a1898e7345@notifybf1.hubspot.com>  # form notification: Austin master plumber, 2021-04-17, after the close
- INSERT gmail.gmail_threads corey.combs2@gmail.com/1696842700449912899  # thread of the next row
- INSERT gmail.gmail_messages corey.combs2@gmail.com/<BD91242C-D633-4B9C-B8E3-8D2C9584FEC1@quillfern.com>  # Amanda's B2B call list, 2021-04-12

## Pasted from Universe Explorer

Run in Universe Explorer at 2026-12-09 07:08:45 UTC, in one transaction. Source: `pgweb-1796804077.json`
in this folder (sha256 74aeb2da516b), the export of `public._changelog`. 46 rows: 40 INSERT, 6 UPDATE, 0 DELETE.

Each line: changelog id, operation, table, row id. An UPDATE line ends with the changelog's own summary;
an INSERT's summary is the whole row and is left in the export.

- 1 INSERT slack.slack_messages f8fe40d516046b5f90a40554bc881240
- 2 UPDATE slack.slack_messages 907c96d740da2dfc45ae09b436102ae6  # reply_count: '9' -> '10', latest_reply: '1617383845.003900' -> '1617383948.004000'
- 3 INSERT slack.slack_messages 1f3c7d6a8d850f4ea2f555d383879453
- 4 UPDATE slack.slack_messages 1a488550dab31e92dfdcd34018111cf2  # reply_count: '2' -> '3', latest_reply: '1617635736.000100' -> '1617635832.000300'
- 5 INSERT slack.slack_messages 272f50b0dca0a5fd7ebcf3ba33610364
- 6 UPDATE slack.slack_messages ff63b564c7c1d7ead1609294db9db233  # reply_count: '10' -> '11', latest_reply: '1617656909.004200' -> '1617657100.004400'
- 7 INSERT slack.slack_messages c48eabe1fe75f554ebf5f0b08c5e8e71
- 8 UPDATE slack.slack_messages ba520a6c129e54fcdb8b4bd7cf64ba33  # reply_count: '28' -> '29', latest_reply: '1617989205.005400' -> '1617989343.005600'
- 9 INSERT slack.slack_messages 992ad435b49ece81494c1dbd8cb3e03a
- 10 UPDATE slack.slack_messages 9782c1c8b7ace11b4402201a1275f4bf  # reply_count: '28' -> '29', latest_reply: '1617833322.022200' -> '1617925277.024100', reply_users_count: '3' -> '4'
- 11 INSERT slack.slack_messages 840b1b251d420825d103715c7caa3707
- 12 UPDATE slack.slack_messages 9fc68f87bf935203f64c7392bfbcfd44  # reply_count: '0' -> '1', latest_reply: NULL -> '1618255562.003900', thread_ts_legacy: NULL -> '1618255477.003700', reply_users_count: '0' -> '1'
- 13 INSERT slack.slack_messages 62e5919329cb95e47aeaae46cec78ae7
- 14 INSERT slack.slack_messages cb80dcef81898b157e81519398f6fef0
- 15 INSERT slack.slack_messages d72b89725aa35b05ff879ba93ae0c071
- 16 INSERT slack.slack_messages 83ce5a06e8fada213bb27e9b4b3a44c0
- 17 INSERT gmail.gmail_threads corey.combs2@gmail.com/1695966547044443171
- 18 INSERT gmail.gmail_messages corey.combs2@gmail.com/<1617399735849.bf4b73f4-b7b9-4f95-b514-933f4852c390@notifybf1.hubspot.com>
- 19 INSERT gmail.gmail_threads corey.combs2@gmail.com/1696240574556232686
- 20 INSERT gmail.gmail_messages corey.combs2@gmail.com/<1617661068936.88597982-c233-4440-8cff-a56e5896e732@notifybf1.hubspot.com>
- 21 INSERT gmail.gmail_threads corey.combs2@gmail.com/1696319073052644405
- 22 INSERT gmail.gmail_messages corey.combs2@gmail.com/<1617735930857.e3e03d95-511d-4ced-b1a9-ec4d26460f8a@notifybf1.hubspot.com>
- 23 INSERT gmail.gmail_threads corey.combs2@gmail.com/1696416125052567976
- 24 INSERT gmail.gmail_messages corey.combs2@gmail.com/<1617828486869.fadc7a8b-bc3d-40ee-b555-1e8674f752c0@notifybf1.hubspot.com>
- 25 INSERT gmail.gmail_threads corey.combs2@gmail.com/1696581322958520970
- 26 INSERT gmail.gmail_messages corey.combs2@gmail.com/<1617986031970.85c50720-1967-4c5c-b5c1-d78375f3fff1@notifybf1.hubspot.com>
- 27 INSERT gmail.gmail_threads corey.combs2@gmail.com/1696945464043552327
- 28 INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618333303839.b5c7feb1-bbc3-4a5c-a226-30a01759fb5a@notifybf1.hubspot.com>
- 29 INSERT gmail.gmail_threads corey.combs2@gmail.com/1696946749597999864
- 30 INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618334529784.5d1c9093-51a5-4a25-a087-f6b4efe3c2ab@notifybf1.hubspot.com>
- 31 INSERT gmail.gmail_threads corey.combs2@gmail.com/1696947030616125514
- 32 INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618334797990.5a9739d3-a492-4689-861d-4facc379f325@notifybf1.hubspot.com>
- 33 INSERT gmail.gmail_threads corey.combs2@gmail.com/1697027230951444240
- 34 INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618411282858.e2423d53-444d-4416-a453-f8b5485ae65b@notifybf1.hubspot.com>
- 35 INSERT gmail.gmail_threads corey.combs2@gmail.com/1697030106146435881
- 36 INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618414024964.f8bb667e-bb5d-4ff7-bf71-9bc802fb5320@notifybf1.hubspot.com>
- 37 INSERT gmail.gmail_threads corey.combs2@gmail.com/1697121575528104870
- 38 INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618501256879.1bfc74db-6e0b-4326-b553-5ad4829029d8@notifybf1.hubspot.com>
- 39 INSERT gmail.gmail_threads corey.combs2@gmail.com/1697135266785597427
- 40 INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618514313853.52aa37c7-2a59-4eca-8490-64a81b1de6f6@notifybf1.hubspot.com>
- 41 INSERT gmail.gmail_threads corey.combs2@gmail.com/1697207092144360427
- 42 INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618582811889.633cb4f5-ebf7-404a-9835-97ec1b978964@notifybf1.hubspot.com>
- 43 INSERT gmail.gmail_threads corey.combs2@gmail.com/1697302501025905238
- 44 INSERT gmail.gmail_messages corey.combs2@gmail.com/<1618673800902.9ddd8290-ba7c-41d5-8722-f8a1898e7345@notifybf1.hubspot.com>
- 45 INSERT gmail.gmail_threads corey.combs2@gmail.com/1696842700449912899
- 46 INSERT gmail.gmail_messages corey.combs2@gmail.com/<BD91242C-D633-4B9C-B8E3-8D2C9584FEC1@quillfern.com>
