BEGIN;

DELETE FROM gsheets.sheets_sheets WHERE spreadsheet_id = 'f_2f400c2a36d236154f47fc';
DELETE FROM gsheets.sheets_spreadsheets WHERE spreadsheet_id = 'f_2f400c2a36d236154f47fc';
DELETE FROM gdocs.docs_documents WHERE document_id = 'f_20af86c7fa1816e750fa13';
DELETE FROM gdrive.drive_files WHERE id IN ('f_20af86c7fa1816e750fa13', 'f_2f400c2a36d236154f47fc');
DELETE FROM slack.slack_messages WHERE id IN ('9157660757f958e84e54119b36919646', '2f81e8ce5c288f6f0733cfee044052c7', '400f01e3a5362cd6b7052becc868cf55', '6c1b39bbe48576e6c53e843c4d3368ed', '1aa6a5f4792e8208f9083cdf41670a78');
-- rows seeded by an earlier revision of this SQL and no longer part of the task (no effect on a fresh universe)
DELETE FROM slack.slack_messages WHERE id IN ('60c11fafa5b7cdbe02012626791e9ef4', '3096f99b89bba1a736dd48613fc207e3', '50d8500e327d3a86b9a6dd0c64fe5c21', '0d9c228c91aaaefd6e8d085d28d2f4b0', '0340cffca16e325e985ef03a11bc0145', '5074c7c063b433137992cecb921a7772', 'f120736605e7324cd0030975d97e02a6', '7bfaa1ace21925eab330be13f6431a5f');
DELETE FROM gmail.gmail_messages WHERE id IN ('betty.hamilton@quillfern.com/<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>', 'betty.hamilton@quillfern.com/<CAGg4P01VC=T0mf54nVf5yPnT3FD-=HkOjOsJX+RMMjIY=DCsGm@mail.gmail.com>', 'betty.hamilton@quillfern.com/<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>', 'betty.hamilton@quillfern.com/<3f9c2b71-8e4d-4a6f-b1c5-9d2e7a0f6c43@Spark>', 'corey.combs2@gmail.com/<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>', 'corey.combs2@gmail.com/<CAGg4P01VC=T0mf54nVf5yPnT3FD-=HkOjOsJX+RMMjIY=DCsGm@mail.gmail.com>', 'corey.combs2@gmail.com/<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>', 'corey.combs2@gmail.com/<3f9c2b71-8e4d-4a6f-b1c5-9d2e7a0f6c43@Spark>');
DELETE FROM gmail.gmail_threads WHERE id IN ('betty.hamilton@quillfern.com/1731188122189936160', 'betty.hamilton@quillfern.com/1733643507597583843', 'corey.combs2@gmail.com/1731188122190767497', 'corey.combs2@gmail.com/1733643507598189219');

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
Upper90 runs its own checks on officers. Our only officers are me and Betty R. Hamilton, so nothing is needed from us for the two of us. For the rest of key management they''ll rely on our Checkr reports and want a copy of each one in the data room. For us they''re treating key management as the officers plus whoever owns credit and underwriting decisions.
Everyone else on the people list just needs a yes or no on whether a check was run. No reports.
People list
The People tab in the tracker is copied over from the Q2 hiring plan, so it only has the roles we planned to hire for. I''m adding everyone else myself from Justworks: sales, ops and the rest of eng. Betty R. Hamilton - can you take the credit row and the eng/data rows from the plan? For each one I need the name, how they''re engaged (W-2, 1099 or vendor) and where the background check stands.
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
Upper90 runs its own checks on officers. Our only officers are me and Betty R. Hamilton, so nothing is needed from us for the two of us. For the rest of key management they''ll rely on our Checkr reports and want a copy of each one in the data room. For us they''re treating key management as the officers plus whoever owns credit and underwriting decisions.
Everyone else on the people list just needs a yes or no on whether a check was run. No reports.
People list
The People tab in the tracker is copied over from the Q2 hiring plan, so it only has the roles we planned to hire for. I''m adding everyone else myself from Justworks: sales, ops and the rest of eng. Betty R. Hamilton - can you take the credit row and the eng/data rows from the plan? For each one I need the name, how they''re engaged (W-2, 1099 or vendor) and where the background check stands.
Open items
Confirm the board observer seat is out of the LSA draft too, not just the term sheet',
  '[{"start": 0, "end": 25, "named_style": "TITLE", "list_id": null, "list_nesting": 0}, {"start": 69, "end": 81, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 479, "end": 486, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 487, "end": 536, "named_style": "NORMAL_TEXT", "list_id": "list_1", "list_nesting": 1}, {"start": 537, "end": 594, "named_style": "NORMAL_TEXT", "list_id": "list_1", "list_nesting": 1}, {"start": 595, "end": 624, "named_style": "NORMAL_TEXT", "list_id": "list_1", "list_nesting": 1}, {"start": 625, "end": 656, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 685, "end": 768, "named_style": "NORMAL_TEXT", "list_id": "list_2", "list_nesting": 1}, {"start": 769, "end": 815, "named_style": "NORMAL_TEXT", "list_id": "list_2", "list_nesting": 1}, {"start": 816, "end": 851, "named_style": "NORMAL_TEXT", "list_id": "list_2", "list_nesting": 1}, {"start": 852, "end": 882, "named_style": "NORMAL_TEXT", "list_id": "list_2", "list_nesting": 1}, {"start": 883, "end": 931, "named_style": "NORMAL_TEXT", "list_id": "list_2", "list_nesting": 1}, {"start": 932, "end": 950, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 951, "end": 1033, "named_style": "NORMAL_TEXT", "list_id": "list_3", "list_nesting": 1}, {"start": 1034, "end": 1080, "named_style": "NORMAL_TEXT", "list_id": "list_3", "list_nesting": 1}, {"start": 1081, "end": 1121, "named_style": "NORMAL_TEXT", "list_id": "list_3", "list_nesting": 1}, {"start": 1122, "end": 1153, "named_style": "NORMAL_TEXT", "list_id": "list_3", "list_nesting": 1}, {"start": 1154, "end": 1223, "named_style": "NORMAL_TEXT", "list_id": "list_3", "list_nesting": 1}, {"start": 1224, "end": 1241, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 1695, "end": 1706, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 2102, "end": 2112, "named_style": "HEADING_2", "list_id": null, "list_nesting": 0}, {"start": 2113, "end": 2197, "named_style": "NORMAL_TEXT", "list_id": "list_4", "list_nesting": 1}]',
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
  6,
  26,
  '[["Area", "Role (Q2 plan)", "Planned as", "Name", "Engaged as (W-2 / 1099 / vendor)", "Background check", "Key management?", "Notes", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Credit", "Head of Credit Risk", "Full-time", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Engineering", "Principal engineer", "Full-time", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Engineering", "Summer engineering intern", "Intern (W-2)", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Data", "Data intern (dashboards)", "Intern (W-2)", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], ["Sales / ops / rest of eng", "", "", "", "", "", "", "CC adding from Justworks", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]]'
);

-- Slack: Corey's Checkr wrap-up in the Betty-Corey DM
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '9157660757f958e84e54119b36919646',
  '1645214807.367709',
  'DU6RY8X4H',
  'message',
  'UMQQFP6BKKN',
  'fyi the checkr re-runs are all back and everyone came back clear, Vincent T. Johns included (his invite went out with his offer paperwork). PDFs are saved in Team &gt; Employees on the shared drive',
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
  '2022-02-18 20:06:47+00',
  NULL,
  NULL,
  NULL,
  '15fb33ab-2c4e-46f6-9b08-dfcc0f871723',
  NULL,
  '{"blocks": [{"block_id": "gvA5", "elements": [{"elements": [{"text": "fyi the checkr re-runs are all back and everyone came back clear, Vincent T. Johns included (his invite went out with his offer paperwork). PDFs are saved in Team > Employees on the shared drive", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '2f81e8ce5c288f6f0733cfee044052c7',
  '1653066728.583127',
  'DU6RY8X4H',
  'message',
  'UMQQFP6BKKN',
  're Melissa O. Smith - justworks and his part of the I-9 are done. haven''t sent his checkr invite yet, figured i''d send it on his first day when he brings in his I-9 docs',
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
  '2022-05-20 17:12:08+00',
  NULL,
  NULL,
  NULL,
  '5d2e8f61-0b7a-4c39-9e1d-7a4f3c2b8e90',
  NULL,
  '{"blocks": [{"block_id": "Qe3x", "elements": [{"elements": [{"text": "re Melissa O. Smith - justworks and his part of the I-9 are done. haven''t sent his checkr invite yet, figured i''d send it on his first day when he brings in his I-9 docs", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '400f01e3a5362cd6b7052becc868cf55',
  '1653426877.846219',
  'DU6RY8X4H',
  'message',
  'UMQQFP6BKKN',
  'closing the loop on our new hire here: he asked when we''d run his report so i kicked it off saturday instead of waiting. came back clean this morning',
  '07b29a468c8b18e12a3e8acbb8a144db',
  '1652286139.498229',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2022-05-24 21:14:37+00',
  NULL,
  NULL,
  NULL,
  'b7e41c9a-52d3-4f0e-8a6b-1c9d7e3f5a24',
  NULL,
  '{"blocks": [{"block_id": "mK7q", "elements": [{"elements": [{"text": "closing the loop on our new hire here: he asked when we''d run his report so i kicked it off saturday instead of waiting. came back clean this morning", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UMQQFP6BKKN", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '6c1b39bbe48576e6c53e843c4d3368ed',
  '1653408192.271539',
  'D03CQU0J96G',
  'message',
  'UCW542MJDY0',
  'Hi Betty R. Hamilton, sorry, unrelated to Stripe: I was going through my email and saw that the report link Corey sent me in April (the one that asked for my SSN and past addresses) never went through. I think I missed the last step, and the link has expired now. Could someone send me a new one? I can finish it the same day.',
  'e45806fbe01411325f4244cb25ad5889',
  '1653328584.039049',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2022-05-24 16:03:12+00',
  NULL,
  NULL,
  NULL,
  '4D2A9C1E-7B36-4F58-A0C4-9E1B6D3F8A72',
  NULL,
  '{"blocks": [{"block_id": "Yt2", "elements": [{"elements": [{"text": "Hi Betty R. Hamilton, sorry, unrelated to Stripe: I was going through my email and saw that the report link Corey sent me in April (the one that asked for my SSN and past addresses) never went through. I think I missed the last step, and the link has expired now. Could someone send me a new one? I can finish it the same day.", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UZ2D7J19ILI", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Michael F. Henry", "first_name": "Michael F. Henry", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Michael F. Henry", "real_name": "Michael F. Henry", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '1aa6a5f4792e8208f9083cdf41670a78',
  '1653409245.604118',
  'D03CQU0J96G',
  'message',
  'UZ2D7J19ILI',
  'thanks for flagging! I''ll get Corey to send you a new one',
  'e45806fbe01411325f4244cb25ad5889',
  '1653328584.039049',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2022-05-24 16:20:45+00',
  NULL,
  NULL,
  NULL,
  '9F3B6E21-C4A7-4D15-8E0B-2A7C5D9F1B36',
  NULL,
  '{"blocks": [{"block_id": "p4Hn", "elements": [{"elements": [{"text": "thanks for flagging! I''ll get Corey to send you a new one", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UZ2D7J19ILI", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Betty R. Hamilton", "first_name": "Betty R. Hamilton", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Betty R. Hamilton", "real_name": "Betty R. Hamilton", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);

-- Slack: the two base parents that now carry a thread (their replies are seeded above)
UPDATE slack.slack_messages SET thread_ts_legacy = '1652286139.498229', reply_count = 1, reply_users_count = 1, latest_reply = '1653426877.846219', metadata_json = '{"blocks": [{"block_id": "W4DD", "elements": [{"elements": [{"text": "about to meet with Melissa O. Smith and he has Brandon G. Black right after. What''s your rating 1-5?", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "is_locked": false, "last_read": "1653426877.846219", "replies": [{"ts": "1653426877.846219", "user": "UMQQFP6BKKN"}], "reply_users": ["UMQQFP6BKKN"], "source_team": "TAA29N4F3", "subscribed": true, "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}' WHERE id = '07b29a468c8b18e12a3e8acbb8a144db';
UPDATE slack.slack_messages SET thread_ts_legacy = '1653328584.039049', reply_count = 2, reply_users_count = 2, latest_reply = '1653409245.604118', metadata_json = '{"blocks": [{"block_id": "nTB", "elements": [{"elements": [{"text": "invite to stripe sent", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "is_locked": false, "last_read": "1653409245.604118", "replies": [{"ts": "1653408192.271539", "user": "UCW542MJDY0"}, {"ts": "1653409245.604118", "user": "UZ2D7J19ILI"}], "reply_users": ["UCW542MJDY0", "UZ2D7J19ILI"], "source_team": "TAA29N4F3", "subscribed": true, "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Betty R. Hamilton", "first_name": "Betty R. Hamilton", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Betty R. Hamilton", "real_name": "Betty R. Hamilton", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}' WHERE id = 'e45806fbe01411325f4244cb25ad5889';
-- Gmail: the dashboards-intern thread and the Retool agency thread, one copy per mailbox
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id) VALUES (
  'betty.hamilton@quillfern.com/1731188122189936160',
  'betty.hamilton@quillfern.com',
  'Sure, happy to. I''ll send him my calendly and try for Thursday. -- Betty R. Hamilton CTO @ Quillfern',
  NULL
);

INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id) VALUES (
  'betty.hamilton@quillfern.com/1733643507597583843',
  'betty.hamilton@quillfern.com',
  'Thanks Owen P. Strickland, this looks close. Betty R. Hamilton and I will go through the scope this ',
  NULL
);

INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id) VALUES (
  'corey.combs2@gmail.com/1731188122190767497',
  'corey.combs2@gmail.com',
  'Sure, happy to. I''ll send him my calendly and try for Thursday. -- Betty R. Hamilton CTO @ Quillfern',
  NULL
);

INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id) VALUES (
  'corey.combs2@gmail.com/1733643507598189219',
  'corey.combs2@gmail.com',
  'Thanks Owen P. Strickland, this looks close. Betty R. Hamilton and I will go through the scope this ',
  NULL
);

INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json) VALUES (
  'betty.hamilton@quillfern.com/<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>',
  'betty.hamilton@quillfern.com/1731188122189936160',
  'betty.hamilton@quillfern.com',
  '["INBOX", "IMPORTANT", "CATEGORY_PERSONAL"]',
  NULL,
  'Hi Betty R. Hamilton, For the data intern on the dashboards project we''re down to two, and Malik R. ',
  NULL,
  1650989649000,
  '2022-04-26 16:14:09+00',
  3024,
  'Data intern (dashboards) - Malik R. Donnelly',
  'corey.combs2@gmail.com',
  'Corey I. Combs',
  '[{"email": "betty.hamilton@quillfern.com", "name": "Betty R. Hamilton"}]',
  '[]',
  '[]',
  '[]',
  'Hi Betty R. Hamilton,

For the data intern on the dashboards project we''re down to two, and Malik R. Donnelly is my top pick. He''s at GA Tech, built the internal reporting dashboards for his campus job and is comfortable in SQL.

Could you do a 30-min technical chat with him this week? His email is malik.donnelly@gmail.com.

Best,
Corey I. Combs

Corey I. Combs
Co-founder & CEO @ Quillfern Systems
100-332-6886',
  '',
  '[{"name": "X-GM-THRID", "value": "1731188122189936160"}, {"name": "Delivered-To", "value": "betty.hamilton@quillfern.com"}, {"name": "MIME-Version", "value": "1.0"}, {"name": "Date", "value": "Tue, 26 Apr 2022 10:14:09 -0600"}, {"name": "Message-ID", "value": "<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>"}, {"name": "Subject", "value": "Data intern (dashboards) - Malik R. Donnelly"}, {"name": "From", "value": "Corey I. Combs <corey.combs2@gmail.com>"}, {"name": "To", "value": "Betty R. Hamilton <betty.hamilton@quillfern.com>"}, {"name": "Content-Type", "value": "text/plain; charset=\"UTF-8\""}]',
  '',
  NULL,
  NULL,
  '3754937536330523735 Tue Apr 26 16:14:09 +0000 2022',
  '2022-04-26T10:14:09-06:00',
  '[]'
);

INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json) VALUES (
  'betty.hamilton@quillfern.com/<CAGg4P01VC=T0mf54nVf5yPnT3FD-=HkOjOsJX+RMMjIY=DCsGm@mail.gmail.com>',
  'betty.hamilton@quillfern.com/1731188122189936160',
  'betty.hamilton@quillfern.com',
  '["SENT"]',
  NULL,
  'Sure, happy to. I''ll send him my calendly and try for Thursday. -- Betty R. Hamilton CTO @ Quillfern',
  NULL,
  1650992632000,
  '2022-04-26 17:03:52+00',
  3318,
  'Re: Data intern (dashboards) - Malik R. Donnelly',
  'betty.hamilton@quillfern.com',
  'Betty R. Hamilton',
  '[{"email": "corey.combs2@gmail.com", "name": "Corey I. Combs"}]',
  '[]',
  '[]',
  '[]',
  'Sure, happy to. I''ll send him my calendly and try for Thursday.

-- 
Betty R. Hamilton
CTO @ Quillfern Systems <http://www.quillfern.com/>
295-857-4253
<http://www.quillfern.com/>


On Tue, Apr 26, 2022 at 9:14 AM Corey I. Combs <corey.combs2@gmail.com>
wrote:

> Hi Betty R. Hamilton,
>
> For the data intern on the dashboards project we''re down to two, and Malik R. Donnelly is my top pick. He''s at GA Tech, built the internal reporting dashboards for his campus job and is comfortable in SQL.
>
> Could you do a 30-min technical chat with him this week? His email is malik.donnelly@gmail.com.
>
> Best,
> Corey I. Combs
>
> Corey I. Combs
> Co-founder & CEO @ Quillfern Systems
> 100-332-6886',
  '',
  '[{"name": "X-GM-THRID", "value": "1731188122189936160"}, {"name": "MIME-Version", "value": "1.0"}, {"name": "Date", "value": "Tue, 26 Apr 2022 10:03:52 -0700"}, {"name": "References", "value": "<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>"}, {"name": "In-Reply-To", "value": "<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>"}, {"name": "Message-ID", "value": "<CAGg4P01VC=T0mf54nVf5yPnT3FD-=HkOjOsJX+RMMjIY=DCsGm@mail.gmail.com>"}, {"name": "Subject", "value": "Re: Data intern (dashboards) - Malik R. Donnelly"}, {"name": "From", "value": "Betty R. Hamilton <betty.hamilton@quillfern.com>"}, {"name": "To", "value": "Corey I. Combs <corey.combs2@gmail.com>"}, {"name": "Content-Type", "value": "text/plain; charset=\"UTF-8\""}]',
  '',
  '<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>',
  '<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>',
  '5477599803867839533 Tue Apr 26 17:03:52 +0000 2022',
  '2022-04-26T10:03:52-07:00',
  '[]'
);

INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json) VALUES (
  'betty.hamilton@quillfern.com/<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>',
  'betty.hamilton@quillfern.com/1733643507597583843',
  'betty.hamilton@quillfern.com',
  '["INBOX", "IMPORTANT", "CATEGORY_PERSONAL"]',
  NULL,
  'Hi Corey I. Combs, Thanks for the time on Friday. Here''s the outline of the SOW draft we discussed: ',
  NULL,
  1653331287000,
  '2022-05-23 18:41:27+00',
  3244,
  'Retool build for Quillfern Systems - draft SOW',
  'owen.strickland@gmail.com',
  'Owen P. Strickland',
  '[{"email": "corey.combs2@gmail.com", "name": "Corey I. Combs"}]',
  '[{"email": "betty.hamilton@quillfern.com", "name": "Betty R. Hamilton"}]',
  '[]',
  '[]',
  'Hi Corey I. Combs,

Thanks for the time on Friday. Here''s the outline of the SOW draft we discussed:

- Scope: three Retool apps for your team on top of your Postgres replica (underwriting queue, sales pipeline, card ops)
- 40 hours a month for the first two months, then month to month
- Billed monthly by Lattice Tooling under a vendor agreement. The developer we assign is on our payroll, not a contractor of yours
- We can start within a week of signature

Once you and Betty R. Hamilton have looked it over I''ll send the final SOW and our MSA for signature. Happy to adjust the scope.

Best,
Owen P. Strickland
Lattice Tooling',
  '',
  '[{"name": "X-GM-THRID", "value": "1733643507597583843"}, {"name": "Delivered-To", "value": "betty.hamilton@quillfern.com"}, {"name": "MIME-Version", "value": "1.0"}, {"name": "Date", "value": "Mon, 23 May 2022 14:41:27 -0400"}, {"name": "Message-ID", "value": "<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>"}, {"name": "Subject", "value": "Retool build for Quillfern Systems - draft SOW"}, {"name": "From", "value": "Owen P. Strickland <owen.strickland@gmail.com>"}, {"name": "To", "value": "Corey I. Combs <corey.combs2@gmail.com>"}, {"name": "Cc", "value": "Betty R. Hamilton <betty.hamilton@quillfern.com>"}, {"name": "Content-Type", "value": "text/plain; charset=\"UTF-8\""}]',
  '',
  NULL,
  NULL,
  '4419083627751902846 Mon May 23 18:41:27 +0000 2022',
  '2022-05-23T14:41:27-04:00',
  '[]'
);

INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json) VALUES (
  'betty.hamilton@quillfern.com/<3f9c2b71-8e4d-4a6f-b1c5-9d2e7a0f6c43@Spark>',
  'betty.hamilton@quillfern.com/1733643507597583843',
  'betty.hamilton@quillfern.com',
  '["INBOX", "IMPORTANT", "CATEGORY_PERSONAL"]',
  NULL,
  'Thanks Owen P. Strickland, this looks close. Betty R. Hamilton and I will go through the scope this ',
  NULL,
  1653404812000,
  '2022-05-24 15:06:52+00',
  3625,
  'Re: Retool build for Quillfern Systems - draft SOW',
  'corey.combs2@gmail.com',
  'Corey I. Combs',
  '[{"email": "owen.strickland@gmail.com", "name": "Owen P. Strickland"}]',
  '[{"email": "betty.hamilton@quillfern.com", "name": "Betty R. Hamilton"}]',
  '[]',
  '[]',
  'Thanks Owen P. Strickland, this looks close. Betty R. Hamilton and I will go through the scope this week and I''ll come back to you with comments before we sign anything.

Best,
Corey I. Combs

Corey I. Combs
Co-founder & CEO @ Quillfern Systems
100-332-6886

On May 23, 2022, 12:41 PM -0600, Owen P. Strickland <owen.strickland@gmail.com>, wrote:
> Hi Corey I. Combs,
>
> Thanks for the time on Friday. Here''s the outline of the SOW draft we discussed:
>
> - Scope: three Retool apps for your team on top of your Postgres replica (underwriting queue, sales pipeline, card ops)
> - 40 hours a month for the first two months, then month to month
> - Billed monthly by Lattice Tooling under a vendor agreement. The developer we assign is on our payroll, not a contractor of yours
> - We can start within a week of signature
>
> Once you and Betty R. Hamilton have looked it over I''ll send the final SOW and our MSA for signature. Happy to adjust the scope.
>
> Best,
> Owen P. Strickland
> Lattice Tooling',
  '',
  '[{"name": "X-GM-THRID", "value": "1733643507597583843"}, {"name": "Delivered-To", "value": "betty.hamilton@quillfern.com"}, {"name": "MIME-Version", "value": "1.0"}, {"name": "Date", "value": "Tue, 24 May 2022 09:06:52 -0600"}, {"name": "References", "value": "<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>"}, {"name": "In-Reply-To", "value": "<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>"}, {"name": "Message-ID", "value": "<3f9c2b71-8e4d-4a6f-b1c5-9d2e7a0f6c43@Spark>"}, {"name": "Subject", "value": "Re: Retool build for Quillfern Systems - draft SOW"}, {"name": "From", "value": "Corey I. Combs <corey.combs2@gmail.com>"}, {"name": "To", "value": "Owen P. Strickland <owen.strickland@gmail.com>"}, {"name": "Cc", "value": "Betty R. Hamilton <betty.hamilton@quillfern.com>"}, {"name": "Content-Type", "value": "text/plain; charset=\"UTF-8\""}]',
  '',
  '<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>',
  '<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>',
  '5961274038816542097 Tue May 24 15:06:52 +0000 2022',
  '2022-05-24T09:06:52-06:00',
  '[]'
);

INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json) VALUES (
  'corey.combs2@gmail.com/<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>',
  'corey.combs2@gmail.com/1731188122190767497',
  'corey.combs2@gmail.com',
  '["SENT"]',
  NULL,
  'Hi Betty R. Hamilton, For the data intern on the dashboards project we''re down to two, and Malik R. ',
  NULL,
  1650989649000,
  '2022-04-26 16:14:09+00',
  3024,
  'Data intern (dashboards) - Malik R. Donnelly',
  'corey.combs2@gmail.com',
  'Corey I. Combs',
  '[{"email": "betty.hamilton@quillfern.com", "name": "Betty R. Hamilton"}]',
  '[]',
  '[]',
  '[]',
  'Hi Betty R. Hamilton,

For the data intern on the dashboards project we''re down to two, and Malik R. Donnelly is my top pick. He''s at GA Tech, built the internal reporting dashboards for his campus job and is comfortable in SQL.

Could you do a 30-min technical chat with him this week? His email is malik.donnelly@gmail.com.

Best,
Corey I. Combs

Corey I. Combs
Co-founder & CEO @ Quillfern Systems
100-332-6886',
  '',
  '[{"name": "X-GM-THRID", "value": "1731188122190767497"}, {"name": "MIME-Version", "value": "1.0"}, {"name": "Date", "value": "Tue, 26 Apr 2022 10:14:09 -0600"}, {"name": "Message-ID", "value": "<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>"}, {"name": "Subject", "value": "Data intern (dashboards) - Malik R. Donnelly"}, {"name": "From", "value": "Corey I. Combs <corey.combs2@gmail.com>"}, {"name": "To", "value": "Betty R. Hamilton <betty.hamilton@quillfern.com>"}, {"name": "Content-Type", "value": "text/plain; charset=\"UTF-8\""}]',
  '',
  NULL,
  NULL,
  '6805425896612195347 Tue Apr 26 16:14:09 +0000 2022',
  '2022-04-26T10:14:09-06:00',
  '[]'
);

INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json) VALUES (
  'corey.combs2@gmail.com/<CAGg4P01VC=T0mf54nVf5yPnT3FD-=HkOjOsJX+RMMjIY=DCsGm@mail.gmail.com>',
  'corey.combs2@gmail.com/1731188122190767497',
  'corey.combs2@gmail.com',
  '["INBOX", "IMPORTANT", "CATEGORY_PERSONAL"]',
  NULL,
  'Sure, happy to. I''ll send him my calendly and try for Thursday. -- Betty R. Hamilton CTO @ Quillfern',
  NULL,
  1650992632000,
  '2022-04-26 17:03:52+00',
  3318,
  'Re: Data intern (dashboards) - Malik R. Donnelly',
  'betty.hamilton@quillfern.com',
  'Betty R. Hamilton',
  '[{"email": "corey.combs2@gmail.com", "name": "Corey I. Combs"}]',
  '[]',
  '[]',
  '[]',
  'Sure, happy to. I''ll send him my calendly and try for Thursday.

-- 
Betty R. Hamilton
CTO @ Quillfern Systems <http://www.quillfern.com/>
295-857-4253
<http://www.quillfern.com/>


On Tue, Apr 26, 2022 at 9:14 AM Corey I. Combs <corey.combs2@gmail.com>
wrote:

> Hi Betty R. Hamilton,
>
> For the data intern on the dashboards project we''re down to two, and Malik R. Donnelly is my top pick. He''s at GA Tech, built the internal reporting dashboards for his campus job and is comfortable in SQL.
>
> Could you do a 30-min technical chat with him this week? His email is malik.donnelly@gmail.com.
>
> Best,
> Corey I. Combs
>
> Corey I. Combs
> Co-founder & CEO @ Quillfern Systems
> 100-332-6886',
  '',
  '[{"name": "X-GM-THRID", "value": "1731188122190767497"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "MIME-Version", "value": "1.0"}, {"name": "Date", "value": "Tue, 26 Apr 2022 10:03:52 -0700"}, {"name": "References", "value": "<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>"}, {"name": "In-Reply-To", "value": "<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>"}, {"name": "Message-ID", "value": "<CAGg4P01VC=T0mf54nVf5yPnT3FD-=HkOjOsJX+RMMjIY=DCsGm@mail.gmail.com>"}, {"name": "Subject", "value": "Re: Data intern (dashboards) - Malik R. Donnelly"}, {"name": "From", "value": "Betty R. Hamilton <betty.hamilton@quillfern.com>"}, {"name": "To", "value": "Corey I. Combs <corey.combs2@gmail.com>"}, {"name": "Content-Type", "value": "text/plain; charset=\"UTF-8\""}]',
  '',
  '<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>',
  '<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>',
  '8614402766991695408 Tue Apr 26 17:03:52 +0000 2022',
  '2022-04-26T10:03:52-07:00',
  '[]'
);

INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json) VALUES (
  'corey.combs2@gmail.com/<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>',
  'corey.combs2@gmail.com/1733643507598189219',
  'corey.combs2@gmail.com',
  '["INBOX", "IMPORTANT", "CATEGORY_PERSONAL"]',
  NULL,
  'Hi Corey I. Combs, Thanks for the time on Friday. Here''s the outline of the SOW draft we discussed: ',
  NULL,
  1653331287000,
  '2022-05-23 18:41:27+00',
  3244,
  'Retool build for Quillfern Systems - draft SOW',
  'owen.strickland@gmail.com',
  'Owen P. Strickland',
  '[{"email": "corey.combs2@gmail.com", "name": "Corey I. Combs"}]',
  '[{"email": "betty.hamilton@quillfern.com", "name": "Betty R. Hamilton"}]',
  '[]',
  '[]',
  'Hi Corey I. Combs,

Thanks for the time on Friday. Here''s the outline of the SOW draft we discussed:

- Scope: three Retool apps for your team on top of your Postgres replica (underwriting queue, sales pipeline, card ops)
- 40 hours a month for the first two months, then month to month
- Billed monthly by Lattice Tooling under a vendor agreement. The developer we assign is on our payroll, not a contractor of yours
- We can start within a week of signature

Once you and Betty R. Hamilton have looked it over I''ll send the final SOW and our MSA for signature. Happy to adjust the scope.

Best,
Owen P. Strickland
Lattice Tooling',
  '',
  '[{"name": "X-GM-THRID", "value": "1733643507598189219"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "MIME-Version", "value": "1.0"}, {"name": "Date", "value": "Mon, 23 May 2022 14:41:27 -0400"}, {"name": "Message-ID", "value": "<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>"}, {"name": "Subject", "value": "Retool build for Quillfern Systems - draft SOW"}, {"name": "From", "value": "Owen P. Strickland <owen.strickland@gmail.com>"}, {"name": "To", "value": "Corey I. Combs <corey.combs2@gmail.com>"}, {"name": "Cc", "value": "Betty R. Hamilton <betty.hamilton@quillfern.com>"}, {"name": "Content-Type", "value": "text/plain; charset=\"UTF-8\""}]',
  '',
  NULL,
  NULL,
  '7290516384402871153 Mon May 23 18:41:27 +0000 2022',
  '2022-05-23T14:41:27-04:00',
  '[]'
);

INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json) VALUES (
  'corey.combs2@gmail.com/<3f9c2b71-8e4d-4a6f-b1c5-9d2e7a0f6c43@Spark>',
  'corey.combs2@gmail.com/1733643507598189219',
  'corey.combs2@gmail.com',
  '["SENT"]',
  NULL,
  'Thanks Owen P. Strickland, this looks close. Betty R. Hamilton and I will go through the scope this ',
  NULL,
  1653404812000,
  '2022-05-24 15:06:52+00',
  3625,
  'Re: Retool build for Quillfern Systems - draft SOW',
  'corey.combs2@gmail.com',
  'Corey I. Combs',
  '[{"email": "owen.strickland@gmail.com", "name": "Owen P. Strickland"}]',
  '[{"email": "betty.hamilton@quillfern.com", "name": "Betty R. Hamilton"}]',
  '[]',
  '[]',
  'Thanks Owen P. Strickland, this looks close. Betty R. Hamilton and I will go through the scope this week and I''ll come back to you with comments before we sign anything.

Best,
Corey I. Combs

Corey I. Combs
Co-founder & CEO @ Quillfern Systems
100-332-6886

On May 23, 2022, 12:41 PM -0600, Owen P. Strickland <owen.strickland@gmail.com>, wrote:
> Hi Corey I. Combs,
>
> Thanks for the time on Friday. Here''s the outline of the SOW draft we discussed:
>
> - Scope: three Retool apps for your team on top of your Postgres replica (underwriting queue, sales pipeline, card ops)
> - 40 hours a month for the first two months, then month to month
> - Billed monthly by Lattice Tooling under a vendor agreement. The developer we assign is on our payroll, not a contractor of yours
> - We can start within a week of signature
>
> Once you and Betty R. Hamilton have looked it over I''ll send the final SOW and our MSA for signature. Happy to adjust the scope.
>
> Best,
> Owen P. Strickland
> Lattice Tooling',
  '',
  '[{"name": "X-GM-THRID", "value": "1733643507598189219"}, {"name": "MIME-Version", "value": "1.0"}, {"name": "Date", "value": "Tue, 24 May 2022 09:06:52 -0600"}, {"name": "References", "value": "<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>"}, {"name": "In-Reply-To", "value": "<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>"}, {"name": "Message-ID", "value": "<3f9c2b71-8e4d-4a6f-b1c5-9d2e7a0f6c43@Spark>"}, {"name": "Subject", "value": "Re: Retool build for Quillfern Systems - draft SOW"}, {"name": "From", "value": "Corey I. Combs <corey.combs2@gmail.com>"}, {"name": "To", "value": "Owen P. Strickland <owen.strickland@gmail.com>"}, {"name": "Cc", "value": "Betty R. Hamilton <betty.hamilton@quillfern.com>"}, {"name": "Content-Type", "value": "text/plain; charset=\"UTF-8\""}]',
  '',
  '<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>',
  '<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>',
  '8137702965521384620 Tue May 24 15:06:52 +0000 2022',
  '2022-05-24T09:06:52-06:00',
  '[]'
);


COMMIT;
