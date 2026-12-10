BEGIN;

DELETE FROM gsheets.sheets_sheets WHERE spreadsheet_id = 'f_2f400c2a36d236154f47fc';
DELETE FROM gsheets.sheets_spreadsheets WHERE spreadsheet_id = 'f_2f400c2a36d236154f47fc';
DELETE FROM gdocs.docs_documents WHERE document_id = 'f_20af86c7fa1816e750fa13';
DELETE FROM gdrive.drive_files WHERE id IN ('f_20af86c7fa1816e750fa13', 'f_2f400c2a36d236154f47fc');

-- Google Doc: Upper90 closing checklist
INSERT INTO gdrive.drive_files (id, name, mime_type, parents_json, owner_email, shared_with_emails_json, shared_roles_json, visibility_role, shared_groups_json, visibility, owners_json, modified_time, created_time, size, trashed, explicitly_trashed, starred, content_path, web_view_link, icon_link, description, drive_id, shared_drive_id, content_text) VALUES (
  'f_20af86c7fa1816e750fa13',
  'Upper90 closing checklist',
  'application/vnd.google-apps.document',
  '["d_b732c2bba1883bdf41adfa"]',
  'corey.combs2@gmail.com',
  '["betty.hamilton@quillfern.com"]',
  '{"betty.hamilton@quillfern.com": "writer"}',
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
  '["d_b732c2bba1883bdf41adfa"]',
  'corey.combs2@gmail.com',
  '["betty.hamilton@quillfern.com"]',
  '{"betty.hamilton@quillfern.com": "writer"}',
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
  '[["Item", "Owner", "Status", "Target", "Notes"], ["Term sheet signature", "Corey", "Waiting on board", "5/27", ""], ["Board consent approving facility", "Corey", "Drafting", "5/31", ""], ["Officer''s certificate", "Corey", "Not started", "6/10", ""], ["Loan and security agreement", "Upper90 counsel", "Not started", "6/10", "Starts after TS is signed"], ["DACA - controlled account", "Corey", "Not started", "6/10", ""], ["Perfection certificate", "Corey", "Not started", "6/10", ""], ["Insurance certificate (loss payee)", "Corey", "Not started", "6/10", ""], ["Background checks - key management", "Corey / Betty", "In progress", "6/10", "Checkr reports go in the data room"], ["People list", "Corey / Betty", "In progress", "6/3", "People tab"], ["Bank statements L12M", "Corey", "In progress", "6/3", ""], ["Credit policy + UW model", "Corey", "Not started", "6/3", ""], ["CC receivables tape", "Corey", "Not started", "6/1", "As of 5/31"], ["Cap table (fully diluted)", "Corey", "Not started", "6/3", ""]]'
);

INSERT INTO gsheets.sheets_sheets (spreadsheet_id, sheet_id, title, "index", row_count, column_count, grid_json) VALUES (
  'f_2f400c2a36d236154f47fc',
  1,
  'People',
  1,
  5,
  26,
  '[["Area", "Role (Q2 plan)", "Planned as", "Name", "Engaged as (W-2 / 1099 / vendor)", "Background check", "Key management?", "Notes"], ["Credit", "Head of Credit Risk", "Full-time", "", "", "", "", ""], ["Engineering", "Summer engineering intern", "Intern (W-2)", "", "", "", "", ""], ["Data", "Data intern (dashboards)", "Intern (W-2)", "", "", "", "", ""], ["Sales / ops", "", "", "", "", "", "", "CC adding from Justworks"]]'
);

COMMIT;
