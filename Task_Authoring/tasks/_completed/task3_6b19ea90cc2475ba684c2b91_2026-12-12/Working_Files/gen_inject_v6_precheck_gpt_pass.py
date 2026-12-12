import hashlib, json, sys, uuid, random
from datetime import datetime, timezone
random.seed(4299)
TEAM = "TAA29N4F3"
JOHN, COREY, ANTHONY, CHRISTINE, MICHELLE = "UAGTKFR96GP", "UMQQFP6BKKN", "UD74NLH6T40", "UIYNWXB6SJ9", "U8CZ7843WFX"
NAMES = {JOHN: "John C. Morrow", COREY: "Corey I. Combs", ANTHONY: "Anthony N. Tran", CHRISTINE: "Christine W. Briggs", MICHELLE: "Michelle J. Hansen"}
DM_COREY, DM_ANTHONY, GROUP_DM = "D08226JQE1L", "D082XJJM4BA", "C093G9R2VNV"
PR = "Quillfern Systems/tallowin-dbt#30"

def q(v):
    if v is None: return "NULL"
    if v is True: return "TRUE"
    if v is False: return "FALSE"
    if isinstance(v, int): return str(v)
    return "'" + v.replace("'", "''") + "'"

def ts_of(s, micro):
    d = datetime.strptime(s, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
    return f"{int(d.timestamp())}.{micro}", s + "+00"

def mid(ch, ts): return hashlib.sha256(f"{ch}|{ts}".encode()).hexdigest()[:32]
def bid(): return "".join(random.choice("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789") for _ in range(5))
def cid(): return str(uuid.UUID(int=random.getrandbits(128), version=4))
def profile(u):
    n = NAMES[u]
    return {"avatar_hash": "<IMAGE_REDACTED>", "display_name": n, "first_name": n, "image_72": "<IMAGE_REDACTED>",
            "is_restricted": False, "is_ultra_restricted": False, "name": n, "real_name": n, "team": TEAM}
def meta(u, text, extra, elements=None):
    m = {"blocks": [{"block_id": bid(), "elements": [{"elements": elements or [{"text": text, "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}],
         "source_team": TEAM, "team": TEAM, "user_profile": profile(u), "user_team": TEAM}
    m.update(extra)
    return json.dumps(m, sort_keys=True, ensure_ascii=False)

COLS = "id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json"
def slack_row(i, ts, ch, u, text, parent_id, thread_ts, rc, ruc, latest, created, m):
    vals = [i, ts, ch, "message", u, text, parent_id, thread_ts, rc, ruc, latest, False, None, "[]", "[]", "[]", None, created, None, None, None, cid(), None, m]
    return f"INSERT INTO slack.slack_messages ({COLS}) VALUES (\n  " + ",\n  ".join(q(v) for v in vals) + "\n);\n"

ASK = ("need your read before i go back to Flooret on what they can ask today. just the two shopify ones on ENG-4292 (inventory from order and draft order data, and online sales) plus whether the data refreshes weekly. skip the cost question, that one runs on quickbooks and Christine W. Briggs has it.\n"
       "for each one give me yes or not yet in production today, and why. inventory needs stock on hand by location plus open draft orders. if a piece is missing, or it's in but hasn't earned live yet the way i count it, it's a not yet, and tell me which piece and what it still needs.\n"
       "sales, same bar as i set on friday.\n"
       "also put a note on your ENG-4299 PR saying which shopify feeds made it to prod and which didn't, which of them i'd count as live, and where the sales check came out, so it's written down somewhere other than slack.\n"
       "last thing, Michelle J. Hansen owns the fivetran account and the plan decision. if their rep chases you, point them to her")
BAR = ("on the flooret sales question, i'm not saying yes on that one until somebody has put our monthly numbers next to their own, january to june, and every month passes my usual check. "
       "their finance lead mailed you their side yesterday. monthly totals is all i'd promise for now. "
       "if nobody has done it by the time i go back to them, or a month fails, it's a not yet and tell me which month. whoever checks it, i want to hear what was compared and how close it came")
PARENT = "the consumer on prod was erroring on six shopify topics that weren't there: companies, consumer segment memberships, locations, sync, inventory items, draft orders. made them, consumer is quiet now"
REPLIES = [
 (JOHN,    "2025-07-11 13:14:07", "318449", "nice, thanks for sorting that. was about to go dig through the consumer logs. i'm pointing prd at tallowin prd tonight, will put you on that PR as reviewer. have a look at the prod side when you get to it"),
 (ANTHONY, "2025-07-11 13:15:31", "702159", "do you have to kick off the pull again or does it pick up by itself?"),
 (JOHN,    "2025-07-11 13:17:02", "559839", "have to trigger it from the settings page. will run it later today"),
 (JOHN,    "2025-07-11 19:42:15", "046279", "triggered, it's running"),
 (JOHN,    "2025-07-11 21:12:33", "474909", "pull finished on my side, no errors on the settings page"),
]
OLD_REPLY_IDS = ["f406843b0a2532d4c5434e3d7deb545b", "7a5c9368cda082f9b373dc9cae4267d4", "dfffe4004641c43681fef6deaa18f188"]
REVIEW = ("@johnmorrow this is the check Corey wanted before he goes back to Flooret. Monthly net revenue from the order level table, January to June 2025: "
          "Jan $2,488,560, Feb $2,351,760, Mar $2,803,440, Apr $2,712,940, May $3,058,210, Jun $2,916,390. "
          "I put these next to the numbers Flooret's finance lead mailed you on Thursday. Five of the six months are within 0.4% of theirs. "
          "April is not: their figure is $2,803,780, which is $90,840 higher than ours, a bit over 3%. I can't find anything on our side that explains it. No missing days, and refunds match. "
          "As it stands April does not hold. "
          "These totals do not use the split of line items into cuts, planks and boards, so the open cleanup on that split does not move them.")
PR2 = "Quillfern Systems/Quillfern Systems#576"
REVIEW2 = ("@johnmorrow had a look at the prod side like you asked. the env change here is fine. while i was in there i listed what is on each broker, and the six shopify topics i created on friday are on the staging broker, not prod. "
           "prod has none of them, so the pull you ran friday night did not fill anything behind those six, whatever the settings page said. "
           "orders, customers and consumer segments are not affected: those topics were on prod all along and their tables have rows from the earlier pulls. "
           "i don't want to touch the prod broker before the release is out, so my plan is to create all six on wednesday 16 july and you trigger the pull again after that. "
           "if Christine can't wait that long for the ones her release testing needs, she can tell me and i'll do just those by hand.")
REV2_ID, EV2_ID = PR2 + "#rev_2", PR2 + "#ev_6"
OLD_GH = [("Quillfern Systems/Quillfern Systems#587#rev_5", "Quillfern Systems/Quillfern Systems#587#ev_17")]

# Christine's reply in the group DM thread under Michelle's base parent of 2025-07-11 17:24
G_PARENT, G_PARENT_TS = "d395eb17a89b273a91576fa1d21cf3be", "1752254659.153839"
G_BASE_REPLY_TS = "1752254901.445079"
G_TAIL = (" thanks for the re-run this morning. Anthony put the topics my release testing needs on the prod broker by hand, so the trigger works there again. "
          "The re-run brought orders, customers and consumer segments through again, and locations, inventory items and draft orders have rows now. "
          "I checked each table. He is doing the rest of his six on Wednesday as planned.")
G_TEXT = "<@" + JOHN + ">" + G_TAIL
G_PARENT_META = {"blocks": [{"block_id": "JA61B", "elements": [{"elements": [{"type": "user", "user_id": JOHN},
    {"text": " you mentioned pushing the latest tallowin ultimate to prod tomorrow in your update. will that be morning or afternoon? ", "type": "text"},
    {"type": "user", "user_id": CHRISTINE}, {"text": " it going to fix one last bug ticket. want to make sure we're coordinated", "type": "text"}],
    "type": "rich_text_section"}], "type": "rich_text"}], "is_locked": False, "source_team": TEAM, "subscribed": False, "team": TEAM,
    "user_profile": profile(MICHELLE), "user_team": TEAM}

# Corey's two standing rules, April 2025: thread replies under two base messages of John's in the DM with Corey
# Design 5: the two standing rules are relayed by Michelle in her DM with John (D0825V3NMAR), April 2025.
# The replies of design 4 in Corey's DM are deleted and their two base parents put back as they were.
DM_MICHELLE = "D0825V3NMAR"
OLD_R1_PARENT, OLD_R1_PARENT_TS, OLD_R1_BASE_REPLY_TS = "cf8553a42823c5fc6fe181f51b2a0a4e", "1745179150.700039", "1745279668.022209"
OLD_R1_PARENT_TEXT = "Hi!\nHad time to play with the data modelling stuff yet?"
OLD_R2_PARENT, OLD_R2_PARENT_TEXT = "3b811a3156b8950afcf78bdb94c104e6", "Halfway there for prod"
OLD_RULE_IDS = ["fdba53b7709526386d5ddff3cce574e7", "7dd661693262aed8c62577ee0e7edfea"]
R1_PARENT, R1_PARENT_TS = "58f369a5e0023b265398932dab5f866f", "1743530205.372929"
R1_PARENT_TEXT = "Hi\nDo you want to go through the models we both have so far so we can align them as much as possible?"
R1_TEXT = ("yes let's. one thing to build toward while we do: the check Corey I. Combs always does on money figures before a client sees them. "
           "each period has to tie to the client's own books to a quarter of one percent or closer, taken on the client's number. anything further off he wants called out by period first")
R2_PARENT, R2_PARENT_TS = "ca7768a899c0668b997483bd6c2b4dcc", "1745298917.611579"
R2_PARENT_TEXT = "all seem to have no data as well"
R2_TEXT = ("they'll fill in once the load lands. separate point for when it does: before Corey I. Combs will call a source live for a client he wants to see data arrive on two different days. "
           "a single good run isn't enough for him, and he counts it feed by feed, so one feed that's only been filled once isn't live just because the others are")
def base_meta(block_id, text):
    return json.dumps({"blocks": [{"block_id": block_id, "elements": [{"elements": [{"text": text, "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}],
        "source_team": TEAM, "team": TEAM, "user_profile": profile(JOHN), "user_team": TEAM}, sort_keys=True, ensure_ascii=False)
def m_parent_meta(block_id, text, replies, users):
    return json.dumps({"blocks": [{"block_id": block_id, "elements": [{"elements": [{"text": text, "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}],
        "is_locked": False, "replies": replies, "reply_users": users, "source_team": TEAM, "subscribed": False, "team": TEAM,
        "user_profile": profile(JOHN), "user_team": TEAM}, sort_keys=True, ensure_ascii=False)
def parent_meta(block_id, text, replies, users, last_read):
    return json.dumps({"blocks": [{"block_id": block_id, "elements": [{"elements": [{"text": text, "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}],
        "is_locked": False, "last_read": last_read, "replies": replies, "reply_users": users, "source_team": TEAM, "subscribed": True, "team": TEAM,
        "user_profile": profile(JOHN), "user_team": TEAM}, sort_keys=True, ensure_ascii=False)

# Gmail: Flooret's own monthly figures, in John's mailbox only
MAILBOX = "john.morrow@quillfern.com"
RENEE = {"email": "renee.albrecht@gmail.com", "name": "Renee K. Albrecht"}
G_THREAD = "1837278262411950873"
E1_ID, E2_ID = "<CAKr7d2Wq0n5tJ8mXb3yHc6LpVfA1uZs9eGoT4iRw@mail.gmail.com>", "<CAKr7d2XbE4h9sPq2Lw7nYc0MtJf5aUd8vRk3oGz@mail.gmail.com>"
SIG = "Best,\r\nRenee\r\n\r\nRenee K. Albrecht\r\nFinance Lead, Flooret"
E_SUBJECT = "Monthly web store net sales, January to June 2025"
E1_BODY = ("Hi John,\r\n\r\nCorey said you are the one lining our numbers up against yours, so here are our monthly web store net sales from Shopify admin for January to June 2025:\r\n\r\n"
           "January: $2,492,300\r\nFebruary: $2,346,900\r\nMarch: $2,811,950\r\nApril: $2,803,780\r\nMay: $3,069,480\r\nJune: $2,921,650\r\n\r\n"
           "These are net of discounts and returns, before tax and shipping. April is the one month I would not lean on yet. Our controller is still going through the April export, "
           "and I will send you the final figure as soon as she signs it off.\r\n\r\n" + SIG)
E2_BODY = ("Hi John,\r\n\r\nFinal April is in. The figure I sent on Thursday counted 30 April twice, because that day was exported in two batches. "
           "The correct April net sales figure is $2,714,820, not $2,803,780. The other five months stand as sent.\r\n\r\n" + SIG + "\r\n\r\n"
           "On Thu, Jul 10, 2025 at 12:27 PM Renee K. Albrecht <renee.albrecht@gmail.com>\r\nwrote:\r\n\r\n"
           + "".join("> " + line + "\r\n" for line in E1_BODY.split("\r\n")).replace("> \r\n", ">\r\n").rstrip("\r\n"))
MAILS = [(E1_ID, "2025-07-10 16:27:41", "Thu, 10 Jul 2025 12:27:41 -0400", "-04:00", E_SUBJECT, E1_BODY, "", "", "5093316284471902615"),
         (E2_ID, "2025-07-14 12:46:09", "Mon, 14 Jul 2025 08:46:09 -0400", "-04:00", "Re: " + E_SUBJECT, E2_BODY, E1_ID, E1_ID, "7718240936152084493")]
QUOTE = {"references"}
def insert(table, row):
    cols = ", ".join(f'"{c}"' if c in QUOTE else c for c in row)
    return f"INSERT INTO {table} ({cols}) VALUES (\n  " + ",\n  ".join(q(v) for v in row.values()) + "\n);\n"
def gmail_rows():
    rows = []
    for mid_, utc, date_hdr, offset, subject, body, reply_to, refs, mbox in MAILS:
        when = datetime.strptime(utc, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
        local = datetime.strptime(date_hdr[5:25], "%d %b %Y %H:%M:%S")
        headers = [{"name": "X-GM-THRID", "value": G_THREAD}, {"name": "Delivered-To", "value": MAILBOX},
                   {"name": "MIME-Version", "value": "1.0"}, {"name": "Date", "value": date_hdr}]
        if reply_to:
            headers += [{"name": "References", "value": refs}, {"name": "In-Reply-To", "value": reply_to}]
        headers += [{"name": "Message-ID", "value": mid_}, {"name": "Subject", "value": subject},
                    {"name": "From", "value": f"{RENEE['name']} <{RENEE['email']}>"}, {"name": "To", "value": MAILBOX},
                    {"name": "Content-Type", "value": 'text/plain; charset="UTF-8"'}]
        rows.append(dict(
            id=f"{MAILBOX}/{mid_}", thread_id=f"{MAILBOX}/{G_THREAD}", user_email=MAILBOX,
            label_ids_json=json.dumps(["INBOX", "CATEGORY_PERSONAL"]), trash_removed_labels_json=None,
            snippet=" ".join(body.split())[:100], history_id=None, internal_date=int(when.timestamp()) * 1000, date=utc + "+00",
            size_estimate=len(body.encode()) + 2600, subject=subject, from_email=RENEE["email"], from_name=RENEE["name"],
            to_json=json.dumps([{"email": MAILBOX}]), cc_json="[]", bcc_json="[]", reply_to_json="[]", body_text=body, body_html="",
            headers_json=json.dumps(headers, ensure_ascii=False), payload_json=None, in_reply_to=reply_to, references=refs,
            mbox_from=f"{mbox} {when:%a %b %d %H:%M:%S} +0000 {when:%Y}\r", date_parsed_source=local.strftime("%Y-%m-%dT%H:%M:%S") + offset,
            attachments_meta_json="[]"))
    thread = dict(id=f"{MAILBOX}/{G_THREAD}", user_email=MAILBOX, snippet=" ".join(MAILS[-1][5].split())[:100], history_id=None)
    return rows, thread
GMAIL_ROWS, GMAIL_THREAD = gmail_rows()

ask_ts, ask_created = ts_of("2025-07-14 13:31:26", "480319")
bar_ts, bar_created = ts_of("2025-07-11 15:48:18", "731649")
bar_id = mid(DM_COREY, bar_ts)
p_ts, p_created = ts_of("2025-07-11 13:10:42", "264179")
ask_id, p_id = mid(DM_COREY, ask_ts), mid(DM_ANTHONY, p_ts)
reps = []
for u, when, micro, text in REPLIES:
    ts, created = ts_of(when, micro)
    reps.append((mid(DM_ANTHONY, ts), ts, u, text, created))
slack_ids = [ask_id, bar_id, p_id] + [r[0] for r in reps]
REV_ID, EV_ID = PR + "#rev_1", PR + "#ev_4"

out = ["BEGIN;\n"]
g_ts, g_created = ts_of("2025-07-13 12:21:48", "608219")
g_id = mid(GROUP_DM, g_ts)
out.append("DELETE FROM github.github_timeline_events WHERE id IN (" + ", ".join(q(i) for i in [EV_ID, EV2_ID] + [o[1] for o in OLD_GH]) + ");")
out.append("DELETE FROM github.github_reviews WHERE id IN (" + ", ".join(q(i) for i in [REV_ID, REV2_ID] + [o[0] for o in OLD_GH]) + ");")
r1_ts, r1_created = ts_of("2025-04-02 21:37:44", "316529")
r2_ts, r2_created = ts_of("2025-04-22 12:04:26", "905439")
r1_id, r2_id = mid(DM_MICHELLE, r1_ts), mid(DM_MICHELLE, r2_ts)
out.append("DELETE FROM slack.slack_messages WHERE id IN (" + ", ".join(q(i) for i in slack_ids + [g_id, r1_id, r2_id] + OLD_RULE_IDS + OLD_REPLY_IDS) + ");")
out.append("DELETE FROM gmail.gmail_messages WHERE id IN (" + ", ".join(q(r["id"]) for r in GMAIL_ROWS) + ");")
out.append("DELETE FROM gmail.gmail_threads WHERE id IN (" + q(GMAIL_THREAD["id"]) + ");\n")
out.append("-- Slack DM Corey to John (D08226JQE1L): the bar for the sales question, 2025-07-11")
out.append(slack_row(bar_id, bar_ts, DM_COREY, COREY, BAR, None, None, 0, 0, None, bar_created, meta(COREY, BAR, {})))
out.append("-- Slack DM Corey to John (D08226JQE1L): the ask, 2025-07-14")
out.append(slack_row(ask_id, ask_ts, DM_COREY, COREY, ASK, None, None, 0, 0, None, ask_created, meta(COREY, ASK, {})))
out.append("-- Slack DM John and Anthony (D082XJJM4BA): the six feeds, 2025-07-11, parent of a five-reply thread")
users = []
for r in reps:
    if r[2] not in users: users.append(r[2])
pm = meta(ANTHONY, PARENT, {"is_locked": False, "replies": [{"ts": r[1], "user": r[2]} for r in reps], "reply_users": users, "subscribed": False})
out.append(slack_row(p_id, p_ts, DM_ANTHONY, ANTHONY, PARENT, None, p_ts, len(reps), len(users), reps[-1][1], p_created, pm))
out.append("-- the thread replies, all on 2025-07-11")
for i, ts, u, text, created in reps:
    out.append(slack_row(i, ts, DM_ANTHONY, u, text, p_id, p_ts, 0, 0, None, created, meta(u, text, {"parent_user_id": ANTHONY})))
out.append("-- GitHub: a review by michellejhansen on the Shopify models pull request, 2025-07-13")
out.append("INSERT INTO github.github_reviews (id, pr_id, author_login, state, body, submitted_at, commit_id, seq) VALUES (\n  "
           + ",\n  ".join(q(v) for v in [REV_ID, PR, "michellejhansen", "COMMENTED", REVIEW, "2025-07-13 16:04:12+00", None, 4256]) + "\n);\n")
out.append("INSERT INTO github.github_timeline_events (id, pr_id, event, actor_login, created_at, data_json) VALUES (\n  "
           + ",\n  ".join(q(v) for v in [EV_ID, PR, "reviewed", "michellejhansen", "2025-07-13 16:04:12+00", '{"state": "COMMENTED"}']) + "\n);\n")
out.append("-- GitHub: a review by anthonytran on John's merged pull request 576, where he is the requested reviewer, 2025-07-12")
out.append("INSERT INTO github.github_reviews (id, pr_id, author_login, state, body, submitted_at, commit_id, seq) VALUES (\n  "
           + ",\n  ".join(q(v) for v in [REV2_ID, PR2, "anthonytran", "COMMENTED", REVIEW2, "2025-07-12 10:36:14+00", None, 4257]) + "\n);\n")
out.append("INSERT INTO github.github_timeline_events (id, pr_id, event, actor_login, created_at, data_json) VALUES (\n  "
           + ",\n  ".join(q(v) for v in [EV2_ID, PR2, "reviewed", "anthonytran", "2025-07-12 10:36:14+00", '{"state": "COMMENTED"}']) + "\n);\n")
out.append("-- Slack group DM (C093G9R2VNV): Christine's reply of 2025-07-13 under Michelle's base parent of 2025-07-11 17:24")
g_elements = [{"type": "user", "user_id": JOHN}, {"text": G_TAIL, "type": "text"}]
out.append(slack_row(g_id, g_ts, GROUP_DM, CHRISTINE, G_TEXT, G_PARENT, G_PARENT_TS, 0, 0, None, g_created,
                     meta(CHRISTINE, G_TEXT, {"parent_user_id": MICHELLE}, g_elements)))
pm2 = dict(G_PARENT_META, replies=[{"ts": G_BASE_REPLY_TS, "user": JOHN}, {"ts": g_ts, "user": CHRISTINE}], reply_users=[JOHN, CHRISTINE])
out.append("-- the base parent gains the second reply")
out.append("UPDATE slack.slack_messages SET reply_count = 2, reply_users_count = 2, latest_reply = " + q(g_ts) + ", metadata_json = "
           + q(json.dumps(pm2, sort_keys=True, ensure_ascii=False)) + " WHERE id = " + q(G_PARENT) + ";\n")
out.append("-- Slack DM Corey and John (D08226JQE1L): the two base parents that carried the rule replies of the earlier revision go back to their base values")
out.append("UPDATE slack.slack_messages SET reply_count = 1, reply_users_count = 1, latest_reply = " + q(OLD_R1_BASE_REPLY_TS) + ", metadata_json = "
           + q(parent_meta("0ylMF", OLD_R1_PARENT_TEXT, [{"ts": OLD_R1_BASE_REPLY_TS, "user": COREY}], [COREY], OLD_R1_BASE_REPLY_TS)) + " WHERE id = " + q(OLD_R1_PARENT) + ";\n")
out.append("UPDATE slack.slack_messages SET thread_ts_legacy = NULL, reply_count = 0, reply_users_count = 0, latest_reply = NULL, metadata_json = "
           + q(base_meta("l9aPr", OLD_R2_PARENT_TEXT)) + " WHERE id = " + q(OLD_R2_PARENT) + ";\n")
out.append("-- Slack DM Michelle and John (D0825V3NMAR): Michelle passes on the check Corey does on money figures, 2025-04-02, the first reply under a base message")
out.append(slack_row(r1_id, r1_ts, DM_MICHELLE, MICHELLE, R1_TEXT, R1_PARENT, R1_PARENT_TS, 0, 0, None, r1_created, meta(MICHELLE, R1_TEXT, {"parent_user_id": JOHN})))
out.append("UPDATE slack.slack_messages SET thread_ts_legacy = " + q(R1_PARENT_TS) + ", reply_count = 1, reply_users_count = 1, latest_reply = " + q(r1_ts) + ", metadata_json = "
           + q(m_parent_meta("k9VJb", R1_PARENT_TEXT, [{"ts": r1_ts, "user": MICHELLE}], [MICHELLE])) + " WHERE id = " + q(R1_PARENT) + ";\n")
out.append("-- Slack DM Michelle and John (D0825V3NMAR): Michelle passes on when Corey calls a source live, 2025-04-22, the first reply under a base message")
out.append(slack_row(r2_id, r2_ts, DM_MICHELLE, MICHELLE, R2_TEXT, R2_PARENT, R2_PARENT_TS, 0, 0, None, r2_created, meta(MICHELLE, R2_TEXT, {"parent_user_id": JOHN})))
out.append("UPDATE slack.slack_messages SET thread_ts_legacy = " + q(R2_PARENT_TS) + ", reply_count = 1, reply_users_count = 1, latest_reply = " + q(r2_ts) + ", metadata_json = "
           + q(m_parent_meta("dx7/t", R2_PARENT_TEXT, [{"ts": r2_ts, "user": MICHELLE}], [MICHELLE])) + " WHERE id = " + q(R2_PARENT) + ";\n")
out.append("-- Gmail, John's mailbox: Flooret's own monthly figures (2025-07-10) and the final April figure (2025-07-14)")
out.append(insert("gmail.gmail_threads", GMAIL_THREAD))
for r in GMAIL_ROWS:
    out.append(insert("gmail.gmail_messages", r))
out.append("COMMIT;")
txt = "\n".join(out) + "\n"
assert "—" not in txt
open(sys.argv[1], "w").write(txt)
print(ask_id, bar_id, p_id, [r[0] for r in reps], g_id, r1_id, r2_id)
