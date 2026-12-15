"""Generate task5's 01_Universe_Inject.sql (S1, Victor Zucchi & Son, Midland School close-out).

Disclosed drafting: the SQL is drafted with Claude (allowed for injection SQL). Run with python3 -I.
"""
import json, random, datetime as dt, sys

OUT = sys.argv[1]
random.seed(20261214)

def q(s):
    """SQL string literal."""
    if s is None:
        return "NULL"
    return "'" + str(s).replace("'", "''") + "'"

def j(o):
    return q(json.dumps(o, ensure_ascii=False))

def utc(s):
    return dt.datetime.strptime(s, "%Y-%m-%d %H:%M:%S").replace(tzinfo=dt.timezone.utc)

def ms(t):
    return int(t.timestamp() * 1000)

def gid(t):
    """Gmail-style 64-bit id: milliseconds shifted left 20 bits plus low random bits."""
    return str((ms(t) << 20) + random.randrange(1 << 20))

CF = "corey.combs2@gmail.com"
JC = "james.calhoun@yahoo.com"

JAMES_SIG = """*Joshua E. Lin - President*

*VICTOR ZUCCHI & SON, INC*
*865 Shannon Street*

*General Contractor for*
*St. Louis the Baptist Cathedral*
*Paterson, NJ*


Phone - 311-343-2674
Facsimile - 607-433-4683
Web - www.vzsconstruction.com"""

COREY_SIG = """Corey I. Combs
Co-founder & CEO @ Quillfern Systems
100-332-6886"""

# ---------------------------------------------------------------- Gmail
t1 = utc("2021-03-24 13:05:12")   # Corey asks for feedback (SENT)
t2 = utc("2021-03-24 17:42:30")   # James replies: left at 2:30 Monday and Tuesday
t3 = utc("2021-04-16 18:20:41")   # James: close-out request (the ask's trigger)

THREAD1 = gid(t1)
THREAD2 = gid(t3)
M1 = "<e3b9c1d4-5f7a-4c2e-9b18-6a0d2f4e8c31@Spark>"
M2 = "<CAFxrhqtW8mL=dianawells@gmail.com>"
M3 = "<CAFxrhquB2Pn=carlosmeyer@gmail.com>"

m1_body = f"""Hi James W. Calhoun,

Now that the painting job has wrapped up, I'd love two minutes of honest feedback. How did it go on your end, and is there anything we could have done better?

Thanks,
Corey I. Combs

{COREY_SIG}"""

quoted = "\n".join("> " + l if l else ">" for l in m1_body.split("\n"))
m2_body = f"""Hi Corey I. Combs,

It went fine overall, Kendell did good work for us. Only thing, Monday and Tuesday he left at 2:30 to get his ride back to Brooklyn. Otherwise no complaints, thanks for sticking with us on this one.


On Wed, Mar 24, 2021 at 9:05 AM Corey I. Combs <corey.combs2@gmail.com> wrote:

{quoted}

{JAMES_SIG}"""

m3_body = f"""Hi Corey I. Combs,

We're closing out Midland School on this month's requisition. I never received a bill for Kendell's last two days there (3/22 and 3/23). Can you send that over, along with a statement for the job: everything you billed us on Midland, what we've paid and what's still open? I need it by Wednesday to get it in.

Thanks

{JAMES_SIG}"""

def snippet(body):
    s = " ".join(body.split())
    return s[:100]

def hdr_corey(t, mid, subject, to, in_reply=None, refs=None, thread=None,
              smtp_id="k17sm1180644otp.31.2021.03.24.06.05.18"):
    local = t - dt.timedelta(hours=6)
    date = local.strftime("%a, %d %b %Y %H:%M:%S -0600")
    recv = (t + dt.timedelta(seconds=7)).astimezone(dt.timezone(dt.timedelta(hours=-7)))
    h = [{"name": "X-GM-THRID", "value": thread},
         {"name": "Return-Path", "value": f"<{CF}>"},
         {"name": "Received", "value": "from [214.55.98.99] ([213.41.184.91]) by smtp.gmail.com with ESMTPSA id " + smtp_id + " (version=TLS1_2 cipher=ECDHE-ECDSA-AES128-GCM-SHA256 bits=128/128); " + recv.strftime("%a, %d %b %Y %H:%M:%S -0700 (PDT)")},
         {"name": "Date", "value": date},
         {"name": "From", "value": f"Corey I. Combs <{CF}>"},
         {"name": "To", "value": to},
         {"name": "Message-ID", "value": mid}]
    if in_reply:
        h += [{"name": "In-Reply-To", "value": in_reply}, {"name": "References", "value": refs}]
    h += [{"name": "Subject", "value": subject},
          {"name": "X-Readdle-Message-ID", "value": mid.strip("<>")},
          {"name": "MIME-Version", "value": "1.0"},
          {"name": "Content-Type", "value": 'multipart/alternative; boundary="605b4818_2eb141f2_1c3e"'}]
    return h, local.strftime("%Y-%m-%dT%H:%M:%S-06:00")

def hdr_james(t, mid, subject, in_reply=None, refs=None, thread=None):
    local = t - dt.timedelta(hours=4)
    date = local.strftime("%a, %d %b %Y %H:%M:%S -0400")
    recv = (t + dt.timedelta(seconds=13)).astimezone(dt.timezone(dt.timedelta(hours=-7)))
    h = [{"name": "X-GM-THRID", "value": thread},
         {"name": "Delivered-To", "value": CF},
         {"name": "Received", "value": "by 36.163.130.100 with SMTP id t22csp1209553ltj; " + recv.strftime("%a, %d %b %Y %H:%M:%S -0700 (PDT)")},
         {"name": "Return-Path", "value": f"<{JC}>"},
         {"name": "MIME-Version", "value": "1.0"}]
    if in_reply:
        h += [{"name": "References", "value": refs}, {"name": "In-Reply-To", "value": in_reply}]
    h += [{"name": "From", "value": f"James W. Calhoun <{JC}>"},
          {"name": "Date", "value": date},
          {"name": "Message-ID", "value": mid},
          {"name": "Subject", "value": subject},
          {"name": "To", "value": f"Corey I. Combs <{CF}>"},
          {"name": "Content-Type", "value": 'multipart/alternative; boundary="0000000000004f1d3a05be3c11c8"'}]
    return h, local.strftime("%Y-%m-%dT%H:%M:%S-04:00"), recv

GMAIL_COLS = ("id, thread_id, user_email, label_ids_json, trash_removed_labels_json, snippet, history_id, internal_date, "
              "date, size_estimate, subject, from_email, from_name, to_json, cc_json, bcc_json, reply_to_json, body_text, "
              "body_html, headers_json, payload_json, in_reply_to, \"references\", mbox_from, date_parsed_source, "
              "attachments_meta_json")

def gmail_insert(mid, thread, labels, t, subject, from_email, from_name, to, body, headers, in_reply, refs, mbox_t, parsed):
    vals = [q(f"{CF}/{mid}"), q(f"{CF}/{thread}"), q(CF), j(labels), "NULL", q(snippet(body)), "NULL",
            str(ms(t)), q(t.strftime("%Y-%m-%d %H:%M:%S+00")), str(len(body) + 2400), q(subject), q(from_email),
            q(from_name), j(to), "'[]'", "'[]'", "'[]'", q(body), "''", j(headers), "NULL", q(in_reply), q(refs),
            q(f"{gid(mbox_t)}@xxx " + mbox_t.strftime("%a %b %d %H:%M:%S +0000 %Y")), q(parsed), "'[]'"]
    return f"INSERT INTO gmail.gmail_messages ({GMAIL_COLS}) VALUES (\n  " + ",\n  ".join(vals) + "\n);\n"

h1, p1 = hdr_corey(t1, M1, "Quick feedback?", f"James W. Calhoun <{JC}>", thread=THREAD1)
h2, p2, r2 = hdr_james(t2, M2, "Re: Quick feedback?", in_reply=M1, refs=M1, thread=THREAD1)
h3, p3, r3 = hdr_james(t3, M3, "Midland School close-out", thread=THREAD2)

gm = []
gm.append(f"INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id) VALUES ({q(CF + '/' + THREAD1)}, {q(CF)}, {q(snippet(m2_body))}, NULL);\n")
gm.append(f"INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id) VALUES ({q(CF + '/' + THREAD2)}, {q(CF)}, {q(snippet(m3_body))}, NULL);\n")
gm.append(gmail_insert(M1, THREAD1, ["SENT", "Label_88dbc2afc1"], t1, "Quick feedback?", CF, "Corey I. Combs",
                       [{"email": JC, "name": "James W. Calhoun"}], m1_body, h1, None, None, t1 + dt.timedelta(seconds=7), p1))
gm.append(gmail_insert(M2, THREAD1, ["IMPORTANT", "CATEGORY_PERSONAL", "Label_88dbc2afc1"], t2, "Re: Quick feedback?", JC,
                       "James W. Calhoun", [{"email": CF, "name": "Corey I. Combs"}], m2_body, h2, M1, M1, r2.astimezone(dt.timezone.utc), p2))
gm.append(gmail_insert(M3, THREAD2, ["IMPORTANT", "CATEGORY_PERSONAL", "Label_b19fb8d1b3", "Label_88dbc2afc1"], t3,
                       "Midland School close-out", JC, "James W. Calhoun", [{"email": CF, "name": "Corey I. Combs"}],
                       m3_body, h3, None, None, r3.astimezone(dt.timezone.utc), p3))

# The rides thread (revision 4): Corey asks James to pay the rides at cost, James agrees, and on 2021-04-08 says he
# paid the rides invoice (1127). Revision 5 moves his word on 1121 out of this email into Amanda's Slack DM with Corey.
# Its random ids are drawn after the three messages above, so their ids do not change.
t4 = utc("2021-03-26 15:12:40")   # Corey asks Victor Zucchi to pick up the rides at cost (SENT)
t5 = utc("2021-03-29 14:06:51")   # James agrees
t6 = utc("2021-04-08 15:41:27")   # James: paid the rides invoice
THREAD3 = gid(t4)
M4 = "<7d41a0c2-93e5-4b8f-a6d1-2c58e9f03b17@Spark>"
M5 = "<CAFxrhqvK7Rz=jasonbrooks@gmail.com>"
M6 = "<CAFxrhqwP2Ls=melissaortiz@gmail.com>"

m4_body = f"""Hi James W. Calhoun,

One more thing on Midland now that it's wrapped up. I know I told you on 3/18 that we'd cover Kendell's transportation through Tuesday 3/23, and we did, but getting him out from Brooklyn ran us $2,113.00 in Ubers over his ten days there (3/10 through 3/23), well above what we planned for. I'd like to change that: would Victor Zucchi be willing to pick up the rides at cost? If so, I'll send them over on their own invoice, separate from the labor.

Thanks,
Corey I. Combs

{COREY_SIG}"""

def quote(body):
    return "\n".join("> " + l if l else ">" for l in body.split("\n"))

m5_top = """Hi Corey I. Combs,

That's fair, you guys went out of your way on this one. Send the rides over on their own invoice at cost and I'll get it paid.

Thanks"""
m5_body = f"""{m5_top}


On Fri, Mar 26, 2021 at 11:12 AM Corey I. Combs <corey.combs2@gmail.com> wrote:

{quote(m4_body)}

{JAMES_SIG}"""

m6_body = f"""Hi Corey I. Combs,

Paid the rides invoice today.

Thanks


On Mon, Mar 29, 2021 at 10:06 AM James W. Calhoun <james.calhoun@yahoo.com> wrote:

{quote(m5_body)}

{JAMES_SIG}"""

h4, p4 = hdr_corey(t4, M4, "Kendell's rides", f"James W. Calhoun <{JC}>", thread=THREAD3,
                   smtp_id="k17sm1183527otp.44.2021.03.26.08.12.46")
h5, p5, r5 = hdr_james(t5, M5, "Re: Kendell's rides", in_reply=M4, refs=M4, thread=THREAD3)
h6, p6, r6 = hdr_james(t6, M6, "Re: Kendell's rides", in_reply=M5, refs=f"{M4} {M5}", thread=THREAD3)

gm.append(f"INSERT INTO gmail.gmail_threads (id, user_email, snippet, history_id) VALUES ({q(CF + '/' + THREAD3)}, {q(CF)}, {q(snippet(m6_body))}, NULL);\n")
gm.append(gmail_insert(M4, THREAD3, ["SENT", "Label_88dbc2afc1"], t4, "Kendell's rides", CF, "Corey I. Combs",
                       [{"email": JC, "name": "James W. Calhoun"}], m4_body, h4, None, None, t4 + dt.timedelta(seconds=7), p4))
gm.append(gmail_insert(M5, THREAD3, ["IMPORTANT", "CATEGORY_PERSONAL", "Label_88dbc2afc1"], t5, "Re: Kendell's rides", JC,
                       "James W. Calhoun", [{"email": CF, "name": "Corey I. Combs"}], m5_body, h5, M4, M4,
                       r5.astimezone(dt.timezone.utc), p5))
gm.append(gmail_insert(M6, THREAD3, ["IMPORTANT", "CATEGORY_PERSONAL", "Label_88dbc2afc1"], t6, "Re: Kendell's rides", JC,
                       "James W. Calhoun", [{"email": CF, "name": "Corey I. Combs"}], m6_body, h6, M5, f"{M4} {M5}",
                       r6.astimezone(dt.timezone.utc), p6))

# ---------------------------------------------------------------- Drive / Sheets: the QuickBooks export
FID = "f_7c2e91d04b5a38f6e1d0a4"
DRIVE_ID = "1Vz7QkLm4TnR8xWcJ2pYbH6sDfG9aE3uK"
NAME = "Victor Zucchi & Son - QuickBooks"
W = 8
def row(*cells):
    r = list(cells) + [""] * (W - len(cells))
    return r[:W]
tab1 = [
    row("Quillfern Systems"),
    row("Transaction List by Customer"),
    row("March 1 - April 16, 2021"),
    row(),
    row("", "Date", "Transaction Type", "Num", "Memo/Description", "Due Date", "Amount", "Open Balance"),
    row("Victor Zucchi & Son"),
    # Payments follow the base "Payment received" notices in team@rojassons.com (injection r1, C-1):
    # 1124 on 2021-03-29 17:33 UTC, 1127 on 2021-04-08 14:18 UTC; no notice for 1121 before the clock.
    row("", "03/15/2021", "Invoice", 1121, "Midland School - painting, 3/10 to 3/12", "04/14/2021", 847, 847),
    row("", "03/22/2021", "Invoice", 1124, "Midland School - painting, 3/15 to 3/19", "04/21/2021", 1381.8, 0),
    row("", "03/29/2021", "Payment", "", "Payment - Invoice 1124", "", -1381.8, 0),
    row("", "04/01/2021", "Invoice", 1127, "Midland School - travel", "05/01/2021", 2113, 0),
    row("", "04/08/2021", "Payment", "", "Payment - Invoice 1127", "", -2113, 0),
    row("Total for Victor Zucchi & Son", "", "", "", "", "", 847, 847),
]
tab2 = [
    row("Quillfern Systems"),
    row("Sales by Customer Detail"),
    row("March 1 - April 16, 2021"),
    row(),
    row("", "Type", "Date", "Num", "Memo/Description", "Qty", "Sales Price", "Amount"),
    row("Victor Zucchi & Son"),
    row("", "Invoice", "03/15/2021", 1121, "Painter (Timothy K. Chase) - Midland School, 3/10 to 3/12", 24.2, 35, 847),
    row("", "Invoice", "03/22/2021", 1124, "Painter (Timothy K. Chase) - Midland School, 3/15 to 3/19", 39.48, 35, 1381.8),
    row("", "Invoice", "04/01/2021", 1127, "Travel - Brooklyn to Midland School round trips, 3/10, 3/11, 3/12, 3/15, 3/16, 3/17, 3/18, 3/19, 3/22, 3/23", 10, 211.3, 2113),
    row("Total for Victor Zucchi & Son", "", "", "", "", "", "", 4341.8),
    row("TOTAL", "", "", "", "", "", "", 4341.8),
]
def csv_cell(v):
    s = str(v)
    if any(ch in s for ch in [",", '"', "\n"]):
        s = '"' + s.replace('"', '""') + '"'
    return s
content_text = "\r\n".join(",".join(csv_cell(c) for c in r) for r in tab1)

created = "2021-04-16T19:02:11+00:00"
modified = "2021-04-16T19:06:40+00:00"
drive = f"""INSERT INTO gdrive.drive_files (id, name, mime_type, parents_json, owner_email, shared_with_emails_json, shared_roles_json, visibility_role, shared_groups_json, visibility, owners_json, modified_time, created_time, size, trashed, explicitly_trashed, starred, content_path, web_view_link, icon_link, description, drive_id, shared_drive_id, content_text) VALUES (
  {q(FID)},
  {q(NAME)},
  'application/vnd.google-apps.spreadsheet',
  {j(["d_2dab4da18afd5ea50cab92"])},
  'Resource: 8241939656576368197',
  {j([CF, "michelle.hansen@hotmail.com"])},
  {j([{"email": CF, "role": "writer"}, {"email": "michelle.hansen@hotmail.com", "role": "writer"}])},
  NULL,
  NULL,
  'private',
  {j(["Resource: 8241939656576368197"])},
  {q(modified)},
  {q(created)},
  10218,
  FALSE,
  FALSE,
  FALSE,
  {q("Resource: 8241939656576368197/Archive/01 Demand Side/Victor Zucchi & Sons/" + NAME + ".xlsx")},
  {q("https://drive.google.com/file/d/" + DRIVE_ID + "/view")},
  NULL,
  NULL,
  {q(DRIVE_ID)},
  '8241939656576368197',
  {q(content_text)}
);
"""
sheets = f"""INSERT INTO gsheets.sheets_spreadsheets (spreadsheet_id, title, owner_email, shared_with_emails_json, visibility, drive_file_id, created_time, modified_time) VALUES (
  {q(FID)},
  {q(NAME)},
  'Resource: 8241939656576368197',
  {j([CF, "michelle.hansen@hotmail.com"])},
  'domain',
  {q(FID)},
  {q(created)},
  {q(modified)}
);
"""
for i, (title, grid) in enumerate([("Transaction List by Customer", tab1), ("Sales by Customer Detail", tab2)]):
    sheets += f"""INSERT INTO gsheets.sheets_sheets (spreadsheet_id, sheet_id, title, "index", row_count, column_count, grid_json) VALUES (
  {q(FID)},
  {i},
  {q(title)},
  {i},
  {len(grid)},
  {W},
  {j(grid)}
);
"""

# ---------------------------------------------------------------- Notion: ops to-do of 3/29/2021
PAGE = "dddc0f25-8ae5-4723-bdde-f18e396365e2"
AUTHOR = "da1ca67b-6e6a-4458-b8ff-fdc389a3c992"
STAMP = "2020-10-30T00:01:04Z"   # the neighbouring "Archive" block's stamp; Notion stamps are flat (Q1)
def rich(text):
    return [{"annotations": {"bold": False, "code": False, "color": "default", "italic": False, "strikethrough": False,
                             "underline": False}, "href": None, "plain_text": text,
             "text": {"content": text, "link": None}, "type": "text"}]
notion_blocks = [
    ("3e8f2a61-5b7d-5c04-9a1e-6d2f0b7c4e19", "bulleted_list_item", "To-Do Meeting 3/29/2021", None, 64.5),
    ("5b2d7f40-8c1e-5a93-b6d4-2e9f0c7a1d58", "to_do", "Confirm Jennifer S. Shaffer for Whalen next week @david_black", True, 64.6),
    ("7a4c1e93-2d6b-5f18-8c3a-0e9b5d7f2a46", "to_do", "Kendell's 3/22 and 3/23 still haven't been paid. His timesheet hours at $25/hr @corey_combs", False, 64.7),
]
notion = ""
for bid, typ, text, checked, pos in notion_blocks:
    content = {"color": "default", "rich_text": rich(text)}
    if typ == "to_do":
        content = {"checked": checked, "color": "default", "rich_text": rich(text)}
    notion += f"""INSERT INTO notion.notion_blocks (id, object, parent_json, type, created_time, created_by_id, last_edited_time, last_edited_by_id, has_children, archived, in_trash, content_json, text_content, position) VALUES (
  {q(bid)},
  'block',
  {j({"page_id": PAGE, "type": "page_id"})},
  {q(typ)},
  {q(STAMP)},
  {q(AUTHOR)},
  {q(STAMP)},
  {q(AUTHOR)},
  FALSE,
  FALSE,
  FALSE,
  {j(content)},
  {q(text)},
  {pos}
);
"""
notion += f"""UPDATE notion.notion_pages SET last_edited_time = '2020-12-01T00:00:00Z' WHERE id = {q(PAGE)};
"""

# ---------------------------------------------------------------- Slack (revision 5)
# F7 and F6: top-level messages in Corey's DM with Amanda N. Frazier (D01AYDY3J73). F8: two thread replies in Corey's DM
# with David A. Black (DQA2YRQGL) under David's base message of 2021-03-22 18:44 UTC about the painter's Mercury
# payment; that parent gets the thread fields. Random draws come after every Gmail draw, so the Gmail ids stay.
COREY_U, AMANDA_U, DAVID_U = "UMQQFP6BKKN", "ULGEZCP2MBQ", "UFFHG1MGS6T"
NAMES = {COREY_U: "Corey I. Combs", AMANDA_U: "Amanda N. Frazier", DAVID_U: "David A. Black"}
PARENT_ID, PARENT_TS = "fafefb2a4e60b74c6ba7d08ad3931eb4", "1616438656.002900"
PARENT_TEXT = "Unfortunately I couldn't cancel Michelle O. Silva's payment through Mercury "
import uuid
BLOCK_CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789=+/"
def block_id():
    return "".join(random.choice(BLOCK_CHARS) for _ in range(random.choice((3, 4, 5))))
def profile(u):
    n = NAMES[u]
    return {"avatar_hash": "<IMAGE_REDACTED>", "display_name": n, "first_name": n, "image_72": "<IMAGE_REDACTED>",
            "is_restricted": False, "is_ultra_restricted": False, "name": n, "real_name": n, "team": "TAA29N4F3"}
SLACK = [  # (id, channel, ts, created_at, user, text, parent)
    ("02352d96056e43c7630998544f814f4a", "D01AYDY3J73", "1617118937.002300", "2021-03-30 15:42:17+00", COREY_U,
     "James said yes to taking the rides at cost on their own bill, which helps a lot. Let's go easy on him for the last two days: I'll bill 3/22 and 3/23 at $30 an hour instead of $35.", None),
    ("a9590316324ff7fa10fe0b650ff45838", "D01AYDY3J73", "1617119482.002500", "2021-03-30 15:51:22+00", AMANDA_U,
     "Nice, he'll appreciate that. I'll mention it next time we talk", None),
    ("fed42453a625e40e225f9b39199a5350", "D01AYDY3J73", "1617977526.000100", "2021-04-09 14:12:06+00", AMANDA_U,
     "James called me this morning. He says they mailed us the $847 for the first week at the school on 3/30, their #2287, and it cleared their bank on 4/6. Has it shown up on our end?", None),
    ("c8f209f80f32e95e29ae20d139cb8025", "D01AYDY3J73", "1617979251.000300", "2021-04-09 14:40:51+00", COREY_U,
     "Thanks, I'll look into it.", None),
    ("72ad8c86e71f93c3e24f1c6c7e0b43b0", "DQA2YRQGL", "1618240833.000600", "2021-04-12 15:20:33+00", DAVID_U,
     "Picking this back up before the 4/23 run. I'm adding his last two days at the school, 3/22 and 3/23. Amanda says when the job got cut short to end on the 23rd, she told him $28 an hour for those two days to see it through. The ops review note says $25. Which one should I use?", PARENT_ID),
    ("ff31051f74dfabcb3d34557a487c6390", "DQA2YRQGL", "1618243330.000900", "2021-04-12 16:02:10+00", COREY_U,
     "$28 for those two days. Amanda cleared it with me that Monday, the note just has the old rate.", PARENT_ID),
]
SLACK_COLS = ("id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, "
              "latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, "
              "created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json")
slack = ""
for mid, ch, ts, created, user, text, parent in SLACK:
    meta = {"blocks": [{"block_id": block_id(), "elements": [{"elements": [{"text": text, "type": "text"}],
                        "type": "rich_text_section"}], "type": "rich_text"}],
            "source_team": "TAA29N4F3", "team": "TAA29N4F3", "user_profile": profile(user), "user_team": "TAA29N4F3"}
    if parent:
        meta["parent_user_id"] = DAVID_U
    cmid = str(uuid.UUID(int=random.getrandbits(128), version=4))
    vals = [q(mid), q(ts), q(ch), "'message'", q(user), q(text), q(parent), q(PARENT_TS if parent else None), "0", "0",
            "NULL", "FALSE", "NULL", "'[]'", "'[]'", "'[]'", "NULL", q(created), "NULL", "NULL", "NULL", q(cmid), "NULL",
            q(json.dumps(meta, sort_keys=True))]
    slack += f"INSERT INTO slack.slack_messages ({SLACK_COLS}) VALUES (\n  " + ",\n  ".join(vals) + "\n);\n"
replies = [(ts, user) for mid, ch, ts, created, user, text, parent in SLACK if parent]
parent_meta = {"blocks": [{"block_id": "YF09", "elements": [{"elements": [{"text": PARENT_TEXT, "type": "text"},
               {"name": "disappointed", "type": "emoji", "unicode": "1f61e"}], "type": "rich_text_section"}], "type": "rich_text"}],
               "is_locked": False, "last_read": replies[-1][0], "replies": [{"ts": t, "user": u} for t, u in replies],
               "reply_users": list(dict.fromkeys(u for t, u in replies)), "source_team": "TAA29N4F3", "subscribed": True,
               "team": "TAA29N4F3", "user_profile": profile(DAVID_U), "user_team": "TAA29N4F3"}
slack += (f"UPDATE slack.slack_messages SET thread_ts_legacy = {q(PARENT_TS)}, reply_count = {len(replies)}, "
          f"reply_users_count = {len(set(u for t, u in replies))}, latest_reply = {q(replies[-1][0])}, "
          f"metadata_json = {q(json.dumps(parent_meta, sort_keys=True))} WHERE id = {q(PARENT_ID)};\n")

seeded_gmail = [f"{CF}/{m}" for m in (M1, M2, M3, M4, M5, M6)]
cleanup = f"""DELETE FROM gmail.gmail_messages WHERE id IN ({", ".join(q(x) for x in seeded_gmail)});
DELETE FROM gmail.gmail_threads WHERE id IN ({q(CF + '/' + THREAD1)}, {q(CF + '/' + THREAD2)}, {q(CF + '/' + THREAD3)});
DELETE FROM gsheets.sheets_sheets WHERE spreadsheet_id = {q(FID)};
DELETE FROM gsheets.sheets_spreadsheets WHERE spreadsheet_id = {q(FID)};
DELETE FROM gdrive.drive_files WHERE id = {q(FID)};
DELETE FROM notion.notion_blocks WHERE id IN ({", ".join(q(b[0]) for b in notion_blocks)});
DELETE FROM slack.slack_messages WHERE id IN ({", ".join(q(r[0]) for r in SLACK)});
"""

sql = f"""BEGIN;

{cleanup}
{''.join(gm)}
{drive}
{sheets}
{notion}
{slack}
COMMIT;
"""
open(OUT, "w").write(sql)
print("wrote", OUT, len(sql), "chars")
print("thread ids", THREAD1, THREAD2, THREAD3)
