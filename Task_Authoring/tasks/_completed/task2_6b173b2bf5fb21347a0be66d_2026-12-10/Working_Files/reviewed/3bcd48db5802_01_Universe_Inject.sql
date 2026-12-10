BEGIN;

DELETE FROM gsheets.sheets_sheets WHERE spreadsheet_id = 'f_2f400c2a36d236154f47fc';
DELETE FROM gsheets.sheets_spreadsheets WHERE spreadsheet_id = 'f_2f400c2a36d236154f47fc';
DELETE FROM gdocs.docs_documents WHERE document_id = 'f_20af86c7fa1816e750fa13';
DELETE FROM gdrive.drive_files WHERE id IN ('f_20af86c7fa1816e750fa13', 'f_2f400c2a36d236154f47fc');
DELETE FROM slack.slack_messages WHERE id IN ('0340cffca16e325e985ef03a11bc0145', '5074c7c063b433137992cecb921a7772', 'f120736605e7324cd0030975d97e02a6', '7bfaa1ace21925eab330be13f6431a5f', '60c11fafa5b7cdbe02012626791e9ef4', '3096f99b89bba1a736dd48613fc207e3', '50d8500e327d3a86b9a6dd0c64fe5c21', '0d9c228c91aaaefd6e8d085d28d2f4b0');

-- Google Doc: Upper90 closing checklist
INSERT INTO gdrive.drive_files (id, name, mime_type, parents_json, owner_email, shared_with_emails_json, shared_roles_json, visibility_role, shared_groups_json, visibility, owners_json, modified_time, created_time, size, trashed, explicitly_trashed, starred, content_path, web_view_link, icon_link, description, drive_id, shared_drive_id, content_text) VALUES (
  'f_20af86c7fa1816e750fa13',
  'Upper90 closing checklist',
  'application/vnd.google-apps.document',
  '["d_63cf8b35d9a8ee34f25728"]',
  'corey.combs2@gmail.com',
  '["betty.hamilton@quillfern.com"]',
  '[{"email": "betty.hamilton@quillfern.com", "role": "writer"}]',
  NULL,
  NULL,
  'private',
  '["corey.combs2@gmail.com"]',
  '2022-05-25 16:18:05+00',
  '2022-05-25 15:52:40+00',
  9412,
  FALSE,
  FALSE,
  FALSE,
  'corey.combs2@gmail.com/Upper90 closing checklist.docx',
  'https://drive.google.com/file/d/18n8uLpVPdD3KHJLUrDevMS75sjiJuhVMH-3XCV-h0bQ/view',
  NULL,
  NULL,
  '18n8uLpVPdD3KHJLUrDevMS75sjiJuhVMH-3XCV-h0bQ',
  NULL,
  'Upper90 closing checklist
Corey I. Combs - last updated May 25, 2022
Where we are
Final term sheet went to the board this morning (Upper90-Quillfern Systems - Term Sheet_vSent_Final). They dropped the board observer seat, so unless someone objects I''m signing this week. Upper90''s counsel starts on the loan and security agreement once it''s signed. Goal is to close and take the first draw before the end of June, which means everything on our side needs to be ready by June 10.
Signing
Term sheet signature (Corey) after board sign-off
Board consent approving the facility (Corey to circulate)
Officer''s certificate (Corey)
Conditions precedent to closing
Pulled from the term sheet:
Loan and security agreement, DACA on the controlled account, perfection certificate
Satisfactory confirmatory diligence by Upper90
Background checks on key management
Payment of fees due at closing
Insurance certificate with Upper90 as loss payee
Diligence requests
Bank statements for the last 12 months, operating and collections accounts (Corey)
Credit policy and the current UW model (Corey)
CC receivables tape as of May 31 (Corey)
Fully diluted cap table (Corey)
Org chart and people list (People tab in the Upper90 closing tracker)
Background checks
Upper90 runs its own checks on officers, so nothing is needed from us for me or Betty R. Hamilton. For the rest of key management they''ll rely on our Checkr reports and want a copy of each one in the data room. For us they''re treating key management as the officers plus whoever owns credit and underwriting decisions.
Everyone else on the people list just needs a yes or no on whether a check was run. No reports.
People list
The People tab in the tracker is copied over from the Q2 hiring plan. I''m adding sales and ops myself from Justworks. Betty R. Hamilton - can you take the credit row and the eng/data rows? For each one I need the name, how they''re engaged (W-2, 1099 or vendor) and where the background check stands.
Open items
Confirm the board observer seat is out of the LSA draft too, not just the term sheet'
);

INSERT INTO gdocs.docs_documents (document_id, title, owner_email, shared_with_emails_json, visibility, body_text, style_runs_json, revision_id, drive_file_id, created_time, modified_time, text_style_runs_json) VALUES (
  'f_20af86c7fa1816e750fa13',
  'Upper90 closing checklist',
  'corey.combs2@gmail.com',
  '["betty.hamilton@quillfern.com"]',
  'private',
  'Upper90 closing checklist
Corey I. Combs - last updated May 25, 2022
Where we are
Final term sheet went to the board this morning (Upper90-Quillfern Systems - Term Sheet_vSent_Final). They dropped the board observer seat, so unless someone objects I''m signing this week. Upper90''s counsel starts on the loan and security agreement once it''s signed. Goal is to close and take the first draw before the end of June, which means everything on our side needs to be ready by June 10.
Signing
Term sheet signature (Corey) after board sign-off
Board consent approving the facility (Corey to circulate)
Officer''s certificate (Corey)
Conditions precedent to closing
Pulled from the term sheet:
Loan and security agreement, DACA on the controlled account, perfection certificate
Satisfactory confirmatory diligence by Upper90
Background checks on key management
Payment of fees due at closing
Insurance certificate with Upper90 as loss payee
Diligence requests
Bank statements for the last 12 months, operating and collections accounts (Corey)
Credit policy and the current UW model (Corey)
CC receivables tape as of May 31 (Corey)
Fully diluted cap table (Corey)
Org chart and people list (People tab in the Upper90 closing tracker)
Background checks
Upper90 runs its own checks on officers, so nothing is needed from us for me or Betty R. Hamilton. For the rest of key management they''ll rely on our Checkr reports and want a copy of each one in the data room. For us they''re treating key management as the officers plus whoever owns credit and underwriting decisions.
Everyone else on the people list just needs a yes or no on whether a check was run. No reports.
People list
The People tab in the tracker is copied over from the Q2 hiring plan. I''m adding sales and ops myself from Justworks. Betty R. Hamilton - can you take the credit row and the eng/data rows? For each one I need the name, how they''re engaged (W-2, 1099 or vendor) and where the background check stands.
Open items
Confirm the board observer seat is out of the LSA draft too, not just the term sheet',
  '[{"start": 0, "end": 25, "named_style": "TITLE", "list_id": null, "list_nesting": 0}, {"start": 69, "end": 81, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 479, "end": 486, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 487, "end": 536, "named_style": "NORMAL_TEXT", "list_id": "list_1", "list_nesting": 1}, {"start": 537, "end": 594, "named_style": "NORMAL_TEXT", "list_id": "list_1", "list_nesting": 1}, {"start": 595, "end": 624, "named_style": "NORMAL_TEXT", "list_id": "list_1", "list_nesting": 1}, {"start": 625, "end": 656, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 685, "end": 768, "named_style": "NORMAL_TEXT", "list_id": "list_2", "list_nesting": 1}, {"start": 769, "end": 815, "named_style": "NORMAL_TEXT", "list_id": "list_2", "list_nesting": 1}, {"start": 816, "end": 851, "named_style": "NORMAL_TEXT", "list_id": "list_2", "list_nesting": 1}, {"start": 852, "end": 882, "named_style": "NORMAL_TEXT", "list_id": "list_2", "list_nesting": 1}, {"start": 883, "end": 931, "named_style": "NORMAL_TEXT", "list_id": "list_2", "list_nesting": 1}, {"start": 932, "end": 950, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 951, "end": 1033, "named_style": "NORMAL_TEXT", "list_id": "list_3", "list_nesting": 1}, {"start": 1034, "end": 1080, "named_style": "NORMAL_TEXT", "list_id": "list_3", "list_nesting": 1}, {"start": 1081, "end": 1121, "named_style": "NORMAL_TEXT", "list_id": "list_3", "list_nesting": 1}, {"start": 1122, "end": 1153, "named_style": "NORMAL_TEXT", "list_id": "list_3", "list_nesting": 1}, {"start": 1154, "end": 1223, "named_style": "NORMAL_TEXT", "list_id": "list_3", "list_nesting": 1}, {"start": 1224, "end": 1241, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 1657, "end": 1668, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 1969, "end": 1979, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 1980, "end": 2064, "named_style": "NORMAL_TEXT", "list_id": "list_4", "list_nesting": 1}]',
  '20af86c7fa',
  'f_20af86c7fa1816e750fa13',
  '2022-05-25 15:52:40+00',
  '2022-05-25 16:18:05+00',
  '[]'
);

-- Google Sheet: Upper90 closing tracker
INSERT INTO gdrive.drive_files (id, name, mime_type, parents_json, owner_email, shared_with_emails_json, shared_roles_json, visibility_role, shared_groups_json, visibility, owners_json, modified_time, created_time, size, trashed, explicitly_trashed, starred, content_path, web_view_link, icon_link, description, drive_id, shared_drive_id, content_text) VALUES (
  'f_2f400c2a36d236154f47fc',
  'Upper90 closing tracker',
  'application/vnd.google-apps.spreadsheet',
  '["d_63cf8b35d9a8ee34f25728"]',
  'corey.combs2@gmail.com',
  '["betty.hamilton@quillfern.com"]',
  '[{"email": "betty.hamilton@quillfern.com", "role": "writer"}]',
  NULL,
  NULL,
  'private',
  '["corey.combs2@gmail.com"]',
  '2022-05-25 16:16:47+00',
  '2022-05-25 16:01:13+00',
  11806,
  FALSE,
  FALSE,
  FALSE,
  'corey.combs2@gmail.com/Upper90 closing tracker.xlsx',
  'https://drive.google.com/file/d/1xvUXczelDmNSheMKiie07wv27KtMIr6R-yBnIKtce4e/view',
  NULL,
  NULL,
  '1xvUXczelDmNSheMKiie07wv27KtMIr6R-yBnIKtce4e',
  NULL,
  'Item,Owner,Status,Target,Notes
Term sheet signature,Corey,Waiting on board,5/27,
Board consent approving facility,Corey,Drafting,5/31,
Officer''s certificate,Corey,Not started,6/10,
Loan and security agreement,Upper90 counsel,Not started,6/10,Starts after TS is signed
DACA - controlled account,Corey,Not started,6/10,
Perfection certificate,Corey,Not started,6/10,
Insurance certificate (loss payee),Corey,Not started,6/10,
Background checks - key management,Corey / Betty,In progress,6/10,Checkr reports go in the data room
People list,Corey / Betty,In progress,6/3,People tab
Bank statements L12M,Corey,In progress,6/3,
Credit policy + UW model,Corey,Not started,6/3,
CC receivables tape,Corey,Not started,6/1,As of 5/31
Cap table (fully diluted),Corey,Not started,6/3,'
);

INSERT INTO gsheets.sheets_spreadsheets (spreadsheet_id, title, owner_email, shared_with_emails_json, visibility, drive_file_id, created_time, modified_time) VALUES (
  'f_2f400c2a36d236154f47fc',
  'Upper90 closing tracker',
  'corey.combs2@gmail.com',
  '["betty.hamilton@quillfern.com"]',
  'private',
  'f_2f400c2a36d236154f47fc',
  '2022-05-25 16:01:13+00',
  '2022-05-25 16:16:47+00'
);

INSERT INTO gsheets.sheets_sheets (spreadsheet_id, sheet_id, title, "index", row_count, column_count, grid_json) VALUES (
  'f_2f400c2a36d236154f47fc',
  0,
  'Checklist',
  0,
  14,
  26,
  '[["Item", "Owner", "Status", "Target", "Notes", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Term sheet signature", "Corey", "Waiting on board", "5/27", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Board consent approving facility", "Corey", "Drafting", "5/31", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Officer''s certificate", "Corey", "Not started", "6/10", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Loan and security agreement", "Upper90 counsel", "Not started", "6/10", "Starts after TS is signed", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["DACA - controlled account", "Corey", "Not started", "6/10", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Perfection certificate", "Corey", "Not started", "6/10", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Insurance certificate (loss payee)", "Corey", "Not started", "6/10", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Background checks - key management", "Corey / Betty", "In progress", "6/10", "Checkr reports go in the data room", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["People list", "Corey / Betty", "In progress", "6/3", "People tab", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Bank statements L12M", "Corey", "In progress", "6/3", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Credit policy + UW model", "Corey", "Not started", "6/3", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["CC receivables tape", "Corey", "Not started", "6/1", "As of 5/31", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Cap table (fully diluted)", "Corey", "Not started", "6/3", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]]'
);

INSERT INTO gsheets.sheets_sheets (spreadsheet_id, sheet_id, title, "index", row_count, column_count, grid_json) VALUES (
  'f_2f400c2a36d236154f47fc',
  1,
  'People',
  1,
  5,
  26,
  '[["Area", "Role (Q2 plan)", "Planned as", "Name", "Engaged as (W-2 / 1099 / vendor)", "Background check", "Key management?", "Notes", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Credit", "Head of Credit Risk", "Full-time", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Engineering", "Summer engineering intern", "Intern (W-2)", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Data", "Data intern (dashboards)", "Intern (W-2)", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Sales / ops", "", "", "", "", "", "", "CC adding from Justworks", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]]'
);

-- Slack: replies under the 2022-02-12 #general background-check thread, and an April #recruiting thread
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '0340cffca16e325e985ef03a11bc0145',
  '1644847957.640929',
  'CAAJB5WSW',
  'message',
  'U7DLO2Z0RZ5',
  'done - the signature box is right at the end of the form',
  'd8f5c40d72759b287366db0e9509acc5',
  '1644706199.173069',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2022-02-14 14:12:37+00',
  NULL,
  NULL,
  NULL,
  '903c9cc9-50af-4c73-8a2f-7827a31ad891',
  NULL,
  '{"blocks": [{"block_id": "p6NP", "elements": [{"elements": [{"text": "done - the signature box is right at the end of the form", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UMQQFP6BKKN", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Anthony U. Stephens", "first_name": "Anthony U. Stephens", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Anthony U. Stephens", "real_name": "Anthony U. Stephens", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '5074c7c063b433137992cecb921a7772',
  '1644853205.993433',
  'CAAJB5WSW',
  'message',
  'UDMQBDEV1EW',
  'Filled it out, thanks for the heads up on the signature',
  'd8f5c40d72759b287366db0e9509acc5',
  '1644706199.173069',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2022-02-14 15:40:05+00',
  NULL,
  NULL,
  NULL,
  'c3194291-4f4a-4853-a226-b97b9bb75588',
  NULL,
  '{"blocks": [{"block_id": "w76", "elements": [{"elements": [{"text": "Filled it out, thanks for the heads up on the signature", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UMQQFP6BKKN", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Megan A. Martin", "first_name": "Megan A. Martin", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Megan A. Martin", "real_name": "Megan A. Martin", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  'f120736605e7324cd0030975d97e02a6',
  '1644857902.889848',
  'CAAJB5WSW',
  'message',
  'UFFHG1MGS6T',
  'Filled mine out this morning',
  'd8f5c40d72759b287366db0e9509acc5',
  '1644706199.173069',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2022-02-14 16:58:22+00',
  NULL,
  NULL,
  NULL,
  'c0b08148-25ce-4b86-bf55-ac3069f07aec',
  NULL,
  '{"blocks": [{"block_id": "tIy", "elements": [{"elements": [{"text": "Filled mine out this morning", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UMQQFP6BKKN", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "David A. Black", "first_name": "David A. Black", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "David A. Black", "real_name": "David A. Black", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '7bfaa1ace21925eab330be13f6431a5f',
  '1644874270.454854',
  'CAAJB5WSW',
  'message',
  'UZ2D7J19ILI',
  'done, took about 5 minutes',
  'd8f5c40d72759b287366db0e9509acc5',
  '1644706199.173069',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2022-02-14 21:31:10+00',
  NULL,
  NULL,
  NULL,
  '79c9d16d-b3a7-4a5b-b8b6-4baa04676ab6',
  NULL,
  '{"blocks": [{"block_id": "GqSf8", "elements": [{"elements": [{"text": "done, took about 5 minutes", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UMQQFP6BKKN", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Betty R. Hamilton", "first_name": "Betty R. Hamilton", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Betty R. Hamilton", "real_name": "Betty R. Hamilton", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '60c11fafa5b7cdbe02012626791e9ef4',
  '1645214807.013321',
  'CAAJB5WSW',
  'message',
  'UMQQFP6BKKN',
  'Checkr results are all back and everyone came back clear. Vincent T. Johns did his through the link in his offer email, so he''s covered too. PDFs are saved in Team &gt; Employees on the shared drive',
  'd8f5c40d72759b287366db0e9509acc5',
  '1644706199.173069',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2022-02-18 20:06:47+00',
  NULL,
  NULL,
  NULL,
  '90e29b94-8147-4c80-b14a-44f7e8fd4168',
  NULL,
  '{"blocks": [{"block_id": "ilVF7", "elements": [{"elements": [{"text": "Checkr results are all back and everyone came back clear. Vincent T. Johns did his through the link in his offer email, so he''s covered too. PDFs are saved in Team > Employees on the shared drive", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UMQQFP6BKKN", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '3096f99b89bba1a736dd48613fc207e3',
  '1650989649.970573',
  'C031JSXGXQS',
  'message',
  'UMQQFP6BKKN',
  'Data intern for the dashboards project - down to 2. Malik R. Donnelly is my top pick (GA Tech, built the internal reporting dashboards for his campus job). <@UZ2D7J19ILI> can you do a 30-min technical chat with him this week?',
  NULL,
  '1650989649.970573',
  2,
  2,
  '1651067300.726099',
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2022-04-26 16:14:09+00',
  NULL,
  NULL,
  NULL,
  'fbde9c38-cb8e-4f8a-b290-992dcf3694f0',
  NULL,
  '{"blocks": [{"block_id": "ysf2", "elements": [{"elements": [{"text": "Data intern for the dashboards project - down to 2. Malik R. Donnelly is my top pick (GA Tech, built the internal reporting dashboards for his campus job). ", "type": "text"}, {"type": "user", "user_id": "UZ2D7J19ILI"}, {"text": " can you do a 30-min technical chat with him this week?", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '50d8500e327d3a86b9a6dd0c64fe5c21',
  '1650992632.232296',
  'C031JSXGXQS',
  'message',
  'UZ2D7J19ILI',
  'yep, send him my calendly',
  '3096f99b89bba1a736dd48613fc207e3',
  '1650989649.970573',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2022-04-26 17:03:52+00',
  NULL,
  NULL,
  NULL,
  'cd3ec23f-eeec-4f57-ae5b-0fde43ef1f8d',
  NULL,
  '{"blocks": [{"block_id": "GjU7q", "elements": [{"elements": [{"text": "yep, send him my calendly", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UMQQFP6BKKN", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Betty R. Hamilton", "first_name": "Betty R. Hamilton", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Betty R. Hamilton", "real_name": "Betty R. Hamilton", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '0d9c228c91aaaefd6e8d085d28d2f4b0',
  '1651067300.726099',
  'C031JSXGXQS',
  'message',
  'UMQQFP6BKKN',
  'done - he''s booked for Thursday afternoon',
  '3096f99b89bba1a736dd48613fc207e3',
  '1650989649.970573',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2022-04-27 13:48:20+00',
  NULL,
  NULL,
  NULL,
  '688c2751-7590-4efe-9cce-d1604bb517e3',
  NULL,
  '{"blocks": [{"block_id": "9OWJ", "elements": [{"elements": [{"text": "done - he''s booked for Thursday afternoon", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UMQQFP6BKKN", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

-- The #general thread parent: its counts and latest reply follow the new replies (absolute values, re-runnable)
UPDATE slack.slack_messages SET reply_count = 6, reply_users_count = 5, latest_reply = '1645214807.013321' WHERE id = 'd8f5c40d72759b287366db0e9509acc5';

COMMIT;
