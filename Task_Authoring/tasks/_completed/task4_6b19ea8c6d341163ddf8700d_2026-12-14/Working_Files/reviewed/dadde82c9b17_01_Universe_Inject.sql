BEGIN;

DELETE FROM gsheets.sheets_sheets WHERE spreadsheet_id = 'f_bb032bbc11cdf36dadd12a';
DELETE FROM gsheets.sheets_spreadsheets WHERE spreadsheet_id = 'f_bb032bbc11cdf36dadd12a';
DELETE FROM gdocs.docs_documents WHERE document_id = 'f_2f0ca31afcb9d502cb2818';
DELETE FROM gdrive.drive_files WHERE id IN ('f_bb032bbc11cdf36dadd12a', 'f_2f0ca31afcb9d502cb2818');
DELETE FROM slack.slack_messages WHERE id IN ('e372b951baf738c08380c596da630c52', 'df50565ddb87d8e24b3f9d4dd0ea107a', 'bd6d2157cf3c072eec25c1914a186d97', 'e57e1894b66cee0651f0762718b3d9eb', '25f31582d17661fe6345b4b29073426f');
DELETE FROM notion.notion_blocks WHERE id IN ('1375a6b3-9c40-504e-b726-e6b069b6d866', '288d6238-4ffa-54d7-bf94-9330e40321c3', '8bdfc699-ee02-5a1c-97e4-369144733d9d', 'c114dde0-f9ef-5402-8121-c2a4b73fc5bb', '44384d6c-1de9-599e-8316-071ab823a8c7');
DELETE FROM notion.notion_property_values WHERE id = 'bab9f28a-9a01-5359-92fe-0c8b6ad2e797';
DELETE FROM notion.notion_pages WHERE id = 'f3f11e0e-2306-485a-90d8-b86e203d2f63';
DELETE FROM gcal.gcal_events WHERE event_id IN ('evt_dc6deb0f93e1cb911ebe72', 'evt_7a2dd262f206c927845abb');

-- Google Sheet: David's draft plan, owned by Corey in the folder david.a.black@quillfern.com, shared with Michelle
INSERT INTO gdrive.drive_files (id, name, mime_type, parents_json, owner_email, shared_with_emails_json, shared_roles_json, visibility_role, shared_groups_json, visibility, owners_json, modified_time, created_time, size, trashed, explicitly_trashed, starred, content_path, web_view_link, icon_link, description, drive_id, shared_drive_id, content_text) VALUES (
  'f_bb032bbc11cdf36dadd12a',
  'Deposit account wind-down',
  'application/vnd.google-apps.spreadsheet',
  '["d_567b8c0be973bc0a4d1cf2"]',
  'corey.combs2@gmail.com',
  '["michelle.hansen@quillfern.com"]',
  '[{"email": "michelle.hansen@quillfern.com", "role": "writer"}]',
  NULL,
  NULL,
  'private',
  '["corey.combs2@gmail.com"]',
  '2024-04-03T21:46:05+00:00',
  '2024-04-03T21:10:38+00:00',
  8734,
  FALSE,
  FALSE,
  FALSE,
  'corey.combs2@gmail.com/david.a.black@quillfern.com/Deposit account wind-down.xlsx',
  'https://drive.google.com/file/d/1obi1-yXoLX-auCRB-HKg5gXbNhbpZPm-n4UQpqBVOkO/view',
  NULL,
  NULL,
  '1obi1-yXoLX-auCRB-HKg5gXbNhbpZPm-n4UQpqBVOkO',
  NULL,
  'Deposit account wind-down,,,,,,,,,,,,,,,,,,,,,,,,,
"Draft by David A. Black, 4/3/2024. All funded deposit accounts on Unit close as part of the shutdown.",,,,,,,,,,,,,,,,,,,,,,,,,
,,,,,,,,,,,,,,,,,,,,,,,,,
#,Step,Owner,Date,Notes,,,,,,,,,,,,,,,,,,,,,
1,Email every deposit customer that their account is closing and that they need to move their money out,David A. Black,Mon 4/8/2024,,,,,,,,,,,,,,,,,,,,,,
2,Customers move their money out with Withdraw Money in the app,Customers,Until the close date,Withdraw Money (ENG-3047) goes out with this week''s release,,,,,,,,,,,,,,,,,,,,,
3,Bulk close all deposit accounts through the Unit API,David A. Black,Mon 4/22/2024,Unit: two weeks'' notice is standard for a wind-down,,,,,,,,,,,,,,,,,,,,,
'
);

INSERT INTO gsheets.sheets_spreadsheets (spreadsheet_id, title, owner_email, shared_with_emails_json, visibility, drive_file_id, created_time, modified_time) VALUES (
  'f_bb032bbc11cdf36dadd12a',
  'Deposit account wind-down',
  'corey.combs2@gmail.com',
  '["michelle.hansen@quillfern.com"]',
  'private',
  'f_bb032bbc11cdf36dadd12a',
  '2024-04-03T21:10:38+00:00',
  '2024-04-03T21:46:05+00:00'
);

INSERT INTO gsheets.sheets_sheets (spreadsheet_id, sheet_id, title, "index", row_count, column_count, grid_json) VALUES (
  'f_bb032bbc11cdf36dadd12a',
  0,
  'Plan',
  0,
  7,
  26,
  '[["Deposit account wind-down", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Draft by David A. Black, 4/3/2024. All funded deposit accounts on Unit close as part of the shutdown.", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["#", "Step", "Owner", "Date", "Notes", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["1", "Email every deposit customer that their account is closing and that they need to move their money out", "David A. Black", "Mon 4/8/2024", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["2", "Customers move their money out with Withdraw Money in the app", "Customers", "Until the close date", "Withdraw Money (ENG-3047) goes out with this week''s release", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["3", "Bulk close all deposit accounts through the Unit API", "David A. Black", "Mon 4/22/2024", "Unit: two weeks'' notice is standard for a wind-down", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]]'
);

-- Slack DM Michelle and David (D03HQ960N6N): David's reply of 2024-04-04 16:41 under his 2024-04-02 14:28 message
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  'e372b951baf738c08380c596da630c52',
  '1712248887.306519',
  'D03HQ960N6N',
  'message',
  'UFFHG1MGS6T',
  'one more thing before I go. re shutting down banking, Zachary got back to me after checking with Thread''s compliance team: they need at least 30 days between the email to customers and closing the accounts, and they have to approve that email before it goes out. I sent him our draft of the email this morning with the close date left blank until we pin it down, and he says Thread will approve it first thing Wednesday 4/10, so it can go out that day. the 2 weeks I put down is wrong, sorry, didn''t get to fix it',
  '9a143594085c93b852601e8b8d747b29',
  '1712068115.944529',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2024-04-04T16:41:27+00:00',
  NULL,
  NULL,
  NULL,
  'cbed1b27-d23b-4c97-a880-fd2659c2f173',
  NULL,
  '{"blocks": [{"block_id": "VOLAs", "elements": [{"elements": [{"text": "one more thing before I go. re shutting down banking, Zachary got back to me after checking with Thread''s compliance team: they need at least 30 days between the email to customers and closing the accounts, and they have to approve that email before it goes out. I sent him our draft of the email this morning with the close date left blank until we pin it down, and he says Thread will approve it first thing Wednesday 4/10, so it can go out that day. the 2 weeks I put down is wrong, sorry, didn''t get to fix it", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UFFHG1MGS6T", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "David A. Black", "first_name": "David A. Black", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "David A. Black", "real_name": "David A. Black", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

UPDATE slack.slack_messages SET thread_ts_legacy = '1712068115.944529', reply_count = 1, reply_users_count = 1, latest_reply = '1712248887.306519', metadata_json = '{"blocks": [{"block_id": "Be4yc", "elements": [{"elements": [{"text": "After 10 years of back and forth it looks like ", "type": "text"}, {"text": "we’re", "type": "text"}, {"text": " good to submit our premium banking tiers to thread ", "type": "text"}, {"name": "pray", "type": "emoji", "unicode": "1f64f"}, {"text": " ", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "is_locked": false, "replies": [{"ts": "1712248887.306519", "user": "UFFHG1MGS6T"}], "reply_users": ["UFFHG1MGS6T"], "source_team": "TAA29N4F3", "subscribed": false, "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "David A. Black", "first_name": "David A. Black", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "David A. Black", "real_name": "David A. Black", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}' WHERE id = '9a143594085c93b852601e8b8d747b29';

-- Slack DM Michelle and Anthony (D06295B7KU5): Anthony's reply of 2024-04-05 13:41 under his 2024-04-02 13:17 message
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  'df50565ddb87d8e24b3f9d4dd0ea107a',
  '1712324512.770483',
  'D06295B7KU5',
  'message',
  'UD74NLH6T40',
  'update on this one since things got hectic: it''s been merged to master since 4/3 but it never got pushed to prod, nothing was deployed after thursday. so for now it only works on staging. it''s all tracked on this ticket, no need for a new one. if you sign it off monday i''ll push it to prod monday night',
  'a1503cc15c0fd2d8d2a4071015a9de85',
  '1712063873.025679',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2024-04-05T13:41:52+00:00',
  NULL,
  NULL,
  NULL,
  '9aa73860-872f-4c0f-9220-fc4de46e3dc3',
  NULL,
  '{"blocks": [{"block_id": "hhN1R", "elements": [{"elements": [{"text": "update on this one since things got hectic: it''s been merged to master since 4/3 but it never got pushed to prod, nothing was deployed after thursday. so for now it only works on staging. it''s all tracked on this ticket, no need for a new one. if you sign it off monday i''ll push it to prod monday night", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UD74NLH6T40", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Anthony N. Tran", "first_name": "Anthony N. Tran", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Anthony N. Tran", "real_name": "Anthony N. Tran", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

UPDATE slack.slack_messages SET thread_ts_legacy = '1712063873.025679', reply_count = 1, reply_users_count = 1, latest_reply = '1712324512.770483', metadata_json = '{"blocks": [{"block_id": "QUW5N", "elements": [{"elements": [{"text": "Hi Michelle J. Hansen, I''ve got a dental appointment today and I may miss standup.\nI''m going to wrap up this ", "type": "text"}, {"text": "ticket", "type": "link", "url": "https://linear.app/Quillfern%20Systems/issue/ENG-3047/allow-customers-to-withdraw-funds-from-their-deposit-account"}, {"text": " today (slightly blocked - need Tara U. Davis to clarify something for me there), and push my first PR to the mobile repo today ( I see i have spike ticket for it, i wanna bootstrap the expo project today and push it in to have a feel, then I''ll work on the spike)", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "is_locked": false, "replies": [{"ts": "1712324512.770483", "user": "UD74NLH6T40"}], "reply_users": ["UD74NLH6T40"], "source_team": "TAA29N4F3", "subscribed": false, "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Anthony N. Tran", "first_name": "Anthony N. Tran", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Anthony N. Tran", "real_name": "Anthony N. Tran", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}' WHERE id = 'a1503cc15c0fd2d8d2a4071015a9de85';

-- Slack DM Michelle and Anthony (D06295B7KU5): Anthony's away week (2024-03-21 15:06) and Michelle's reply
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  'e57e1894b66cee0651f0762718b3d9eb',
  '1711033601.218734',
  'D06295B7KU5',
  'message',
  'UD74NLH6T40',
  'Hi Michelle J. Hansen, putting this on your radar early: my sister''s wedding is in Lagos the week of May 27, so I''ll be fully offline that whole week, no laptop with me. back online Monday June 3. if anything I own lands that week, let''s plan it for after I''m back',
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
  '2024-03-21T15:06:41+00:00',
  NULL,
  NULL,
  NULL,
  '64d05b90-f27a-4c4f-b573-75353676c8d9',
  NULL,
  '{"blocks": [{"block_id": "0L8DU", "elements": [{"elements": [{"text": "Hi Michelle J. Hansen, putting this on your radar early: my sister''s wedding is in Lagos the week of May 27, so I''ll be fully offline that whole week, no laptop with me. back online Monday June 3. if anything I own lands that week, let''s plan it for after I''m back", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Anthony N. Tran", "first_name": "Anthony N. Tran", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Anthony N. Tran", "real_name": "Anthony N. Tran", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '25f31582d17661fe6345b4b29073426f',
  '1711035849.604117',
  'D06295B7KU5',
  'message',
  'U8CZ7843WFX',
  'Thanks for the heads up, and congrats to your sister! Anything of yours that week can wait until you''re back.',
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
  '2024-03-21T15:44:09+00:00',
  NULL,
  NULL,
  NULL,
  'dd45efcc-8d81-46f9-8b77-96edd4da90ea',
  NULL,
  '{"blocks": [{"block_id": "Jp7kQ", "elements": [{"elements": [{"text": "Thanks for the heads up, and congrats to your sister! Anything of yours that week can wait until you''re back.", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Michelle J. Hansen", "first_name": "Michelle J. Hansen", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Michelle J. Hansen", "real_name": "Michelle J. Hansen", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

-- Calendar: Anthony's away week (Mon 2024-05-27 to Fri 2024-05-31, all day), on his calendar and Michelle's
INSERT INTO gcal.gcal_events (event_id, calendar_id, summary, description, location, start_ts, end_ts, start_json, end_json, organizer_email, creator_email, attendees_json, status, visibility, transparency, rrule_json, recurring_event_id, original_start_json, sequence, created, updated, hangout_link, ical_uid, extras_json) VALUES (
  'evt_dc6deb0f93e1cb911ebe72',
  'anthony.tran@quillfern.com',
  'Anthony OOO',
  'Family wedding in Lagos. Offline all week, no laptop. Back Mon June 3.',
  '',
  '2024-05-27T00:00:00+00:00',
  '2024-06-01T00:00:00+00:00',
  '{"date": "2024-05-27"}',
  '{"date": "2024-06-01"}',
  'anthony.tran@quillfern.com',
  'anthony.tran@quillfern.com',
  '[{"displayName": "Anthony N. Tran", "email": "anthony.tran@quillfern.com", "optional": null, "responseStatus": "accepted"}, {"displayName": "Michelle J. Hansen", "email": "michelle.hansen@quillfern.com", "optional": null, "responseStatus": "accepted"}]',
  'confirmed',
  NULL,
  'opaque',
  '[]',
  NULL,
  NULL,
  0,
  '2024-03-21T15:09:27+00:00',
  '2024-03-21T15:44:53+00:00',
  NULL,
  'wqmsep5sbr2sl3avwaz7htlhhj',
  NULL
);

INSERT INTO gcal.gcal_events (event_id, calendar_id, summary, description, location, start_ts, end_ts, start_json, end_json, organizer_email, creator_email, attendees_json, status, visibility, transparency, rrule_json, recurring_event_id, original_start_json, sequence, created, updated, hangout_link, ical_uid, extras_json) VALUES (
  'evt_7a2dd262f206c927845abb',
  'michelle.hansen@quillfern.com',
  'Anthony OOO',
  'Family wedding in Lagos. Offline all week, no laptop. Back Mon June 3.',
  '',
  '2024-05-27T00:00:00+00:00',
  '2024-06-01T00:00:00+00:00',
  '{"date": "2024-05-27"}',
  '{"date": "2024-06-01"}',
  'anthony.tran@quillfern.com',
  'michelle.hansen@quillfern.com',
  '[{"displayName": "Anthony N. Tran", "email": "anthony.tran@quillfern.com", "optional": null, "responseStatus": "accepted"}, {"displayName": "Michelle J. Hansen", "email": "michelle.hansen@quillfern.com", "optional": null, "responseStatus": "accepted"}]',
  'confirmed',
  NULL,
  'opaque',
  '[]',
  NULL,
  NULL,
  0,
  '2024-03-21T15:09:27+00:00',
  '2024-03-21T15:44:52+00:00',
  NULL,
  'wqmsep5sbr2sl3avwaz7htlhhj',
  NULL
);

-- Notion: Corey's who-owns-what page under General, and its entry among General's child pages
INSERT INTO notion.notion_pages (id, object, created_time, created_by_id, last_edited_time, last_edited_by_id, cover_json, icon_json, parent_json, archived, in_trash, is_locked, url, public_url) VALUES (
  'f3f11e0e-2306-485a-90d8-b86e203d2f63',
  'page',
  '2024-04-05T00:00:00Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  '2024-04-05T00:00:00Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  'null',
  'null',
  '{"page_id": "519af91e-6e7b-46ca-8bba-1c60db65d03c", "type": "page_id"}',
  FALSE,
  FALSE,
  FALSE,
  '',
  NULL
);

INSERT INTO notion.notion_property_values (id, page_id, property_id, property_type, value_json, title_text) VALUES (
  'bab9f28a-9a01-5359-92fe-0c8b6ad2e797',
  'f3f11e0e-2306-485a-90d8-b86e203d2f63',
  '26348f41-f28e-5e50-b8bb-1eb54c3979c7',
  'title',
  '[{"plain_text": "Who owns what (from April 8, 2024)", "text": {"content": "Who owns what (from April 8, 2024)"}, "type": "text"}]',
  'Who owns what (from April 8, 2024)'
);

INSERT INTO notion.notion_blocks (id, object, parent_json, type, created_time, created_by_id, last_edited_time, last_edited_by_id, has_children, archived, in_trash, content_json, text_content, position) VALUES (
  '1375a6b3-9c40-504e-b726-e6b069b6d866',
  'block',
  '{"page_id": "519af91e-6e7b-46ca-8bba-1c60db65d03c", "type": "page_id"}',
  'child_page',
  '2024-04-05T00:00:00Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  '2024-04-05T00:00:00Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  FALSE,
  FALSE,
  FALSE,
  '{"page_id": "f3f11e0e-2306-485a-90d8-b86e203d2f63", "title": "Who owns what (from April 8, 2024)"}',
  '',
  6.0
);

INSERT INTO notion.notion_blocks (id, object, parent_json, type, created_time, created_by_id, last_edited_time, last_edited_by_id, has_children, archived, in_trash, content_json, text_content, position) VALUES (
  '288d6238-4ffa-54d7-bf94-9330e40321c3',
  'block',
  '{"page_id": "f3f11e0e-2306-485a-90d8-b86e203d2f63", "type": "page_id"}',
  'paragraph',
  '2024-04-05T00:00:00Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  '2024-04-05T00:00:00Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  FALSE,
  FALSE,
  FALSE,
  '{"color": "default", "rich_text": [{"annotations": {"bold": false, "code": false, "color": "default", "italic": false, "strikethrough": false, "underline": false}, "href": null, "plain_text": "Now that we''re three, this is who owns what. If something isn''t on here, ask Corey.", "text": {"content": "Now that we''re three, this is who owns what. If something isn''t on here, ask Corey.", "link": null}, "type": "text"}]}',
  'Now that we''re three, this is who owns what. If something isn''t on here, ask Corey.',
  1.0
);

INSERT INTO notion.notion_blocks (id, object, parent_json, type, created_time, created_by_id, last_edited_time, last_edited_by_id, has_children, archived, in_trash, content_json, text_content, position) VALUES (
  '8bdfc699-ee02-5a1c-97e4-369144733d9d',
  'block',
  '{"page_id": "f3f11e0e-2306-485a-90d8-b86e203d2f63", "type": "page_id"}',
  'bulleted_list_item',
  '2024-04-05T00:00:00Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  '2024-04-05T00:00:00Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  FALSE,
  FALSE,
  FALSE,
  '{"color": "default", "rich_text": [{"annotations": {"bold": false, "code": false, "color": "default", "italic": false, "strikethrough": false, "underline": false}, "href": null, "plain_text": "Corey: investors, partners and anything that goes out to customers", "text": {"content": "Corey: investors, partners and anything that goes out to customers", "link": null}, "type": "text"}]}',
  'Corey: investors, partners and anything that goes out to customers',
  2.0
);

INSERT INTO notion.notion_blocks (id, object, parent_json, type, created_time, created_by_id, last_edited_time, last_edited_by_id, has_children, archived, in_trash, content_json, text_content, position) VALUES (
  'c114dde0-f9ef-5402-8121-c2a4b73fc5bb',
  'block',
  '{"page_id": "f3f11e0e-2306-485a-90d8-b86e203d2f63", "type": "page_id"}',
  'bulleted_list_item',
  '2024-04-05T00:00:00Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  '2024-04-05T00:00:00Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  FALSE,
  FALSE,
  FALSE,
  '{"color": "default", "rich_text": [{"annotations": {"bold": false, "code": false, "color": "default", "italic": false, "strikethrough": false, "underline": false}, "href": null, "plain_text": "Michelle: product, sign-off on every release, the Unit dashboard", "text": {"content": "Michelle: product, sign-off on every release, the Unit dashboard", "link": null}, "type": "text"}]}',
  'Michelle: product, sign-off on every release, the Unit dashboard',
  3.0
);

INSERT INTO notion.notion_blocks (id, object, parent_json, type, created_time, created_by_id, last_edited_time, last_edited_by_id, has_children, archived, in_trash, content_json, text_content, position) VALUES (
  '44384d6c-1de9-599e-8316-071ab823a8c7',
  'block',
  '{"page_id": "f3f11e0e-2306-485a-90d8-b86e203d2f63", "type": "page_id"}',
  'bulleted_list_item',
  '2024-04-05T00:00:00Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  '2024-04-05T00:00:00Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  FALSE,
  FALSE,
  FALSE,
  '{"color": "default", "rich_text": [{"annotations": {"bold": false, "code": false, "color": "default", "italic": false, "strikethrough": false, "underline": false}, "href": null, "plain_text": "Anthony: engineering, pushing releases to prod, anything that runs through the Unit API", "text": {"content": "Anthony: engineering, pushing releases to prod, anything that runs through the Unit API", "link": null}, "type": "text"}]}',
  'Anthony: engineering, pushing releases to prod, anything that runs through the Unit API',
  4.0
);

UPDATE notion.notion_pages SET last_edited_time = '2024-04-05T00:00:00Z' WHERE id = '519af91e-6e7b-46ca-8bba-1c60db65d03c';
-- Google Doc: the executed Vaya Pilot SOW (October 2023), beside the Master Agreement in the Vendors drive's Vaya folder
INSERT INTO gdrive.drive_files (id, name, mime_type, parents_json, owner_email, shared_with_emails_json, shared_roles_json, visibility_role, shared_groups_json, visibility, owners_json, modified_time, created_time, size, trashed, explicitly_trashed, starred, content_path, web_view_link, icon_link, description, drive_id, shared_drive_id, content_text) VALUES (
  'f_2f0ca31afcb9d502cb2818',
  'Vaya_Quillfern Systems_Pilot SOW',
  'application/vnd.google-apps.document',
  '["d_8b42038d9060e9fac5ae1c"]',
  'Resource: 2595143922388875826',
  '["corey.combs2@gmail.com", "david.a.black@quillfern.com", "michelle.hansen@quillfern.com"]',
  '[{"email": "corey.combs2@gmail.com", "role": "writer"}, {"email": "david.a.black@quillfern.com", "role": "reader"}, {"email": "michelle.hansen@quillfern.com", "role": "reader"}]',
  NULL,
  NULL,
  'private',
  '["Resource: 2595143922388875826"]',
  '2023-10-11T02:34:52+00:00',
  '2023-10-11T02:31:06+00:00',
  14872,
  FALSE,
  FALSE,
  FALSE,
  'Resource: 2595143922388875826/Vendors/Vaya/Vaya_Quillfern Systems_Pilot SOW.docx',
  'https://drive.google.com/file/d/1ZJZWypZFM6iiLgPR7IwDeG3PX8XDhW8-gl68n3qqbuA/view',
  NULL,
  NULL,
  '1ZJZWypZFM6iiLgPR7IwDeG3PX8XDhW8-gl68n3qqbuA',
  '2595143922388875826',
  'PILOT STATEMENT OF WORK (“PILOT SOW”)
Effective Date of Pilot SOW: October 3, 2023
Parties: Vaya Technologies Inc. (“Vaya”) and Quillfern Systems (“Embedding Platform”)
Effective Date of Master Agreement: October 3, 2023
1. General
This Pilot SOW is executed pursuant to the Master Agreement between Vaya and Embedding Platform with the Effective Date of Master Agreement listed above (the “Master Agreement”). This Pilot SOW, in combination with the Master Agreement, is an Agreement as defined in the Master Agreement, and it incorporates and is subject to all of the terms and conditions of the Master Agreement. Capitalized terms not defined here have the meanings given in the Master Agreement.
2. Description of Pilot
Vaya will offer unsecured revolving lines of credit and term loans (the “Product”) to Prospective Borrowers through a Vaya microsite at https://quillfern.direct.vaya.finance/login. Vaya screens Prospective Borrowers for credit risk, makes offers of credit to those who qualify, and administers all credit it extends through its own platform. A Prospective Borrower who accepts an offer is a “Borrower”. Embedding Platform introduces interested Prospective Borrowers to Vaya and has no responsibility for or liability arising from any credit relationship between Vaya and a Borrower.
3. Linked Accounts
A Borrower may link a Quillfern Systems deposit account on Vaya’s platform to receive its advances (the “Linked Account”). Vaya disburses advances to the Linked Account and debits repayments from it.
4. Closing a Linked Account
Embedding Platform will notify Vaya in writing, in the manner set out in Section 11(d) of the Master Agreement, before it closes any Linked Account, whatever the reason for the closing. The Linked Account may close no earlier than the last business day of the calendar month following the month in which Embedding Platform sends that written notification, so that Vaya can move the Borrower’s line to another bank account at month end.
5. Term of Pilot SOW
This Pilot SOW is effective on the Effective Date of Pilot SOW listed above and terminates on December 1, 2024. Either Party may terminate it earlier, with or without cause, by written notification to the other Party. After termination, Vaya will make no new extension of credit under the Pilot, and any extension of credit then outstanding may remain outstanding and be repaid on its existing terms. Section 4 continues to apply to a Linked Account for as long as any extension of credit to its Borrower remains outstanding.
Executed by the Parties through DocuSign on October 10, 2023.
VAYA TECHNOLOGIES INC.
By: Sara W. Levine
Title: Co-Founder & CEO
QUILLFERN SYSTEMS
By: Corey I. Combs
Title: Co-Founder & CEO'
);

INSERT INTO gdocs.docs_documents (document_id, title, owner_email, shared_with_emails_json, visibility, body_text, style_runs_json, revision_id, drive_file_id, created_time, modified_time, text_style_runs_json) VALUES (
  'f_2f0ca31afcb9d502cb2818',
  'Vaya_Quillfern Systems_Pilot SOW',
  'Resource: 2595143922388875826',
  '["corey.combs2@gmail.com", "david.a.black@quillfern.com", "michelle.hansen@quillfern.com"]',
  'domain',
  'PILOT STATEMENT OF WORK (“PILOT SOW”)
Effective Date of Pilot SOW: October 3, 2023
Parties: Vaya Technologies Inc. (“Vaya”) and Quillfern Systems (“Embedding Platform”)
Effective Date of Master Agreement: October 3, 2023
1. General
This Pilot SOW is executed pursuant to the Master Agreement between Vaya and Embedding Platform with the Effective Date of Master Agreement listed above (the “Master Agreement”). This Pilot SOW, in combination with the Master Agreement, is an Agreement as defined in the Master Agreement, and it incorporates and is subject to all of the terms and conditions of the Master Agreement. Capitalized terms not defined here have the meanings given in the Master Agreement.
2. Description of Pilot
Vaya will offer unsecured revolving lines of credit and term loans (the “Product”) to Prospective Borrowers through a Vaya microsite at https://quillfern.direct.vaya.finance/login. Vaya screens Prospective Borrowers for credit risk, makes offers of credit to those who qualify, and administers all credit it extends through its own platform. A Prospective Borrower who accepts an offer is a “Borrower”. Embedding Platform introduces interested Prospective Borrowers to Vaya and has no responsibility for or liability arising from any credit relationship between Vaya and a Borrower.
3. Linked Accounts
A Borrower may link a Quillfern Systems deposit account on Vaya’s platform to receive its advances (the “Linked Account”). Vaya disburses advances to the Linked Account and debits repayments from it.
4. Closing a Linked Account
Embedding Platform will notify Vaya in writing, in the manner set out in Section 11(d) of the Master Agreement, before it closes any Linked Account, whatever the reason for the closing. The Linked Account may close no earlier than the last business day of the calendar month following the month in which Embedding Platform sends that written notification, so that Vaya can move the Borrower’s line to another bank account at month end.
5. Term of Pilot SOW
This Pilot SOW is effective on the Effective Date of Pilot SOW listed above and terminates on December 1, 2024. Either Party may terminate it earlier, with or without cause, by written notification to the other Party. After termination, Vaya will make no new extension of credit under the Pilot, and any extension of credit then outstanding may remain outstanding and be repaid on its existing terms. Section 4 continues to apply to a Linked Account for as long as any extension of credit to its Borrower remains outstanding.
Executed by the Parties through DocuSign on October 10, 2023.
VAYA TECHNOLOGIES INC.
By: Sara W. Levine
Title: Co-Founder & CEO
QUILLFERN SYSTEMS
By: Corey I. Combs
Title: Co-Founder & CEO',
  '[{"start": 0, "end": 37, "named_style": "TITLE", "list_id": null, "list_nesting": 0}, {"start": 221, "end": 231, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 700, "end": 723, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 1307, "end": 1325, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 1526, "end": 1553, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 1990, "end": 2010, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}]',
  '2f0ca31afc',
  'f_2f0ca31afcb9d502cb2818',
  '2023-10-11T02:31:06+00:00',
  '2023-10-11T02:34:52+00:00',
  '[]'
);

-- Linear PRO-362 (base, David, 2024-03-01): why the ticket matters, pointing at section 4 of the Pilot SOW
UPDATE linear.linear_issues SET description = '**Business Context:**

We currently have a partner call Vaya that our customers use to access Line of Credit and Term Loan offerings. Users who are approved for either of these offers can only access the funds from a Quillfern Systems deposit account. If they do not have one, they''ll have to open one. 

The process today works like this:

* Customers discover Vaya via the /Funding page of our app
* They select an option and then are taken to [https://quillfern.direct.vaya.finance/login](https://quillfern.direct.vaya.finance/login) where they set up an account and go through Vaya''s application
  * You can see Vayas application here: [https://www.loom.com/share/288f86191ec84da0ac17379c3593be0a](https://www.loom.com/share/288f86191ec84da0ac17379c3593be0a)
* Once their application is approved, Vaya informs the customer that they need to connect their Quillfern Systems deposit account to Vaya.
  * If they do not have a deposit account, we need to send them the terms and conditions via EMAIL, have them explicitly accept them, open the account for them manually, and then inform them to link their account to Vaya
* Once this process is done, they can access their Line of Credit/Term loan funds from their Quillfern Systems deposit account.

**Why this matters:**

* A borrower''s draws only go into their linked Quillfern Systems deposit account, so closing that account cuts them off from their line.
* Under our pilot SOW with Vaya, we have to give Vaya written notice before we close a linked account and wait out the period the SOW sets before it can close.
* Right now we can''t see in our app which deposit accounts have a Vaya line linked, only Vaya can, so until this ships any deposit account we close (fraud, inactivity, a customer asking) has to be treated as linked. Showing the loan details in our app fixes that.' WHERE id = 'b6633a4e-9640-463c-99e8-18ea362206ec';
-- Slack DM Michelle and Corey (D03HMBC11DK): Corey's ask, Sunday 2024-04-07 19:38
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  'bd6d2157cf3c072eec25c1914a186d97',
  '1712518694.552971',
  'D03HMBC11DK',
  'message',
  'UMQQFP6BKKN',
  'memo''s going out to investors tonight. deposit accounts close along with everything else. david started a wind-down sheet for them before he left, it''s in drive and shared with you. can you take it over and fix whatever needs fixing? owners should match the who owns what page in notion now that we''re three <https://www.notion.so/Quillfern%20Systems/Who-owns-what-from-April-8-2024-f3f11e0e2306485a90d8b86e203d2f63> i''m assuming anthony''s withdraw button went out with this week''s release like david planned, so customers can move their own money out with it before we close them. i want this wrapped up as fast as we can. open a linear issue for the bulk close so anthony has it, and dm me the dates plus anything that''s changed from david''s plan once it''s set',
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
  '2024-04-07T19:38:14+00:00',
  NULL,
  NULL,
  NULL,
  'f4169315-ca37-41c2-be03-ba1ab633c0a6',
  NULL,
  '{"blocks": [{"block_id": "toCwT", "elements": [{"elements": [{"text": "memo''s going out to investors tonight. deposit accounts close along with everything else. david started a wind-down sheet for them before he left, it''s in drive and shared with you. can you take it over and fix whatever needs fixing? owners should match the who owns what page in notion now that we''re three ", "type": "text"}, {"type": "link", "url": "https://www.notion.so/Quillfern%20Systems/Who-owns-what-from-April-8-2024-f3f11e0e2306485a90d8b86e203d2f63"}, {"text": " i''m assuming anthony''s withdraw button went out with this week''s release like david planned, so customers can move their own money out with it before we close them. i want this wrapped up as fast as we can. open a linear issue for the bulk close so anthony has it, and dm me the dates plus anything that''s changed from david''s plan once it''s set", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

COMMIT;
