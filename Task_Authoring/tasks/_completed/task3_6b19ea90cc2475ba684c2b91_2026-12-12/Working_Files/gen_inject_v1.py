import hashlib, json, sys, uuid, random
from datetime import datetime, timezone
random.seed(4299)
TEAM = "TAA29N4F3"
JOHN, COREY, ANTHONY = "UAGTKFR96GP", "UMQQFP6BKKN", "UD74NLH6T40"
NAMES = {JOHN: "John C. Morrow", COREY: "Corey I. Combs", ANTHONY: "Anthony N. Tran"}
DM_COREY, DM_ANTHONY = "D08226JQE1L", "D082XJJM4BA"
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
def meta(u, text, extra):
    m = {"blocks": [{"block_id": bid(), "elements": [{"elements": [{"text": text, "type": "text"}], "type": "rich_text_section"}], "type": "rich_text"}],
         "source_team": TEAM, "team": TEAM, "user_profile": profile(u), "user_team": TEAM}
    m.update(extra)
    return json.dumps(m, sort_keys=True, ensure_ascii=False)

COLS = "id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, latest_reply, is_activity_message, subtype, reactions_json, files_json, attachments_json, attachment_text, created_at, edited_ts, edited_user, bot_id, client_msg_id, permalink, metadata_json"
def slack_row(i, ts, ch, u, text, parent_id, thread_ts, rc, ruc, latest, created, m):
    vals = [i, ts, ch, "message", u, text, parent_id, thread_ts, rc, ruc, latest, False, None, "[]", "[]", "[]", None, created, None, None, None, cid(), None, m]
    return f"INSERT INTO slack.slack_messages ({COLS}) VALUES (\n  " + ",\n  ".join(q(v) for v in vals) + "\n);\n"

ASK = ("need your read before i go back to Flooret on what they can ask today. just the two shopify ones on ENG-4292 (inventory from order and draft order data, and online sales) plus whether the data refreshes weekly. skip the cost question, that one runs on quickbooks and Christine W. Briggs has it.\n"
       "for each one give me yes or not yet in production today, and why. sales only has to hold for monthly totals for now. inventory needs stock on hand by location plus open draft orders. if a piece is missing it's a not yet, and tell me which piece.\n"
       "also put a note on your ENG-4299 PR saying which shopify feeds made it to prod and which didn't, so it's written down somewhere other than slack.\n"
       "last thing, Michelle J. Hansen owns the fivetran account and the plan decision. if their rep chases you, point them to her")
PARENT = "the consumer on prod was erroring on six shopify topics that weren't there: companies, consumer segment memberships, locations, sync, inventory items, draft orders. made them, consumer is quiet now"
REPLIES = [
 (JOHN,    "2025-07-11 13:14:07", "318449", "nice, thanks for sorting that. was about to go dig through the consumer logs"),
 (ANTHONY, "2025-07-11 13:15:31", "702159", "do you have to kick off the pull again or does it pick up by itself?"),
 (JOHN,    "2025-07-11 13:17:02", "559839", "have to trigger it from the settings page. will run it later today"),
 (JOHN,    "2025-07-11 19:42:15", "046279", "triggered, it's running"),
 (ANTHONY, "2025-07-12 09:38:20", "881409", "bad news on this one. the six i made yesterday went on the staging broker, not prod"),
 (ANTHONY, "2025-07-12 09:40:11", "237589", "prod still has none of them, so everything behind those six is empty over there. orders, products and customers were already on prod so those are fine. not touching the prod broker until the release is out, i'll create them on wednesday 16 july. you'll need to trigger again after that"),
 (JOHN,    "2025-07-12 11:03:48", "615929", "ah ok. ping me wednesday when they're in and i'll rerun"),
]
REVIEW = ("@johnmorrow picking up the model review Corey had on his list. I compared monthly net revenue from the order level table against the monthly totals Flooret's finance lead exported from their Shopify admin, January to June 2025. "
          "Every month is within 0.4%. June is $2,914,380 on our side against $2,921,650 on theirs, 0.25% apart. "
          "These totals do not use the split of line items into cuts, planks and boards, so the open cleanup on that split does not move them.")

ask_ts, ask_created = ts_of("2025-07-14 13:31:26", "480319")
p_ts, p_created = ts_of("2025-07-11 13:10:42", "264179")
ask_id, p_id = mid(DM_COREY, ask_ts), mid(DM_ANTHONY, p_ts)
reps = []
for u, when, micro, text in REPLIES:
    ts, created = ts_of(when, micro)
    reps.append((mid(DM_ANTHONY, ts), ts, u, text, created))
slack_ids = [ask_id, p_id] + [r[0] for r in reps]
REV_ID, EV_ID = PR + "#rev_1", PR + "#ev_4"

out = ["BEGIN;\n"]
out.append("DELETE FROM github.github_timeline_events WHERE id = " + q(EV_ID) + ";")
out.append("DELETE FROM github.github_reviews WHERE id = " + q(REV_ID) + ";")
out.append("DELETE FROM slack.slack_messages WHERE id IN (" + ", ".join(q(i) for i in slack_ids) + ");\n")
out.append("-- Slack DM Corey to John (D08226JQE1L): the ask, 2025-07-14")
out.append(slack_row(ask_id, ask_ts, DM_COREY, COREY, ASK, None, None, 0, 0, None, ask_created, meta(COREY, ASK, {})))
out.append("-- Slack DM John and Anthony (D082XJJM4BA): the six feeds, 2025-07-11, parent of a seven-reply thread")
users = []
for r in reps:
    if r[2] not in users: users.append(r[2])
pm = meta(ANTHONY, PARENT, {"is_locked": False, "replies": [{"ts": r[1], "user": r[2]} for r in reps], "reply_users": users, "subscribed": False})
out.append(slack_row(p_id, p_ts, DM_ANTHONY, ANTHONY, PARENT, None, p_ts, len(reps), len(users), reps[-1][1], p_created, pm))
out.append("-- the thread replies, 2025-07-11 and 2025-07-12")
for i, ts, u, text, created in reps:
    out.append(slack_row(i, ts, DM_ANTHONY, u, text, p_id, p_ts, 0, 0, None, created, meta(u, text, {"parent_user_id": ANTHONY})))
out.append("-- GitHub: a review by michellejhansen on the Shopify models pull request, 2025-07-13")
out.append("INSERT INTO github.github_reviews (id, pr_id, author_login, state, body, submitted_at, commit_id, seq) VALUES (\n  "
           + ",\n  ".join(q(v) for v in [REV_ID, PR, "michellejhansen", "COMMENTED", REVIEW, "2025-07-13 16:04:12+00", None, 4256]) + "\n);\n")
out.append("INSERT INTO github.github_timeline_events (id, pr_id, event, actor_login, created_at, data_json) VALUES (\n  "
           + ",\n  ".join(q(v) for v in [EV_ID, PR, "reviewed", "michellejhansen", "2025-07-13 16:04:12+00", '{"state": "COMMENTED"}']) + "\n);\n")
out.append("COMMIT;")
txt = "\n".join(out) + "\n"
assert "—" not in txt
open(sys.argv[1], "w").write(txt)
print(ask_id, p_id, [r[0] for r in reps])
