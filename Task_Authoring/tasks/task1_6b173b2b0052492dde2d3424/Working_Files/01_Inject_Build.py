"""Build 01_Universe_Inject.sql for task1_6b173b2b0052492dde2d3424 as plain literal SQL.

Nothing is run against any database. Ids follow the base conventions the lint checks:
Slack id = first 32 hex of sha256("<channel_id>|<ts>"); Gmail ids start with "<mailbox>/";
internal_date is `date` in milliseconds. Fixed seeds keep every id stable between runs.
"""
import datetime as dt
import hashlib
import json
import re
import sys
import uuid

OUT_SQL, OUT_LOG = sys.argv[1], sys.argv[2]
UTC = dt.timezone.utc
COREY, AMANDA, ANTHONY, DAVID, MEGAN = "UMQQFP6BKKN", "ULGEZCP2MBQ", "U7DLO2Z0RZ5", "UFFHG1MGS6T", "UDMQBDEV1EW"
BOT_USER = "U3LZN7EJHJ9"
NAMES = {COREY: "Corey I. Combs", AMANDA: "Amanda N. Frazier", ANTHONY: "Anthony U. Stephens"}
EMOJI = {"joy": "1f602", "fire": "1f525"}


def q(value):
    if value is None:
        return "NULL"
    if value is True:
        return "TRUE"
    if value is False:
        return "FALSE"
    if isinstance(value, int):
        return str(value)
    return "'" + str(value).replace("'", "''") + "'"


def det_uuid(seed, upper=False):
    u = str(uuid.UUID(bytes=hashlib.md5(seed.encode()).digest(), version=4))
    return u.upper() if upper else u


def block_id(seed):
    alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789+/"
    h = hashlib.sha256(seed.encode()).digest()
    return "".join(alphabet[b % 64] for b in h[:3 + h[3] % 3])


def blocks(text):
    parts, pos = [], 0
    for m in re.finditer(r"<@(U[A-Z0-9]+)>|:([a-z_]+):", text):
        if m.start() > pos:
            parts.append({"text": text[pos:m.start()], "type": "text"})
        if m.group(1):
            parts.append({"type": "user", "user_id": m.group(1)})
        else:
            parts.append({"name": m.group(2), "type": "emoji", "unicode": EMOJI[m.group(2)]})
        pos = m.end()
    if pos < len(text):
        parts.append({"text": text[pos:], "type": "text"})
    return parts


def slack_row(channel, when, suffix, user, text, parent=None, mobile=False):
    """-> (id, ts, columns dict). `parent` is (id, ts, parent author)."""
    moment = dt.datetime.fromisoformat(when).replace(tzinfo=UTC)
    ts = f"{int(moment.timestamp())}.{suffix}"
    mid = hashlib.sha256(f"{channel}|{ts}".encode()).hexdigest()[:32]
    meta = {"blocks": [{"block_id": block_id(mid), "elements": [{"elements": blocks(text), "type": "rich_text_section"}], "type": "rich_text"}]}
    if parent:
        meta["parent_user_id"] = parent[2]
    meta.update({"source_team": "TAA29N4F3", "team": "TAA29N4F3",
                 "user_profile": {"avatar_hash": "<IMAGE_REDACTED>", "display_name": NAMES[user], "first_name": NAMES[user],
                                  "image_72": "<IMAGE_REDACTED>", "is_restricted": False, "is_ultra_restricted": False,
                                  "name": NAMES[user], "real_name": NAMES[user], "team": "TAA29N4F3"},
                 "user_team": "TAA29N4F3"})
    row = {"id": mid, "ts": ts, "channel_id": channel, "type": "message", "user_id": user, "text": text,
           "thread_parent_id": parent[0] if parent else None, "thread_ts_legacy": parent[1] if parent else None,
           "reply_count": 0, "reply_users_count": 0, "latest_reply": None, "is_activity_message": False, "subtype": None,
           "reactions_json": "[]", "files_json": "[]", "attachments_json": "[]", "attachment_text": None,
           "created_at": moment.strftime("%Y-%m-%d %H:%M:%S+00"), "edited_ts": None, "edited_user": None, "bot_id": None,
           "client_msg_id": det_uuid("client|" + mid, upper=mobile), "permalink": None,
           "metadata_json": json.dumps(meta, ensure_ascii=True, sort_keys=False)}
    return mid, ts, row


def insert(table, row, key="id"):
    cols = ", ".join(f'"{c}"' if c == "references" else c for c in row)
    return [f"DELETE FROM {table} WHERE {key} = {q(row[key])};",
            f"INSERT INTO {table} ({cols})\nVALUES ({', '.join(q(v) for v in row.values())});"]


out, log = [], []

# ------------------------------------------------------------------------------------------ Slack
SLACK = [
    # label, channel, when (UTC), ts suffix, author, text, parent (id, ts, author) or None, mobile client,
    # parent update (reply_count, reply_users_count, thread_ts_legacy or None) or None
    ("Corey, #bot__new_user_sign_ups_demand, reply in the 2021-04-02 sign-up thread: a card on file is what counts as qualified",
     "C01BN90FKDZ", "2021-04-02T17:19:08", "004000", COREY,
     "and fyi that's the bar for the kpi - card on file = qualified. a sign up with no card doesn't count",
     ("907c96d740da2dfc45ae09b436102ae6", "1617355841.001000", BOT_USER), False, (10, 3, None)),
    ("Corey, #bot__gig_created, reply under project [218]: account [1605] and its two projects are not counted",
     "C0150B9TH2S", "2021-04-05T15:17:12", "000300", COREY,
     "so not counting him as a sign up, or these two as requests. will let him down easy by email",
     ("1a488550dab31e92dfdcd34018111cf2", "1617583998.008700", BOT_USER), False, (3, 2, None)),
    ("Corey, #bot__demand_user_info, reply under the [1607] card event: it does not count",
     "C01SPNG0FUN", "2021-04-05T21:11:40", "004400", COREY,
     f"to answer the question <@{AMANDA}> - no. card or no card, that one doesn't count :joy:",
     ("ff63b564c7c1d7ead1609294db9db233", "1617651790.000300", BOT_USER), False, (11, 3, None)),
    ("Corey, #bot__demand_user_info, reply in the [1614] thread: the first checkout request that counts",
     "C01SPNG0FUN", "2021-04-09T17:29:03", "005600", COREY,
     "also fwiw this is the first one off the checkout page that we can actually count. 1 down, 3 to go by monday",
     ("ba520a6c129e54fcdb8b4bd7cf64ba33", "1617917014.000900", COREY), False, (29, 4, None)),
    ("Corey, #demand_growth, reply in Anthony's 2021-04-07 thread: what a supply sign-up is for the KPI",
     "CBEDADUMT", "2021-04-08T23:41:17", "024100", COREY,
     f"<@{ANTHONY}> listened to all of them - not questioning you :joy: one thing so we're all counting the same way for the kpi: "
     "a sign up = the plumber filled out the form himself, the license # checks out on the state lookup (master, or journeyman now) "
     "and he's in austin. one per plumber. this is not the march interview kpi - a good call on its own doesn't count",
     ("9782c1c8b7ace11b4402201a1275f4bf", "1617830798.003000", ANTHONY), True, (29, 4, None)),
    ("Corey, #general, reply under his 2021-04-12 restatement of the supply KPI: it runs through 2021-04-16",
     "CAAJB5WSW", "2021-04-12T19:26:02", "003900", COREY,
     "this one runs through friday 4/16 fyi",
     ("9fc68f87bf935203f64c7392bfbcfd44", "1618255477.003700", COREY), False, (1, 1, "1618255477.003700")),
    ("Amanda, #qa, after her base 'hubspot support fixed': she ran a test submission under her own name",
     "C018HBKH04S", "2021-04-13T17:04:26", "001800", AMANDA,
     "ran a test submission under my name to be sure , it went through. pls ignore that one",
     None, False, None),
    ("Corey, #demand_growth, top-level on 2021-04-16: the raw form count",
     "CBEDADUMT", "2021-04-16T15:52:40", "056800", COREY,
     f"<@{ANTHONY}> <@{MEGAN}> <@{DAVID}> - 13 on the plumber form now!!! double digits :fire:",
     None, True, None),
    ("Anthony, DM to David, 2021-04-16: one licence number is not on the state lookup",
     "D01BX5A86N8", "2021-04-16T20:15:33", "031900", ANTHONY,
     "ran the austin plumbers from the form through the tsbpe lookup this afternoon. everybody checks out except Isaac Voss from yesterday, "
     "nothing comes up under his number. called him and he's still an apprentice, sits for the journeyman exam in june. good guy, just not licensed yet",
     None, True, None),
    ("Corey, #strategy-archived, top-level on 2021-04-08: two Austin restaurant owners answered the B2B questions",
     "G0177R7238W", "2021-04-08T20:47:19", "011400", COREY,
     f"<@{AMANDA}> - add 2 to the b2b count from down here. sat down with two restaurant owners on south congress at lunch and both went "
     "through all the questions (last plumbing emergency, who they called, what it cost them)",
     None, True, None),
]

out.append("-- Slack: ten messages in existing channels and threads. Each reply is followed by its parent's counters.")
for label, channel, when, suffix, user, text, parent, mobile, parent_update in SLACK:
    mid, ts, row = slack_row(channel, when, suffix, user, text, parent, mobile)
    out.append(f"\n-- {label}")
    out += insert("slack.slack_messages", row)
    log.append(f"INSERT slack.slack_messages {mid}  # {label}")
    if parent_update:
        count, users, legacy = parent_update
        sets = f"reply_count = {count}, reply_users_count = {users}, latest_reply = {q(ts)}"
        if legacy:
            sets += f", thread_ts_legacy = {q(legacy)}"
        out.append(f"UPDATE slack.slack_messages SET {sets} WHERE id = {q(parent[0])};")
        log.append(f"UPDATE slack.slack_messages {parent[0]}  # reply counters of the parent of {mid}")

# ------------------------------------------------------------------------------------------ Gmail
BOX = "corey.combs2@gmail.com"
FORM = "Contractor Sign-up Form"
TO3 = [{"email": BOX}, {"email": "david.a.black@quillfern.com"}, {"email": "anthony.stephens@quillfern.com"}]
OLD_PAGE = ('https://www.quillfern.com/contractor-sign-up', 'Contractor sign up')
NEW_PAGE = ('https://www.quillfern.com/findwork-plumbing', 'Emergency repair and maintenance projects, sent to your phone.')


def thread_number(moment, seed):
    return str((int(moment.timestamp() * 1000) + 1400 << 20) | (int(hashlib.sha256(seed.encode()).hexdigest()[:5], 16)))


def offset_iso(moment, hours):
    local = moment + dt.timedelta(hours=hours)
    return local.strftime("%Y-%m-%dT%H:%M:%S") + f"{hours:+03d}:00"


def gmail_rows(mid_text, when, subject, from_email, from_name, to, cc, reply_to, body, labels, size, local_hours, opened=True):
    moment = dt.datetime.fromisoformat(when).replace(tzinfo=UTC)
    number = thread_number(moment, mid_text)
    thread_id, message_id = f"{BOX}/{number}", f"{BOX}/{mid_text}"
    snippet = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", body)).strip()[:100]
    local = moment + dt.timedelta(hours=local_hours)
    headers = [{"name": "X-GM-THRID", "value": number}, {"name": "Delivered-To", "value": BOX}]
    if reply_to:
        headers.append({"name": "Reply-To", "value": f"{reply_to[0]['name']} <{reply_to[0]['email']}>"})
    headers += [{"name": "Date", "value": local.strftime("%a, %-d %b %Y %H:%M:%S ") + f"{local_hours:+03d}00"},
                {"name": "From", "value": f"{from_name} <{from_email}>"},
                {"name": "To", "value": ", ".join((f"{p['name']} <{p['email']}>" if p.get("name") else p["email"]) for p in to)}]
    if cc:
        headers.append({"name": "Cc", "value": ", ".join(f"{p['name']} <{p['email']}>" for p in cc)})
    headers += [{"name": "Message-ID", "value": mid_text}, {"name": "Subject", "value": subject}, {"name": "MIME-Version", "value": "1.0"}]
    thread = {"id": thread_id, "user_email": BOX, "snippet": snippet, "history_id": None}
    message = {"id": message_id, "thread_id": thread_id, "user_email": BOX, "label_ids_json": json.dumps(labels),
               "trash_removed_labels_json": None, "snippet": snippet, "history_id": None,
               "internal_date": int(moment.timestamp() * 1000), "date": moment.strftime("%Y-%m-%d %H:%M:%S+00"),
               "size_estimate": size, "subject": subject, "from_email": from_email, "from_name": from_name,
               "to_json": json.dumps(to), "cc_json": json.dumps(cc), "bcc_json": "[]", "reply_to_json": json.dumps(reply_to),
               "body_text": body, "body_html": "", "headers_json": json.dumps(headers), "payload_json": "{}", "in_reply_to": "",
               "references": "", "mbox_from": f"{number}@xxx " + (moment + dt.timedelta(seconds=1)).strftime("%a %b %d %H:%M:%S +0000 %Y"),
               "date_parsed_source": offset_iso(moment, local_hours), "attachments_meta_json": "[]"}
    return thread, message


def form_body(kind, page, fields, contact):
    head = f'{kind} on HubSpot Form "{FORM}"'
    lines = [head, "", head,
             f'Page submitted on: <a href="{page[0]}" target="_blank" style="text-decoration: none; color: #00a4bd;">{page[1]}</a>'
             + f"{fields[0][0]}:", fields[0][1]]
    for name, value in fields[1:]:
        lines += [f"{name}:", value]
    lines += ["CONTACT", contact]
    return "\n".join(lines)


def long_form(first, last, company, phone, email, licence_type, licence, city, zip_code, years, insured, heard):
    return [("First name", first), ("Last name", last), ("Company name", company), ("Phone number", phone), ("Email", email),
            ("Trade", "Plumbing"), ("License type", licence_type), ("License number", licence), ("City", city), ("Zip code", zip_code),
            ("Years in business", years), ("Do you carry general liability insurance?", insured), ("How did you hear about us?", heard)]


def short_form(first, last, company, phone, email, licence_type, licence, city):
    return [("First name", first), ("Last name", last), ("Company name", company), ("Phone number", phone), ("Email", email),
            ("License type", licence_type), ("License number", licence), ("City", city)]


NEW, AGAIN = "New submission", "Contact reconversion by submitting"
OPENED, UNOPENED = ["Label_b19fb8d1b3", "CATEGORY_UPDATES"], ["CATEGORY_UPDATES"]
FORMS = [
    # label, when (UTC), kind, page, fields, contact, labels
    ("Austin master plumber, 2021-04-02", "2021-04-02T21:42:16", NEW, OLD_PAGE,
     long_form("Curtis", "Beaumont", "Beaumont Plumbing", "512-436-0187", "curtis@beaumontplumbingatx.com", "Master", "M-38214",
               "Austin", "78745", "11", "Yes", "Megan called me"), "Curtis L. Beaumont", OPENED),
    ("Austin master plumber, 2021-04-05", "2021-04-05T22:17:49", NEW, OLD_PAGE,
     long_form("Rosa", "Quintanilla", "Quintanilla Plumbing Co", "512-908-2264", "rosa.quintanilla.plumbing@gmail.com", "Master", "M-41907",
               "Austin", "78702", "6", "Yes", "Phone call from Anthony"), "Rosa E. Quintanilla", OPENED),
    ("Austin master plumber, 2021-04-06", "2021-04-06T19:05:31", NEW, OLD_PAGE,
     long_form("Dwight", "Lindqvist", "Lindqvist & Sons Plumbing", "512-271-6630", "office@lindqvistplumbing.com", "Master", "M-36650",
               "Austin", "78758", "23", "Yes", "Your guy Anthony called the shop"), "Dwight P. Lindqvist", OPENED),
    ("Austin journeyman, 2021-04-07, after the form began taking journeymen", "2021-04-07T20:48:07", NEW, NEW_PAGE,
     long_form("Darnell", "Whitfield", "Self employed", "737-204-9915", "dwhitfield.plumb@gmail.com", "Journeyman", "J-52871",
               "Austin", "78723", "4", "Yes", "Facebook group post"), "Darnell J. Whitfield", OPENED),
    ("Austin master plumber, 2021-04-09", "2021-04-09T16:33:52", NEW, NEW_PAGE,
     long_form("Glenn", "Hatcher", "Hatcher Plumbing Services", "512-663-7402", "glenn@hatcherplumbingservices.com", "Master", "M-29984",
               "Austin", "78748", "17", "Yes", "Megan from your team called"), "Glenn R. Hatcher", OPENED),
    ("Amanda's test submission after the form fix, 2021-04-13", "2021-04-13T17:01:44", NEW, NEW_PAGE,
     short_form("Amanda", "Frazier", "Quillfern Systems", "305-271-3046", "amanda.frazier@quillfern.com", "Master", "0000", "Austin"),
     "Amanda N. Frazier", OPENED),
    ("The Austin plumbing contractor from the base thread, 2021-04-13", "2021-04-13T17:22:10", NEW, NEW_PAGE,
     short_form("Mary", "Dixon", "Dixon Plumbing LLC", "512-584-1173", "mgdixon.plumbing@gmail.com", "Master", "M-44120", "Austin"),
     "Mary G. Dixon", OPENED),
    ("The same contact again four minutes later, 2021-04-13", "2021-04-13T17:26:38", AGAIN, NEW_PAGE,
     short_form("Mary", "Dixon", "Dixon Plumbing", "512-584-1173", "mgdixon.plumbing@gmail.com", "Master", "M-44120", "Austin"),
     "Mary G. Dixon", OPENED),
    ("Manhattan master plumber, 2021-04-14", "2021-04-14T14:41:23", NEW, NEW_PAGE,
     short_form("Vincent", "Moretti", "Moretti Plumbing & Heating", "212-837-4406", "vmoretti@morettiplumbingnyc.com", "Master", "LMP 2187",
                "New York"), "Vincent A. Moretti", OPENED),
    ("Brooklyn master plumber, 2021-04-14", "2021-04-14T15:27:05", NEW, NEW_PAGE,
     short_form("Tomasz", "Wrobel", "TKW Plumbing Corp", "718-349-2281", "tomasz@tkwplumbing.com", "Master", "LMP 1764", "Brooklyn"),
     "Tomasz K. Wrobel", OPENED),
    ("Austin journeyman, 2021-04-15", "2021-04-15T15:40:57", NEW, NEW_PAGE,
     short_form("Hector", "Tavarez", "Self employed", "737-318-5529", "hector.tavarez84@gmail.com", "Journeyman", "J-55013", "Austin"),
     "Hector M. Tavarez", OPENED),
    ("Austin sign-up whose licence number does not check out, 2021-04-15", "2021-04-15T19:18:34", NEW, NEW_PAGE,
     short_form("Isaac", "Voss", "Self employed", "512-702-8846", "isaacvoss.atx@gmail.com", "Journeyman", "J-60377", "Austin"),
     "Isaac D. Voss", OPENED),
    ("Austin master plumber, 2021-04-16", "2021-04-16T14:20:12", NEW, NEW_PAGE,
     short_form("Lorraine", "Abernathy", "Abernathy Plumbing", "512-459-3318", "lorraine@abernathyplumbing.com", "Master", "M-33471", "Austin"),
     "Lorraine C. Abernathy", OPENED),
    ("Austin master plumber, 2021-04-17, after the close", "2021-04-17T15:36:41", NEW, NEW_PAGE,
     short_form("Abel", "Okafor", "Okafor Plumbing & Drain", "512-817-6650", "abel@okaforplumbing.com", "Master", "M-40256", "Austin"),
     "Abel R. Okafor", UNOPENED),
]

out.append("\n\n-- Gmail: fourteen HubSpot notifications for the contractor sign-up form, in Corey's mailbox with David on `to`.")
for label, when, kind, page, fields, contact, labels in FORMS:
    moment = dt.datetime.fromisoformat(when).replace(tzinfo=UTC)
    stamp = int(moment.timestamp() * 1000) - 260 + int(hashlib.md5(when.encode()).hexdigest()[:2], 16)
    mid_text = f"<{stamp}.{det_uuid('hubspot|' + when)}@notifybf1.hubspot.com>"
    body = form_body(kind, page, fields, contact)
    subject = f'{kind} on HubSpot Form "{FORM}"'
    thread, message = gmail_rows(mid_text, when, subject, "notifications@thomasford.com", "Thomas-Ford", TO3, [],
                                 [{"email": "noreply@valdezyork.com", "name": "Valdez-York"}], body, labels,
                                 9800 + len(body), -4)
    out.append(f"\n-- {label}")
    out.append(f"DELETE FROM gmail.gmail_messages WHERE id = {q(message['id'])};")
    out += insert("gmail.gmail_threads", thread)
    out.append(insert("gmail.gmail_messages", message)[1])
    log.append(f"INSERT gmail.gmail_threads {thread['id']}  # thread of the next row")
    log.append(f"INSERT gmail.gmail_messages {message['id']}  # form notification: {label}")

NOTES = """Corey - before jam pad today, here is everyone I actually got on the phone for the b2b calls since Tuesday. Everything else was voicemail or a gatekeeper.

4/6 - Residential PM, manages about 40 units in Astoria. Went through all the questions. This is the 1 out of 20 from Tuesday.
4/7 - Boutique hotel on the Lower East Side, chief engineer. Picked up but had to run and said to email him. No answers.
4/7 - Residential PM, three walk-ups in Bushwick. All the questions. His super handles everything, emergencies go to whoever picks up.
4/8 - Residential PM, small apartment building. All the questions. He is the one who signed up on the app right after and posted the carpentry job.
4/8 - Restaurant group with two locations in Midtown, ops manager. All the questions. Grease trap backed up last month and they paid $900 for a Sunday call.
4/9 - Diner in Sunnyside, owner. Not interested , hung up before I got to question 1.
4/9 - Hotel in Williamsburg, facilities director. All the questions. They keep a plumber on retainer but he is 2 hours out at night.
4/9 - Cafe and bakery in Park Slope, manager. Said the owner deals with vendors and to call back. No answers.

Recordings are all in aircall if you want to listen before we talk.

Amanda N. Frazier"""

when = "2021-04-12T13:48:21"
mid_text = f"<{det_uuid('amanda|b2b', upper=True)}@quillfern.com>"
thread, message = gmail_rows(mid_text, when, "b2b calls - who I reached", "amanda.frazier@quillfern.com", "Amanda N. Frazier",
                             [{"email": BOX, "name": "Corey I. Combs"}],
                             [{"email": "david.a.black@quillfern.com", "name": "David A. Black"}], [], NOTES,
                             ["IMPORTANT", "Label_b19fb8d1b3", "CATEGORY_PERSONAL"], 4100 + len(NOTES), -4)
out.append("\n\n-- Gmail: Amanda's list of the B2B calls she got through on, to Corey with David on cc.")
out.append(f"DELETE FROM gmail.gmail_messages WHERE id = {q(message['id'])};")
out += insert("gmail.gmail_threads", thread)
out.append(insert("gmail.gmail_messages", message)[1])
log.append(f"INSERT gmail.gmail_threads {thread['id']}  # thread of the next row")
log.append(f"INSERT gmail.gmail_messages {message['id']}  # Amanda's B2B call list, 2021-04-12")

# The file submitted to /injection on 2026-12-09 starts with an empty line: its four header comment lines were removed by hand.
header = """
BEGIN;
"""
text = header + "\n" + "\n".join(out) + "\n\nCOMMIT;\n"
assert "—" not in text and "―" not in text, "em dash in the SQL"
open(OUT_SQL, "w", encoding="utf-8").write(text)

changelog = ["# Changelog", "",
             "Expected changes, one line per row the SQL adds or changes: 46 in all. 40 rows are added (10 Slack",
             "messages, 15 Gmail threads, 15 Gmail messages) and 6 Slack thread parents get new reply counters. The",
             "SQL's own DELETE lines remove nothing on a first run. After running the SQL in Universe Explorer, paste",
             "the matching `_changelog` rows under the second heading and compare the two lists.", "",
             "## Expected", ""] + [f"- {line}" for line in log] + ["", "## Pasted from Universe Explorer", "", "(not run yet)", ""]
open(OUT_LOG, "w", encoding="utf-8").write("\n".join(changelog))
print(len([l for l in log if l.startswith("INSERT")]), "inserts,", len([l for l in log if l.startswith("UPDATE")]), "updates")
