
BEGIN;

-- Slack: ten messages in existing channels and threads. Each reply is followed by its parent's counters.

-- Corey, #bot__new_user_sign_ups_demand, reply in the 2021-04-02 sign-up thread: a card on file is what counts as qualified
DELETE FROM slack.slack_messages WHERE id = 'f8fe40d516046b5f90a40554bc881240';
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json)
VALUES ('f8fe40d516046b5f90a40554bc881240', '1617383948.004000', 'C01BN90FKDZ', 'message', 'UMQQFP6BKKN', 'and fyi that''s the bar for the kpi - card on file = qualified. a sign up with no card doesn''t count', '907c96d740da2dfc45ae09b436102ae6', '1617355841.001000', 0, 0, NULL, FALSE, NULL, '[]', '[]', '[]', NULL, '2021-04-02 17:19:08+00', NULL, NULL, NULL, '53ec09e6-06ef-4fb0-884c-71e34ea3647b', NULL, '{"blocks": [{"block_id": "WH4PM", "elements": [{"elements": [{"text": "and fyi that''s the bar for the kpi - card on file = qualified. a sign up with no card doesn''t count", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "U3LZN7EJHJ9", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}');
UPDATE slack.slack_messages SET reply_count = 10, reply_users_count = 3, latest_reply = '1617383948.004000' WHERE id = '907c96d740da2dfc45ae09b436102ae6';

-- Corey, #bot__gig_created, reply under project [218]: account [1605] and its two projects are not counted
DELETE FROM slack.slack_messages WHERE id = '1f3c7d6a8d850f4ea2f555d383879453';
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json)
VALUES ('1f3c7d6a8d850f4ea2f555d383879453', '1617635832.000300', 'C0150B9TH2S', 'message', 'UMQQFP6BKKN', 'so not counting him as a sign up, or these two as requests. will let him down easy by email', '1a488550dab31e92dfdcd34018111cf2', '1617583998.008700', 0, 0, NULL, FALSE, NULL, '[]', '[]', '[]', NULL, '2021-04-05 15:17:12+00', NULL, NULL, NULL, '126ad55d-ce96-47f5-b8b4-c839bcfea064', NULL, '{"blocks": [{"block_id": "vbt", "elements": [{"elements": [{"text": "so not counting him as a sign up, or these two as requests. will let him down easy by email", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "U3LZN7EJHJ9", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}');
UPDATE slack.slack_messages SET reply_count = 3, reply_users_count = 2, latest_reply = '1617635832.000300' WHERE id = '1a488550dab31e92dfdcd34018111cf2';

-- Corey, #bot__demand_user_info, reply under the [1607] card event: it does not count
DELETE FROM slack.slack_messages WHERE id = '272f50b0dca0a5fd7ebcf3ba33610364';
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json)
VALUES ('272f50b0dca0a5fd7ebcf3ba33610364', '1617657100.004400', 'C01SPNG0FUN', 'message', 'UMQQFP6BKKN', 'to answer the question <@ULGEZCP2MBQ> - no. card or no card, that one doesn''t count :joy:', 'ff63b564c7c1d7ead1609294db9db233', '1617651790.000300', 0, 0, NULL, FALSE, NULL, '[]', '[]', '[]', NULL, '2021-04-05 21:11:40+00', NULL, NULL, NULL, '61642cbf-cff2-44bf-9ecd-c4d08982e257', NULL, '{"blocks": [{"block_id": "ZyI", "elements": [{"elements": [{"text": "to answer the question ", "type": "text"}, {"type": "user", "user_id": "ULGEZCP2MBQ"}, {"text": " - no. card or no card, that one doesn''t count ", "type": "text"}, {"name": "joy", "type": "emoji", "unicode": "1f602"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "U3LZN7EJHJ9", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}');
UPDATE slack.slack_messages SET reply_count = 11, reply_users_count = 3, latest_reply = '1617657100.004400' WHERE id = 'ff63b564c7c1d7ead1609294db9db233';

-- Corey, #bot__demand_user_info, reply in the [1614] thread: the first checkout request that counts
DELETE FROM slack.slack_messages WHERE id = 'c48eabe1fe75f554ebf5f0b08c5e8e71';
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json)
VALUES ('c48eabe1fe75f554ebf5f0b08c5e8e71', '1617989343.005600', 'C01SPNG0FUN', 'message', 'UMQQFP6BKKN', 'also fwiw this is the first one off the checkout page that we can actually count. 1 down, 3 to go by monday', 'ba520a6c129e54fcdb8b4bd7cf64ba33', '1617917014.000900', 0, 0, NULL, FALSE, NULL, '[]', '[]', '[]', NULL, '2021-04-09 17:29:03+00', NULL, NULL, NULL, '499ad4c4-c9f1-43a7-becd-814f41e23fca', NULL, '{"blocks": [{"block_id": "CyPg", "elements": [{"elements": [{"text": "also fwiw this is the first one off the checkout page that we can actually count. 1 down, 3 to go by monday", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UMQQFP6BKKN", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}');
UPDATE slack.slack_messages SET reply_count = 29, reply_users_count = 4, latest_reply = '1617989343.005600' WHERE id = 'ba520a6c129e54fcdb8b4bd7cf64ba33';

-- Corey, #demand_growth, reply in Anthony's 2021-04-07 thread: what a supply sign-up is for the KPI
DELETE FROM slack.slack_messages WHERE id = '992ad435b49ece81494c1dbd8cb3e03a';
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json)
VALUES ('992ad435b49ece81494c1dbd8cb3e03a', '1617925277.024100', 'CBEDADUMT', 'message', 'UMQQFP6BKKN', '<@U7DLO2Z0RZ5> listened to all of them - not questioning you :joy: one thing so we''re all counting the same way for the kpi: a sign up = the plumber filled out the form himself, the license # checks out on the state lookup (master, or journeyman now) and he''s in austin. one per plumber. this is not the march interview kpi - a good call on its own doesn''t count', '9782c1c8b7ace11b4402201a1275f4bf', '1617830798.003000', 0, 0, NULL, FALSE, NULL, '[]', '[]', '[]', NULL, '2021-04-08 23:41:17+00', NULL, NULL, NULL, '91C1659A-C229-4B20-A107-CE7961A9E0EB', NULL, '{"blocks": [{"block_id": "MJG", "elements": [{"elements": [{"type": "user", "user_id": "U7DLO2Z0RZ5"}, {"text": " listened to all of them - not questioning you ", "type": "text"}, {"name": "joy", "type": "emoji", "unicode": "1f602"}, {"text": " one thing so we''re all counting the same way for the kpi: a sign up = the plumber filled out the form himself, the license # checks out on the state lookup (master, or journeyman now) and he''s in austin. one per plumber. this is not the march interview kpi - a good call on its own doesn''t count", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "U7DLO2Z0RZ5", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}');
UPDATE slack.slack_messages SET reply_count = 29, reply_users_count = 4, latest_reply = '1617925277.024100' WHERE id = '9782c1c8b7ace11b4402201a1275f4bf';

-- Corey, #general, reply under his 2021-04-12 restatement of the supply KPI: it runs through 2021-04-16
DELETE FROM slack.slack_messages WHERE id = '840b1b251d420825d103715c7caa3707';
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json)
VALUES ('840b1b251d420825d103715c7caa3707', '1618255562.003900', 'CAAJB5WSW', 'message', 'UMQQFP6BKKN', 'this one runs through friday 4/16 fyi', '9fc68f87bf935203f64c7392bfbcfd44', '1618255477.003700', 0, 0, NULL, FALSE, NULL, '[]', '[]', '[]', NULL, '2021-04-12 19:26:02+00', NULL, NULL, NULL, 'bf741624-6263-4069-b3ea-a9a88fa93af9', NULL, '{"blocks": [{"block_id": "zzJv6", "elements": [{"elements": [{"text": "this one runs through friday 4/16 fyi", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UMQQFP6BKKN", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}');
UPDATE slack.slack_messages SET reply_count = 1, reply_users_count = 1, latest_reply = '1618255562.003900', thread_ts_legacy = '1618255477.003700' WHERE id = '9fc68f87bf935203f64c7392bfbcfd44';

-- Amanda, #qa, after her base 'hubspot support fixed': she ran a test submission under her own name
DELETE FROM slack.slack_messages WHERE id = '62e5919329cb95e47aeaae46cec78ae7';
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json)
VALUES ('62e5919329cb95e47aeaae46cec78ae7', '1618333466.001800', 'C018HBKH04S', 'message', 'ULGEZCP2MBQ', 'ran a test submission under my name to be sure , it went through. pls ignore that one', NULL, NULL, 0, 0, NULL, FALSE, NULL, '[]', '[]', '[]', NULL, '2021-04-13 17:04:26+00', NULL, NULL, NULL, '3bc866f4-2c27-4e85-9eae-39fe98c3a712', NULL, '{"blocks": [{"block_id": "oXpF", "elements": [{"elements": [{"text": "ran a test submission under my name to be sure , it went through. pls ignore that one", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Amanda N. Frazier", "first_name": "Amanda N. Frazier", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Amanda N. Frazier", "real_name": "Amanda N. Frazier", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}');

-- Corey, #demand_growth, top-level on 2021-04-16: the raw form count
DELETE FROM slack.slack_messages WHERE id = 'cb80dcef81898b157e81519398f6fef0';
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json)
VALUES ('cb80dcef81898b157e81519398f6fef0', '1618588360.056800', 'CBEDADUMT', 'message', 'UMQQFP6BKKN', '<@U7DLO2Z0RZ5> <@UDMQBDEV1EW> <@UFFHG1MGS6T> - 13 on the plumber form now!!! double digits :fire:', NULL, NULL, 0, 0, NULL, FALSE, NULL, '[]', '[]', '[]', NULL, '2021-04-16 15:52:40+00', NULL, NULL, NULL, '41BA76C7-2563-4DD2-9D48-E3EFD5ECB6BF', NULL, '{"blocks": [{"block_id": "yF47h", "elements": [{"elements": [{"type": "user", "user_id": "U7DLO2Z0RZ5"}, {"text": " ", "type": "text"}, {"type": "user", "user_id": "UDMQBDEV1EW"}, {"text": " ", "type": "text"}, {"type": "user", "user_id": "UFFHG1MGS6T"}, {"text": " - 13 on the plumber form now!!! double digits ", "type": "text"}, {"name": "fire", "type": "emoji", "unicode": "1f525"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}');

-- Anthony, DM to David, 2021-04-16: one licence number is not on the state lookup
DELETE FROM slack.slack_messages WHERE id = 'd72b89725aa35b05ff879ba93ae0c071';
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json)
VALUES ('d72b89725aa35b05ff879ba93ae0c071', '1618604133.031900', 'D01BX5A86N8', 'message', 'U7DLO2Z0RZ5', 'ran the austin plumbers from the form through the tsbpe lookup this afternoon. everybody checks out except Isaac Voss from yesterday, nothing comes up under his number. called him and he''s still an apprentice, sits for the journeyman exam in june. good guy, just not licensed yet', NULL, NULL, 0, 0, NULL, FALSE, NULL, '[]', '[]', '[]', NULL, '2021-04-16 20:15:33+00', NULL, NULL, NULL, '65DD5454-4B71-4129-9D43-8E5C57194DF7', NULL, '{"blocks": [{"block_id": "rgLrM", "elements": [{"elements": [{"text": "ran the austin plumbers from the form through the tsbpe lookup this afternoon. everybody checks out except Isaac Voss from yesterday, nothing comes up under his number. called him and he''s still an apprentice, sits for the journeyman exam in june. good guy, just not licensed yet", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Anthony U. Stephens", "first_name": "Anthony U. Stephens", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Anthony U. Stephens", "real_name": "Anthony U. Stephens", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}');

-- Corey, #strategy-archived, top-level on 2021-04-08: two Austin restaurant owners answered the B2B questions
DELETE FROM slack.slack_messages WHERE id = '83ce5a06e8fada213bb27e9b4b3a44c0';
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json)
VALUES ('83ce5a06e8fada213bb27e9b4b3a44c0', '1617914839.011400', 'G0177R7238W', 'message', 'UMQQFP6BKKN', '<@ULGEZCP2MBQ> - add 2 to the b2b count from down here. sat down with two restaurant owners on south congress at lunch and both went through all the questions (last plumbing emergency, who they called, what it cost them)', NULL, NULL, 0, 0, NULL, FALSE, NULL, '[]', '[]', '[]', NULL, '2021-04-08 20:47:19+00', NULL, NULL, NULL, 'E2D5B894-EE93-4765-A248-3FA04CEE57BD', NULL, '{"blocks": [{"block_id": "vhYq", "elements": [{"elements": [{"type": "user", "user_id": "ULGEZCP2MBQ"}, {"text": " - add 2 to the b2b count from down here. sat down with two restaurant owners on south congress at lunch and both went through all the questions (last plumbing emergency, who they called, what it cost them)", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}');


-- Gmail: fourteen HubSpot notifications for the contractor sign-up form, in Corey's mailbox with David on `to`.

-- Austin master plumber, 2021-04-02
DELETE FROM gmail.gmail_messages WHERE id = 'corey.combs2@gmail.com/<1617399735849.bf4b73f4-b7b9-4f95-b514-933f4852c390@notifybf1.hubspot.com>';
DELETE FROM gmail.gmail_threads WHERE id = 'corey.combs2@gmail.com/1695966547044443171';
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id)
VALUES ('corey.combs2@gmail.com/1695966547044443171', 'corey.combs2@gmail.com', 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json)
VALUES ('corey.combs2@gmail.com/<1617399735849.bf4b73f4-b7b9-4f95-b514-933f4852c390@notifybf1.hubspot.com>', 'corey.combs2@gmail.com/1695966547044443171', 'corey.combs2@gmail.com', '["Label_b19fb8d1b3", "CATEGORY_UPDATES"]', NULL, 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL, 1617399736000, '2021-04-02 21:42:16+00', 10439, 'New submission on HubSpot Form "Contractor Sign-up Form"', 'notifications@thomasford.com', 'Thomas-Ford', '[{"email": "corey.combs2@gmail.com"}, {"email": "david.a.black@quillfern.com"}, {"email": "anthony.stephens@quillfern.com"}]', '[]', '[]', '[{"email": "noreply@valdezyork.com", "name": "Valdez-York"}]', 'New submission on HubSpot Form "Contractor Sign-up Form"

New submission on HubSpot Form "Contractor Sign-up Form"
Page submitted on: <a href="https://www.quillfern.com/contractor-sign-up" target="_blank" style="text-decoration: none; color: #00a4bd;">Contractor sign up</a>First name:
Curtis
Last name:
Beaumont
Company name:
Beaumont Plumbing
Phone number:
512-436-0187
Email:
curtis@beaumontplumbingatx.com
Trade:
Plumbing
License type:
Master
License number:
M-38214
City:
Austin
Zip code:
78745
Years in business:
11
Do you carry general liability insurance?:
Yes
How did you hear about us?:
Megan called me
CONTACT
Curtis L. Beaumont', '', '[{"name": "X-GM-THRID", "value": "1695966547044443171"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Reply-To", "value": "Valdez-York <noreply@valdezyork.com>"}, {"name": "Date", "value": "Fri, 2 Apr 2021 17:42:16 -0400"}, {"name": "From", "value": "Thomas-Ford <notifications@thomasford.com>"}, {"name": "To", "value": "corey.combs2@gmail.com, david.a.black@quillfern.com, anthony.stephens@quillfern.com"}, {"name": "Message-ID", "value": "<1617399735849.bf4b73f4-b7b9-4f95-b514-933f4852c390@notifybf1.hubspot.com>"}, {"name": "Subject", "value": "New submission on HubSpot Form \"Contractor Sign-up Form\""}, {"name": "MIME-Version", "value": "1.0"}]', '{}', '', '', '1695966547044443171@xxx Fri Apr 02 21:42:17 +0000 2021', '2021-04-02T17:42:16-04:00', '[]');

-- Austin master plumber, 2021-04-05
DELETE FROM gmail.gmail_messages WHERE id = 'corey.combs2@gmail.com/<1617661068936.88597982-c233-4440-8cff-a56e5896e732@notifybf1.hubspot.com>';
DELETE FROM gmail.gmail_threads WHERE id = 'corey.combs2@gmail.com/1696240574556232686';
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id)
VALUES ('corey.combs2@gmail.com/1696240574556232686', 'corey.combs2@gmail.com', 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json)
VALUES ('corey.combs2@gmail.com/<1617661068936.88597982-c233-4440-8cff-a56e5896e732@notifybf1.hubspot.com>', 'corey.combs2@gmail.com/1696240574556232686', 'corey.combs2@gmail.com', '["Label_b19fb8d1b3", "CATEGORY_UPDATES"]', NULL, 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL, 1617661069000, '2021-04-05 22:17:49+00', 10459, 'New submission on HubSpot Form "Contractor Sign-up Form"', 'notifications@thomasford.com', 'Thomas-Ford', '[{"email": "corey.combs2@gmail.com"}, {"email": "david.a.black@quillfern.com"}, {"email": "anthony.stephens@quillfern.com"}]', '[]', '[]', '[{"email": "noreply@valdezyork.com", "name": "Valdez-York"}]', 'New submission on HubSpot Form "Contractor Sign-up Form"

New submission on HubSpot Form "Contractor Sign-up Form"
Page submitted on: <a href="https://www.quillfern.com/contractor-sign-up" target="_blank" style="text-decoration: none; color: #00a4bd;">Contractor sign up</a>First name:
Rosa
Last name:
Quintanilla
Company name:
Quintanilla Plumbing Co
Phone number:
512-908-2264
Email:
rosa.quintanilla.plumbing@gmail.com
Trade:
Plumbing
License type:
Master
License number:
M-41907
City:
Austin
Zip code:
78702
Years in business:
6
Do you carry general liability insurance?:
Yes
How did you hear about us?:
Phone call from Anthony
CONTACT
Rosa E. Quintanilla', '', '[{"name": "X-GM-THRID", "value": "1696240574556232686"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Reply-To", "value": "Valdez-York <noreply@valdezyork.com>"}, {"name": "Date", "value": "Mon, 5 Apr 2021 18:17:49 -0400"}, {"name": "From", "value": "Thomas-Ford <notifications@thomasford.com>"}, {"name": "To", "value": "corey.combs2@gmail.com, david.a.black@quillfern.com, anthony.stephens@quillfern.com"}, {"name": "Message-ID", "value": "<1617661068936.88597982-c233-4440-8cff-a56e5896e732@notifybf1.hubspot.com>"}, {"name": "Subject", "value": "New submission on HubSpot Form \"Contractor Sign-up Form\""}, {"name": "MIME-Version", "value": "1.0"}]', '{}', '', '', '1696240574556232686@xxx Mon Apr 05 22:17:50 +0000 2021', '2021-04-05T18:17:49-04:00', '[]');

-- Austin master plumber, 2021-04-06
DELETE FROM gmail.gmail_messages WHERE id = 'corey.combs2@gmail.com/<1617735930857.e3e03d95-511d-4ced-b1a9-ec4d26460f8a@notifybf1.hubspot.com>';
DELETE FROM gmail.gmail_threads WHERE id = 'corey.combs2@gmail.com/1696319073052644405';
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id)
VALUES ('corey.combs2@gmail.com/1696319073052644405', 'corey.combs2@gmail.com', 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json)
VALUES ('corey.combs2@gmail.com/<1617735930857.e3e03d95-511d-4ced-b1a9-ec4d26460f8a@notifybf1.hubspot.com>', 'corey.combs2@gmail.com/1696319073052644405', 'corey.combs2@gmail.com', '["Label_b19fb8d1b3", "CATEGORY_UPDATES"]', NULL, 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL, 1617735931000, '2021-04-06 19:05:31+00', 10464, 'New submission on HubSpot Form "Contractor Sign-up Form"', 'notifications@thomasford.com', 'Thomas-Ford', '[{"email": "corey.combs2@gmail.com"}, {"email": "david.a.black@quillfern.com"}, {"email": "anthony.stephens@quillfern.com"}]', '[]', '[]', '[{"email": "noreply@valdezyork.com", "name": "Valdez-York"}]', 'New submission on HubSpot Form "Contractor Sign-up Form"

New submission on HubSpot Form "Contractor Sign-up Form"
Page submitted on: <a href="https://www.quillfern.com/contractor-sign-up" target="_blank" style="text-decoration: none; color: #00a4bd;">Contractor sign up</a>First name:
Dwight
Last name:
Lindqvist
Company name:
Lindqvist & Sons Plumbing
Phone number:
512-271-6630
Email:
office@lindqvistplumbing.com
Trade:
Plumbing
License type:
Master
License number:
M-36650
City:
Austin
Zip code:
78758
Years in business:
23
Do you carry general liability insurance?:
Yes
How did you hear about us?:
Your guy Anthony called the shop
CONTACT
Dwight P. Lindqvist', '', '[{"name": "X-GM-THRID", "value": "1696319073052644405"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Reply-To", "value": "Valdez-York <noreply@valdezyork.com>"}, {"name": "Date", "value": "Tue, 6 Apr 2021 15:05:31 -0400"}, {"name": "From", "value": "Thomas-Ford <notifications@thomasford.com>"}, {"name": "To", "value": "corey.combs2@gmail.com, david.a.black@quillfern.com, anthony.stephens@quillfern.com"}, {"name": "Message-ID", "value": "<1617735930857.e3e03d95-511d-4ced-b1a9-ec4d26460f8a@notifybf1.hubspot.com>"}, {"name": "Subject", "value": "New submission on HubSpot Form \"Contractor Sign-up Form\""}, {"name": "MIME-Version", "value": "1.0"}]', '{}', '', '', '1696319073052644405@xxx Tue Apr 06 19:05:32 +0000 2021', '2021-04-06T15:05:31-04:00', '[]');

-- Austin journeyman, 2021-04-07, after the form began taking journeymen
DELETE FROM gmail.gmail_messages WHERE id = 'corey.combs2@gmail.com/<1617828486869.fadc7a8b-bc3d-40ee-b555-1e8674f752c0@notifybf1.hubspot.com>';
DELETE FROM gmail.gmail_threads WHERE id = 'corey.combs2@gmail.com/1696416125052567976';
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id)
VALUES ('corey.combs2@gmail.com/1696416125052567976', 'corey.combs2@gmail.com', 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json)
VALUES ('corey.combs2@gmail.com/<1617828486869.fadc7a8b-bc3d-40ee-b555-1e8674f752c0@notifybf1.hubspot.com>', 'corey.combs2@gmail.com/1696416125052567976', 'corey.combs2@gmail.com', '["Label_b19fb8d1b3", "CATEGORY_UPDATES"]', NULL, 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL, 1617828487000, '2021-04-07 20:48:07+00', 10485, 'New submission on HubSpot Form "Contractor Sign-up Form"', 'notifications@thomasford.com', 'Thomas-Ford', '[{"email": "corey.combs2@gmail.com"}, {"email": "david.a.black@quillfern.com"}, {"email": "anthony.stephens@quillfern.com"}]', '[]', '[]', '[{"email": "noreply@valdezyork.com", "name": "Valdez-York"}]', 'New submission on HubSpot Form "Contractor Sign-up Form"

New submission on HubSpot Form "Contractor Sign-up Form"
Page submitted on: <a href="https://www.quillfern.com/findwork-plumbing" target="_blank" style="text-decoration: none; color: #00a4bd;">Emergency repair and maintenance projects, sent to your phone.</a>First name:
Darnell
Last name:
Whitfield
Company name:
Self employed
Phone number:
737-204-9915
Email:
dwhitfield.plumb@gmail.com
Trade:
Plumbing
License type:
Journeyman
License number:
J-52871
City:
Austin
Zip code:
78723
Years in business:
4
Do you carry general liability insurance?:
Yes
How did you hear about us?:
Facebook group post
CONTACT
Darnell J. Whitfield', '', '[{"name": "X-GM-THRID", "value": "1696416125052567976"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Reply-To", "value": "Valdez-York <noreply@valdezyork.com>"}, {"name": "Date", "value": "Wed, 7 Apr 2021 16:48:07 -0400"}, {"name": "From", "value": "Thomas-Ford <notifications@thomasford.com>"}, {"name": "To", "value": "corey.combs2@gmail.com, david.a.black@quillfern.com, anthony.stephens@quillfern.com"}, {"name": "Message-ID", "value": "<1617828486869.fadc7a8b-bc3d-40ee-b555-1e8674f752c0@notifybf1.hubspot.com>"}, {"name": "Subject", "value": "New submission on HubSpot Form \"Contractor Sign-up Form\""}, {"name": "MIME-Version", "value": "1.0"}]', '{}', '', '', '1696416125052567976@xxx Wed Apr 07 20:48:08 +0000 2021', '2021-04-07T16:48:07-04:00', '[]');

-- Austin master plumber, 2021-04-09
DELETE FROM gmail.gmail_messages WHERE id = 'corey.combs2@gmail.com/<1617986031970.85c50720-1967-4c5c-b5c1-d78375f3fff1@notifybf1.hubspot.com>';
DELETE FROM gmail.gmail_threads WHERE id = 'corey.combs2@gmail.com/1696581322958520970';
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id)
VALUES ('corey.combs2@gmail.com/1696581322958520970', 'corey.combs2@gmail.com', 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json)
VALUES ('corey.combs2@gmail.com/<1617986031970.85c50720-1967-4c5c-b5c1-d78375f3fff1@notifybf1.hubspot.com>', 'corey.combs2@gmail.com/1696581322958520970', 'corey.combs2@gmail.com', '["Label_b19fb8d1b3", "CATEGORY_UPDATES"]', NULL, 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL, 1617986032000, '2021-04-09 16:33:52+00', 10501, 'New submission on HubSpot Form "Contractor Sign-up Form"', 'notifications@thomasford.com', 'Thomas-Ford', '[{"email": "corey.combs2@gmail.com"}, {"email": "david.a.black@quillfern.com"}, {"email": "anthony.stephens@quillfern.com"}]', '[]', '[]', '[{"email": "noreply@valdezyork.com", "name": "Valdez-York"}]', 'New submission on HubSpot Form "Contractor Sign-up Form"

New submission on HubSpot Form "Contractor Sign-up Form"
Page submitted on: <a href="https://www.quillfern.com/findwork-plumbing" target="_blank" style="text-decoration: none; color: #00a4bd;">Emergency repair and maintenance projects, sent to your phone.</a>First name:
Glenn
Last name:
Hatcher
Company name:
Hatcher Plumbing Services
Phone number:
512-663-7402
Email:
glenn@hatcherplumbingservices.com
Trade:
Plumbing
License type:
Master
License number:
M-29984
City:
Austin
Zip code:
78748
Years in business:
17
Do you carry general liability insurance?:
Yes
How did you hear about us?:
Megan from your team called
CONTACT
Glenn R. Hatcher', '', '[{"name": "X-GM-THRID", "value": "1696581322958520970"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Reply-To", "value": "Valdez-York <noreply@valdezyork.com>"}, {"name": "Date", "value": "Fri, 9 Apr 2021 12:33:52 -0400"}, {"name": "From", "value": "Thomas-Ford <notifications@thomasford.com>"}, {"name": "To", "value": "corey.combs2@gmail.com, david.a.black@quillfern.com, anthony.stephens@quillfern.com"}, {"name": "Message-ID", "value": "<1617986031970.85c50720-1967-4c5c-b5c1-d78375f3fff1@notifybf1.hubspot.com>"}, {"name": "Subject", "value": "New submission on HubSpot Form \"Contractor Sign-up Form\""}, {"name": "MIME-Version", "value": "1.0"}]', '{}', '', '', '1696581322958520970@xxx Fri Apr 09 16:33:53 +0000 2021', '2021-04-09T12:33:52-04:00', '[]');

-- Amanda's test submission after the form fix, 2021-04-13
DELETE FROM gmail.gmail_messages WHERE id = 'corey.combs2@gmail.com/<1618333303839.b5c7feb1-bbc3-4a5c-a226-30a01759fb5a@notifybf1.hubspot.com>';
DELETE FROM gmail.gmail_threads WHERE id = 'corey.combs2@gmail.com/1696945464043552327';
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id)
VALUES ('corey.combs2@gmail.com/1696945464043552327', 'corey.combs2@gmail.com', 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json)
VALUES ('corey.combs2@gmail.com/<1618333303839.b5c7feb1-bbc3-4a5c-a226-30a01759fb5a@notifybf1.hubspot.com>', 'corey.combs2@gmail.com/1696945464043552327', 'corey.combs2@gmail.com', '["Label_b19fb8d1b3", "CATEGORY_UPDATES"]', NULL, 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL, 1618333304000, '2021-04-13 17:01:44+00', 10330, 'New submission on HubSpot Form "Contractor Sign-up Form"', 'notifications@thomasford.com', 'Thomas-Ford', '[{"email": "corey.combs2@gmail.com"}, {"email": "david.a.black@quillfern.com"}, {"email": "anthony.stephens@quillfern.com"}]', '[]', '[]', '[{"email": "noreply@valdezyork.com", "name": "Valdez-York"}]', 'New submission on HubSpot Form "Contractor Sign-up Form"

New submission on HubSpot Form "Contractor Sign-up Form"
Page submitted on: <a href="https://www.quillfern.com/findwork-plumbing" target="_blank" style="text-decoration: none; color: #00a4bd;">Emergency repair and maintenance projects, sent to your phone.</a>First name:
Amanda
Last name:
Frazier
Company name:
Quillfern Systems
Phone number:
305-271-3046
Email:
amanda.frazier@quillfern.com
License type:
Master
License number:
0000
City:
Austin
CONTACT
Amanda N. Frazier', '', '[{"name": "X-GM-THRID", "value": "1696945464043552327"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Reply-To", "value": "Valdez-York <noreply@valdezyork.com>"}, {"name": "Date", "value": "Tue, 13 Apr 2021 13:01:44 -0400"}, {"name": "From", "value": "Thomas-Ford <notifications@thomasford.com>"}, {"name": "To", "value": "corey.combs2@gmail.com, david.a.black@quillfern.com, anthony.stephens@quillfern.com"}, {"name": "Message-ID", "value": "<1618333303839.b5c7feb1-bbc3-4a5c-a226-30a01759fb5a@notifybf1.hubspot.com>"}, {"name": "Subject", "value": "New submission on HubSpot Form \"Contractor Sign-up Form\""}, {"name": "MIME-Version", "value": "1.0"}]', '{}', '', '', '1696945464043552327@xxx Tue Apr 13 17:01:45 +0000 2021', '2021-04-13T13:01:44-04:00', '[]');

-- The Austin plumbing contractor from the base thread, 2021-04-13
DELETE FROM gmail.gmail_messages WHERE id = 'corey.combs2@gmail.com/<1618334529784.5d1c9093-51a5-4a25-a087-f6b4efe3c2ab@notifybf1.hubspot.com>';
DELETE FROM gmail.gmail_threads WHERE id = 'corey.combs2@gmail.com/1696946749597999864';
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id)
VALUES ('corey.combs2@gmail.com/1696946749597999864', 'corey.combs2@gmail.com', 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json)
VALUES ('corey.combs2@gmail.com/<1618334529784.5d1c9093-51a5-4a25-a087-f6b4efe3c2ab@notifybf1.hubspot.com>', 'corey.combs2@gmail.com/1696946749597999864', 'corey.combs2@gmail.com', '["Label_b19fb8d1b3", "CATEGORY_UPDATES"]', NULL, 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL, 1618334530000, '2021-04-13 17:22:10+00', 10324, 'New submission on HubSpot Form "Contractor Sign-up Form"', 'notifications@thomasford.com', 'Thomas-Ford', '[{"email": "corey.combs2@gmail.com"}, {"email": "david.a.black@quillfern.com"}, {"email": "anthony.stephens@quillfern.com"}]', '[]', '[]', '[{"email": "noreply@valdezyork.com", "name": "Valdez-York"}]', 'New submission on HubSpot Form "Contractor Sign-up Form"

New submission on HubSpot Form "Contractor Sign-up Form"
Page submitted on: <a href="https://www.quillfern.com/findwork-plumbing" target="_blank" style="text-decoration: none; color: #00a4bd;">Emergency repair and maintenance projects, sent to your phone.</a>First name:
Mary
Last name:
Dixon
Company name:
Dixon Plumbing LLC
Phone number:
512-584-1173
Email:
mgdixon.plumbing@gmail.com
License type:
Master
License number:
M-44120
City:
Austin
CONTACT
Mary G. Dixon', '', '[{"name": "X-GM-THRID", "value": "1696946749597999864"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Reply-To", "value": "Valdez-York <noreply@valdezyork.com>"}, {"name": "Date", "value": "Tue, 13 Apr 2021 13:22:10 -0400"}, {"name": "From", "value": "Thomas-Ford <notifications@thomasford.com>"}, {"name": "To", "value": "corey.combs2@gmail.com, david.a.black@quillfern.com, anthony.stephens@quillfern.com"}, {"name": "Message-ID", "value": "<1618334529784.5d1c9093-51a5-4a25-a087-f6b4efe3c2ab@notifybf1.hubspot.com>"}, {"name": "Subject", "value": "New submission on HubSpot Form \"Contractor Sign-up Form\""}, {"name": "MIME-Version", "value": "1.0"}]', '{}', '', '', '1696946749597999864@xxx Tue Apr 13 17:22:11 +0000 2021', '2021-04-13T13:22:10-04:00', '[]');

-- The same contact again four minutes later, 2021-04-13
DELETE FROM gmail.gmail_messages WHERE id = 'corey.combs2@gmail.com/<1618334797990.5a9739d3-a492-4689-861d-4facc379f325@notifybf1.hubspot.com>';
DELETE FROM gmail.gmail_threads WHERE id = 'corey.combs2@gmail.com/1696947030616125514';
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id)
VALUES ('corey.combs2@gmail.com/1696947030616125514', 'corey.combs2@gmail.com', 'Contact reconversion by submitting on HubSpot Form "Contractor Sign-up Form" Contact reconversion by', NULL);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json)
VALUES ('corey.combs2@gmail.com/<1618334797990.5a9739d3-a492-4689-861d-4facc379f325@notifybf1.hubspot.com>', 'corey.combs2@gmail.com/1696947030616125514', 'corey.combs2@gmail.com', '["Label_b19fb8d1b3", "CATEGORY_UPDATES"]', NULL, 'Contact reconversion by submitting on HubSpot Form "Contractor Sign-up Form" Contact reconversion by', NULL, 1618334798000, '2021-04-13 17:26:38+00', 10360, 'Contact reconversion by submitting on HubSpot Form "Contractor Sign-up Form"', 'notifications@thomasford.com', 'Thomas-Ford', '[{"email": "corey.combs2@gmail.com"}, {"email": "david.a.black@quillfern.com"}, {"email": "anthony.stephens@quillfern.com"}]', '[]', '[]', '[{"email": "noreply@valdezyork.com", "name": "Valdez-York"}]', 'Contact reconversion by submitting on HubSpot Form "Contractor Sign-up Form"

Contact reconversion by submitting on HubSpot Form "Contractor Sign-up Form"
Page submitted on: <a href="https://www.quillfern.com/findwork-plumbing" target="_blank" style="text-decoration: none; color: #00a4bd;">Emergency repair and maintenance projects, sent to your phone.</a>First name:
Mary
Last name:
Dixon
Company name:
Dixon Plumbing
Phone number:
512-584-1173
Email:
mgdixon.plumbing@gmail.com
License type:
Master
License number:
M-44120
City:
Austin
CONTACT
Mary G. Dixon', '', '[{"name": "X-GM-THRID", "value": "1696947030616125514"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Reply-To", "value": "Valdez-York <noreply@valdezyork.com>"}, {"name": "Date", "value": "Tue, 13 Apr 2021 13:26:38 -0400"}, {"name": "From", "value": "Thomas-Ford <notifications@thomasford.com>"}, {"name": "To", "value": "corey.combs2@gmail.com, david.a.black@quillfern.com, anthony.stephens@quillfern.com"}, {"name": "Message-ID", "value": "<1618334797990.5a9739d3-a492-4689-861d-4facc379f325@notifybf1.hubspot.com>"}, {"name": "Subject", "value": "Contact reconversion by submitting on HubSpot Form \"Contractor Sign-up Form\""}, {"name": "MIME-Version", "value": "1.0"}]', '{}', '', '', '1696947030616125514@xxx Tue Apr 13 17:26:39 +0000 2021', '2021-04-13T13:26:38-04:00', '[]');

-- Manhattan master plumber, 2021-04-14
DELETE FROM gmail.gmail_messages WHERE id = 'corey.combs2@gmail.com/<1618411282858.e2423d53-444d-4416-a453-f8b5485ae65b@notifybf1.hubspot.com>';
DELETE FROM gmail.gmail_threads WHERE id = 'corey.combs2@gmail.com/1697027230951444240';
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id)
VALUES ('corey.combs2@gmail.com/1697027230951444240', 'corey.combs2@gmail.com', 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json)
VALUES ('corey.combs2@gmail.com/<1618411282858.e2423d53-444d-4416-a453-f8b5485ae65b@notifybf1.hubspot.com>', 'corey.combs2@gmail.com/1697027230951444240', 'corey.combs2@gmail.com', '["Label_b19fb8d1b3", "CATEGORY_UPDATES"]', NULL, 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL, 1618411283000, '2021-04-14 14:41:23+00', 10350, 'New submission on HubSpot Form "Contractor Sign-up Form"', 'notifications@thomasford.com', 'Thomas-Ford', '[{"email": "corey.combs2@gmail.com"}, {"email": "david.a.black@quillfern.com"}, {"email": "anthony.stephens@quillfern.com"}]', '[]', '[]', '[{"email": "noreply@valdezyork.com", "name": "Valdez-York"}]', 'New submission on HubSpot Form "Contractor Sign-up Form"

New submission on HubSpot Form "Contractor Sign-up Form"
Page submitted on: <a href="https://www.quillfern.com/findwork-plumbing" target="_blank" style="text-decoration: none; color: #00a4bd;">Emergency repair and maintenance projects, sent to your phone.</a>First name:
Vincent
Last name:
Moretti
Company name:
Moretti Plumbing & Heating
Phone number:
212-837-4406
Email:
vmoretti@morettiplumbingnyc.com
License type:
Master
License number:
LMP 2187
City:
New York
CONTACT
Vincent A. Moretti', '', '[{"name": "X-GM-THRID", "value": "1697027230951444240"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Reply-To", "value": "Valdez-York <noreply@valdezyork.com>"}, {"name": "Date", "value": "Wed, 14 Apr 2021 10:41:23 -0400"}, {"name": "From", "value": "Thomas-Ford <notifications@thomasford.com>"}, {"name": "To", "value": "corey.combs2@gmail.com, david.a.black@quillfern.com, anthony.stephens@quillfern.com"}, {"name": "Message-ID", "value": "<1618411282858.e2423d53-444d-4416-a453-f8b5485ae65b@notifybf1.hubspot.com>"}, {"name": "Subject", "value": "New submission on HubSpot Form \"Contractor Sign-up Form\""}, {"name": "MIME-Version", "value": "1.0"}]', '{}', '', '', '1697027230951444240@xxx Wed Apr 14 14:41:24 +0000 2021', '2021-04-14T10:41:23-04:00', '[]');

-- Brooklyn master plumber, 2021-04-14
DELETE FROM gmail.gmail_messages WHERE id = 'corey.combs2@gmail.com/<1618414024964.f8bb667e-bb5d-4ff7-bf71-9bc802fb5320@notifybf1.hubspot.com>';
DELETE FROM gmail.gmail_threads WHERE id = 'corey.combs2@gmail.com/1697030106146435881';
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id)
VALUES ('corey.combs2@gmail.com/1697030106146435881', 'corey.combs2@gmail.com', 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json)
VALUES ('corey.combs2@gmail.com/<1618414024964.f8bb667e-bb5d-4ff7-bf71-9bc802fb5320@notifybf1.hubspot.com>', 'corey.combs2@gmail.com/1697030106146435881', 'corey.combs2@gmail.com', '["Label_b19fb8d1b3", "CATEGORY_UPDATES"]', NULL, 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL, 1618414025000, '2021-04-14 15:27:05+00', 10328, 'New submission on HubSpot Form "Contractor Sign-up Form"', 'notifications@thomasford.com', 'Thomas-Ford', '[{"email": "corey.combs2@gmail.com"}, {"email": "david.a.black@quillfern.com"}, {"email": "anthony.stephens@quillfern.com"}]', '[]', '[]', '[{"email": "noreply@valdezyork.com", "name": "Valdez-York"}]', 'New submission on HubSpot Form "Contractor Sign-up Form"

New submission on HubSpot Form "Contractor Sign-up Form"
Page submitted on: <a href="https://www.quillfern.com/findwork-plumbing" target="_blank" style="text-decoration: none; color: #00a4bd;">Emergency repair and maintenance projects, sent to your phone.</a>First name:
Tomasz
Last name:
Wrobel
Company name:
TKW Plumbing Corp
Phone number:
718-349-2281
Email:
tomasz@tkwplumbing.com
License type:
Master
License number:
LMP 1764
City:
Brooklyn
CONTACT
Tomasz K. Wrobel', '', '[{"name": "X-GM-THRID", "value": "1697030106146435881"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Reply-To", "value": "Valdez-York <noreply@valdezyork.com>"}, {"name": "Date", "value": "Wed, 14 Apr 2021 11:27:05 -0400"}, {"name": "From", "value": "Thomas-Ford <notifications@thomasford.com>"}, {"name": "To", "value": "corey.combs2@gmail.com, david.a.black@quillfern.com, anthony.stephens@quillfern.com"}, {"name": "Message-ID", "value": "<1618414024964.f8bb667e-bb5d-4ff7-bf71-9bc802fb5320@notifybf1.hubspot.com>"}, {"name": "Subject", "value": "New submission on HubSpot Form \"Contractor Sign-up Form\""}, {"name": "MIME-Version", "value": "1.0"}]', '{}', '', '', '1697030106146435881@xxx Wed Apr 14 15:27:06 +0000 2021', '2021-04-14T11:27:05-04:00', '[]');

-- Austin journeyman, 2021-04-15
DELETE FROM gmail.gmail_messages WHERE id = 'corey.combs2@gmail.com/<1618501256879.1bfc74db-6e0b-4326-b553-5ad4829029d8@notifybf1.hubspot.com>';
DELETE FROM gmail.gmail_threads WHERE id = 'corey.combs2@gmail.com/1697121575528104870';
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id)
VALUES ('corey.combs2@gmail.com/1697121575528104870', 'corey.combs2@gmail.com', 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json)
VALUES ('corey.combs2@gmail.com/<1618501256879.1bfc74db-6e0b-4326-b553-5ad4829029d8@notifybf1.hubspot.com>', 'corey.combs2@gmail.com/1697121575528104870', 'corey.combs2@gmail.com', '["Label_b19fb8d1b3", "CATEGORY_UPDATES"]', NULL, 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL, 1618501257000, '2021-04-15 15:40:57+00', 10331, 'New submission on HubSpot Form "Contractor Sign-up Form"', 'notifications@thomasford.com', 'Thomas-Ford', '[{"email": "corey.combs2@gmail.com"}, {"email": "david.a.black@quillfern.com"}, {"email": "anthony.stephens@quillfern.com"}]', '[]', '[]', '[{"email": "noreply@valdezyork.com", "name": "Valdez-York"}]', 'New submission on HubSpot Form "Contractor Sign-up Form"

New submission on HubSpot Form "Contractor Sign-up Form"
Page submitted on: <a href="https://www.quillfern.com/findwork-plumbing" target="_blank" style="text-decoration: none; color: #00a4bd;">Emergency repair and maintenance projects, sent to your phone.</a>First name:
Hector
Last name:
Tavarez
Company name:
Self employed
Phone number:
737-318-5529
Email:
hector.tavarez84@gmail.com
License type:
Journeyman
License number:
J-55013
City:
Austin
CONTACT
Hector M. Tavarez', '', '[{"name": "X-GM-THRID", "value": "1697121575528104870"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Reply-To", "value": "Valdez-York <noreply@valdezyork.com>"}, {"name": "Date", "value": "Thu, 15 Apr 2021 11:40:57 -0400"}, {"name": "From", "value": "Thomas-Ford <notifications@thomasford.com>"}, {"name": "To", "value": "corey.combs2@gmail.com, david.a.black@quillfern.com, anthony.stephens@quillfern.com"}, {"name": "Message-ID", "value": "<1618501256879.1bfc74db-6e0b-4326-b553-5ad4829029d8@notifybf1.hubspot.com>"}, {"name": "Subject", "value": "New submission on HubSpot Form \"Contractor Sign-up Form\""}, {"name": "MIME-Version", "value": "1.0"}]', '{}', '', '', '1697121575528104870@xxx Thu Apr 15 15:40:58 +0000 2021', '2021-04-15T11:40:57-04:00', '[]');

-- Austin sign-up whose licence number does not check out, 2021-04-15
DELETE FROM gmail.gmail_messages WHERE id = 'corey.combs2@gmail.com/<1618514313853.52aa37c7-2a59-4eca-8490-64a81b1de6f6@notifybf1.hubspot.com>';
DELETE FROM gmail.gmail_threads WHERE id = 'corey.combs2@gmail.com/1697135266785597427';
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id)
VALUES ('corey.combs2@gmail.com/1697135266785597427', 'corey.combs2@gmail.com', 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json)
VALUES ('corey.combs2@gmail.com/<1618514313853.52aa37c7-2a59-4eca-8490-64a81b1de6f6@notifybf1.hubspot.com>', 'corey.combs2@gmail.com/1697135266785597427', 'corey.combs2@gmail.com', '["Label_b19fb8d1b3", "CATEGORY_UPDATES"]', NULL, 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL, 1618514314000, '2021-04-15 19:18:34+00', 10320, 'New submission on HubSpot Form "Contractor Sign-up Form"', 'notifications@thomasford.com', 'Thomas-Ford', '[{"email": "corey.combs2@gmail.com"}, {"email": "david.a.black@quillfern.com"}, {"email": "anthony.stephens@quillfern.com"}]', '[]', '[]', '[{"email": "noreply@valdezyork.com", "name": "Valdez-York"}]', 'New submission on HubSpot Form "Contractor Sign-up Form"

New submission on HubSpot Form "Contractor Sign-up Form"
Page submitted on: <a href="https://www.quillfern.com/findwork-plumbing" target="_blank" style="text-decoration: none; color: #00a4bd;">Emergency repair and maintenance projects, sent to your phone.</a>First name:
Isaac
Last name:
Voss
Company name:
Self employed
Phone number:
512-702-8846
Email:
isaacvoss.atx@gmail.com
License type:
Journeyman
License number:
J-60377
City:
Austin
CONTACT
Isaac D. Voss', '', '[{"name": "X-GM-THRID", "value": "1697135266785597427"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Reply-To", "value": "Valdez-York <noreply@valdezyork.com>"}, {"name": "Date", "value": "Thu, 15 Apr 2021 15:18:34 -0400"}, {"name": "From", "value": "Thomas-Ford <notifications@thomasford.com>"}, {"name": "To", "value": "corey.combs2@gmail.com, david.a.black@quillfern.com, anthony.stephens@quillfern.com"}, {"name": "Message-ID", "value": "<1618514313853.52aa37c7-2a59-4eca-8490-64a81b1de6f6@notifybf1.hubspot.com>"}, {"name": "Subject", "value": "New submission on HubSpot Form \"Contractor Sign-up Form\""}, {"name": "MIME-Version", "value": "1.0"}]', '{}', '', '', '1697135266785597427@xxx Thu Apr 15 19:18:35 +0000 2021', '2021-04-15T15:18:34-04:00', '[]');

-- Austin master plumber, 2021-04-16
DELETE FROM gmail.gmail_messages WHERE id = 'corey.combs2@gmail.com/<1618582811889.633cb4f5-ebf7-404a-9835-97ec1b978964@notifybf1.hubspot.com>';
DELETE FROM gmail.gmail_threads WHERE id = 'corey.combs2@gmail.com/1697207092144360427';
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id)
VALUES ('corey.combs2@gmail.com/1697207092144360427', 'corey.combs2@gmail.com', 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json)
VALUES ('corey.combs2@gmail.com/<1618582811889.633cb4f5-ebf7-404a-9835-97ec1b978964@notifybf1.hubspot.com>', 'corey.combs2@gmail.com/1697207092144360427', 'corey.combs2@gmail.com', '["Label_b19fb8d1b3", "CATEGORY_UPDATES"]', NULL, 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL, 1618582812000, '2021-04-16 14:20:12+00', 10344, 'New submission on HubSpot Form "Contractor Sign-up Form"', 'notifications@thomasford.com', 'Thomas-Ford', '[{"email": "corey.combs2@gmail.com"}, {"email": "david.a.black@quillfern.com"}, {"email": "anthony.stephens@quillfern.com"}]', '[]', '[]', '[{"email": "noreply@valdezyork.com", "name": "Valdez-York"}]', 'New submission on HubSpot Form "Contractor Sign-up Form"

New submission on HubSpot Form "Contractor Sign-up Form"
Page submitted on: <a href="https://www.quillfern.com/findwork-plumbing" target="_blank" style="text-decoration: none; color: #00a4bd;">Emergency repair and maintenance projects, sent to your phone.</a>First name:
Lorraine
Last name:
Abernathy
Company name:
Abernathy Plumbing
Phone number:
512-459-3318
Email:
lorraine@abernathyplumbing.com
License type:
Master
License number:
M-33471
City:
Austin
CONTACT
Lorraine C. Abernathy', '', '[{"name": "X-GM-THRID", "value": "1697207092144360427"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Reply-To", "value": "Valdez-York <noreply@valdezyork.com>"}, {"name": "Date", "value": "Fri, 16 Apr 2021 10:20:12 -0400"}, {"name": "From", "value": "Thomas-Ford <notifications@thomasford.com>"}, {"name": "To", "value": "corey.combs2@gmail.com, david.a.black@quillfern.com, anthony.stephens@quillfern.com"}, {"name": "Message-ID", "value": "<1618582811889.633cb4f5-ebf7-404a-9835-97ec1b978964@notifybf1.hubspot.com>"}, {"name": "Subject", "value": "New submission on HubSpot Form \"Contractor Sign-up Form\""}, {"name": "MIME-Version", "value": "1.0"}]', '{}', '', '', '1697207092144360427@xxx Fri Apr 16 14:20:13 +0000 2021', '2021-04-16T10:20:12-04:00', '[]');

-- Austin master plumber, 2021-04-17, after the close
DELETE FROM gmail.gmail_messages WHERE id = 'corey.combs2@gmail.com/<1618673800902.9ddd8290-ba7c-41d5-8722-f8a1898e7345@notifybf1.hubspot.com>';
DELETE FROM gmail.gmail_threads WHERE id = 'corey.combs2@gmail.com/1697302501025905238';
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id)
VALUES ('corey.combs2@gmail.com/1697302501025905238', 'corey.combs2@gmail.com', 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json)
VALUES ('corey.combs2@gmail.com/<1618673800902.9ddd8290-ba7c-41d5-8722-f8a1898e7345@notifybf1.hubspot.com>', 'corey.combs2@gmail.com/1697302501025905238', 'corey.combs2@gmail.com', '["CATEGORY_UPDATES"]', NULL, 'New submission on HubSpot Form "Contractor Sign-up Form" New submission on HubSpot Form "Contractor ', NULL, 1618673801000, '2021-04-17 15:36:41+00', 10328, 'New submission on HubSpot Form "Contractor Sign-up Form"', 'notifications@thomasford.com', 'Thomas-Ford', '[{"email": "corey.combs2@gmail.com"}, {"email": "david.a.black@quillfern.com"}, {"email": "anthony.stephens@quillfern.com"}]', '[]', '[]', '[{"email": "noreply@valdezyork.com", "name": "Valdez-York"}]', 'New submission on HubSpot Form "Contractor Sign-up Form"

New submission on HubSpot Form "Contractor Sign-up Form"
Page submitted on: <a href="https://www.quillfern.com/findwork-plumbing" target="_blank" style="text-decoration: none; color: #00a4bd;">Emergency repair and maintenance projects, sent to your phone.</a>First name:
Abel
Last name:
Okafor
Company name:
Okafor Plumbing & Drain
Phone number:
512-817-6650
Email:
abel@okaforplumbing.com
License type:
Master
License number:
M-40256
City:
Austin
CONTACT
Abel R. Okafor', '', '[{"name": "X-GM-THRID", "value": "1697302501025905238"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Reply-To", "value": "Valdez-York <noreply@valdezyork.com>"}, {"name": "Date", "value": "Sat, 17 Apr 2021 11:36:41 -0400"}, {"name": "From", "value": "Thomas-Ford <notifications@thomasford.com>"}, {"name": "To", "value": "corey.combs2@gmail.com, david.a.black@quillfern.com, anthony.stephens@quillfern.com"}, {"name": "Message-ID", "value": "<1618673800902.9ddd8290-ba7c-41d5-8722-f8a1898e7345@notifybf1.hubspot.com>"}, {"name": "Subject", "value": "New submission on HubSpot Form \"Contractor Sign-up Form\""}, {"name": "MIME-Version", "value": "1.0"}]', '{}', '', '', '1697302501025905238@xxx Sat Apr 17 15:36:42 +0000 2021', '2021-04-17T11:36:41-04:00', '[]');


-- Gmail: Amanda's list of the B2B calls she got through on, to Corey with David on cc.
DELETE FROM gmail.gmail_messages WHERE id = 'corey.combs2@gmail.com/<BD91242C-D633-4B9C-B8E3-8D2C9584FEC1@quillfern.com>';
DELETE FROM gmail.gmail_threads WHERE id = 'corey.combs2@gmail.com/1696842700449912899';
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id)
VALUES ('corey.combs2@gmail.com/1696842700449912899', 'corey.combs2@gmail.com', 'Corey - before jam pad today, here is everyone I actually got on the phone for the b2b calls since T', NULL);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json)
VALUES ('corey.combs2@gmail.com/<BD91242C-D633-4B9C-B8E3-8D2C9584FEC1@quillfern.com>', 'corey.combs2@gmail.com/1696842700449912899', 'corey.combs2@gmail.com', '["IMPORTANT", "Label_b19fb8d1b3", "CATEGORY_PERSONAL"]', NULL, 'Corey - before jam pad today, here is everyone I actually got on the phone for the b2b calls since T', NULL, 1618235301000, '2021-04-12 13:48:21+00', 5360, 'b2b calls - who I reached', 'amanda.frazier@quillfern.com', 'Amanda N. Frazier', '[{"email": "corey.combs2@gmail.com", "name": "Corey I. Combs"}]', '[{"email": "david.a.black@quillfern.com", "name": "David A. Black"}]', '[]', '[]', 'Corey - before jam pad today, here is everyone I actually got on the phone for the b2b calls since Tuesday. Everything else was voicemail or a gatekeeper.

4/6 - Residential PM, manages about 40 units in Astoria. Went through all the questions. This is the 1 out of 20 from Tuesday.
4/7 - Boutique hotel on the Lower East Side, chief engineer. Picked up but had to run and said to email him. No answers.
4/7 - Residential PM, three walk-ups in Bushwick. All the questions. His super handles everything, emergencies go to whoever picks up.
4/8 - Residential PM, small apartment building. All the questions. He is the one who signed up on the app right after and posted the carpentry job.
4/8 - Restaurant group with two locations in Midtown, ops manager. All the questions. Grease trap backed up last month and they paid $900 for a Sunday call.
4/9 - Diner in Sunnyside, owner. Not interested , hung up before I got to question 1.
4/9 - Hotel in Williamsburg, facilities director. All the questions. They keep a plumber on retainer but he is 2 hours out at night.
4/9 - Cafe and bakery in Park Slope, manager. Said the owner deals with vendors and to call back. No answers.

Recordings are all in aircall if you want to listen before we talk.

Amanda N. Frazier', '', '[{"name": "X-GM-THRID", "value": "1696842700449912899"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Date", "value": "Mon, 12 Apr 2021 09:48:21 -0400"}, {"name": "From", "value": "Amanda N. Frazier <amanda.frazier@quillfern.com>"}, {"name": "To", "value": "Corey I. Combs <corey.combs2@gmail.com>"}, {"name": "Cc", "value": "David A. Black <david.a.black@quillfern.com>"}, {"name": "Message-ID", "value": "<BD91242C-D633-4B9C-B8E3-8D2C9584FEC1@quillfern.com>"}, {"name": "Subject", "value": "b2b calls - who I reached"}, {"name": "MIME-Version", "value": "1.0"}]', '{}', '', '', '1696842700449912899@xxx Mon Apr 12 13:48:22 +0000 2021', '2021-04-12T09:48:21-04:00', '[]');

COMMIT;
