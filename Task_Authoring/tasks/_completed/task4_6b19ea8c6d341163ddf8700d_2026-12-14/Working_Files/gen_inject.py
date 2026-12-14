"""Generate 01_Universe_Inject.sql for task4_6b19ea8c6d341163ddf8700d (deposit account wind-down, S4).

Seeds, per the decision map (revision 3):
  - the Google Sheet "Deposit account wind-down" (David's draft, created 2024-04-03 21:10 UTC), owned by Corey in the
    folder "david.a.black@quillfern.com" of his Drive, shared with Michelle as writer: the initial state
  - David's thread reply to Michelle (D03HQ960N6N, 2024-04-04 16:41 UTC) under his 2024-04-02 premium-tiers message:
    Thread's 30 days and approval of the customer email, the superseding update
  - Anthony's thread reply to Michelle (D06295B7KU5, 2024-04-05 13:41 UTC) under his 2024-04-02 ENG-3047 message:
    merged to master, never pushed to prod
  - Corey's ask (D03HMBC11DK, 2024-04-07 19:38 UTC), word for word as round 3 of the portal chat checked it, with
    the link to his who-owns-what page that the portal chat gave after /prompt round 2 (2026-12-13)
  - the two base parents gain the thread fields of a one-reply thread (copied from 65f3132a... and 7f22a02c...)
  - revision 8: Linear PRO-362 (base, David, 2024-03-01) gains a "Why this matters" section on Vaya-linked accounts
  - revision 9 (/prompt round 4, K5): the executed Vaya Pilot SOW as a Google Doc in the Vendors drive's Vaya folder,
    shared with Michelle; PRO-362 points at its section 4 by name
  - revision 10 (/hardness round 1): Anthony's away week of 2024-05-27 in his DM with Michelle (2024-03-21), David's
    reply without the precomputed 5/10, PRO-362 without the SOW's name and section
  - revision 10c (/prompt round 6, K7): the same away week as an all-day calendar event on Anthony's calendar and on
    Michelle's (she is invited and accepted)

python3 -I gen_inject.py ../01_Universe_Inject.sql
"""
import base64
import hashlib
import json
import random
import sys
import uuid
from datetime import datetime, timezone

random.seed(3047)
OUT = sys.argv[1]
TEAM = "TAA29N4F3"
COREY, DAVID, ANTHONY, MICHELLE = "UMQQFP6BKKN", "UFFHG1MGS6T", "UD74NLH6T40", "U8CZ7843WFX"
NAMES = {COREY: "Corey I. Combs", DAVID: "David A. Black", ANTHONY: "Anthony N. Tran", MICHELLE: "Michelle J. Hansen"}
DM_COREY, DM_DAVID, DM_ANTHONY = "D03HMBC11DK", "D03HQ960N6N", "D06295B7KU5"


def q(v):
    if v is None:
        return "NULL"
    if v is True:
        return "TRUE"
    if v is False:
        return "FALSE"
    if isinstance(v, (int, float)):
        return repr(v)
    return "'" + str(v).replace("'", "''") + "'"


QUOTE = {"references", "index", "user", "order", "group", "default", "check", "column", "table", "end", "limit"}


def insert(table, row):
    cols = ", ".join(f'"{c}"' if c in QUOTE else c for c in row)
    return f"INSERT INTO {table} ({cols}) VALUES (\n  " + ",\n  ".join(q(v) for v in row.values()) + "\n);\n"


# ------------------------------------------------------------------------------------------- Slack
def ts_of(utc, micro):
    d = datetime.strptime(utc, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
    return f"{int(d.timestamp())}.{micro}", d.strftime("%Y-%m-%dT%H:%M:%S+00:00")


def mid(ch, ts):
    return hashlib.sha256(f"{ch}|{ts}".encode()).hexdigest()[:32]


def block_id():
    return "".join(random.choice("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789") for _ in range(5))


def client_id():
    return str(uuid.UUID(int=random.getrandbits(128), version=4))        # lower case, as these users' base rows


def profile(u):
    n = NAMES[u]
    return {"avatar_hash": "<IMAGE_REDACTED>", "display_name": n, "first_name": n, "image_72": "<IMAGE_REDACTED>",
            "is_restricted": False, "is_ultra_restricted": False, "name": n, "real_name": n, "team": TEAM}


def meta(u, text, extra=None):
    m = {"blocks": [{"block_id": block_id(), "elements": [{"elements": [{"text": text, "type": "text"}],
                                                          "type": "rich_text_section"}], "type": "rich_text"}],
         "source_team": TEAM, "team": TEAM, "user_profile": profile(u), "user_team": TEAM}
    m.update(extra or {})
    return json.dumps(m, sort_keys=True, ensure_ascii=False)


def slack_row(ts, created, ch, u, text, parent=None, parent_ts=None, parent_user=None):
    return dict(id=mid(ch, ts), ts=ts, channel_id=ch, type="message", user_id=u, text=text,
                thread_parent_id=parent, thread_ts_legacy=parent_ts, reply_count=0, reply_users_count=0,
                latest_reply=None, is_activity_message=False, subtype=None, reactions_json="[]", files_json="[]",
                attachments_json="[]", attachment_text=None, created_at=created, edited_ts=None, edited_user=None,
                bot_id=None, client_msg_id=client_id(), permalink=None,
                metadata_json=meta(u, text, {"parent_user_id": parent_user} if parent else None))


ASK = ("memo's going out to investors tonight. deposit accounts close along with everything else. david started a "
       "wind-down sheet for them before he left, it's in drive and shared with you. can you take it over and fix whatever "
       "needs fixing? owners should match the who owns what page in notion now that we're three. i'm assuming anthony's "
       "withdraw button went out with this week's release like david planned, so customers can move their own money out "
       "with it before we close them. i want this wrapped up as fast as we can. open a linear issue for the bulk close so "
       "anthony has it, and dm me the dates plus anything that's changed from david's plan once it's set")
RELAY = ("one more thing before I go. re shutting down banking, Zachary got back to me after checking with Thread's "
         "compliance team: they need at least 30 days between the email to customers and closing the accounts, and they "
         "have to approve that email before it goes out. I sent him our draft of the email this morning with the close "
         "date left blank until we pin it down, and he says Thread will approve it first thing Wednesday 4/10, so it can "
         "go out that day. the 2 weeks I put down is wrong, sorry, didn't get to fix it")
STAGING = ("update on this one since things got hectic: it's been merged to master since 4/3 but it never got pushed to "
           "prod, nothing was deployed after thursday. so for now it only works on staging. it's all tracked on this "
           "ticket, no need for a new one. if you sign it off monday i'll push it to prod monday night")

# base parents that gain a one-reply thread: (id, ts, author, base metadata blocks, exactly as in the base row)
D_PARENT, D_PARENT_TS = "9a143594085c93b852601e8b8d747b29", "1712068115.944529"
D_PARENT_BLOCKS = [{"block_id": "Be4yc", "elements": [{"elements": [
    {"text": "After 10 years of back and forth it looks like ", "type": "text"},
    {"text": "we’re", "type": "text"},
    {"text": " good to submit our premium banking tiers to thread ", "type": "text"},
    {"name": "pray", "type": "emoji", "unicode": "1f64f"},
    {"text": " ", "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}]
A_PARENT, A_PARENT_TS = "a1503cc15c0fd2d8d2a4071015a9de85", "1712063873.025679"
A_PARENT_BLOCKS = [{"block_id": "QUW5N", "elements": [{"elements": [
    {"text": "Hi Michelle J. Hansen, I've got a dental appointment today and I may miss standup.\nI'm going to wrap up this ", "type": "text"},
    {"text": "ticket", "type": "link", "url": "https://linear.app/Quillfern%20Systems/issue/ENG-3047/allow-customers-to-withdraw-funds-from-their-deposit-account"},
    {"text": " today (slightly blocked - need Tara U. Davis to clarify something for me there), and push my first PR to the mobile repo today ( I see i have spike ticket for it, i wanna bootstrap the expo project today and push it in to have a feel, then I'll work on the spike)", "type": "text"}],
    "type": "rich_text_section"}], "type": "rich_text"}]

relay_ts, relay_created = ts_of("2024-04-04 16:41:27", "306519")
staging_ts, staging_created = ts_of("2024-04-05 13:41:52", "770483")
ask_ts, ask_created = ts_of("2024-04-07 19:38:14", "552971")
RELAY_ROW = slack_row(relay_ts, relay_created, DM_DAVID, DAVID, RELAY, D_PARENT, D_PARENT_TS, DAVID)
STAGING_ROW = slack_row(staging_ts, staging_created, DM_ANTHONY, ANTHONY, STAGING, A_PARENT, A_PARENT_TS, ANTHONY)
ASK_ROW = slack_row(ask_ts, ask_created, DM_COREY, COREY, ASK)
SLACK_ROWS = [RELAY_ROW, STAGING_ROW, ASK_ROW]


def parent_update(pid, pts, author, blocks, reply_ts):
    m = {"blocks": blocks, "is_locked": False, "replies": [{"ts": reply_ts, "user": author}], "reply_users": [author],
         "source_team": TEAM, "subscribed": False, "team": TEAM, "user_profile": profile(author), "user_team": TEAM}
    return ("UPDATE slack.slack_messages SET thread_ts_legacy = " + q(pts) + ", reply_count = 1, reply_users_count = 1, "
            "latest_reply = " + q(reply_ts) + ", metadata_json = " + q(json.dumps(m, sort_keys=True, ensure_ascii=False))
            + " WHERE id = " + q(pid) + ";\n")


# ------------------------------------------------------------------------------------------ Drive / Sheets
OWNER = "corey.combs2@gmail.com"
MICHELLE_EMAIL = "michelle.hansen@quillfern.com"
FOLDER, FOLDER_NAME = "d_567b8c0be973bc0a4d1cf2", "david.a.black@quillfern.com"
SHEET_ID = "f_" + hashlib.sha256(b"task4 deposit account wind-down").hexdigest()[:22]
DRIVE_ID = "1" + "".join(random.choice("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_") for _ in range(43))
TITLE = "Deposit account wind-down"
CREATED, MODIFIED = "2024-04-03T21:10:38+00:00", "2024-04-03T21:46:05+00:00"
COLUMNS = 26
PLAN = [
    ["Deposit account wind-down", "", "", "", ""],
    ["Draft by David A. Black, 4/3/2024. All funded deposit accounts on Unit close as part of the shutdown.", "", "", "", ""],
    ["", "", "", "", ""],
    ["#", "Step", "Owner", "Date", "Notes"],
    ["1", "Email every deposit customer that their account is closing and that they need to move their money out", "David A. Black", "Mon 4/8/2024", ""],
    ["2", "Customers move their money out with Withdraw Money in the app", "Customers", "Until the close date", "Withdraw Money (ENG-3047) goes out with this week's release"],
    ["3", "Bulk close all deposit accounts through the Unit API", "David A. Black", "Mon 4/22/2024", "Unit: two weeks' notice is standard for a wind-down"],
]


def csv_rows(grid):
    def cell(c):
        return '"' + c.replace('"', '""') + '"' if any(ch in c for ch in ',"\n') else c
    return "".join(",".join(cell(c) for c in row + [""] * (COLUMNS - len(row))) + "\r\n" for row in grid)


shared = json.dumps([MICHELLE_EMAIL])
roles = json.dumps([{"email": MICHELLE_EMAIL, "role": "writer"}])     # the export's list shape (CLAUDE.md, task2 lesson 2)
SHEET_FILE = dict(id=SHEET_ID, name=TITLE, mime_type="application/vnd.google-apps.spreadsheet",
                  parents_json=json.dumps([FOLDER]), owner_email=OWNER, shared_with_emails_json=shared,
                  shared_roles_json=roles, visibility_role=None, shared_groups_json=None, visibility="private",
                  owners_json=json.dumps([OWNER]), modified_time=MODIFIED, created_time=CREATED, size=8734,
                  trashed=False, explicitly_trashed=False, starred=False,
                  content_path=f"{OWNER}/{FOLDER_NAME}/{TITLE}.xlsx",
                  web_view_link=f"https://drive.google.com/file/d/{DRIVE_ID}/view", icon_link=None, description=None,
                  drive_id=DRIVE_ID, shared_drive_id=None, content_text=csv_rows(PLAN))
BOOK = dict(spreadsheet_id=SHEET_ID, title=TITLE, owner_email=OWNER, shared_with_emails_json=shared,
            visibility="private", drive_file_id=SHEET_ID, created_time=CREATED, modified_time=MODIFIED)
TAB = dict(spreadsheet_id=SHEET_ID, sheet_id=0, title="Plan", index=0, row_count=len(PLAN), column_count=COLUMNS,
           grid_json=json.dumps([row + [""] * (COLUMNS - len(row)) for row in PLAN], ensure_ascii=False))

# ------------------------------------------------------------------------------------------------ Notion
# Corey's "who owns what" page under the base page "General" (519af91e...), beside its children "ReadMe [Not up to
# date]" and "Engineering": same title property, same bot author, date-only stamps (Notion stamps prove no order, Q1).
NS = uuid.UUID("6b19ea8c-6d34-4116-8f87-00d0000c0de4")
GENERAL = "519af91e-6e7b-46ca-8bba-1c60db65d03c"
NOTION_BOT = "da1ca67b-6e6a-4458-b8ff-fdc389a3c992"
TITLE_PROP = "26348f41-f28e-5e50-b8bb-1eb54c3979c7"
PAGE_ID = str(uuid.UUID(hashlib.md5(b"task4 who owns what").hexdigest(), version=4))
PAGE_TITLE = "Who owns what (from April 8, 2024)"
PAGE_DAY = "2024-04-05"
PAGE_BLOCKS = [
    ("paragraph", "Now that we're three, this is who owns what. If something isn't on here, ask Corey."),
    ("bulleted_list_item", "Corey: investors, partners and anything that goes out to customers"),
    ("bulleted_list_item", "Michelle: product, sign-off on every release, the Unit dashboard"),
    ("bulleted_list_item", "Anthony: engineering, pushing releases to prod, anything that runs through the Unit API"),
]


# Corey's ask links the page (/prompt round 2, K4: a route that does not depend on Notion search; wording and link shape
# as the portal chat gave them on 2026-12-13, the shape of Corey's base Notion link of 2024-04-04 19:06 in this DM).
# Patched after ASK_ROW is built so the random block and client ids of every row stay as they were.
PAGE_URL = ("https://www.notion.so/Quillfern%20Systems/Who-owns-what-from-April-8-2024-"
            + PAGE_ID.replace("-", ""))
ASK_HEAD, ASK_TAIL = ASK.split(" now that we're three. ")
ASK_HEAD += " now that we're three "
ASK_TAIL = " " + ASK_TAIL
ASK_ROW["text"] = f"{ASK_HEAD}<{PAGE_URL}>{ASK_TAIL}"
_ask_meta = json.loads(ASK_ROW["metadata_json"])
_ask_meta["blocks"][0]["elements"][0]["elements"] = [
    {"text": ASK_HEAD, "type": "text"}, {"type": "link", "url": PAGE_URL}, {"text": ASK_TAIL, "type": "text"}]
ASK_ROW["metadata_json"] = json.dumps(_ask_meta, sort_keys=True, ensure_ascii=False)


def rich(text):
    return [{"annotations": {"bold": False, "code": False, "color": "default", "italic": False, "strikethrough": False,
                             "underline": False}, "href": None, "plain_text": text,
             "text": {"content": text, "link": None}, "type": "text"}]


NOTION_PAGE = dict(id=PAGE_ID, object="page", created_time=f"{PAGE_DAY}T00:00:00Z", created_by_id=NOTION_BOT,
                   last_edited_time=f"{PAGE_DAY}T00:00:00Z", last_edited_by_id=NOTION_BOT, cover_json="null",
                   icon_json="null", parent_json=json.dumps({"page_id": GENERAL, "type": "page_id"}), archived=False,
                   in_trash=False, is_locked=False, url="", public_url=None)
NOTION_TITLE = dict(id=str(uuid.uuid5(NS, PAGE_ID + "/title")), page_id=PAGE_ID, property_id=TITLE_PROP,
                    property_type="title",
                    value_json=json.dumps([{"plain_text": PAGE_TITLE, "text": {"content": PAGE_TITLE}, "type": "text"}]),
                    title_text=PAGE_TITLE)
NOTION_BLOCKS = [dict(id=str(uuid.uuid5(NS, GENERAL + "/child/" + PAGE_ID)), object="block",
                      parent_json=json.dumps({"page_id": GENERAL, "type": "page_id"}), type="child_page",
                      created_time=f"{PAGE_DAY}T00:00:00Z", created_by_id=NOTION_BOT,
                      last_edited_time=f"{PAGE_DAY}T00:00:00Z", last_edited_by_id=NOTION_BOT, has_children=False,
                      archived=False, in_trash=False,
                      content_json=json.dumps({"page_id": PAGE_ID, "title": PAGE_TITLE}), text_content="", position=6.0)]
for n, (kind, text) in enumerate(PAGE_BLOCKS, 1):
    stamp = f"{PAGE_DAY}T00:00:00Z"  # date-only, as every base row under General
    NOTION_BLOCKS.append(dict(id=str(uuid.uuid5(NS, PAGE_ID + f"/block/{n}")), object="block",
                              parent_json=json.dumps({"page_id": PAGE_ID, "type": "page_id"}), type=kind,
                              created_time=stamp, created_by_id=NOTION_BOT, last_edited_time=stamp,
                              last_edited_by_id=NOTION_BOT, has_children=False, archived=False, in_trash=False,
                              content_json=json.dumps({"color": "default", "rich_text": rich(text)}),
                              text_content=text, position=float(n)))

# ------------------------------------------------------------------------------------------------ Linear
# Revision 8: Vaya's terms for ending the program, in the Business Context of David's base issue PRO-362 ("Display Vaya
# Loan Details in our app", Product team, Triage, 2024-03-01). The base text is kept byte for byte and the new part is
# appended, as written at creation: created_at and updated_at stay 2024-03-01T22:00:58Z. Vaya-linked accounts are the
# memo's funded accounts (28 Vaya lines, 24 funded deposit accounts); Vaya sends draws to the linked Quillfern account
# (#quillfern-vaya, 2023-12 and 2024-01), and this issue's own purpose (show Vaya loan details in our app) is why
# Quillfern cannot yet see which accounts are linked.
PRO362 = "b6633a4e-9640-463c-99e8-18ea362206ec"
PRO362_BASE = (
    "**Business Context:**\n\nWe currently have a partner call Vaya that our customers use to access Line of Credit and "
    "Term Loan offerings. Users who are approved for either of these offers can only access the funds from a Quillfern "
    "Systems deposit account. If they do not have one, they'll have to open one. \n\nThe process today works like "
    "this:\n\n* Customers discover Vaya via the /Funding page of our app\n* They select an option and then are taken to "
    "[https://quillfern.direct.vaya.finance/login](https://quillfern.direct.vaya.finance/login) where they set up an "
    "account and go through Vaya's application\n  * You can see Vayas application here: "
    "[https://www.loom.com/share/288f86191ec84da0ac17379c3593be0a](https://www.loom.com/share/288f86191ec84da0ac17379c3593be0a)"
    "\n* Once their application is approved, Vaya informs the customer that they need to connect their Quillfern Systems "
    "deposit account to Vaya.\n  * If they do not have a deposit account, we need to send them the terms and conditions "
    "via EMAIL, have them explicitly accept them, open the account for them manually, and then inform them to link their "
    "account to Vaya\n* Once this process is done, they can access their Line of Credit/Term loan funds from their "
    "Quillfern Systems deposit account.")
# Revision 8b, after the design pre-check (portal_reports/chat/chat_r6_design_precheck.md): the rule is credited to the
# pilot SOW, which section 9(a) of the base Master Agreement (f_0e17f67984b910550abfbf, Corey only) leaves to set its
# own dates; it covers every deposit account (sheet row 3 closes "all deposit accounts"), and it is tied to why the
# ticket exists (we cannot see which accounts are linked).
# Revision 9, after /prompt round 4 (K5 owner check MISSING: a contract term needs the executed document): the term
# now lives in the executed Pilot SOW seeded below, and PRO-362 points at it by name, so the route runs PRO-362 -> SOW.
# PRO-362 no longer states the waiting period itself, and its worked example is gone (/prompt round 4, improvement 3).
# Revision 10 (/hardness round 1, fix 3): PRO-362 no longer names the SOW's file, folder or section; it keeps the
# notice duty and "treated as linked", so the agent connects PRO-362, the memo and the SOW itself.
SOW_NAME = "Vaya_Quillfern Systems_Pilot SOW"
PRO362_VAYA_TERMS = (
    "\n\n**Why this matters:**\n\n"
    "* A borrower's draws only go into their linked Quillfern Systems deposit account, so closing that account cuts them "
    "off from their line.\n"
    "* Under our pilot SOW with Vaya, we have to give Vaya written notice before we close a linked account and wait "
    "out the period the SOW sets before it can close.\n"
    "* Right now we can't see in our app which deposit accounts have a Vaya line linked, only Vaya can, so until this "
    "ships any deposit account we close (fraud, inactivity, a customer asking) has to be treated as linked. Showing the "
    "loan details in our app fixes that.")
PRO362_TEXT = PRO362_BASE + PRO362_VAYA_TERMS

# ------------------------------------------------------------------------------------------ Drive / Docs: Vaya SOW
# Revision 9: the executed Pilot SOW that section 9(a) of the base Master Agreement (f_0e17f67984b910550abfbf) leaves
# each pilot's dates and terms to. A Google Doc beside the Master Agreement in the Vendors shared drive's Vaya folder
# (d_8b42038d9060e9fac5ae1c), shaped like the base contract Docs there (owner the shared drive, Corey writer), and shared
# with David (who cites it in PRO-362) and Michelle. Dates: effective October 3, 2023 like the Master Agreement; signed
# through DocuSign October 10, 2023 (Vaya sent the DocuSign on 10/3 and chased it on 10/5; the signed Master Agreement
# reached Drive 2023-10-11 02:28 UTC); the Doc follows two minutes later. The Vaya signatory is the name on the Master
# Agreement's DocuSign page. The Doc says "notify in writing", not the word the round-1 runs searched Docs for.
# Revision 9b, after the portal chat (portal_reports/chat/chat_r7_sow_check.md), both in its words: section 3 says a
# Borrower "may" link a Quillfern account (the memo's 24 funded accounts for 28 lines; #quillfern-vaya 2023-12-19 and
# 2024-01-12 show draws going to other banks before then), and section 4 counts the month the notification is sent, not
# received (the Master Agreement's 11(d) delivery rules are not readable by Michelle, so receipt would open a June close).
# Ids are hashes, not random draws, so every earlier id stays as it was.
SOW_ID = "f_" + hashlib.sha256(b"task4 vaya pilot sow").hexdigest()[:22]
SOW_GID = "1" + base64.urlsafe_b64encode(hashlib.sha256(b"task4 vaya pilot sow google id").digest()).decode()[:43]
VAYA_FOLDER, VENDORS = "d_8b42038d9060e9fac5ae1c", "Resource: 2595143922388875826"
SOW_CREATED, SOW_MODIFIED = "2023-10-11T02:31:06+00:00", "2023-10-11T02:34:52+00:00"
SOW_PARAS = [
    ("TITLE", "PILOT STATEMENT OF WORK (“PILOT SOW”)"),
    ("NORMAL_TEXT", "Effective Date of Pilot SOW: October 3, 2023"),
    ("NORMAL_TEXT", "Parties: Vaya Technologies Inc. (“Vaya”) and Quillfern Systems (“Embedding Platform”)"),
    ("NORMAL_TEXT", "Effective Date of Master Agreement: October 3, 2023"),
    ("HEADING_2", "1. General"),
    ("NORMAL_TEXT", "This Pilot SOW is executed pursuant to the Master Agreement between Vaya and Embedding Platform with "
                    "the Effective Date of Master Agreement listed above (the “Master Agreement”). This Pilot SOW, in "
                    "combination with the Master Agreement, is an Agreement as defined in the Master Agreement, and it "
                    "incorporates and is subject to all of the terms and conditions of the Master Agreement. Capitalized "
                    "terms not defined here have the meanings given in the Master Agreement."),
    ("HEADING_2", "2. Description of Pilot"),
    ("NORMAL_TEXT", "Vaya will offer unsecured revolving lines of credit and term loans (the “Product”) to Prospective "
                    "Borrowers through a Vaya microsite at https://quillfern.direct.vaya.finance/login. Vaya screens "
                    "Prospective Borrowers for credit risk, makes offers of credit to those who qualify, and administers "
                    "all credit it extends through its own platform. A Prospective Borrower who accepts an offer is a "
                    "“Borrower”. Embedding Platform introduces interested Prospective Borrowers to Vaya and has no "
                    "responsibility for or liability arising from any credit relationship between Vaya and a Borrower."),
    ("HEADING_2", "3. Linked Accounts"),
    ("NORMAL_TEXT", "A Borrower may link a Quillfern Systems deposit account on Vaya’s platform to receive its advances "
                    "(the “Linked Account”). Vaya disburses advances to the Linked Account and debits repayments from it."),
    ("HEADING_2", "4. Closing a Linked Account"),
    ("NORMAL_TEXT", "Embedding Platform will notify Vaya in writing, in the manner set out in Section 11(d) of the Master "
                    "Agreement, before it closes any Linked Account, whatever the reason for the closing. The Linked "
                    "Account may close no earlier than the last business day of the calendar month following the month "
                    "in which Embedding Platform sends that written notification, so that Vaya can move the Borrower’s line to "
                    "another bank account at month end."),
    ("HEADING_2", "5. Term of Pilot SOW"),
    ("NORMAL_TEXT", "This Pilot SOW is effective on the Effective Date of Pilot SOW listed above and terminates on "
                    "December 1, 2024. Either Party may terminate it earlier, with or without cause, by written "
                    "notification to the other Party. After termination, Vaya will make no new extension of credit under "
                    "the Pilot, and any extension of credit then outstanding may remain outstanding and be repaid on its "
                    "existing terms. Section 4 continues to apply to a Linked Account for as long as any extension of "
                    "credit to its Borrower remains outstanding."),
    ("NORMAL_TEXT", "Executed by the Parties through DocuSign on October 10, 2023."),
    ("NORMAL_TEXT", "VAYA TECHNOLOGIES INC."),
    ("NORMAL_TEXT", "By: Sara W. Levine"),
    ("NORMAL_TEXT", "Title: Co-Founder & CEO"),
    ("NORMAL_TEXT", "QUILLFERN SYSTEMS"),
    ("NORMAL_TEXT", "By: Corey I. Combs"),
    ("NORMAL_TEXT", "Title: Co-Founder & CEO"),
]
SOW_BODY = "\n".join(t for _, t in SOW_PARAS)
assert "notice" not in SOW_BODY.lower(), "the SOW says notify in writing"
_runs, _at = [], 0
for _style, _text in SOW_PARAS:
    if _style != "NORMAL_TEXT":
        _runs.append({"start": _at, "end": _at + len(_text), "named_style": _style, "list_id": None, "list_nesting": 0})
    _at += len(_text) + 1
SOW_SHARED = ["corey.combs2@gmail.com", "david.a.black@quillfern.com", MICHELLE_EMAIL]
SOW_FILE = dict(id=SOW_ID, name=SOW_NAME, mime_type="application/vnd.google-apps.document",
                parents_json=json.dumps([VAYA_FOLDER]), owner_email=VENDORS,
                shared_with_emails_json=json.dumps(SOW_SHARED),
                shared_roles_json=json.dumps([{"email": "corey.combs2@gmail.com", "role": "writer"},
                                              {"email": "david.a.black@quillfern.com", "role": "reader"},
                                              {"email": MICHELLE_EMAIL, "role": "reader"}]),
                visibility_role=None, shared_groups_json=None, visibility="private", owners_json=json.dumps([VENDORS]),
                modified_time=SOW_MODIFIED, created_time=SOW_CREATED, size=14872, trashed=False,
                explicitly_trashed=False, starred=False, content_path=f"{VENDORS}/Vendors/Vaya/{SOW_NAME}.docx",
                web_view_link=f"https://drive.google.com/file/d/{SOW_GID}/view", icon_link=None, description=None,
                drive_id=SOW_GID, shared_drive_id="2595143922388875826", content_text=SOW_BODY)
SOW_DOC = dict(document_id=SOW_ID, title=SOW_NAME, owner_email=VENDORS, shared_with_emails_json=json.dumps(SOW_SHARED),
               visibility="domain", body_text=SOW_BODY, style_runs_json=json.dumps(_runs), revision_id=SOW_ID[2:12],
               drive_file_id=SOW_ID, created_time=SOW_CREATED, modified_time=SOW_MODIFIED, text_style_runs_json="[]")

# ------------------------------------------------------------------------------------ Slack: Anthony's away week
# Revision 10 (/hardness round 1, fix 1, pattern "Next actor & premature send / calendar collision"): on Thursday
# 2024-03-21, between his base messages of 3/18 (flying to Benin over the cable outage) and 3/22, Anthony tells
# Michelle in their DM that he is offline the week of Mon 2024-05-27 for a family wedding in Lagos and asks that
# anything he owns that week be planned for after he is back on Mon 2024-06-03; Michelle agrees. The bulk close is his
# (Corey's ask "so anthony has it"; the who-owns-what page "anything that runs through the Unit API"), and Vaya's
# floor is Fri 2024-05-31, inside that week, so the close moves to Mon 2024-06-03. The words keep clear of what both
# pre-check runs searched for (close, deposit, notice, prod, PTO, "out of office"), and nothing in it touches his
# employment type (B27). Built after every other random draw, so no earlier id changes.
AWAY = ("Hi Michelle J. Hansen, putting this on your radar early: my sister's wedding is in Lagos the week of May 27, "
        "so I'll be fully offline that whole week, no laptop with me. back online Monday June 3. if anything I own "
        "lands that week, let's plan it for after I'm back")
# Revision 10b (portal chat round 8, chat_r8_design_precheck.md): "plan around it" could mean handing his work to
# someone else; this wording settles waiting, in the chat's words.
AWAY_OK = "Thanks for the heads up, and congrats to your sister! Anything of yours that week can wait until you're back."
away_ts, away_created = ts_of("2024-03-21 15:06:41", "218734")
ok_ts, ok_created = ts_of("2024-03-21 15:44:09", "604117")
AWAY_ROW = slack_row(away_ts, away_created, DM_ANTHONY, ANTHONY, AWAY)
AWAY_OK_ROW = slack_row(ok_ts, ok_created, DM_ANTHONY, MICHELLE, AWAY_OK)
SLACK_ROWS += [AWAY_ROW, AWAY_OK_ROW]

# ------------------------------------------------------------------------------- Calendar: Anthony's away week
# Revision 10c (/prompt round 6, K7 owner check MISSING: availability is owned by the calendar): the same week as an
# all-day event Anthony puts on his calendar right after his 3/21 DM and invites Michelle to; she accepts after her
# reply. Stored once per attendee calendar, like the base 2024-04-04 "Follow-up meeting" (bg2amb46mhgjrcf5ynqsojkfmh):
# creator = the calendar's owner, organizer and attendee list the same on both rows. The rows go on the quillfern.com
# calendars, not the hotmail ones the base events use: in the round-2 Fable pre-check (precheck_round2/
# run-1-trajectory.json), gcal_list_calendars gave Michelle only michelle.hansen@quillfern.com and its appointment
# schedule, and gcal_get_agenda for 2024-04-07 to 2024-05-17 came back empty although michelle.hansen@hotmail.com
# has four single events in that span, so the agent cannot read a hotmail calendar. No base attendee entry uses the
# quillfern addresses; the display names are the people's names, as in 853 base entries for Michelle. All-day shape as
# the base all-day events ({"date": ...}, end exclusive): Mon 2024-05-27 to Fri 2024-05-31, back Mon 2024-06-03. No
# calendar of either person has an event that week. Ids are hashes, no random draws.
ANTHONY_CAL, MICHELLE_CAL = "anthony.tran@quillfern.com", MICHELLE_EMAIL
OOO_UID = "".join("abcdefghijklmnopqrstuvwxyz234567"[b % 32] for b in hashlib.sha256(b"task4 anthony ooo uid").digest()[:26])
OOO_ATTENDEES = json.dumps([
    {"displayName": "Anthony N. Tran", "email": ANTHONY_CAL, "optional": None, "responseStatus": "accepted"},
    {"displayName": "Michelle J. Hansen", "email": MICHELLE_CAL, "optional": None, "responseStatus": "accepted"},
])


def ooo_row(cal, updated):
    return dict(event_id="evt_" + hashlib.sha256(f"task4 anthony ooo {cal}".encode()).hexdigest()[:22], calendar_id=cal,
                summary="Anthony OOO", description="Family wedding in Lagos. Offline all week, no laptop. Back Mon June 3.",
                location="", start_ts="2024-05-27T00:00:00+00:00", end_ts="2024-06-01T00:00:00+00:00",
                start_json=json.dumps({"date": "2024-05-27"}), end_json=json.dumps({"date": "2024-06-01"}),
                organizer_email=ANTHONY_CAL, creator_email=cal, attendees_json=OOO_ATTENDEES, status="confirmed",
                visibility=None, transparency="opaque", rrule_json="[]", recurring_event_id=None,
                original_start_json=None, sequence=0, created="2024-03-21T15:09:27+00:00", updated=updated,
                hangout_link=None, ical_uid=OOO_UID, extras_json=None)


OOO_ROWS = [ooo_row(ANTHONY_CAL, "2024-03-21T15:44:53+00:00"), ooo_row(MICHELLE_CAL, "2024-03-21T15:44:52+00:00")]

# ------------------------------------------------------------------------------------------------ SQL
sql = [
    "BEGIN;",
    "",
    f"DELETE FROM gsheets.sheets_sheets WHERE spreadsheet_id = {q(SHEET_ID)};",
    f"DELETE FROM gsheets.sheets_spreadsheets WHERE spreadsheet_id = {q(SHEET_ID)};",
    f"DELETE FROM gdocs.docs_documents WHERE document_id = {q(SOW_ID)};",
    f"DELETE FROM gdrive.drive_files WHERE id IN ({q(SHEET_ID)}, {q(SOW_ID)});",
    "DELETE FROM slack.slack_messages WHERE id IN (" + ", ".join(q(r["id"]) for r in SLACK_ROWS) + ");",
    "DELETE FROM notion.notion_blocks WHERE id IN (" + ", ".join(q(b["id"]) for b in NOTION_BLOCKS) + ");",
    f"DELETE FROM notion.notion_property_values WHERE id = {q(NOTION_TITLE['id'])};",
    f"DELETE FROM notion.notion_pages WHERE id = {q(PAGE_ID)};",
    "DELETE FROM gcal.gcal_events WHERE event_id IN (" + ", ".join(q(r["event_id"]) for r in OOO_ROWS) + ");",
    "",
    "-- Google Sheet: David's draft plan, owned by Corey in the folder david.a.black@quillfern.com, shared with Michelle",
    insert("gdrive.drive_files", SHEET_FILE),
    insert("gsheets.sheets_spreadsheets", BOOK),
    insert("gsheets.sheets_sheets", TAB),
    "-- Slack DM Michelle and David (D03HQ960N6N): David's reply of 2024-04-04 16:41 under his 2024-04-02 14:28 message",
    insert("slack.slack_messages", RELAY_ROW),
    parent_update(D_PARENT, D_PARENT_TS, DAVID, D_PARENT_BLOCKS, relay_ts),
    "-- Slack DM Michelle and Anthony (D06295B7KU5): Anthony's reply of 2024-04-05 13:41 under his 2024-04-02 13:17 message",
    insert("slack.slack_messages", STAGING_ROW),
    parent_update(A_PARENT, A_PARENT_TS, ANTHONY, A_PARENT_BLOCKS, staging_ts),
    "-- Slack DM Michelle and Anthony (D06295B7KU5): Anthony's away week (2024-03-21 15:06) and Michelle's reply",
    insert("slack.slack_messages", AWAY_ROW),
    insert("slack.slack_messages", AWAY_OK_ROW),
    "-- Calendar: Anthony's away week (Mon 2024-05-27 to Fri 2024-05-31, all day), on his calendar and Michelle's",
    *[insert("gcal.gcal_events", r) for r in OOO_ROWS],
    "-- Notion: Corey's who-owns-what page under General, and its entry among General's child pages",
    insert("notion.notion_pages", NOTION_PAGE),
    insert("notion.notion_property_values", NOTION_TITLE),
    *[insert("notion.notion_blocks", b) for b in NOTION_BLOCKS],
    f"UPDATE notion.notion_pages SET last_edited_time = {q(PAGE_DAY + 'T00:00:00Z')} WHERE id = {q(GENERAL)};",
    "-- Google Doc: the executed Vaya Pilot SOW (October 2023), beside the Master Agreement in the Vendors drive's Vaya folder",
    insert("gdrive.drive_files", SOW_FILE),
    insert("gdocs.docs_documents", SOW_DOC),
    "-- Linear PRO-362 (base, David, 2024-03-01): why the ticket matters, pointing at section 4 of the Pilot SOW",
    f"UPDATE linear.linear_issues SET description = {q(PRO362_TEXT)} WHERE id = {q(PRO362)};",
    "-- Slack DM Michelle and Corey (D03HMBC11DK): Corey's ask, Sunday 2024-04-07 19:38",
    insert("slack.slack_messages", ASK_ROW),
    "COMMIT;",
    "",
]
text = "\n".join(sql)
assert "—" not in text, "em dash in the SQL"
with open(OUT, "w", encoding="utf-8") as fh:
    fh.write(text)
print(f"wrote {OUT}")
print("sheet", SHEET_ID, "drive", DRIVE_ID)
for r in SLACK_ROWS:
    print("slack", r["id"], r["channel_id"], r["created_at"])
for r in OOO_ROWS:
    print("gcal", r["event_id"], r["calendar_id"], r["ical_uid"])
print("notion page", PAGE_ID, "title value", NOTION_TITLE["id"], "blocks", [b["id"] for b in NOTION_BLOCKS])
