BEGIN;

DELETE FROM gmail.gmail_messages WHERE id IN ('corey.combs2@gmail.com/<e3b9c1d4-5f7a-4c2e-9b18-6a0d2f4e8c31@Spark>', 'corey.combs2@gmail.com/<CAFxrhqtW8mL=dianawells@gmail.com>', 'corey.combs2@gmail.com/<CAFxrhquB2Pn=carlosmeyer@gmail.com>', 'corey.combs2@gmail.com/<7d41a0c2-93e5-4b8f-a6d1-2c58e9f03b17@Spark>', 'corey.combs2@gmail.com/<CAFxrhqvK7Rz=jasonbrooks@gmail.com>', 'corey.combs2@gmail.com/<CAFxrhqwP2Ls=melissaortiz@gmail.com>');
DELETE FROM gmail.gmail_threads WHERE id IN ('corey.combs2@gmail.com/1695118641856704998', 'corey.combs2@gmail.com/1697222220579455004', 'corey.combs2@gmail.com/1695307855299060311');
DELETE FROM gsheets.sheets_sheets WHERE spreadsheet_id = 'f_7c2e91d04b5a38f6e1d0a4';
DELETE FROM gsheets.sheets_spreadsheets WHERE spreadsheet_id = 'f_7c2e91d04b5a38f6e1d0a4';
DELETE FROM gdrive.drive_files WHERE id = 'f_7c2e91d04b5a38f6e1d0a4';
DELETE FROM notion.notion_blocks WHERE id IN ('3e8f2a61-5b7d-5c04-9a1e-6d2f0b7c4e19', '5b2d7f40-8c1e-5a93-b6d4-2e9f0c7a1d58', '7a4c1e93-2d6b-5f18-8c3a-0e9b5d7f2a46');
DELETE FROM slack.slack_messages WHERE id IN ('02352d96056e43c7630998544f814f4a', 'a9590316324ff7fa10fe0b650ff45838', 'fed42453a625e40e225f9b39199a5350', 'c8f209f80f32e95e29ae20d139cb8025', '72ad8c86e71f93c3e24f1c6c7e0b43b0', 'ff31051f74dfabcb3d34557a487c6390');

INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id) VALUES ('corey.combs2@gmail.com/1695118641856704998', 'corey.combs2@gmail.com', 'Hi Corey I. Combs, It went fine overall, Kendell did good work for us. Only thing, Monday and Tuesda', NULL);
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id) VALUES ('corey.combs2@gmail.com/1697222220579455004', 'corey.combs2@gmail.com', 'Hi Corey I. Combs, We''re closing out Midland School on this month''s requisition. I never received a ', NULL);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json) VALUES (
  'corey.combs2@gmail.com/<e3b9c1d4-5f7a-4c2e-9b18-6a0d2f4e8c31@Spark>',
  'corey.combs2@gmail.com/1695118641856704998',
  'corey.combs2@gmail.com',
  '["SENT", "Label_88dbc2afc1"]',
  NULL,
  'Hi James W. Calhoun, Now that the painting job has wrapped up, I''d love two minutes of honest feedba',
  NULL,
  1616591112000,
  '2021-03-24 13:05:12+00',
  2670,
  'Quick feedback?',
  'corey.combs2@gmail.com',
  'Corey I. Combs',
  '[{"email": "james.calhoun@yahoo.com", "name": "James W. Calhoun"}]',
  '[]',
  '[]',
  '[]',
  'Hi James W. Calhoun,

Now that the painting job has wrapped up, I''d love two minutes of honest feedback. How did it go on your end, and is there anything we could have done better?

Thanks,
Corey I. Combs

Corey I. Combs
Co-founder & CEO @ Quillfern Systems
100-332-6886',
  '',
  '[{"name": "X-GM-THRID", "value": "1695118641856704998"}, {"name": "Return-Path", "value": "<corey.combs2@gmail.com>"}, {"name": "Received", "value": "from [214.55.98.99] ([213.41.184.91]) by smtp.gmail.com with ESMTPSA id k17sm1180644otp.31.2021.03.24.06.05.18 (version=TLS1_2 cipher=ECDHE-ECDSA-AES128-GCM-SHA256 bits=128/128); Wed, 24 Mar 2021 06:05:19 -0700 (PDT)"}, {"name": "Date", "value": "Wed, 24 Mar 2021 07:05:12 -0600"}, {"name": "From", "value": "Corey I. Combs <corey.combs2@gmail.com>"}, {"name": "To", "value": "James W. Calhoun <james.calhoun@yahoo.com>"}, {"name": "Message-ID", "value": "<e3b9c1d4-5f7a-4c2e-9b18-6a0d2f4e8c31@Spark>"}, {"name": "Subject", "value": "Quick feedback?"}, {"name": "X-Readdle-Message-ID", "value": "e3b9c1d4-5f7a-4c2e-9b18-6a0d2f4e8c31@Spark"}, {"name": "MIME-Version", "value": "1.0"}, {"name": "Content-Type", "value": "multipart/alternative; boundary=\"605b4818_2eb141f2_1c3e\""}]',
  NULL,
  NULL,
  NULL,
  '1695118649197261552@xxx Wed Mar 24 13:05:19 +0000 2021',
  '2021-03-24T07:05:12-06:00',
  '[]'
);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json) VALUES (
  'corey.combs2@gmail.com/<CAFxrhqtW8mL=dianawells@gmail.com>',
  'corey.combs2@gmail.com/1695118641856704998',
  'corey.combs2@gmail.com',
  '["IMPORTANT", "CATEGORY_PERSONAL", "Label_88dbc2afc1"]',
  NULL,
  'Hi Corey I. Combs, It went fine overall, Kendell did good work for us. Only thing, Monday and Tuesda',
  NULL,
  1616607750000,
  '2021-03-24 17:42:30+00',
  3219,
  'Re: Quick feedback?',
  'james.calhoun@yahoo.com',
  'James W. Calhoun',
  '[{"email": "corey.combs2@gmail.com", "name": "Corey I. Combs"}]',
  '[]',
  '[]',
  '[]',
  'Hi Corey I. Combs,

It went fine overall, Kendell did good work for us. Only thing, Monday and Tuesday he left at 2:30 to get his ride back to Brooklyn. Otherwise no complaints, thanks for sticking with us on this one.


On Wed, Mar 24, 2021 at 9:05 AM Corey I. Combs <corey.combs2@gmail.com> wrote:

> Hi James W. Calhoun,
>
> Now that the painting job has wrapped up, I''d love two minutes of honest feedback. How did it go on your end, and is there anything we could have done better?
>
> Thanks,
> Corey I. Combs
>
> Corey I. Combs
> Co-founder & CEO @ Quillfern Systems
> 100-332-6886

*Joshua E. Lin - President*

*VICTOR ZUCCHI & SON, INC*
*865 Shannon Street*

*General Contractor for*
*St. Louis the Baptist Cathedral*
*Paterson, NJ*


Phone - 311-343-2674
Facsimile - 607-433-4683
Web - www.vzsconstruction.com',
  '',
  '[{"name": "X-GM-THRID", "value": "1695118641856704998"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Received", "value": "by 36.163.130.100 with SMTP id t22csp1209553ltj; Wed, 24 Mar 2021 10:42:43 -0700 (PDT)"}, {"name": "Return-Path", "value": "<james.calhoun@yahoo.com>"}, {"name": "MIME-Version", "value": "1.0"}, {"name": "References", "value": "<e3b9c1d4-5f7a-4c2e-9b18-6a0d2f4e8c31@Spark>"}, {"name": "In-Reply-To", "value": "<e3b9c1d4-5f7a-4c2e-9b18-6a0d2f4e8c31@Spark>"}, {"name": "From", "value": "James W. Calhoun <james.calhoun@yahoo.com>"}, {"name": "Date", "value": "Wed, 24 Mar 2021 13:42:30 -0400"}, {"name": "Message-ID", "value": "<CAFxrhqtW8mL=dianawells@gmail.com>"}, {"name": "Subject", "value": "Re: Quick feedback?"}, {"name": "To", "value": "Corey I. Combs <corey.combs2@gmail.com>"}, {"name": "Content-Type", "value": "multipart/alternative; boundary=\"0000000000004f1d3a05be3c11c8\""}]',
  NULL,
  '<e3b9c1d4-5f7a-4c2e-9b18-6a0d2f4e8c31@Spark>',
  '<e3b9c1d4-5f7a-4c2e-9b18-6a0d2f4e8c31@Spark>',
  '1695136101695639582@xxx Wed Mar 24 17:42:43 +0000 2021',
  '2021-03-24T13:42:30-04:00',
  '[]'
);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json) VALUES (
  'corey.combs2@gmail.com/<CAFxrhquB2Pn=carlosmeyer@gmail.com>',
  'corey.combs2@gmail.com/1697222220579455004',
  'corey.combs2@gmail.com',
  '["IMPORTANT", "CATEGORY_PERSONAL", "Label_b19fb8d1b3", "Label_88dbc2afc1"]',
  NULL,
  'Hi Corey I. Combs, We''re closing out Midland School on this month''s requisition. I never received a ',
  NULL,
  1618597241000,
  '2021-04-16 18:20:41+00',
  2968,
  'Midland School close-out',
  'james.calhoun@yahoo.com',
  'James W. Calhoun',
  '[{"email": "corey.combs2@gmail.com", "name": "Corey I. Combs"}]',
  '[]',
  '[]',
  '[]',
  'Hi Corey I. Combs,

We''re closing out Midland School on this month''s requisition. I never received a bill for Kendell''s last two days there (3/22 and 3/23). Can you send that over, along with a statement for the job: everything you billed us on Midland, what we''ve paid and what''s still open? I need it by Wednesday to get it in.

Thanks

*Joshua E. Lin - President*

*VICTOR ZUCCHI & SON, INC*
*865 Shannon Street*

*General Contractor for*
*St. Louis the Baptist Cathedral*
*Paterson, NJ*


Phone - 311-343-2674
Facsimile - 607-433-4683
Web - www.vzsconstruction.com',
  '',
  '[{"name": "X-GM-THRID", "value": "1697222220579455004"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Received", "value": "by 36.163.130.100 with SMTP id t22csp1209553ltj; Fri, 16 Apr 2021 11:20:54 -0700 (PDT)"}, {"name": "Return-Path", "value": "<james.calhoun@yahoo.com>"}, {"name": "MIME-Version", "value": "1.0"}, {"name": "From", "value": "James W. Calhoun <james.calhoun@yahoo.com>"}, {"name": "Date", "value": "Fri, 16 Apr 2021 14:20:41 -0400"}, {"name": "Message-ID", "value": "<CAFxrhquB2Pn=carlosmeyer@gmail.com>"}, {"name": "Subject", "value": "Midland School close-out"}, {"name": "To", "value": "Corey I. Combs <corey.combs2@gmail.com>"}, {"name": "Content-Type", "value": "multipart/alternative; boundary=\"0000000000004f1d3a05be3c11c8\""}]',
  NULL,
  NULL,
  NULL,
  '1697222234210383649@xxx Fri Apr 16 18:20:54 +0000 2021',
  '2021-04-16T14:20:41-04:00',
  '[]'
);
INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id) VALUES ('corey.combs2@gmail.com/1695307855299060311', 'corey.combs2@gmail.com', 'Hi Corey I. Combs, Paid the rides invoice today. Thanks On Mon, Mar 29, 2021 at 10:06 AM James W. Ca', NULL);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json) VALUES (
  'corey.combs2@gmail.com/<7d41a0c2-93e5-4b8f-a6d1-2c58e9f03b17@Spark>',
  'corey.combs2@gmail.com/1695307855299060311',
  'corey.combs2@gmail.com',
  '["SENT", "Label_88dbc2afc1"]',
  NULL,
  'Hi James W. Calhoun, One more thing on Midland now that it''s wrapped up. I know I told you on 3/18 t',
  NULL,
  1616771560000,
  '2021-03-26 15:12:40+00',
  2961,
  'Kendell''s rides',
  'corey.combs2@gmail.com',
  'Corey I. Combs',
  '[{"email": "james.calhoun@yahoo.com", "name": "James W. Calhoun"}]',
  '[]',
  '[]',
  '[]',
  'Hi James W. Calhoun,

One more thing on Midland now that it''s wrapped up. I know I told you on 3/18 that we''d cover Kendell''s transportation through Tuesday 3/23, and we did, but getting him out from Brooklyn ran us $2,113.00 in Ubers over his ten days there (3/10 through 3/23), well above what we planned for. I''d like to change that: would Victor Zucchi be willing to pick up the rides at cost? If so, I''ll send them over on their own invoice, separate from the labor.

Thanks,
Corey I. Combs

Corey I. Combs
Co-founder & CEO @ Quillfern Systems
100-332-6886',
  '',
  '[{"name": "X-GM-THRID", "value": "1695307855299060311"}, {"name": "Return-Path", "value": "<corey.combs2@gmail.com>"}, {"name": "Received", "value": "from [214.55.98.99] ([213.41.184.91]) by smtp.gmail.com with ESMTPSA id k17sm1183527otp.44.2021.03.26.08.12.46 (version=TLS1_2 cipher=ECDHE-ECDSA-AES128-GCM-SHA256 bits=128/128); Fri, 26 Mar 2021 08:12:47 -0700 (PDT)"}, {"name": "Date", "value": "Fri, 26 Mar 2021 09:12:40 -0600"}, {"name": "From", "value": "Corey I. Combs <corey.combs2@gmail.com>"}, {"name": "To", "value": "James W. Calhoun <james.calhoun@yahoo.com>"}, {"name": "Message-ID", "value": "<7d41a0c2-93e5-4b8f-a6d1-2c58e9f03b17@Spark>"}, {"name": "Subject", "value": "Kendell''s rides"}, {"name": "X-Readdle-Message-ID", "value": "7d41a0c2-93e5-4b8f-a6d1-2c58e9f03b17@Spark"}, {"name": "MIME-Version", "value": "1.0"}, {"name": "Content-Type", "value": "multipart/alternative; boundary=\"605b4818_2eb141f2_1c3e\""}]',
  NULL,
  NULL,
  NULL,
  '1695307862638938036@xxx Fri Mar 26 15:12:47 +0000 2021',
  '2021-03-26T09:12:40-06:00',
  '[]'
);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json) VALUES (
  'corey.combs2@gmail.com/<CAFxrhqvK7Rz=jasonbrooks@gmail.com>',
  'corey.combs2@gmail.com/1695307855299060311',
  'corey.combs2@gmail.com',
  '["IMPORTANT", "CATEGORY_PERSONAL", "Label_88dbc2afc1"]',
  NULL,
  'Hi Corey I. Combs, That''s fair, you guys went out of your way on this one. Send the rides over on th',
  NULL,
  1617026811000,
  '2021-03-29 14:06:51+00',
  3447,
  'Re: Kendell''s rides',
  'james.calhoun@yahoo.com',
  'James W. Calhoun',
  '[{"email": "corey.combs2@gmail.com", "name": "Corey I. Combs"}]',
  '[]',
  '[]',
  '[]',
  'Hi Corey I. Combs,

That''s fair, you guys went out of your way on this one. Send the rides over on their own invoice at cost and I''ll get it paid.

Thanks


On Fri, Mar 26, 2021 at 11:12 AM Corey I. Combs <corey.combs2@gmail.com> wrote:

> Hi James W. Calhoun,
>
> One more thing on Midland now that it''s wrapped up. I know I told you on 3/18 that we''d cover Kendell''s transportation through Tuesday 3/23, and we did, but getting him out from Brooklyn ran us $2,113.00 in Ubers over his ten days there (3/10 through 3/23), well above what we planned for. I''d like to change that: would Victor Zucchi be willing to pick up the rides at cost? If so, I''ll send them over on their own invoice, separate from the labor.
>
> Thanks,
> Corey I. Combs
>
> Corey I. Combs
> Co-founder & CEO @ Quillfern Systems
> 100-332-6886

*Joshua E. Lin - President*

*VICTOR ZUCCHI & SON, INC*
*865 Shannon Street*

*General Contractor for*
*St. Louis the Baptist Cathedral*
*Paterson, NJ*


Phone - 311-343-2674
Facsimile - 607-433-4683
Web - www.vzsconstruction.com',
  '',
  '[{"name": "X-GM-THRID", "value": "1695307855299060311"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Received", "value": "by 36.163.130.100 with SMTP id t22csp1209553ltj; Mon, 29 Mar 2021 07:07:04 -0700 (PDT)"}, {"name": "Return-Path", "value": "<james.calhoun@yahoo.com>"}, {"name": "MIME-Version", "value": "1.0"}, {"name": "References", "value": "<7d41a0c2-93e5-4b8f-a6d1-2c58e9f03b17@Spark>"}, {"name": "In-Reply-To", "value": "<7d41a0c2-93e5-4b8f-a6d1-2c58e9f03b17@Spark>"}, {"name": "From", "value": "James W. Calhoun <james.calhoun@yahoo.com>"}, {"name": "Date", "value": "Mon, 29 Mar 2021 10:06:51 -0400"}, {"name": "Message-ID", "value": "<CAFxrhqvK7Rz=jasonbrooks@gmail.com>"}, {"name": "Subject", "value": "Re: Kendell''s rides"}, {"name": "To", "value": "Corey I. Combs <corey.combs2@gmail.com>"}, {"name": "Content-Type", "value": "multipart/alternative; boundary=\"0000000000004f1d3a05be3c11c8\""}]',
  NULL,
  '<7d41a0c2-93e5-4b8f-a6d1-2c58e9f03b17@Spark>',
  '<7d41a0c2-93e5-4b8f-a6d1-2c58e9f03b17@Spark>',
  '1695575519002794709@xxx Mon Mar 29 14:07:04 +0000 2021',
  '2021-03-29T10:06:51-04:00',
  '[]'
);
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, body_html, headers_json, payload_json, in_reply_to, "references", mbox_from, date_parsed_source, attachments_meta_json) VALUES (
  'corey.combs2@gmail.com/<CAFxrhqwP2Ls=melissaortiz@gmail.com>',
  'corey.combs2@gmail.com/1695307855299060311',
  'corey.combs2@gmail.com',
  '["IMPORTANT", "CATEGORY_PERSONAL", "Label_88dbc2afc1"]',
  NULL,
  'Hi Corey I. Combs, Paid the rides invoice today. Thanks On Mon, Mar 29, 2021 at 10:06 AM James W. Ca',
  NULL,
  1617896487000,
  '2021-04-08 15:41:27+00',
  3878,
  'Re: Kendell''s rides',
  'james.calhoun@yahoo.com',
  'James W. Calhoun',
  '[{"email": "corey.combs2@gmail.com", "name": "Corey I. Combs"}]',
  '[]',
  '[]',
  '[]',
  'Hi Corey I. Combs,

Paid the rides invoice today.

Thanks


On Mon, Mar 29, 2021 at 10:06 AM James W. Calhoun <james.calhoun@yahoo.com> wrote:

> Hi Corey I. Combs,
>
> That''s fair, you guys went out of your way on this one. Send the rides over on their own invoice at cost and I''ll get it paid.
>
> Thanks
>
>
> On Fri, Mar 26, 2021 at 11:12 AM Corey I. Combs <corey.combs2@gmail.com> wrote:
>
> > Hi James W. Calhoun,
> >
> > One more thing on Midland now that it''s wrapped up. I know I told you on 3/18 that we''d cover Kendell''s transportation through Tuesday 3/23, and we did, but getting him out from Brooklyn ran us $2,113.00 in Ubers over his ten days there (3/10 through 3/23), well above what we planned for. I''d like to change that: would Victor Zucchi be willing to pick up the rides at cost? If so, I''ll send them over on their own invoice, separate from the labor.
> >
> > Thanks,
> > Corey I. Combs
> >
> > Corey I. Combs
> > Co-founder & CEO @ Quillfern Systems
> > 100-332-6886
>
> *Joshua E. Lin - President*
>
> *VICTOR ZUCCHI & SON, INC*
> *865 Shannon Street*
>
> *General Contractor for*
> *St. Louis the Baptist Cathedral*
> *Paterson, NJ*
>
>
> Phone - 311-343-2674
> Facsimile - 607-433-4683
> Web - www.vzsconstruction.com

*Joshua E. Lin - President*

*VICTOR ZUCCHI & SON, INC*
*865 Shannon Street*

*General Contractor for*
*St. Louis the Baptist Cathedral*
*Paterson, NJ*


Phone - 311-343-2674
Facsimile - 607-433-4683
Web - www.vzsconstruction.com',
  '',
  '[{"name": "X-GM-THRID", "value": "1695307855299060311"}, {"name": "Delivered-To", "value": "corey.combs2@gmail.com"}, {"name": "Received", "value": "by 36.163.130.100 with SMTP id t22csp1209553ltj; Thu, 08 Apr 2021 08:41:40 -0700 (PDT)"}, {"name": "Return-Path", "value": "<james.calhoun@yahoo.com>"}, {"name": "MIME-Version", "value": "1.0"}, {"name": "References", "value": "<7d41a0c2-93e5-4b8f-a6d1-2c58e9f03b17@Spark> <CAFxrhqvK7Rz=jasonbrooks@gmail.com>"}, {"name": "In-Reply-To", "value": "<CAFxrhqvK7Rz=jasonbrooks@gmail.com>"}, {"name": "From", "value": "James W. Calhoun <james.calhoun@yahoo.com>"}, {"name": "Date", "value": "Thu, 08 Apr 2021 11:41:27 -0400"}, {"name": "Message-ID", "value": "<CAFxrhqwP2Ls=melissaortiz@gmail.com>"}, {"name": "Subject", "value": "Re: Kendell''s rides"}, {"name": "To", "value": "Corey I. Combs <corey.combs2@gmail.com>"}, {"name": "Content-Type", "value": "multipart/alternative; boundary=\"0000000000004f1d3a05be3c11c8\""}]',
  NULL,
  '<CAFxrhqvK7Rz=jasonbrooks@gmail.com>',
  '<7d41a0c2-93e5-4b8f-a6d1-2c58e9f03b17@Spark> <CAFxrhqvK7Rz=jasonbrooks@gmail.com>',
  '1696487440384627779@xxx Thu Apr 08 15:41:40 +0000 2021',
  '2021-04-08T11:41:27-04:00',
  '[]'
);

INSERT INTO gdrive.drive_files (id, name, mime_type, parents_json, owner_email, shared_with_emails_json, shared_roles_json, visibility_role, shared_groups_json, visibility, owners_json, modified_time, created_time, size, trashed, explicitly_trashed, starred, content_path, web_view_link, icon_link, description, drive_id, shared_drive_id, content_text) VALUES (
  'f_7c2e91d04b5a38f6e1d0a4',
  'Victor Zucchi & Son - QuickBooks',
  'application/vnd.google-apps.spreadsheet',
  '["d_2dab4da18afd5ea50cab92"]',
  'Resource: 8241939656576368197',
  '["corey.combs2@gmail.com", "michelle.hansen@hotmail.com"]',
  '[{"email": "corey.combs2@gmail.com", "role": "writer"}, {"email": "michelle.hansen@hotmail.com", "role": "writer"}]',
  NULL,
  NULL,
  'private',
  '["Resource: 8241939656576368197"]',
  '2021-04-16T19:06:40+00:00',
  '2021-04-16T19:02:11+00:00',
  10218,
  FALSE,
  FALSE,
  FALSE,
  'Resource: 8241939656576368197/Archive/01 Demand Side/Victor Zucchi & Sons/Victor Zucchi & Son - QuickBooks.xlsx',
  'https://drive.google.com/file/d/1Vz7QkLm4TnR8xWcJ2pYbH6sDfG9aE3uK/view',
  NULL,
  NULL,
  '1Vz7QkLm4TnR8xWcJ2pYbH6sDfG9aE3uK',
  '8241939656576368197',
  'Quillfern Systems,,,,,,,
Transaction List by Customer,,,,,,,
"March 1 - April 16, 2021",,,,,,,
,,,,,,,
,Date,Transaction Type,Num,Memo/Description,Due Date,Amount,Open Balance
Victor Zucchi & Son,,,,,,,
,03/15/2021,Invoice,1121,"Midland School - painting, 3/10 to 3/12",04/14/2021,847,847
,03/22/2021,Invoice,1124,"Midland School - painting, 3/15 to 3/19",04/21/2021,1381.8,0
,03/29/2021,Payment,,Payment - Invoice 1124,,-1381.8,0
,04/01/2021,Invoice,1127,Midland School - travel,05/01/2021,2113,0
,04/08/2021,Payment,,Payment - Invoice 1127,,-2113,0
Total for Victor Zucchi & Son,,,,,,847,847'
);

INSERT INTO gsheets.sheets_spreadsheets (spreadsheet_id, title, owner_email, shared_with_emails_json, visibility, drive_file_id, created_time, modified_time) VALUES (
  'f_7c2e91d04b5a38f6e1d0a4',
  'Victor Zucchi & Son - QuickBooks',
  'Resource: 8241939656576368197',
  '["corey.combs2@gmail.com", "michelle.hansen@hotmail.com"]',
  'domain',
  'f_7c2e91d04b5a38f6e1d0a4',
  '2021-04-16T19:02:11+00:00',
  '2021-04-16T19:06:40+00:00'
);
INSERT INTO gsheets.sheets_sheets (spreadsheet_id, sheet_id, title, "index", row_count, column_count, grid_json) VALUES (
  'f_7c2e91d04b5a38f6e1d0a4',
  0,
  'Transaction List by Customer',
  0,
  12,
  8,
  '[["Quillfern Systems", "", "", "", "", "", "", ""], ["Transaction List by Customer", "", "", "", "", "", "", ""], ["March 1 - April 16, 2021", "", "", "", "", "", "", ""], ["", "", "", "", "", "", "", ""], ["", "Date", "Transaction Type", "Num", "Memo/Description", "Due Date", "Amount", "Open Balance"], ["Victor Zucchi & Son", "", "", "", "", "", "", ""], ["", "03/15/2021", "Invoice", 1121, "Midland School - painting, 3/10 to 3/12", "04/14/2021", 847, 847], ["", "03/22/2021", "Invoice", 1124, "Midland School - painting, 3/15 to 3/19", "04/21/2021", 1381.8, 0], ["", "03/29/2021", "Payment", "", "Payment - Invoice 1124", "", -1381.8, 0], ["", "04/01/2021", "Invoice", 1127, "Midland School - travel", "05/01/2021", 2113, 0], ["", "04/08/2021", "Payment", "", "Payment - Invoice 1127", "", -2113, 0], ["Total for Victor Zucchi & Son", "", "", "", "", "", 847, 847]]'
);
INSERT INTO gsheets.sheets_sheets (spreadsheet_id, sheet_id, title, "index", row_count, column_count, grid_json) VALUES (
  'f_7c2e91d04b5a38f6e1d0a4',
  1,
  'Sales by Customer Detail',
  1,
  11,
  8,
  '[["Quillfern Systems", "", "", "", "", "", "", ""], ["Sales by Customer Detail", "", "", "", "", "", "", ""], ["March 1 - April 16, 2021", "", "", "", "", "", "", ""], ["", "", "", "", "", "", "", ""], ["", "Type", "Date", "Num", "Memo/Description", "Qty", "Sales Price", "Amount"], ["Victor Zucchi & Son", "", "", "", "", "", "", ""], ["", "Invoice", "03/15/2021", 1121, "Painter (Timothy K. Chase) - Midland School, 3/10 to 3/12", 24.2, 35, 847], ["", "Invoice", "03/22/2021", 1124, "Painter (Timothy K. Chase) - Midland School, 3/15 to 3/19", 39.48, 35, 1381.8], ["", "Invoice", "04/01/2021", 1127, "Travel - Brooklyn to Midland School round trips, 3/10, 3/11, 3/12, 3/15, 3/16, 3/17, 3/18, 3/19, 3/22, 3/23", 10, 211.3, 2113], ["Total for Victor Zucchi & Son", "", "", "", "", "", "", 4341.8], ["TOTAL", "", "", "", "", "", "", 4341.8]]'
);

INSERT INTO notion.notion_blocks (id, object, parent_json, type, created_time, created_by_id, last_edited_time, last_edited_by_id, has_children, archived, in_trash, content_json, text_content, position) VALUES (
  '3e8f2a61-5b7d-5c04-9a1e-6d2f0b7c4e19',
  'block',
  '{"page_id": "dddc0f25-8ae5-4723-bdde-f18e396365e2", "type": "page_id"}',
  'bulleted_list_item',
  '2020-10-30T00:01:04Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  '2020-10-30T00:01:04Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  FALSE,
  FALSE,
  FALSE,
  '{"color": "default", "rich_text": [{"annotations": {"bold": false, "code": false, "color": "default", "italic": false, "strikethrough": false, "underline": false}, "href": null, "plain_text": "To-Do Meeting 3/29/2021", "text": {"content": "To-Do Meeting 3/29/2021", "link": null}, "type": "text"}]}',
  'To-Do Meeting 3/29/2021',
  64.5
);
INSERT INTO notion.notion_blocks (id, object, parent_json, type, created_time, created_by_id, last_edited_time, last_edited_by_id, has_children, archived, in_trash, content_json, text_content, position) VALUES (
  '5b2d7f40-8c1e-5a93-b6d4-2e9f0c7a1d58',
  'block',
  '{"page_id": "dddc0f25-8ae5-4723-bdde-f18e396365e2", "type": "page_id"}',
  'to_do',
  '2020-10-30T00:01:04Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  '2020-10-30T00:01:04Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  FALSE,
  FALSE,
  FALSE,
  '{"checked": true, "color": "default", "rich_text": [{"annotations": {"bold": false, "code": false, "color": "default", "italic": false, "strikethrough": false, "underline": false}, "href": null, "plain_text": "Confirm Jennifer S. Shaffer for Whalen next week @david_black", "text": {"content": "Confirm Jennifer S. Shaffer for Whalen next week @david_black", "link": null}, "type": "text"}]}',
  'Confirm Jennifer S. Shaffer for Whalen next week @david_black',
  64.6
);
INSERT INTO notion.notion_blocks (id, object, parent_json, type, created_time, created_by_id, last_edited_time, last_edited_by_id, has_children, archived, in_trash, content_json, text_content, position) VALUES (
  '7a4c1e93-2d6b-5f18-8c3a-0e9b5d7f2a46',
  'block',
  '{"page_id": "dddc0f25-8ae5-4723-bdde-f18e396365e2", "type": "page_id"}',
  'to_do',
  '2020-10-30T00:01:04Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  '2020-10-30T00:01:04Z',
  'da1ca67b-6e6a-4458-b8ff-fdc389a3c992',
  FALSE,
  FALSE,
  FALSE,
  '{"checked": false, "color": "default", "rich_text": [{"annotations": {"bold": false, "code": false, "color": "default", "italic": false, "strikethrough": false, "underline": false}, "href": null, "plain_text": "Kendell''s 3/22 and 3/23 still haven''t been paid. His timesheet hours at $25/hr @corey_combs", "text": {"content": "Kendell''s 3/22 and 3/23 still haven''t been paid. His timesheet hours at $25/hr @corey_combs", "link": null}, "type": "text"}]}',
  'Kendell''s 3/22 and 3/23 still haven''t been paid. His timesheet hours at $25/hr @corey_combs',
  64.7
);
UPDATE notion.notion_pages SET last_edited_time = '2020-12-01T00:00:00Z' WHERE id = 'dddc0f25-8ae5-4723-bdde-f18e396365e2';

INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '02352d96056e43c7630998544f814f4a',
  '1617118937.002300',
  'D01AYDY3J73',
  'message',
  'UMQQFP6BKKN',
  'James said yes to taking the rides at cost on their own bill, which helps a lot. Let''s go easy on him for the last two days: I''ll bill 3/22 and 3/23 at $30 an hour instead of $35.',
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
  '2021-03-30 15:42:17+00',
  NULL,
  NULL,
  NULL,
  'c7482a53-2f29-4c69-a829-1e8e847fe74c',
  NULL,
  '{"blocks": [{"block_id": "HDPOE", "elements": [{"elements": [{"text": "James said yes to taking the rides at cost on their own bill, which helps a lot. Let''s go easy on him for the last two days: I''ll bill 3/22 and 3/23 at $30 an hour instead of $35.", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  'a9590316324ff7fa10fe0b650ff45838',
  '1617119482.002500',
  'D01AYDY3J73',
  'message',
  'ULGEZCP2MBQ',
  'Nice, he''ll appreciate that. I''ll mention it next time we talk',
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
  '2021-03-30 15:51:22+00',
  NULL,
  NULL,
  NULL,
  'e0d57fc7-c8e8-4bd9-ac3d-756b07d48781',
  NULL,
  '{"blocks": [{"block_id": "VNX", "elements": [{"elements": [{"text": "Nice, he''ll appreciate that. I''ll mention it next time we talk", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Amanda N. Frazier", "first_name": "Amanda N. Frazier", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Amanda N. Frazier", "real_name": "Amanda N. Frazier", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  'fed42453a625e40e225f9b39199a5350',
  '1617977526.000100',
  'D01AYDY3J73',
  'message',
  'ULGEZCP2MBQ',
  'James called me this morning. He says they mailed us the $847 for the first week at the school on 3/30, their #2287, and it cleared their bank on 4/6. Has it shown up on our end?',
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
  '2021-04-09 14:12:06+00',
  NULL,
  NULL,
  NULL,
  '9cb8ee2c-b114-4334-a549-4a7073fa610e',
  NULL,
  '{"blocks": [{"block_id": "HbZOo", "elements": [{"elements": [{"text": "James called me this morning. He says they mailed us the $847 for the first week at the school on 3/30, their #2287, and it cleared their bank on 4/6. Has it shown up on our end?", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Amanda N. Frazier", "first_name": "Amanda N. Frazier", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Amanda N. Frazier", "real_name": "Amanda N. Frazier", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  'c8f209f80f32e95e29ae20d139cb8025',
  '1617979251.000300',
  'D01AYDY3J73',
  'message',
  'UMQQFP6BKKN',
  'Thanks, I''ll look into it.',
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
  '2021-04-09 14:40:51+00',
  NULL,
  NULL,
  NULL,
  '352925e9-60d5-417e-9e3b-a3b4f54e47d4',
  NULL,
  '{"blocks": [{"block_id": "bXlGm", "elements": [{"elements": [{"text": "Thanks, I''ll look into it.", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  '72ad8c86e71f93c3e24f1c6c7e0b43b0',
  '1618240833.000600',
  'DQA2YRQGL',
  'message',
  'UFFHG1MGS6T',
  'Picking this back up before the 4/23 run. I''m adding his last two days at the school, 3/22 and 3/23. Amanda says when the job got cut short to end on the 23rd, she told him $28 an hour for those two days to see it through. The ops review note says $25. Which one should I use?',
  'fafefb2a4e60b74c6ba7d08ad3931eb4',
  '1616438656.002900',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2021-04-12 15:20:33+00',
  NULL,
  NULL,
  NULL,
  '1fd53c47-ca86-4987-828d-cee3b6692033',
  NULL,
  '{"blocks": [{"block_id": "rWWZz", "elements": [{"elements": [{"text": "Picking this back up before the 4/23 run. I''m adding his last two days at the school, 3/22 and 3/23. Amanda says when the job got cut short to end on the 23rd, she told him $28 an hour for those two days to see it through. The ops review note says $25. Which one should I use?", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UFFHG1MGS6T", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "David A. Black", "first_name": "David A. Black", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "David A. Black", "real_name": "David A. Black", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);
INSERT INTO slack.slack_messages (id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json) VALUES (
  'ff31051f74dfabcb3d34557a487c6390',
  '1618243330.000900',
  'DQA2YRQGL',
  'message',
  'UMQQFP6BKKN',
  '$28 for those two days. Amanda cleared it with me that Monday, the note just has the old rate.',
  'fafefb2a4e60b74c6ba7d08ad3931eb4',
  '1616438656.002900',
  0,
  0,
  NULL,
  FALSE,
  NULL,
  '[]',
  '[]',
  '[]',
  NULL,
  '2021-04-12 16:02:10+00',
  NULL,
  NULL,
  NULL,
  'b112aea9-b899-4c13-b4d2-3c9fa31941e0',
  NULL,
  '{"blocks": [{"block_id": "hSusH", "elements": [{"elements": [{"text": "$28 for those two days. Amanda cleared it with me that Monday, the note just has the old rate.", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}], "parent_user_id": "UFFHG1MGS6T", "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "Corey I. Combs", "first_name": "Corey I. Combs", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "Corey I. Combs", "real_name": "Corey I. Combs", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}'
);
UPDATE slack.slack_messages SET thread_ts_legacy = '1616438656.002900', reply_count = 2, reply_users_count = 2, latest_reply = '1618243330.000900', metadata_json = '{"blocks": [{"block_id": "YF09", "elements": [{"elements": [{"text": "Unfortunately I couldn''t cancel Michelle O. Silva''s payment through Mercury ", "type": "text"}, {"name": "disappointed", "type": "emoji", "unicode": "1f61e"}], "type": "rich_text_section"}], "type": "rich_text"}], "is_locked": false, "last_read": "1618243330.000900", "replies": [{"ts": "1618240833.000600", "user": "UFFHG1MGS6T"}, {"ts": "1618243330.000900", "user": "UMQQFP6BKKN"}], "reply_users": ["UFFHG1MGS6T", "UMQQFP6BKKN"], "source_team": "TAA29N4F3", "subscribed": true, "team": "TAA29N4F3", "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": "David A. Black", "first_name": "David A. Black", "image_72": "<IMAGE_REDACTED>", "is_restricted": false, "is_ultra_restricted": false, "name": "David A. Black", "real_name": "David A. Black", "team": "TAA29N4F3"}, "user_team": "TAA29N4F3"}' WHERE id = 'fafefb2a4e60b74c6ba7d08ad3931eb4';

COMMIT;
