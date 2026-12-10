"""Generate 01_Universe_Inject.sql for task2_6b173b2bf5fb21347a0be66d (Upper90 closing checklist Doc + tracker Sheet)."""
import json
import sys

OUT = sys.argv[1]

COREY = "corey.combs2@gmail.com"
BETTY = "betty.hamilton@quillfern.com"
FOLDER = "d_63cf8b35d9a8ee34f25728"          # Corey's My Drive root (the Upper90 folder is on a shared drive)
# shared_roles_json: the live Postgres rows hold an object {"email": "role"} (5,132 of 5,132 in the download);
# /injection round 1 read the service export, where it is a list of {"email","role"}. Pick after the portal chat answers.
ROLES_SHAPE = "list"                         # the /injection review and the portal chat (2026-12-09) require the export's list

DOC_ID, DOC_DRIVE = "f_20af86c7fa1816e750fa13", "18n8uLpVPdD3KHJLUrDevMS75sjiJuhVMH-3XCV-h0bQ"
SHEET_ID, SHEET_DRIVE = "f_2f400c2a36d236154f47fc", "1xvUXczelDmNSheMKiie07wv27KtMIr6R-yBnIKtce4e"
DOC_TITLE, SHEET_TITLE = "Upper90 closing checklist", "Upper90 closing tracker"
DOC_CREATED, DOC_MODIFIED = "2022-05-25 15:52:40+00", "2022-05-25 16:18:05+00"
SHEET_CREATED, SHEET_MODIFIED = "2022-05-25 16:01:13+00", "2022-05-25 16:16:47+00"

# (kind, text): kind is title | meta | heading | para | item
DOC = [
    ("title", "Upper90 closing checklist"),
    ("meta", "Corey I. Combs - last updated May 25, 2022"),
    ("heading", "Where we are"),
    ("para", "Final term sheet went to the board this morning (Upper90-Quillfern Systems - Term Sheet_vSent_Final). "
             "They dropped the board observer seat, so unless someone objects I'm signing this week. Upper90's counsel "
             "starts on the loan and security agreement once it's signed. Goal is to close and take the first draw before "
             "the end of June, which means everything on our side needs to be ready by June 10."),
    ("heading", "Signing"),
    ("item", "Term sheet signature (Corey) after board sign-off"),
    ("item", "Board consent approving the facility (Corey to circulate)"),
    ("item", "Officer's certificate (Corey)"),
    ("heading", "Conditions precedent to closing"),
    ("para", "Pulled from the term sheet:"),
    ("item", "Loan and security agreement, DACA on the controlled account, perfection certificate"),
    ("item", "Satisfactory confirmatory diligence by Upper90"),
    ("item", "Background checks on key management"),
    ("item", "Payment of fees due at closing"),
    ("item", "Insurance certificate with Upper90 as loss payee"),
    ("heading", "Diligence requests"),
    ("item", "Bank statements for the last 12 months, operating and collections accounts (Corey)"),
    ("item", "Credit policy and the current UW model (Corey)"),
    ("item", "CC receivables tape as of May 31 (Corey)"),
    ("item", "Fully diluted cap table (Corey)"),
    ("item", "Org chart and people list (People tab in the Upper90 closing tracker)"),
    ("heading", "Background checks"),
    ("para", "Upper90 runs its own checks on officers. Our only officers are me and Betty R. Hamilton, so nothing is "
             "needed from us for the two of us. For the rest of key management they'll rely on our Checkr reports and "
             "want a copy of each one in the data room. For us they're treating key management as the officers plus "
             "whoever owns credit and underwriting decisions."),
    ("para", "Everyone else on the people list just needs a yes or no on whether a check was run. No reports."),
    ("heading", "People list"),
    ("para", "The People tab in the tracker is copied over from the Q2 hiring plan, so it only has the roles we planned "
             "to hire for. I'm adding everyone else myself from Justworks: sales, ops and the rest of eng. Betty R. "
             "Hamilton - can you take the credit row and the eng/data rows from the plan? For each one I need the name, "
             "how they're engaged (W-2, 1099 or vendor) and where the background check stands."),
    ("heading", "Open items"),
    ("item", "Confirm the board observer seat is out of the LSA draft too, not just the term sheet"),
]

CHECKLIST = [
    ["Item", "Owner", "Status", "Target", "Notes"],
    ["Term sheet signature", "Corey", "Waiting on board", "5/27", ""],
    ["Board consent approving facility", "Corey", "Drafting", "5/31", ""],
    ["Officer's certificate", "Corey", "Not started", "6/10", ""],
    ["Loan and security agreement", "Upper90 counsel", "Not started", "6/10", "Starts after TS is signed"],
    ["DACA - controlled account", "Corey", "Not started", "6/10", ""],
    ["Perfection certificate", "Corey", "Not started", "6/10", ""],
    ["Insurance certificate (loss payee)", "Corey", "Not started", "6/10", ""],
    ["Background checks - key management", "Corey / Betty", "In progress", "6/10", "Checkr reports go in the data room"],
    ["People list", "Corey / Betty", "In progress", "6/3", "People tab"],
    ["Bank statements L12M", "Corey", "In progress", "6/3", ""],
    ["Credit policy + UW model", "Corey", "Not started", "6/3", ""],
    ["CC receivables tape", "Corey", "Not started", "6/1", "As of 5/31"],
    ["Cap table (fully diluted)", "Corey", "Not started", "6/3", ""],
]
PEOPLE = [
    ["Area", "Role (Q2 plan)", "Planned as", "Name", "Engaged as (W-2 / 1099 / vendor)", "Background check",
     "Key management?", "Notes"],
    ["Credit", "Head of Credit Risk", "Full-time", "", "", "", "", ""],
    ["Engineering", "Principal engineer", "Full-time", "", "", "", "", ""],
    ["Engineering", "Summer engineering intern", "Intern (W-2)", "", "", "", "", ""],
    ["Data", "Data intern (dashboards)", "Intern (W-2)", "", "", "", "", ""],
    ["Sales / ops / rest of eng", "", "", "", "", "", "", "CC adding from Justworks"],
]


def body_and_runs(doc):
    text, runs, lists = "", [], 0
    prev = None
    for kind, line in doc:
        start = len(text)
        text += line + "\n"
        end = start + len(line)
        if kind == "title":
            runs.append({"start": start, "end": end, "named_style": "TITLE", "list_id": None, "list_nesting": 0})
        elif kind == "heading":
            runs.append({"start": start, "end": end, "named_style": "HEADING_2", "list_id": None, "list_nesting": 0})
        elif kind == "item":
            if prev != "item":
                lists += 1
            runs.append({"start": start, "end": end, "named_style": "NORMAL_TEXT", "list_id": f"list_{lists}",
                         "list_nesting": 1})
        prev = kind
    return text.rstrip("\n"), runs


def csv_rows(grid):
    def cell(v):
        v = str(v)
        return '"' + v.replace('"', '""') + '"' if any(ch in v for ch in ',"\n') else v
    return "\n".join(",".join(cell(v) for v in row) for row in grid)      # plain \n: editors strip a raw \r in the SQL file


def q(value):
    if value is None:
        return "NULL"
    if isinstance(value, bool):
        return "TRUE" if value else "FALSE"
    if isinstance(value, int):
        return str(value)
    return "'" + str(value).replace("'", "''") + "'"


# PostgreSQL reserves "references" (gmail_messages has such a column); "index" is quoted the way base SQL does it
QUOTE = {"references", "index", "user", "order", "group", "default", "check", "column", "table", "end", "limit"}


def insert(table, row):
    cols = ", ".join(f'"{c}"' if c in QUOTE else c for c in row)
    vals = ",\n  ".join(q(v) for v in row.values())
    return f"INSERT INTO {table} ({cols}) VALUES (\n  {vals}\n);\n"


body, runs = body_and_runs(DOC)
shared = json.dumps([BETTY])
roles = (json.dumps({BETTY: "writer"}) if ROLES_SHAPE == "object"
         else json.dumps([{"email": BETTY, "role": "writer"}]))

drive_common = dict(parents_json=json.dumps([FOLDER]), owner_email=COREY, shared_with_emails_json=shared,
                    shared_roles_json=roles, visibility_role=None, shared_groups_json=None, visibility="private",
                    owners_json=json.dumps([COREY]))

doc_file = dict(id=DOC_ID, name=DOC_TITLE, mime_type="application/vnd.google-apps.document", **drive_common,
                modified_time=DOC_MODIFIED, created_time=DOC_CREATED, size=9412, trashed=False, explicitly_trashed=False,
                starred=False, content_path=f"{COREY}/{DOC_TITLE}.docx",
                web_view_link=f"https://drive.google.com/file/d/{DOC_DRIVE}/view", icon_link=None, description=None,
                drive_id=DOC_DRIVE, shared_drive_id=None, content_text=body)
doc_row = dict(document_id=DOC_ID, title=DOC_TITLE, owner_email=COREY, shared_with_emails_json=shared,
               visibility="private", body_text=body, style_runs_json=json.dumps(runs), revision_id=DOC_ID[2:12],
               drive_file_id=DOC_ID, created_time=DOC_CREATED, modified_time=DOC_MODIFIED, text_style_runs_json="[]")
sheet_file = dict(id=SHEET_ID, name=SHEET_TITLE, mime_type="application/vnd.google-apps.spreadsheet", **drive_common,
                  modified_time=SHEET_MODIFIED, created_time=SHEET_CREATED, size=11806, trashed=False,
                  explicitly_trashed=False, starred=False, content_path=f"{COREY}/{SHEET_TITLE}.xlsx",
                  web_view_link=f"https://drive.google.com/file/d/{SHEET_DRIVE}/view", icon_link=None, description=None,
                  drive_id=SHEET_DRIVE, shared_drive_id=None, content_text=csv_rows(CHECKLIST))
book_row = dict(spreadsheet_id=SHEET_ID, title=SHEET_TITLE, owner_email=COREY, shared_with_emails_json=shared,
                visibility="private", drive_file_id=SHEET_ID, created_time=SHEET_CREATED, modified_time=SHEET_MODIFIED)
COLUMNS = 26
tabs = [dict(spreadsheet_id=SHEET_ID, sheet_id=i, title=title, index=i, row_count=len(grid), column_count=COLUMNS,
             grid_json=json.dumps([row + [""] * (COLUMNS - len(row)) for row in grid], ensure_ascii=False))
        for i, (title, grid) in enumerate([("Checklist", CHECKLIST), ("People", PEOPLE)])]


# ----------------------------------------------------------------------------------------------- Slack
import hashlib
from datetime import datetime, timezone

TEAM = "TAA29N4F3"
PEOPLE_SLACK = {"UMQQFP6BKKN": "Corey I. Combs", "UZ2D7J19ILI": "Betty R. Hamilton", "U7DLO2Z0RZ5": "Anthony U. Stephens",
                "UFFHG1MGS6T": "David A. Black", "UDMQBDEV1EW": "Megan A. Martin",
                "UCW542MJDY0": "Michael F. Henry"}   # the summer intern's Slack profile name (portal chat r7 q4 c)
GENERAL, DM_BETTY_COREY = "CAAJB5WSW", "DU6RY8X4H"
BG_PARENT, BG_PARENT_TS = "d8f5c40d72759b287366db0e9509acc5", "1644706199.173069"   # base: Corey, 2022-02-12 22:49 UTC
# Rows seeded by revision 4 (/injection round 2) and dropped in revision 5: removed again if they are present.
# /injection round 2 advisory C-1: the export lists Betty in no public channel at S2, only DMs, so the deciding
# Checkr message moved into the Betty-Corey DM and the #recruiting thread (archived, 0 members) became an email.
DROPPED_SLACK_IDS = ["60c11fafa5b7cdbe02012626791e9ef4", "3096f99b89bba1a736dd48613fc207e3",
                     "50d8500e327d3a86b9a6dd0c64fe5c21", "0d9c228c91aaaefd6e8d085d28d2f4b0",
                     # revision 6 drops the four #general "done" replies of revisions 4-5: the portal chat
                     # (portal_reports/chat/chat_r3_q7_general_visibility.md) says #general lists only Corey and one other
                     # member, so Betty cannot read the thread and none of the four authors is a listed member.
                     "0340cffca16e325e985ef03a11bc0145", "5074c7c063b433137992cecb921a7772",
                     "f120736605e7324cd0030975d97e02a6", "7bfaa1ace21925eab330be13f6431a5f"]
# Revisions 4-5 also set the parent's reply_count to 5. Revision 6 leaves the parent alone (base: 1 reply, Corey's
# Checkr link), so it must run on a fresh universe: redeploy the Explorer env with Snapshot: None first.

DM_BETTY_INTERN = "D03CQU0J96G"
# base parents that gain seeded replies in revision 9: (id, ts, author, block_id, text)
PE_PARENT, PE_PARENT_TS = "07b29a468c8b18e12a3e8acbb8a144db", "1652286139.498229"       # Corey, 2022-05-11 16:22:19 UTC
STRIPE_PARENT, STRIPE_PARENT_TS = "e45806fbe01411325f4244cb25ad5889", "1653328584.039049"  # Betty, 2022-05-23 17:56:24 UTC
BASE_PARENTS = {
    PE_PARENT: (PE_PARENT_TS, "UMQQFP6BKKN", "W4DD",
                "about to meet with Melissa O. Smith and he has Brandon G. Black right after. What's your rating 1-5?"),
    STRIPE_PARENT: (STRIPE_PARENT_TS, "UZ2D7J19ILI", "nTB", "invite to stripe sent"),
}

# (key, ts fraction, client_msg_id, block_id, channel, thread parent id, parent ts, parent user, user, UTC time, parts)
# parts: text, or ("user", id) for a mention
SLACK = [
    ("dm_checkr", "367709", "15fb33ab-2c4e-46f6-9b08-dfcc0f871723", "gvA5", DM_BETTY_COREY, None,
     None, None, "UMQQFP6BKKN", "2022-02-18 20:06:47",
     ["fyi the checkr re-runs are all back and everyone came back clear, Vincent T. Johns included (his invite went "
      "out with his offer paperwork). PDFs are saved in Team > Employees on the shared drive"]),
    # revision 7: settles the principal engineer's check (Betty, 2022-05-13: "also mentioned the bg check in case we
    # hadn't done that"); the base DM calls him Melissa O. Smith, as the Justworks I-9 email of 2022-05-19 also does
    ("dm_pe_checkr", "583127", "5d2e8f61-0b7a-4c39-9e1d-7a4f3c2b8e90", "Qe3x", DM_BETTY_COREY, None,
     None, None, "UMQQFP6BKKN", "2022-05-20 17:12:08",
     ["re Melissa O. Smith - justworks and his part of the I-9 are done. haven't sent his checkr invite yet, figured "
      "i'd send it on his first day when he brings in his I-9 docs"]),
    # revision 9 (pre-check round 1 and /hardness round 1: both models solved revision 8). Two reversals, each a
    # normal thread reply under a base parent: a history read does not return them and they share no word with any
    # search either run made. Trap A: the principal engineer's check was run after all.
    ("rply_pe_done", "846219", "b7e41c9a-52d3-4f0e-8a6b-1c9d7e3f5a24", "mK7q", DM_BETTY_COREY, PE_PARENT,
     PE_PARENT_TS, "UMQQFP6BKKN", "UMQQFP6BKKN", "2022-05-24 21:14:37",
     ["closing the loop on our new hire here: he asked when we'd run his report so i kicked it off saturday instead "
      "of waiting. came back clean this morning"]),
    # Trap B: the summer intern's April check never went through; Betty puts the new link on Corey.
    ("rply_intern_expired", "271539", "4D2A9C1E-7B36-4F58-A0C4-9E1B6D3F8A72", "Yt2", DM_BETTY_INTERN, STRIPE_PARENT,
     STRIPE_PARENT_TS, "UZ2D7J19ILI", "UCW542MJDY0", "2022-05-24 16:03:12",
     ["Hi Betty R. Hamilton, sorry, unrelated to Stripe: I was going through my email and saw that the report link "
      "Corey sent me in April (the one that asked for my SSN and past addresses) never went through. I think I missed "
      "the last step, and the link has expired now. Could someone send me a new one? I can finish it the same day."]),
    ("rply_betty_ack", "604118", "9F3B6E21-C4A7-4D15-8E0B-2A7C5D9F1B36", "p4Hn", DM_BETTY_INTERN, STRIPE_PARENT,
     STRIPE_PARENT_TS, "UZ2D7J19ILI", "UZ2D7J19ILI", "2022-05-24 16:20:45",
     ["thanks for flagging! I'll get Corey to send you a new one"]),
]


def epoch(utc):
    return int(datetime.strptime(utc, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc).timestamp())


TS = {m[0]: f"{epoch(m[9])}.{m[1]}" for m in SLACK}
# base message ids are the first 32 hex characters of sha256("<channel_id>|<ts>")
MID = {m[0]: hashlib.sha256(f"{m[4]}|{TS[m[0]]}".encode()).hexdigest()[:32] for m in SLACK}
MID[BG_PARENT] = BG_PARENT
for _base in BASE_PARENTS:
    MID[_base] = _base


def slack_text(parts):
    out = ""
    for part in parts:
        out += f"<@{part[1]}>" if isinstance(part, tuple) else part.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return out


def blocks(parts):
    elements = [{"type": "user", "user_id": p[1]} if isinstance(p, tuple) else {"text": p, "type": "text"} for p in parts]
    return [{"block_id": None, "elements": [{"elements": elements, "type": "rich_text_section"}], "type": "rich_text"}]


def slack_rows():
    replies = {}
    for m in SLACK:
        if m[5]:
            replies.setdefault(m[5], []).append(m)
    rows = []
    for mid, _, client, block_id, channel, parent, parent_ts, parent_user, user, utc, parts in SLACK:
        name = PEOPLE_SLACK[user]
        meta_blocks = blocks(parts)
        meta_blocks[0]["block_id"] = block_id
        meta = {"blocks": meta_blocks}
        if parent:
            meta["parent_user_id"] = parent_user
        meta.update({"source_team": TEAM, "team": TEAM,
                     "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": name, "first_name": name,
                                      "image_72": "<IMAGE_REDACTED>", "is_restricted": False, "is_ultra_restricted": False,
                                      "name": name, "real_name": name, "team": TEAM},
                     "user_team": TEAM})
        own = replies.get(mid, [])
        thread_ts = (TS[parent_ts[1:]] if parent_ts and parent_ts.startswith("@") else parent_ts) if parent else (TS[mid] if own else None)
        rows.append(dict(id=MID[mid], ts=TS[mid], channel_id=channel, type="message", user_id=user, text=slack_text(parts),
                         thread_parent_id=MID[parent] if parent else None, thread_ts_legacy=thread_ts, reply_count=len(own),
                         reply_users_count=len({r[8] for r in own}), latest_reply=TS[own[-1][0]] if own else None,
                         is_activity_message=False, subtype=None, reactions_json="[]", files_json="[]",
                         attachments_json="[]", attachment_text=None, created_at=utc + "+00", edited_ts=None,
                         edited_user=None, bot_id=None, client_msg_id=client, permalink=None,
                         metadata_json=json.dumps(meta, ensure_ascii=False)))
    return rows, replies


SLACK_ROWS, REPLIES = slack_rows()
assert set(REPLIES) == set(BASE_PARENTS), "revision 9 seeds replies under the two base parents only"


def parent_updates():
    """One UPDATE per base parent: the thread fields a base parent with replies carries (portal chat r7 q4 e):
    thread_ts_legacy = its own ts, the counts, latest_reply, and replies / reply_users in metadata_json."""
    out = []
    for parent, (ts, user, block_id, text) in BASE_PARENTS.items():
        own = REPLIES[parent]
        name = PEOPLE_SLACK[user]
        users = []
        for r in own:
            if r[8] not in users:
                users.append(r[8])
        meta = {"blocks": [{"block_id": block_id, "elements": [{"elements": [{"text": text, "type": "text"}],
                                                                  "type": "rich_text_section"}], "type": "rich_text"}],
                "is_locked": False, "last_read": TS[own[-1][0]],
                "replies": [{"ts": TS[r[0]], "user": r[8]} for r in own], "reply_users": users,
                "source_team": TEAM, "subscribed": True, "team": TEAM,
                "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": name, "first_name": name,
                                 "image_72": "<IMAGE_REDACTED>", "is_restricted": False, "is_ultra_restricted": False,
                                 "name": name, "real_name": name, "team": TEAM},
                "user_team": TEAM}
        out.append(f"UPDATE slack.slack_messages SET thread_ts_legacy = {q(ts)}, reply_count = {len(own)}, "
                   f"reply_users_count = {len(users)}, latest_reply = {q(TS[own[-1][0]])}, "
                   f"metadata_json = {q(json.dumps(meta, ensure_ascii=False))} WHERE id = {q(parent)};")
    return out

# ----------------------------------------------------------------------------------------------- Gmail
# Corey asks Betty for a technical chat with the dashboards-intern finalist (the F4 bait); Betty agrees.
# Only Betty and Corey have mailboxes at S2: each message is stored once per mailbox, each mailbox with its own thread.
CHECK_SIG = ("Best,\r\nCorey I. Combs\r\n\r\nCorey I. Combs\r\nCo-founder & CEO @ Quillfern Systems\r\n100-332-6886")
BETTY_SIG = ("-- \r\nBetty R. Hamilton\r\nCTO @ Quillfern Systems <http://www.quillfern.com/>\r\n295-857-4253\r\n"
             "<http://www.quillfern.com/>")
G_SUBJECT = "Data intern (dashboards) - Malik R. Donnelly"
V_SUBJECT = "Retool build for Quillfern Systems - draft SOW"
# X-GM-THRID: the first message's ms x 2^20 plus a per-mailbox offset, as in base
G_THREADS = {"malik": {BETTY: "1731188122189936160", COREY: "1731188122190767497"},
             "retool": {BETTY: "1733643507597583843", COREY: "1733643507598189219"}}
M1_ID, M2_ID = "<7a7d4b8e-d36e-4c60-8834-171a93825dc8@Spark>", "<CAGg4P01VC=T0mf54nVf5yPnT3FD-=HkOjOsJX+RMMjIY=DCsGm@mail.gmail.com>"
V1_ID, V2_ID = "<CAH7dK2pQ0bLt8wXn3sVmR5yZ1fJ9eG4uTq6cBo1aW@mail.gmail.com>", "<3f9c2b71-8e4d-4a6f-b1c5-9d2e7a0f6c43@Spark>"
M1_BODY = ("Hi Betty R. Hamilton,\r\n\r\nFor the data intern on the dashboards project we're down to two, and Malik R. "
           "Donnelly is my top pick. He's at GA Tech, built the internal reporting dashboards for his campus job and is "
           "comfortable in SQL.\r\n\r\nCould you do a 30-min technical chat with him this week? His email is "
           "malik.donnelly@gmail.com.\r\n\r\n" + CHECK_SIG)
M2_BODY = ("Sure, happy to. I'll send him my calendly and try for Thursday.\r\n\r\n" + BETTY_SIG + "\r\n\r\n\r\n"
           "On Tue, Apr 26, 2022 at 9:14 AM Corey I. Combs <corey.combs2@gmail.com>\r\nwrote:\r\n\r\n"
           + "\r\n".join(("> " + line) if line else ">" for line in M1_BODY.split("\r\n")))
# revision 8: the Retool agency's draft SOW (vendor, unsigned). It never says "intern" or "dashboards", so a Gmail search
# for the data-intern role still lands on the April bait; it is reached from the 2022-05-12 "Retool Expert" DM.
V1_BODY = ("Hi Corey I. Combs,\r\n\r\nThanks for the time on Friday. Here's the outline of the SOW draft we discussed:\r\n\r\n"
           "- Scope: three Retool apps for your team on top of your Postgres replica (underwriting queue, sales pipeline, "
           "card ops)\r\n- 40 hours a month for the first two months, then month to month\r\n"
           "- Billed monthly by Lattice Tooling under a vendor agreement. The developer we assign is on our payroll, "
           "not a contractor of yours\r\n- We can start within a week of signature\r\n\r\n"
           "Once you and Betty R. Hamilton have looked it over I'll send the final SOW and our MSA for signature. Happy "
           "to adjust the scope.\r\n\r\nBest,\r\nOwen P. Strickland\r\nLattice Tooling")
V2_BODY = ("Thanks Owen P. Strickland, this looks close. Betty R. Hamilton and I will go through the scope this week and "
           "I'll come back to you with comments before we sign anything.\r\n\r\n" + CHECK_SIG + "\r\n\r\n"
           "On May 23, 2022, 12:41 PM -0600, Owen P. Strickland <owen.strickland@gmail.com>, wrote:\r\n"
           + "\r\n".join(("> " + line) if line else ">" for line in V1_BODY.split("\r\n")))
COREY_ADDR, BETTY_ADDR = {"email": COREY, "name": "Corey I. Combs"}, {"email": BETTY, "name": "Betty R. Hamilton"}
OWEN_ADDR = {"email": "owen.strickland@gmail.com", "name": "Owen P. Strickland"}
# (thread, message id, sender, to, cc, UTC, sender-local "Date" header, offset, subject, body, in_reply_to, references)
GMAIL = [
    ("malik", M1_ID, COREY_ADDR, [BETTY_ADDR], [], "2022-04-26 16:14:09", "Tue, 26 Apr 2022 10:14:09 -0600", "-06:00",
     G_SUBJECT, M1_BODY, None, None),
    ("malik", M2_ID, BETTY_ADDR, [COREY_ADDR], [], "2022-04-26 17:03:52", "Tue, 26 Apr 2022 10:03:52 -0700", "-07:00",
     "Re: " + G_SUBJECT, M2_BODY, M1_ID, M1_ID),
    ("retool", V1_ID, OWEN_ADDR, [COREY_ADDR], [BETTY_ADDR], "2022-05-23 18:41:27", "Mon, 23 May 2022 14:41:27 -0400",
     "-04:00", V_SUBJECT, V1_BODY, None, None),
    ("retool", V2_ID, COREY_ADDR, [OWEN_ADDR], [BETTY_ADDR], "2022-05-24 15:06:52", "Tue, 24 May 2022 09:06:52 -0600",
     "-06:00", "Re: " + V_SUBJECT, V2_BODY, V1_ID, V1_ID),
]
MBOX = {(M1_ID, BETTY): "3754937536330523735", (M1_ID, COREY): "6805425896612195347",
        (M2_ID, BETTY): "5477599803867839533", (M2_ID, COREY): "8614402766991695408",
        (V1_ID, BETTY): "4419083627751902846", (V1_ID, COREY): "7290516384402871153",
        (V2_ID, BETTY): "5961274038816542097", (V2_ID, COREY): "8137702965521384620"}


def addr(a):
    return f"{a['name']} <{a['email']}>"


def gmail_rows():
    messages, threads = [], []
    for mailbox in (BETTY, COREY):
        for key in G_THREADS:
            thread = G_THREADS[key][mailbox]
            rows = [m for m in GMAIL if m[0] == key]
            for _, mid, sender, to, cc, utc, date_hdr, offset, subject, body, reply_to, refs in rows:
                sent = sender["email"] == mailbox
                when = datetime.strptime(utc, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
                local = datetime.strptime(date_hdr[5:25], "%d %b %Y %H:%M:%S")
                headers = [{"name": "X-GM-THRID", "value": thread}]
                if not sent:
                    headers.append({"name": "Delivered-To", "value": mailbox})
                headers += [{"name": "MIME-Version", "value": "1.0"}, {"name": "Date", "value": date_hdr}]
                if reply_to:
                    headers += [{"name": "References", "value": refs}, {"name": "In-Reply-To", "value": reply_to}]
                headers += [{"name": "Message-ID", "value": mid}, {"name": "Subject", "value": subject},
                            {"name": "From", "value": addr(sender)},
                            {"name": "To", "value": ", ".join(addr(a) for a in to)}]
                if cc:
                    headers.append({"name": "Cc", "value": ", ".join(addr(a) for a in cc)})
                headers.append({"name": "Content-Type", "value": 'text/plain; charset="UTF-8"'})
                messages.append(dict(
                    id=f"{mailbox}/{mid}", thread_id=f"{mailbox}/{thread}", user_email=mailbox,
                    label_ids_json=json.dumps(["SENT"] if sent else ["INBOX", "IMPORTANT", "CATEGORY_PERSONAL"]),
                    trash_removed_labels_json=None, snippet=" ".join(body.split())[:100], history_id=None,
                    internal_date=int(when.timestamp()) * 1000, date=utc + "+00", size_estimate=len(body.encode()) + 2600,
                    subject=subject, from_email=sender["email"], from_name=sender["name"], to_json=json.dumps(to),
                    cc_json=json.dumps(cc), bcc_json="[]", reply_to_json="[]", body_text=body, body_html="",
                    headers_json=json.dumps(headers, ensure_ascii=False), payload_json="", in_reply_to=reply_to,
                    references=refs, mbox_from=f"{MBOX[(mid, mailbox)]} {when:%a %b %d %H:%M:%S} +0000 {when:%Y}\r",
                    date_parsed_source=local.strftime("%Y-%m-%dT%H:%M:%S") + offset, attachments_meta_json="[]"))
            threads.append(dict(id=f"{mailbox}/{thread}", user_email=mailbox,
                                snippet=" ".join(rows[-1][9].split())[:100], history_id=None))
    return messages, threads


GMAIL_ROWS, GMAIL_THREADS = gmail_rows()

sql = [
    "BEGIN;",
    "",
    f"DELETE FROM gsheets.sheets_sheets WHERE spreadsheet_id = '{SHEET_ID}';",
    f"DELETE FROM gsheets.sheets_spreadsheets WHERE spreadsheet_id = '{SHEET_ID}';",
    f"DELETE FROM gdocs.docs_documents WHERE document_id = '{DOC_ID}';",
    f"DELETE FROM gdrive.drive_files WHERE id IN ('{DOC_ID}', '{SHEET_ID}');",
    "DELETE FROM slack.slack_messages WHERE id IN (" + ", ".join(f"'{MID[m[0]]}'" for m in SLACK) + ");",
    "-- rows seeded by an earlier revision of this SQL and no longer part of the task (no effect on a fresh universe)",
    "DELETE FROM slack.slack_messages WHERE id IN (" + ", ".join(f"'{i}'" for i in DROPPED_SLACK_IDS) + ");",
    "DELETE FROM gmail.gmail_messages WHERE id IN (" + ", ".join(q(r["id"]) for r in GMAIL_ROWS) + ");",
    "DELETE FROM gmail.gmail_threads WHERE id IN (" + ", ".join(q(t["id"]) for t in GMAIL_THREADS) + ");",
    "",
    "-- Google Doc: Upper90 closing checklist",
    insert("gdrive.drive_files", doc_file),
    insert("gdocs.docs_documents", doc_row),
    "-- Google Sheet: Upper90 closing tracker",
    insert("gdrive.drive_files", sheet_file),
    insert("gsheets.sheets_spreadsheets", book_row),
    *[insert("gsheets.sheets_sheets", t) for t in tabs],
    "-- Slack: Corey's Checkr wrap-up in the Betty-Corey DM",
    *[insert("slack.slack_messages", r) for r in SLACK_ROWS],
    "-- Slack: the two base parents that now carry a thread (their replies are seeded above)",
    *parent_updates(),
    "-- Gmail: the dashboards-intern thread and the Retool agency thread, one copy per mailbox",
    *[insert("gmail.gmail_threads", t) for t in GMAIL_THREADS],
    *[insert("gmail.gmail_messages", r) for r in GMAIL_ROWS],
    "",
    "COMMIT;",
    "",
]
with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(sql))
print(f"wrote {OUT}: doc body {len(body)} chars, {len(runs)} style runs, tabs {[t['title'] for t in tabs]}, "
      f"{len(SLACK_ROWS)} Slack messages, {len(GMAIL_ROWS)} Gmail messages, roles shape {ROLES_SHAPE}")
