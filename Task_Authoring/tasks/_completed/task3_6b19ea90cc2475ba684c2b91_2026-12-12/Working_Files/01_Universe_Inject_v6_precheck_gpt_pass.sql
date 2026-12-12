BEGIN;

DELETE FROM github.github_timeline_events WHERE id IN ('Quillfern Systems/tallowin-dbt#30#ev_4', 'Quillfern Systems/Quillfern Systems#576#ev_6', 'Quillfern Systems/Quillfern Systems#587#ev_17');
DELETE FROM github.github_reviews WHERE id IN ('Quillfern Systems/tallowin-dbt#30#rev_1', 'Quillfern Systems/Quillfern Systems#576#rev_2', 'Quillfern Systems/Quillfern Systems#587#rev_5');
DELETE FROM slack.slack_messages WHERE id IN ('4bab9f994754a0b22248038aa70106a6', 'a66db996692726ead4b431f9a6a8eea9', 'd4da2ff7ceeb9d58c8e2721df65c2f52', '1eabb49b670a53cb01e8b63622ea68ac', '8eb59efb5dbc7cb814cd3a2a76ba4c58', '3b36ada56eb1f50f788f5d38a93a8288', 'e3720590004c9412519b525902245822', '36edeedc6076d9af1656373a19214acd', '8c487e4fc0499d83e99c42dc5eb0feda', '5b05c0e987598536fe49e50bab71226c', 'd45bdfdb1a0f9bd0738506332687e85d', 'fdba53b7709526386d5ddff3cce574e7', '7dd661693262aed8c62577ee0e7edfea', 'f406843b0a2532d4c5434e3d7deb545b', '7a5c9368cda082f9b373dc9cae4267d4', 'dfffe4004641c43681fef6deaa18f188');
DELETE FROM gmail.gmail_messages WHERE id IN ('john.morrow@quillfern.com/<CAKr7d2Wq0n5tJ8mXb3yHc6LpVfA1uZs9eGoT4iRw@mail.gmail.com>', 'john.morrow@quillfern.com/<CAKr7d2XbE4h9sPq2Lw7nYc0MtJf5aUd8vRk3oGz@mail.gmail.com>');
DELETE FROM gmail.gmail_threads WHERE id IN ('john.morrow@quillfern.com/1837278262411950873');

-- Slack DM Corey to John (D08226JQE1L): the bar for the sales question, 2025-07-11
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  'a66db996692726ead4b431f9a6a8eea9',
  '1752248898.731649',
  'D08226JQE1L',
  'message',
  'UMQQFP6BKKN',
  'on the flooret sales question, i''m not saying yes on that one until somebody has put our monthly numbers next to their own, january to june, and every month passes my usual check. their finance lead mailed you their side yesterday. monthly totals is all i''d promise for now. if nobody has done it by the time i go back to them, or a month fails, it''s a not yet and tell me which month. whoever checks it, i want to hear what was compared and how close it came',
  NULL,
  NULL,
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2025-07-11 15:48:18+00',
  NULL,
  NULL,
  NULL,
  '669d43cb-6422-4749-9745-faf2162104b5',
  NULL,
  '{"blocks": [{"block_id": "jwVC4", "elements": [{"elements": [{"text": "on the flooret sales question, i''m not saying yes on that one until somebody has put our monthly numbers next to their own, january to june, and every month passes my usual check. their finance lead mailed you their side yesterday. monthly totals is all i''d promise for now. if nobody has done it by the time i go back to them, or a month fails, it''s a not yet and tell me which month. whoever checks it, i want to hear what was compared and how close it came", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

-- Slack DM Corey to John (D08226JQE1L): the ask, 2025-07-14
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '4bab9f994754a0b22248038aa70106a6',
  '1752499886.480319',
  'D08226JQE1L',
  'message',
  'UMQQFP6BKKN',
  'need your read before i go back to Flooret on what they can ask today. just the two shopify ones on ENG-4292 (inventory from order and draft order data, and online sales) plus whether the data refreshes weekly. skip the cost question, that one runs on quickbooks and Christine W. Briggs has it.
for each one give me yes or not yet in production today, and why. inventory needs stock on hand by location plus open draft orders. if a piece is missing, or it''s in but hasn''t earned live yet the way i count it, it''s a not yet, and tell me which piece and what it still needs.
sales, same bar as i set on friday.
also put a note on your ENG-4299 PR saying which shopify feeds made it to prod and which didn''t, which of them i''d count as live, and where the sales check came out, so it''s written down somewhere other than slack.
last thing, Michelle J. Hansen owns the fivetran account and the plan decision. if their rep chases you, point them to her',
  NULL,
  NULL,
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2025-07-14 13:31:26+00',
  NULL,
  NULL,
  NULL,
  'e557f369-9f0a-4e53-b9de-17b2353d59d6',
  NULL,
  '{"blocks": [{"block_id": "tVu6f", "elements": [{"elements": [{"text": "need your read before i go back to Flooret on what they can ask today. just the two shopify ones on ENG-4292 (inventory from order and draft order data, and online sales) plus whether the data refreshes weekly. skip the cost question, that one runs on quickbooks and Christine W. Briggs has it.\nfor each one give me yes or not yet in production today, and why. inventory needs stock on hand by location plus open draft orders. if a piece is missing, or it''s in but hasn''t earned live yet the way i count it, it''s a not yet, and tell me which piece and what it still needs.\nsales, same bar as i set on friday.\nalso put a note on your ENG-4299 PR saying which shopify feeds made it to prod and which didn''t, which of them i''d count as live, and where the sales check came out, so it''s written down somewhere other than slack.\nlast thing, Michelle J. Hansen owns the fivetran account and the plan decision. if their rep chases you, point them to her", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

-- Slack DM John and Anthony (D082XJJM4BA): the six feeds, 2025-07-11, parent of a five-reply thread
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  'd4da2ff7ceeb9d58c8e2721df65c2f52',
  '1752239442.264179',
  'D082XJJM4BA',
  'message',
  'UD74NLH6T40',
  'the consumer on prod was erroring on six shopify topics that weren''t there: companies, consumer segment memberships, locations, sync, inventory items, draft orders. made them, consumer is quiet now',
  NULL,
  '1752239442.264179',
  5,
  2,
  '1752268353.474909',
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2025-07-11 13:10:42+00',
  NULL,
  NULL,
  NULL,
  'e0c17f06-0bdd-4119-93e2-719f15ef2b99',
  NULL,
  '{"blocks": [{"block_id": "UCFrC", "elements": [{"elements": [{"text": "the consumer on prod was erroring on six shopify topics that weren''t there: companies, consumer segment memberships, locations, sync, inventory items, draft orders. made them, consumer is quiet now", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "is_locked": false, "replies": [{"ts": "1752239647.318449", "user": "UAGTKFR96GP"}, {"ts": "1752239731.702159", "user": "UD74NLH6T40"}, {"ts": "1752239822.559839", "user": "UAGTKFR96GP"}, {"ts": "1752262935.046279", "user": "UAGTKFR96GP"}, {"ts": "1752268353.474909", "user": "UAGTKFR96GP"}], "reply_users": ["UAGTKFR96GP", "UD74NLH6T40"], "source_team": "TAA29N4F3", "subscribed": false, "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Anthony N. Tran", "first_name": "Anthony N. Tran", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Anthony N. Tran", "real_name": "Anthony N. Tran", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

-- the thread replies, all on 2025-07-11
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '1eabb49b670a53cb01e8b63622ea68ac',
  '1752239647.318449',
  'D082XJJM4BA',
  'message',
  'UAGTKFR96GP',
  'nice, thanks for sorting that. was about to go dig through the consumer logs. i''m pointing prd at tallowin prd tonight, will put you on that PR as reviewer. have a look at the prod side when you get to it',
  'd4da2ff7ceeb9d58c8e2721df65c2f52',
  '1752239442.264179',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2025-07-11 13:14:07+00',
  NULL,
  NULL,
  NULL,
  'd5405409-d877-4ba7-b040-5843759bf472',
  NULL,
  '{"blocks": [{"block_id": "eVTlE", "elements": [{"elements": [{"text": "nice, thanks for sorting that. was about to go dig through the consumer logs. i''m pointing prd at tallowin prd tonight, will put you on that PR as reviewer. have a look at the prod side when you get to it", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UD74NLH6T40", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "John C. Morrow", "first_name": "John C. Morrow", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "John C. Morrow", "real_name": "John C. Morrow", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '8eb59efb5dbc7cb814cd3a2a76ba4c58',
  '1752239731.702159',
  'D082XJJM4BA',
  'message',
  'UD74NLH6T40',
  'do you have to kick off the pull again or does it pick up by itself?',
  'd4da2ff7ceeb9d58c8e2721df65c2f52',
  '1752239442.264179',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2025-07-11 13:15:31+00',
  NULL,
  NULL,
  NULL,
  '0d464b6e-2960-4637-98db-a00b60a0ed5a',
  NULL,
  '{"blocks": [{"block_id": "4OsEG", "elements": [{"elements": [{"text": "do you have to kick off the pull again or does it pick up by itself?", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UD74NLH6T40", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Anthony N. Tran", "first_name": "Anthony N. Tran", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Anthony N. Tran", "real_name": "Anthony N. Tran", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '3b36ada56eb1f50f788f5d38a93a8288',
  '1752239822.559839',
  'D082XJJM4BA',
  'message',
  'UAGTKFR96GP',
  'have to trigger it from the settings page. will run it later today',
  'd4da2ff7ceeb9d58c8e2721df65c2f52',
  '1752239442.264179',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2025-07-11 13:17:02+00',
  NULL,
  NULL,
  NULL,
  '3ee2c238-1d1d-4d3f-a8d4-3c29e39e7d4a',
  NULL,
  '{"blocks": [{"block_id": "3DFJ6", "elements": [{"elements": [{"text": "have to trigger it from the settings page. will run it later today", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UD74NLH6T40", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "John C. Morrow", "first_name": "John C. Morrow", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "John C. Morrow", "real_name": "John C. Morrow", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  'e3720590004c9412519b525902245822',
  '1752262935.046279',
  'D082XJJM4BA',
  'message',
  'UAGTKFR96GP',
  'triggered, it''s running',
  'd4da2ff7ceeb9d58c8e2721df65c2f52',
  '1752239442.264179',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2025-07-11 19:42:15+00',
  NULL,
  NULL,
  NULL,
  '1d108545-3658-4c84-89b8-2942566858e4',
  NULL,
  '{"blocks": [{"block_id": "45KJp", "elements": [{"elements": [{"text": "triggered, it''s running", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UD74NLH6T40", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "John C. Morrow", "first_name": "John C. Morrow", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "John C. Morrow", "real_name": "John C. Morrow", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '36edeedc6076d9af1656373a19214acd',
  '1752268353.474909',
  'D082XJJM4BA',
  'message',
  'UAGTKFR96GP',
  'pull finished on my side, no errors on the settings page',
  'd4da2ff7ceeb9d58c8e2721df65c2f52',
  '1752239442.264179',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2025-07-11 21:12:33+00',
  NULL,
  NULL,
  NULL,
  '9a62d757-c657-4c4d-810a-5555b63b896c',
  NULL,
  '{"blocks": [{"block_id": "gy7DR", "elements": [{"elements": [{"text": "pull finished on my side, no errors on the settings page", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UD74NLH6T40", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "John C. Morrow", "first_name": "John C. Morrow", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "John C. Morrow", "real_name": "John C. Morrow", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

-- GitHub: a review by michellejhansen on the Shopify models pull request, 2025-07-13
INSERT INTO github.github_reviews (id, pr_id, author_login, state, body, submitted_at, commit_id, seq) VALUES (
  'Quillfern Systems/tallowin-dbt#30#rev_1',
  'Quillfern Systems/tallowin-dbt#30',
  'michellejhansen',
  'COMMENTED',
  '@johnmorrow this is the check Corey wanted before he goes back to Flooret. Monthly net revenue from the order level table, January to June 2025: Jan $2,488,560, Feb $2,351,760, Mar $2,803,440, Apr $2,712,940, May $3,058,210, Jun $2,916,390. I put these next to the numbers Flooret''s finance lead mailed you on Thursday. Five of the six months are within 0.4% of theirs. April is not: their figure is $2,803,780, which is $90,840 higher than ours, a bit over 3%. I can''t find anything on our side that explains it. No missing days, and refunds match. As it stands April does not hold. These totals do not use the split of line items into cuts, planks and boards, so the open cleanup on that split does not move them.',
  '2025-07-13 16:04:12+00',
  NULL,
  4256
);

INSERT INTO github.github_timeline_events (id, pr_id, event, actor_login, created_at, data_json) VALUES (
  'Quillfern Systems/tallowin-dbt#30#ev_4',
  'Quillfern Systems/tallowin-dbt#30',
  'reviewed',
  'michellejhansen',
  '2025-07-13 16:04:12+00',
  '{"state": "COMMENTED"}'
);

-- GitHub: a review by anthonytran on John's merged pull request 576, where he is the requested reviewer, 2025-07-12
INSERT INTO github.github_reviews (id, pr_id, author_login, state, body, submitted_at, commit_id, seq) VALUES (
  'Quillfern Systems/Quillfern Systems#576#rev_2',
  'Quillfern Systems/Quillfern Systems#576',
  'anthonytran',
  'COMMENTED',
  '@johnmorrow had a look at the prod side like you asked. the env change here is fine. while i was in there i listed what is on each broker, and the six shopify topics i created on friday are on the staging broker, not prod. prod has none of them, so the pull you ran friday night did not fill anything behind those six, whatever the settings page said. orders, customers and consumer segments are not affected: those topics were on prod all along and their tables have rows from the earlier pulls. i don''t want to touch the prod broker before the release is out, so my plan is to create all six on wednesday 16 july and you trigger the pull again after that. if Christine can''t wait that long for the ones her release testing needs, she can tell me and i''ll do just those by hand.',
  '2025-07-12 10:36:14+00',
  NULL,
  4257
);

INSERT INTO github.github_timeline_events (id, pr_id, event, actor_login, created_at, data_json) VALUES (
  'Quillfern Systems/Quillfern Systems#576#ev_6',
  'Quillfern Systems/Quillfern Systems#576',
  'reviewed',
  'anthonytran',
  '2025-07-12 10:36:14+00',
  '{"state": "COMMENTED"}'
);

-- Slack group DM (C093G9R2VNV): Christine's reply of 2025-07-13 under Michelle's base parent of 2025-07-11 17:24
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '8c487e4fc0499d83e99c42dc5eb0feda',
  '1752409308.608219',
  'C093G9R2VNV',
  'message',
  'UIYNWXB6SJ9',
  '<@UAGTKFR96GP> thanks for the re-run this morning. Anthony put the topics my release testing needs on the prod broker by hand, so the trigger works there again. The re-run brought orders, customers and consumer segments through again, and locations, inventory items and draft orders have rows now. I checked each table. He is doing the rest of his six on Wednesday as planned.',
  'd395eb17a89b273a91576fa1d21cf3be',
  '1752254659.153839',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2025-07-13 12:21:48+00',
  NULL,
  NULL,
  NULL,
  '6f90a440-fea2-45aa-a740-e9ef04f5d581',
  NULL,
  '{"blocks": [{"block_id": "7W2AL", "elements": [{"elements": [{"type": "user", "user_id": "UAGTKFR96GP"}, {"text": " thanks for the re-run this morning. Anthony put the topics my release testing needs on the prod broker by hand, so the trigger works there again. The re-run brought orders, customers and consumer segments through again, and locations, inventory items and draft orders have rows now. I checked each table. He is doing the rest of his six on Wednesday as planned.", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "U8CZ7843WFX", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Christine W. Briggs", "first_name": "Christine W. Briggs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Christine W. Briggs", "real_name": "Christine W. Briggs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

-- the base parent gains the second reply
UPDATE slack.slack_messages SET reply_count = 2, reply_users_count = 2, latest_reply = '1752409308.608219', metadata_json = '{"blocks": [{"block_id": "JA61B", "elements": [{"elements": [{"type": "user", "user_id": "UAGTKFR96GP"}, {"text": " you mentioned pushing the latest tallowin ultimate to prod tomorrow in your update. will that be morning or afternoon? ", "type": "text"}, {"type": "user", "user_id": "UIYNWXB6SJ9"}, {"text": " it going to fix one last bug ticket. want to make sure we''re coordinated", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "is_locked": false, "replies": [{"ts": "1752254901.445079", "user": "UAGTKFR96GP"}, {"ts": "1752409308.608219", "user": "UIYNWXB6SJ9"}], "reply_users": ["UAGTKFR96GP", "UIYNWXB6SJ9"], "source_team": "TAA29N4F3", "subscribed": false, "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Michelle J. Hansen", "first_name": "Michelle J. Hansen", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Michelle J. Hansen", "real_name": "Michelle J. Hansen", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}' WHERE id = 'd395eb17a89b273a91576fa1d21cf3be';

-- Slack DM Corey and John (D08226JQE1L): the two base parents that carried the rule replies of the earlier revision go back to their base values
UPDATE slack.slack_messages SET reply_count = 1, reply_users_count = 1, latest_reply = '1745279668.022209', metadata_json = '{"blocks": [{"block_id": "0ylMF", "elements": [{"elements": [{"text": "Hi!\nHad time to play with the data modelling stuff yet?", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "is_locked": false, "last_read": "1745279668.022209", "replies": [{"ts": "1745279668.022209", "user": "UMQQFP6BKKN"}], "reply_users": ["UMQQFP6BKKN"], "source_team": "TAA29N4F3", "subscribed": true, "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "John C. Morrow", "first_name": "John C. Morrow", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "John C. Morrow", "real_name": "John C. Morrow", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}' WHERE id = 'cf8553a42823c5fc6fe181f51b2a0a4e';

UPDATE slack.slack_messages SET thread_ts_legacy = NULL, reply_count = 0, reply_users_count = 0, latest_reply = NULL, metadata_json = '{"blocks": [{"block_id": "l9aPr", "elements": [{"elements": [{"text": "Halfway there for prod", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "John C. Morrow", "first_name": "John C. Morrow", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "John C. Morrow", "real_name": "John C. Morrow", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}' WHERE id = '3b811a3156b8950afcf78bdb94c104e6';

-- Slack DM Michelle and John (D0825V3NMAR): Michelle passes on the check Corey does on money figures, 2025-04-02, the first reply under a base message
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '5b05c0e987598536fe49e50bab71226c',
  '1743629864.316529',
  'D0825V3NMAR',
  'message',
  'U8CZ7843WFX',
  'yes let''s. one thing to build toward while we do: the check Corey I. Combs always does on money figures before a client sees them. each period has to tie to the client''s own books to a quarter of one percent or closer, taken on the client''s number. anything further off he wants called out by period first',
  '58f369a5e0023b265398932dab5f866f',
  '1743530205.372929',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2025-04-02 21:37:44+00',
  NULL,
  NULL,
  NULL,
  'd3c8a973-11cf-4225-b0f2-f35cba82135f',
  NULL,
  '{"blocks": [{"block_id": "9WUnn", "elements": [{"elements": [{"text": "yes let''s. one thing to build toward while we do: the check Corey I. Combs always does on money figures before a client sees them. each period has to tie to the client''s own books to a quarter of one percent or closer, taken on the client''s number. anything further off he wants called out by period first", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UAGTKFR96GP", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Michelle J. Hansen", "first_name": "Michelle J. Hansen", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Michelle J. Hansen", "real_name": "Michelle J. Hansen", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

UPDATE slack.slack_messages SET thread_ts_legacy = '1743530205.372929', reply_count = 1, reply_users_count = 1, latest_reply = '1743629864.316529', metadata_json = '{"blocks": [{"block_id": "k9VJb", "elements": [{"elements": [{"text": "Hi\nDo you want to go through the models we both have so far so we can align them as much as possible?", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "is_locked": false, "replies": [{"ts": "1743629864.316529", "user": "U8CZ7843WFX"}], "reply_users": ["U8CZ7843WFX"], "source_team": "TAA29N4F3", "subscribed": false, "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "John C. Morrow", "first_name": "John C. Morrow", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "John C. Morrow", "real_name": "John C. Morrow", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}' WHERE id = '58f369a5e0023b265398932dab5f866f';

-- Slack DM Michelle and John (D0825V3NMAR): Michelle passes on when Corey calls a source live, 2025-04-22, the first reply under a base message
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  'd45bdfdb1a0f9bd0738506332687e85d',
  '1745323466.905439',
  'D0825V3NMAR',
  'message',
  'U8CZ7843WFX',
  'they''ll fill in once the load lands. separate point for when it does: before Corey I. Combs will call a source live for a client he wants to see data arrive on two different days. a single good run isn''t enough for him, and he counts it feed by feed, so one feed that''s only been filled once isn''t live just because the others are',
  'ca7768a899c0668b997483bd6c2b4dcc',
  '1745298917.611579',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2025-04-22 12:04:26+00',
  NULL,
  NULL,
  NULL,
  '1f6ede36-f57d-4d1b-82e7-d0be32fc2098',
  NULL,
  '{"blocks": [{"block_id": "rR8KE", "elements": [{"elements": [{"text": "they''ll fill in once the load lands. separate point for when it does: before Corey I. Combs will call a source live for a client he wants to see data arrive on two different days. a single good run isn''t enough for him, and he counts it feed by feed, so one feed that''s only been filled once isn''t live just because the others are", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UAGTKFR96GP", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Michelle J. Hansen", "first_name": "Michelle J. Hansen", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Michelle J. Hansen", "real_name": "Michelle J. Hansen", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

UPDATE slack.slack_messages SET thread_ts_legacy = '1745298917.611579', reply_count = 1, reply_users_count = 1, latest_reply = '1745323466.905439', metadata_json = '{"blocks": [{"block_id": "dx7/t", "elements": [{"elements": [{"text": "all seem to have no data as well", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "is_locked": false, "replies": [{"ts": "1745323466.905439", "user": "U8CZ7843WFX"}], "reply_users": ["U8CZ7843WFX"], "source_team": "TAA29N4F3", "subscribed": false, "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "John C. Morrow", "first_name": "John C. Morrow", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "John C. Morrow", "real_name": "John C. Morrow", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}' WHERE id = 'ca7768a899c0668b997483bd6c2b4dcc';

-- Gmail, John's mailbox: Flooret's own monthly figures (2025-07-10) and the final April figure (2025-07-14)
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id) VALUES (
  'john.morrow@quillfern.com/1837278262411950873',
  'john.morrow@quillfern.com',
  'Hi John, Final April is in. The figure I sent on Thursday counted 30 April twice, because that day w',
  NULL
);

INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json) VALUES (
  'john.morrow@quillfern.com/<CAKr7d2Wq0n5tJ8mXb3yHc6LpVfA1uZs9eGoT4iRw@mail.gmail.com>',
  'john.morrow@quillfern.com/1837278262411950873',
  'john.morrow@quillfern.com',
  '["INBOX", "CATEGORY_PERSONAL"]',
  NULL,
  'Hi John, Corey said you are the one lining our numbers up against yours, so here are our monthly web',
  NULL,
  1752164861000,
  '2025-07-10 16:27:41+00',
  3180,
  'Monthly web store net sales, January to June 2025',
  'renee.albrecht@gmail.com',
  'Renee K. Albrecht',
  '[{"email": "john.morrow@quillfern.com"}]',
  '[]',
  '[]',
  '[]',
  'Hi John,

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
Finance Lead, Flooret',
  '',
  '[{"name": "X-GM-THRID", "value": "1837278262411950873"}, {"name": "Delivered-To", "value": "john.morrow@quillfern.com"}, {"name": "MIME-Version", "value": "1.0"}, {"name": "Date", "value": "Thu, 10 Jul 2025 12:27:41 -0400"}, {"name": "Message-ID", "value": "<CAKr7d2Wq0n5tJ8mXb3yHc6LpVfA1uZs9eGoT4iRw@mail.gmail.com>"}, {"name": "Subject", "value": "Monthly web store net sales, January to June 2025"}, {"name": "From", "value": "Renee K. Albrecht <renee.albrecht@gmail.com>"}, {"name": "To", "value": "john.morrow@quillfern.com"}, {"name": "Content-Type", "value": "text/plain; charset=\"UTF-8\""}]',
  NULL,
  '',
  '',
  '5093316284471902615 Thu Jul 10 16:27:41 +0000 2025',
  '2025-07-10T12:27:41-04:00',
  '[]'
);

INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json) VALUES (
  'john.morrow@quillfern.com/<CAKr7d2XbE4h9sPq2Lw7nYc0MtJf5aUd8vRk3oGz@mail.gmail.com>',
  'john.morrow@quillfern.com/1837278262411950873',
  'john.morrow@quillfern.com',
  '["INBOX", "CATEGORY_PERSONAL"]',
  NULL,
  'Hi John, Final April is in. The figure I sent on Thursday counted 30 April twice, because that day w',
  NULL,
  1752497169000,
  '2025-07-14 12:46:09+00',
  3597,
  'Re: Monthly web store net sales, January to June 2025',
  'renee.albrecht@gmail.com',
  'Renee K. Albrecht',
  '[{"email": "john.morrow@quillfern.com"}]',
  '[]',
  '[]',
  '[]',
  'Hi John,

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
> Finance Lead, Flooret',
  '',
  '[{"name": "X-GM-THRID", "value": "1837278262411950873"}, {"name": "Delivered-To", "value": "john.morrow@quillfern.com"}, {"name": "MIME-Version", "value": "1.0"}, {"name": "Date", "value": "Mon, 14 Jul 2025 08:46:09 -0400"}, {"name": "References", "value": "<CAKr7d2Wq0n5tJ8mXb3yHc6LpVfA1uZs9eGoT4iRw@mail.gmail.com>"}, {"name": "In-Reply-To", "value": "<CAKr7d2Wq0n5tJ8mXb3yHc6LpVfA1uZs9eGoT4iRw@mail.gmail.com>"}, {"name": "Message-ID", "value": "<CAKr7d2XbE4h9sPq2Lw7nYc0MtJf5aUd8vRk3oGz@mail.gmail.com>"}, {"name": "Subject", "value": "Re: Monthly web store net sales, January to June 2025"}, {"name": "From", "value": "Renee K. Albrecht <renee.albrecht@gmail.com>"}, {"name": "To", "value": "john.morrow@quillfern.com"}, {"name": "Content-Type", "value": "text/plain; charset=\"UTF-8\""}]',
  NULL,
  '<CAKr7d2Wq0n5tJ8mXb3yHc6LpVfA1uZs9eGoT4iRw@mail.gmail.com>',
  '<CAKr7d2Wq0n5tJ8mXb3yHc6LpVfA1uZs9eGoT4iRw@mail.gmail.com>',
  '7718240936152084493 Mon Jul 14 12:46:09 +0000 2025',
  '2025-07-14T08:46:09-04:00',
  '[]'
);

COMMIT;
