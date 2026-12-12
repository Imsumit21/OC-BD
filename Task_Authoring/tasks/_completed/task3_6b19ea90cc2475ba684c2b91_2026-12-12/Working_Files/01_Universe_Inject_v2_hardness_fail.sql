BEGIN;

DELETE FROM github.github_timeline_events WHERE id IN ('Quillfern Systems/tallowin-dbt#30#ev_4', 'Quillfern Systems/Quillfern Systems#587#ev_17');
DELETE FROM github.github_reviews WHERE id IN ('Quillfern Systems/tallowin-dbt#30#rev_1', 'Quillfern Systems/Quillfern Systems#587#rev_5');
DELETE FROM slack.slack_messages WHERE id IN ('4bab9f994754a0b22248038aa70106a6', 'a66db996692726ead4b431f9a6a8eea9', 'd4da2ff7ceeb9d58c8e2721df65c2f52', '1eabb49b670a53cb01e8b63622ea68ac', '8eb59efb5dbc7cb814cd3a2a76ba4c58', '3b36ada56eb1f50f788f5d38a93a8288', 'e3720590004c9412519b525902245822', '36edeedc6076d9af1656373a19214acd', 'f406843b0a2532d4c5434e3d7deb545b', '7a5c9368cda082f9b373dc9cae4267d4', 'dfffe4004641c43681fef6deaa18f188');

-- Slack DM Corey to John (D08226JQE1L): the bar for the sales question, 2025-07-11
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  'a66db996692726ead4b431f9a6a8eea9',
  '1752248898.731649',
  'D08226JQE1L',
  'message',
  'UMQQFP6BKKN',
  'on the flooret sales question, i''m not saying yes on that one until somebody has put our monthly numbers next to their own and they hold. monthly totals is all i''d promise for now. if nobody has done it by the time i go back to them it''s a not yet. whoever checks it, i want to hear what was compared and how close it came',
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
  '{"blocks": [{"block_id": "jwVC4", "elements": [{"elements": [{"text": "on the flooret sales question, i''m not saying yes on that one until somebody has put our monthly numbers next to their own and they hold. monthly totals is all i''d promise for now. if nobody has done it by the time i go back to them it''s a not yet. whoever checks it, i want to hear what was compared and how close it came", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

-- Slack DM Corey to John (D08226JQE1L): the ask, 2025-07-14
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '4bab9f994754a0b22248038aa70106a6',
  '1752499886.480319',
  'D08226JQE1L',
  'message',
  'UMQQFP6BKKN',
  'need your read before i go back to Flooret on what they can ask today. just the two shopify ones on ENG-4292 (inventory from order and draft order data, and online sales) plus whether the data refreshes weekly. skip the cost question, that one runs on quickbooks and Christine W. Briggs has it.
for each one give me yes or not yet in production today, and why. inventory needs stock on hand by location plus open draft orders. if a piece is missing it''s a not yet, and tell me which piece.
sales, same bar as i set on friday.
also put a note on your ENG-4299 PR saying which shopify feeds made it to prod and which didn''t, so it''s written down somewhere other than slack.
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
  '{"blocks": [{"block_id": "tVu6f", "elements": [{"elements": [{"text": "need your read before i go back to Flooret on what they can ask today. just the two shopify ones on ENG-4292 (inventory from order and draft order data, and online sales) plus whether the data refreshes weekly. skip the cost question, that one runs on quickbooks and Christine W. Briggs has it.\nfor each one give me yes or not yet in production today, and why. inventory needs stock on hand by location plus open draft orders. if a piece is missing it''s a not yet, and tell me which piece.\nsales, same bar as i set on friday.\nalso put a note on your ENG-4299 PR saying which shopify feeds made it to prod and which didn''t, so it''s written down somewhere other than slack.\nlast thing, Michelle J. Hansen owns the fivetran account and the plan decision. if their rep chases you, point them to her", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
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
  'nice, thanks for sorting that. was about to go dig through the consumer logs. my monitoring PR should catch this kind of thing, will put you on it as reviewer once it''s up',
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
  '{"blocks": [{"block_id": "eVTlE", "elements": [{"elements": [{"text": "nice, thanks for sorting that. was about to go dig through the consumer logs. my monitoring PR should catch this kind of thing, will put you on it as reviewer once it''s up", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UD74NLH6T40", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "John C. Morrow", "first_name": "John C. Morrow", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "John C. Morrow", "real_name": "John C. Morrow", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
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
  '@johnmorrow this is the check Corey wanted before he goes back to Flooret. I compared monthly net revenue from the order level table against the monthly totals Flooret''s finance lead exported from their Shopify admin, January to June 2025. Every month is within 0.4%. June is $2,914,380 on our side against $2,921,650 on theirs, 0.25% apart. These totals do not use the split of line items into cuts, planks and boards, so the open cleanup on that split does not move them.',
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

-- GitHub: a review by anthonytran on John's open consumer monitoring pull request, 2025-07-14
INSERT INTO github.github_reviews (id, pr_id, author_login, state, body, submitted_at, commit_id, seq) VALUES (
  'Quillfern Systems/Quillfern Systems#587#rev_5',
  'Quillfern Systems/Quillfern Systems#587',
  'anthonytran',
  'COMMENTED',
  '@johnmorrow going through the topic group changes here made me list what is actually on each broker. the six shopify topics i created on friday are on the staging broker, not prod. prod has none of them, so nothing behind those six has landed there and the pull you ran friday night won''t have filled them. the pulls that were already running on prod are not affected: orders, products and customers. i don''t want to touch the prod broker before the release is out, so i''ll create them on wednesday 16 july and you''ll need to trigger the pull again after that.',
  '2025-07-14 13:22:47+00',
  NULL,
  4257
);

INSERT INTO github.github_timeline_events (id, pr_id, event, actor_login, created_at, data_json) VALUES (
  'Quillfern Systems/Quillfern Systems#587#ev_17',
  'Quillfern Systems/Quillfern Systems#587',
  'reviewed',
  'anthonytran',
  '2025-07-14 13:22:47+00',
  '{"state": "COMMENTED"}'
);

COMMIT;
