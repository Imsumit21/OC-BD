#!/usr/bin/env python3
"""Can the assigned persona read this record? Guideline 10 section 3, applied to the slice data.

    python3 -I Task_Authoring/tools/visibility.py reach --task <label>
    python3 -I Task_Authoring/tools/visibility.py check --task <label> <service.table> <row id> [more ids]

The local search and Universe Explorer show everything. The agent and the verifier see only what
the persona can read, so every record a task relies on is checked here first.

Answers are yes, no or unsure, each with its basis:
  Slack      member of the channel (members_json); a DM or group DM the persona is party to
  Gmail      the persona's own mailbox (user_email), or the persona on to / cc / bcc / from of a message that
             is stored in someone else's mailbox. The second basis follows the guideline's wording, but it is
             marked `confirm`: check one such record in the Eval Portal chat before a task depends on it
  Drive      owner or on shared_with_emails_json. A file open to "anyone" or to the domain, or one that only
             its parent folder shares, is `unsure`: the guideline does not say how those are listed
  Docs, Sheets   the Drive file's answer (they inherit Drive sharing), or their own sharing columns
  Calendar   the persona's own calendar, or an event they organise or are invited to (S3 to S5; not yet
             proven on real data, because only S1 is downloaded)
  GitHub, Linear, Notion, Contacts   unscoped: every persona reads them
A table of a service that does not exist at the slice is `no`, even when the download holds rows.
"""

import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import reference  # noqa: E402
from common import REFERENCES, TASKS, UNIVERSE, read_json  # noqa: E402
from slicedb import Slice, SliceProblem, emails_in, loads  # noqa: E402

ORDER = {"yes": 2, "unsure": 1, "no": 0}


def answer(visible, basis, why, confirm=False):
    return {"visible": visible, "basis": basis, "why": why, "confirm": confirm}


class Persona:
    """The assigned seat as the slice data knows it: its mail address and its Slack user ids."""

    def __init__(self, piece, name, email):
        self.name, self.email = name or "", (email or "").strip().lower()
        self.domain = self.email.rsplit("@", 1)[-1]
        found = piece.rows("slack.slack_users", "lower(email) = ? OR real_name = ?", (self.email, self.name))
        self.slack_ids = sorted({r["id"] for r in found})


def app_of(ref, pg_table):
    """The app key ('sheets') of a table's schema ('gsheets'), or None for a schema that is no PY-9 app."""
    schema = pg_table.split(".", 1)[0]
    return next((k for k, app in ref["apps"].items() if app["server"] == schema), None)


def check(piece, persona, ref, pg_table, row, lookup=None):
    """-> answer(). `lookup(pg_table, key)` resolves parent rows; an injection preview passes one that also sees
    the rows the SQL adds."""
    lookup = lookup or piece.row
    app = app_of(ref, pg_table)
    if app is None:
        return answer("unsure", "unknown table", f"{pg_table} does not belong to one of the ten services")
    if piece.name not in ref["apps"][app]["slices"]:
        return answer("no", "service not at this slice", f"{ref['apps'][app]['name']} does not exist at {piece.name}")
    if ref["apps"][app]["acl"] == "unscoped":
        return answer("yes", "unscoped service", f"{ref['apps'][app]['name']} is readable by every persona")
    name = pg_table.split(".", 1)[1]

    if name == "slack_channels":
        members = loads(row.get("members_json"), []) or []
        if not persona.slack_ids:
            return answer("no", "no Slack user", f"no Slack user found for {persona.name or persona.email}")
        kind = "DM" if row.get("is_im") else "group DM" if row.get("is_mpim") else "channel"
        label = row.get("name") or row.get("id")
        if set(persona.slack_ids) & set(members):
            return answer("yes", f"member of the {kind}", f"{persona.slack_ids[0]} is in members_json of {label}")
        return answer("no", f"not a member of the {kind}", f"none of {', '.join(persona.slack_ids)} is in members_json of {label}")
    if name in ("slack_messages", "slack_files"):
        channel = lookup("slack.slack_channels", row.get("channel_id")) if row.get("channel_id") else None
        if channel is None:
            return answer("unsure", "channel not found", f"channel {row.get('channel_id')!r} is not in the slice")
        found = check(piece, persona, ref, "slack.slack_channels", channel, lookup)
        if name == "slack_files" and found["visible"] == "yes":
            found = answer("yes", found["basis"], found["why"] + "; Slack file bytes are not served, only metadata")
        return found

    if name == "gmail_messages":
        owner = (row.get("user_email") or "").lower()
        if owner == persona.email:
            return answer("yes", "own mailbox", f"the message is in {persona.email}'s mailbox")
        for column in ("to_json", "cc_json", "bcc_json"):
            if persona.email in emails_in(row.get(column)):
                return answer("yes", f"on {column[:-5]}, in another mailbox",
                              f"{persona.email} is on {column[:-5]}; the stored copy is in {owner}'s mailbox", confirm=True)
        if (row.get("from_email") or "").lower() == persona.email:
            return answer("yes", "sender, in another mailbox",
                          f"{persona.email} sent it; the stored copy is in {owner}'s mailbox", confirm=True)
        return answer("no", "not on the message", f"{persona.email} is not the mailbox owner, sender or a recipient")
    if name == "gmail_threads":
        if (row.get("user_email") or "").lower() == persona.email:
            return answer("yes", "own mailbox", f"the thread is in {persona.email}'s mailbox")
        best = answer("no", "not on any message", f"{persona.email} is on no message of the thread")
        for message in piece.rows("gmail.gmail_messages", "thread_id = ?", (row.get("id"),), limit=200):
            found = check(piece, persona, ref, "gmail.gmail_messages", message, lookup)
            if ORDER[found["visible"]] > ORDER[best["visible"]]:
                best = found
        return best
    if name == "gmail_attachments":
        message = lookup("gmail.gmail_messages", row.get("message_id"))
        if message is None:
            return answer("unsure", "message not found", f"message {row.get('message_id')!r} is not in the slice")
        return check(piece, persona, ref, "gmail.gmail_messages", message, lookup)

    if name == "drive_files":
        return _drive(piece, persona, row, lookup, depth=0)
    if name in ("docs_documents", "sheets_spreadsheets"):
        own = _shared(persona, row)
        file_row = lookup("gdrive.drive_files", row.get("drive_file_id")) if row.get("drive_file_id") else None
        if file_row is not None:
            through = _drive(piece, persona, file_row, lookup, depth=0)
            return through if ORDER[through["visible"]] >= ORDER[own["visible"]] else own
        return own
    if name == "sheets_sheets":
        book = lookup("gsheets.sheets_spreadsheets", row.get("spreadsheet_id"))
        if book is None:
            return answer("unsure", "spreadsheet not found", f"spreadsheet {row.get('spreadsheet_id')!r} is not in the slice")
        return check(piece, persona, ref, "gsheets.sheets_spreadsheets", book, lookup)

    if name in ("gcal_events", "gcal_calendars"):
        calendar = row if name == "gcal_calendars" else lookup("gcal.gcal_calendars", row.get("calendar_id"))
        if calendar and (calendar.get("owner_email") or "").lower() == persona.email:
            return answer("yes", "own calendar", f"the calendar belongs to {persona.email}")
        if name == "gcal_events":
            if persona.email in emails_in(row.get("attendees_json")):
                return answer("yes", "invited", f"{persona.email} is an attendee")
            if persona.email in ((row.get("organizer_email") or "").lower(), (row.get("creator_email") or "").lower()):
                return answer("yes", "organiser", f"{persona.email} organised or created the event")
        rules = piece.rows("gcal.gcal_acl_rules", "calendar_id = ?", ((calendar or row).get("calendar_id"),), limit=200)
        if any(persona.email in json.dumps(rule).lower() for rule in rules):
            return answer("unsure", "calendar ACL rule", f"an ACL rule on the calendar names {persona.email}; "
                          "how the agent's Calendar tools apply it is not confirmed")
        return answer("no", "not on the calendar or event", f"{persona.email} neither owns the calendar nor is invited")
    return answer("unsure", "no rule for this table", f"{pg_table} is on a scoped service and has no visibility rule here")


def _shared(persona, row):
    if (row.get("owner_email") or "").lower() == persona.email:
        return answer("yes", "owner", f"{persona.email} owns it")
    if persona.email in emails_in(row.get("shared_with_emails_json")):
        return answer("yes", "shared with the persona", f"{persona.email} is on shared_with_emails_json")
    visibility = (row.get("visibility") or "").lower()
    if visibility == "anyone":
        return answer("unsure", "open to anyone with the link", "visibility is 'anyone'; whether list and search return it "
                      "for this persona is not stated in the guidelines")
    if visibility == "domain":
        if persona.domain.endswith("quillfern.com"):
            return answer("unsure", "shared with the domain", "visibility is 'domain'; whether that counts as shared with "
                          "the persona is not stated in the guidelines")
        return answer("no", "domain sharing, persona outside the domain",
                      f"visibility is 'domain' and {persona.email} is not a quillfern.com address")
    if row.get("shared_groups_json") not in (None, "", "[]", "null"):
        return answer("unsure", "shared with a group", "the file is shared with a group; membership is not in the slice data")
    return answer("no", "not shared with the persona", f"{persona.email} is neither the owner nor on shared_with_emails_json")


def _drive(piece, persona, row, lookup, depth):
    own = _shared(persona, row)
    if own["visible"] != "no" or depth >= 6:
        return own
    for parent_id in loads(row.get("parents_json"), []) or []:
        parent = lookup("gdrive.drive_files", parent_id)
        if parent and _drive(piece, persona, parent, lookup, depth + 1)["visible"] == "yes":
            return answer("unsure", "only the parent folder is shared",
                          f"the persona can read the folder '{parent.get('name')}', not the file itself; inheritance is "
                          "not confirmed")
    return own


def reach(piece, persona, ref):
    """What the persona can read at this slice, service by service. -> {"apps": {...}, "warnings": [...]}"""
    out, warnings = {}, []
    like = f"%{persona.email}%"
    count = piece.scalar
    for app_key in ref["slices"][piece.name]["apps"]:
        app = ref["apps"][app_key]
        if app_key == "gmail":
            own = count("SELECT count(*) FROM gmail_messages WHERE lower(user_email) = ?", (persona.email,)) or 0
            other = count("SELECT count(*) FROM gmail_messages WHERE lower(user_email) <> ? AND (to_json LIKE ? OR cc_json LIKE ? "
                          "OR bcc_json LIKE ? OR lower(from_email) = ?)", (persona.email, like, like, like, persona.email)) or 0
            out[app_key] = {"own_mailbox_messages": own, "on_messages_in_other_mailboxes": other,
                            "all_messages": count("SELECT count(*) FROM gmail_messages") or 0}
            if own == 0:
                warnings.append(f"{persona.email} has no mailbox of its own at {piece.name}"
                                + (f"; the persona is on {other:,} messages stored in other mailboxes, which count only if "
                                   "the to/cc/bcc basis holds (confirm in the portal chat)" if other else
                                   " and is on no message: Gmail searches will return nothing"))
        elif app_key == "slack":
            channels = [c for c in piece.rows("slack.slack_channels") if set(persona.slack_ids) & set(loads(c["members_json"], []) or [])]
            ids = [c["id"] for c in channels]
            messages = 0
            for start in range(0, len(ids), 400):
                part = ids[start:start + 400]
                messages += count(f"SELECT count(*) FROM slack_messages WHERE channel_id IN ({','.join('?' * len(part))})", part) or 0
            out[app_key] = {"slack_user_ids": persona.slack_ids,
                            "channels": sum(1 for c in channels if not c["is_im"] and not c["is_mpim"]),
                            "direct_messages": sum(1 for c in channels if c["is_im"] or c["is_mpim"]),
                            "messages_in_them": messages, "all_messages": count("SELECT count(*) FROM slack_messages") or 0}
            if not persona.slack_ids:
                warnings.append(f"no Slack user found for {persona.name or persona.email} at {piece.name}")
        elif app_key in ("drive", "docs", "sheets"):
            stored = {"drive": "drive_files", "docs": "docs_documents", "sheets": "sheets_spreadsheets"}[app_key]
            owned = count(f"SELECT count(*) FROM {stored} WHERE lower(owner_email) = ?", (persona.email,)) or 0
            shared = count(f"SELECT count(*) FROM {stored} WHERE shared_with_emails_json LIKE ?", (like,)) or 0
            loose = count(f"SELECT count(*) FROM {stored} WHERE visibility IN ('anyone', 'domain')") or 0
            out[app_key] = {"owned": owned, "shared_with_persona": shared, "open_to_anyone_or_domain": loose,
                            "all": count(f"SELECT count(*) FROM {stored}") or 0}
            if owned + shared == 0:
                warnings.append(f"nothing in {app['name']} is owned by or shared with {persona.email} at {piece.name}"
                                + (f" ({loose} items are open to anyone or to the domain: unsure)" if loose else ""))
        elif app_key == "calendar":
            own = count("SELECT count(*) FROM gcal_events e JOIN gcal_calendars c ON c.calendar_id = e.calendar_id "
                        "WHERE lower(c.owner_email) = ?", (persona.email,)) or 0
            invited = count("SELECT count(*) FROM gcal_events WHERE attendees_json LIKE ?", (like,)) or 0
            out[app_key] = {"events_on_own_calendar": own, "events_invited_to": invited}
        else:
            out[app_key] = {"unscoped": True}
    return {"slice": piece.name, "persona": {"name": persona.name, "email": persona.email}, "apps": out, "warnings": warnings}


def from_task(label, tasks_dir=TASKS, universe_root=UNIVERSE, references_dir=REFERENCES):
    """Open the slice and the persona a task's context names. -> (Slice, Persona, reference, context)"""
    path = Path(tasks_dir) / label / "Working_Files" / "00_Task_Context.json"
    if not path.is_file():
        raise SliceProblem(f"{label} has no task context; run /create-goal {label} first")
    context = read_json(path)
    assigned = context.get("assignment") or {}
    if context.get("status") not in ("ready",) or not assigned.get("slice") or not (assigned.get("persona") or {}).get("email"):
        raise SliceProblem(f"{label}: the assignment is not ready (status {context.get('status')}); fix it with /create-goal first")
    piece = Slice(assigned["slice"], universe_root)
    return piece, Persona(piece, assigned["persona"]["name"], assigned["persona"]["email"]), reference.load(references_dir), context


def render_reach(found):
    lines = [f"WHAT {found['persona']['name'] or found['persona']['email']} CAN READ AT {found['slice']}"]
    for app, numbers in found["apps"].items():
        if numbers.get("unscoped"):
            lines.append(f"  {app:<9} unscoped: everything")
        else:
            lines.append(f"  {app:<9} " + ", ".join(f"{k.replace('_', ' ')} {v:,}" if isinstance(v, int) else f"{k.replace('_', ' ')} {v}"
                                                   for k, v in numbers.items()))
    lines += ["  WARN " + w for w in found["warnings"]]
    return "\n".join(lines)


def main(argv):
    if len(argv) < 3 or argv[0] not in ("reach", "check") or argv[1] != "--task":
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    try:
        piece, persona, ref, _ = from_task(argv[2])
    except (SliceProblem, reference.ReferenceProblem) as problem:
        print(f"STOP: {problem}", file=sys.stderr)
        return 2
    if argv[0] == "reach":
        print(render_reach(reach(piece, persona, ref)))
        return 0
    if len(argv) < 5:
        print("check needs a table and at least one row id", file=sys.stderr)
        return 2
    table, worst = argv[3], 0
    if table not in piece.tables:
        print(f"no table {table}; names look like slack.slack_messages", file=sys.stderr)
        return 2
    for key_value in argv[4:]:
        row = piece.row(table, key_value)
        if row is None:
            print(f"NOT FOUND  {table} {key_value}: no such row at {piece.name}")
            worst = 1
            continue
        found = check(piece, persona, ref, table, row)
        print(f"{found['visible'].upper():<6} {table} {key_value}: {found['why']}" + ("  [confirm in the portal chat]" if found["confirm"] else ""))
        worst = max(worst, 0 if found["visible"] == "yes" else 1)
    return worst


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
