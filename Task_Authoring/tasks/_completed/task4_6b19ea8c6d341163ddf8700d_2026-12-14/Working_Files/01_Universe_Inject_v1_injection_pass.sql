BEGIN;

DELETE FROM gsheets.sheets_sheets WHERE spreadsheet_id = 'f_bb032bbc11cdf36dadd12a';
DELETE FROM gsheets.sheets_spreadsheets WHERE spreadsheet_id = 'f_bb032bbc11cdf36dadd12a';
DELETE FROM gdrive.drive_files WHERE id = 'f_bb032bbc11cdf36dadd12a';
DELETE FROM slack.slack_messages WHERE id IN ('e372b951baf738c08380c596da630c52', 'df50565ddb87d8e24b3f9d4dd0ea107a', 'bd6d2157cf3c072eec25c1914a186d97');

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
2,Customers move their money out with Withdraw Money in the app,Customers,by Fri 4/19/2024,Withdraw Money (ENG-3047) goes out with this week''s release,,,,,,,,,,,,,,,,,,,,,
3,Bulk close all deposit accounts through the Unit API,David A. Black,Mon 4/22/2024,Unit: two weeks'' notice is standard for a wind-down,,,,,,,,,,,,,,,,,,,,,
4,Check every account shows Closed in the Unit dashboard,David A. Black,Tue 4/23/2024,,,,,,,,,,,,,,,,,,,,,,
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
  8,
  26,
  '[["Deposit account wind-down", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Draft by David A. Black, 4/3/2024. All funded deposit accounts on Unit close as part of the shutdown.", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["#", "Step", "Owner", "Date", "Notes", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["1", "Email every deposit customer that their account is closing and that they need to move their money out", "David A. Black", "Mon 4/8/2024", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["2", "Customers move their money out with Withdraw Money in the app", "Customers", "by Fri 4/19/2024", "Withdraw Money (ENG-3047) goes out with this week''s release", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["3", "Bulk close all deposit accounts through the Unit API", "David A. Black", "Mon 4/22/2024", "Unit: two weeks'' notice is standard for a wind-down", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["4", "Check every account shows Closed in the Unit dashboard", "David A. Black", "Tue 4/23/2024", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]]'
);

-- Slack DM Michelle and David (D03HQ960N6N): David's reply of 2024-04-04 16:41 under his 2024-04-02 14:28 message
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  'e372b951baf738c08380c596da630c52',
  '1712248887.306519',
  'D03HQ960N6N',
  'message',
  'UFFHG1MGS6T',
  'one more thing before I go. re shutting down banking, Zachary got back to me after checking with Thread''s compliance team: they need at least 30 days between the email to customers and closing the accounts, and they have to approve that email before it goes out. so the 2 weeks I put down is wrong, sorry, didn''t get to fix it',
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
  '{"blocks": [{"block_id": "VOLAs", "elements": [{"elements": [{"text": "one more thing before I go. re shutting down banking, Zachary got back to me after checking with Thread''s compliance team: they need at least 30 days between the email to customers and closing the accounts, and they have to approve that email before it goes out. so the 2 weeks I put down is wrong, sorry, didn''t get to fix it", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UFFHG1MGS6T", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "David A. Black", "first_name": "David A. Black", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "David A. Black", "real_name": "David A. Black", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

UPDATE slack.slack_messages SET thread_ts_legacy = '1712068115.944529', reply_count = 1, reply_users_count = 1, latest_reply = '1712248887.306519', metadata_json = '{"blocks": [{"block_id": "Be4yc", "elements": [{"elements": [{"text": "After 10 years of back and forth it looks like ", "type": "text"}, {"text": "we’re", "type": "text"}, {"text": " good to submit our premium banking tiers to thread ", "type": "text"}, {"name": "pray", "type": "emoji", "unicode": "1f64f"}, {"text": " ", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "is_locked": false, "replies": [{"ts": "1712248887.306519", "user": "UFFHG1MGS6T"}], "reply_users": ["UFFHG1MGS6T"], "source_team": "TAA29N4F3", "subscribed": false, "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "David A. Black", "first_name": "David A. Black", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "David A. Black", "real_name": "David A. Black", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}' WHERE id = '9a143594085c93b852601e8b8d747b29';

-- Slack DM Michelle and Anthony (D06295B7KU5): Anthony's reply of 2024-04-05 13:41 under his 2024-04-02 13:17 message
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  'df50565ddb87d8e24b3f9d4dd0ea107a',
  '1712324512.770483',
  'D06295B7KU5',
  'message',
  'UD74NLH6T40',
  'update on this one since things got hectic: it''s been merged to master since 4/3 but it never got pushed to prod, nothing was deployed after thursday. so for now it only works on staging, and it needs your sign off before we push it',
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
  '{"blocks": [{"block_id": "hhN1R", "elements": [{"elements": [{"text": "update on this one since things got hectic: it''s been merged to master since 4/3 but it never got pushed to prod, nothing was deployed after thursday. so for now it only works on staging, and it needs your sign off before we push it", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UD74NLH6T40", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Anthony N. Tran", "first_name": "Anthony N. Tran", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Anthony N. Tran", "real_name": "Anthony N. Tran", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

UPDATE slack.slack_messages SET thread_ts_legacy = '1712063873.025679', reply_count = 1, reply_users_count = 1, latest_reply = '1712324512.770483', metadata_json = '{"blocks": [{"block_id": "QUW5N", "elements": [{"elements": [{"text": "Hi Michelle J. Hansen, I''ve got a dental appointment today and I may miss standup.\nI''m going to wrap up this ", "type": "text"}, {"text": "ticket", "type": "link", "url": "https://linear.app/Quillfern%20Systems/issue/ENG-3047/allow-customers-to-withdraw-funds-from-their-deposit-account"}, {"text": " today (slightly blocked - need Tara U. Davis to clarify something for me there), and push my first PR to the mobile repo today ( I see i have spike ticket for it, i wanna bootstrap the expo project today and push it in to have a feel, then I''ll work on the spike)", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "is_locked": false, "replies": [{"ts": "1712324512.770483", "user": "UD74NLH6T40"}], "reply_users": ["UD74NLH6T40"], "source_team": "TAA29N4F3", "subscribed": false, "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Anthony N. Tran", "first_name": "Anthony N. Tran", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Anthony N. Tran", "real_name": "Anthony N. Tran", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}' WHERE id = 'a1503cc15c0fd2d8d2a4071015a9de85';

-- Slack DM Michelle and Corey (D03HMBC11DK): Corey's ask, Sunday 2024-04-07 19:38
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  'bd6d2157cf3c072eec25c1914a186d97',
  '1712518694.552971',
  'D03HMBC11DK',
  'message',
  'UMQQFP6BKKN',
  'memo''s going out to investors tonight. deposit accounts close along with everything else. david started a wind-down sheet for them before he left, it''s in drive and shared with you. can you take it over? fix whatever needs fixing with the owners, and add anything that''s missing. i''m assuming anthony''s withdraw button went out with this week''s release like david planned, so customers can move their own money out before we close them. open a linear issue for anything eng has to do and dm me the dates once it''s set',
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
  '{"blocks": [{"block_id": "toCwT", "elements": [{"elements": [{"text": "memo''s going out to investors tonight. deposit accounts close along with everything else. david started a wind-down sheet for them before he left, it''s in drive and shared with you. can you take it over? fix whatever needs fixing with the owners, and add anything that''s missing. i''m assuming anthony''s withdraw button went out with this week''s release like david planned, so customers can move their own money out before we close them. open a linear issue for anything eng has to do and dm me the dates once it''s set", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

COMMIT;
