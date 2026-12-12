"""Shared set-up for the Task_Authoring tests. Standard library only.

    python3 -I -m unittest discover -s Task_Authoring/tests          every test
    python3 -I Task_Authoring/tests/test_assignment.py               one file

The tests read the real reference documents (that is the point: they pin what the documents say) and
write only inside a temporary folder. They need no universe data: a slice folder is faked with a
slice.json and an empty search.sqlite.

Every fixture under fixtures/ is MADE UP and says so in its first lines. There is no real assignment
and no real portal report in this repository yet.
"""

import copy
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
BUNDLE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BUNDLE / "tools"))

import register  # noqa: E402

FIXTURES = Path(__file__).resolve().parent / "fixtures"
REFERENCES = BUNDLE / "references"
TEMPLATE = REFERENCES / "Task_Template"
REGISTER = BUNDLE / "learnings" / "rule_register.json"
ASSIGNMENT = FIXTURES / "assignment_s1_MADE_UP.md"
CUTOFFS = {"S1": "2021-04-18 01:55:00+00", "S2": "2022-05-25 16:35:00+00", "S3": "2023-04-12 15:00:00+00",
           "S4": "2024-04-07 20:06:00+00", "S5": "2025-07-14 14:21:00+00"}


class TempCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="task-authoring-test-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.tasks = self.tmp / "tasks"
        self.learnings = self.tmp / "learnings"

    def universe(self, *slices, cutoff=None, database=True):
        """A stand-in for universe_export/ holding the named slices."""
        root = self.tmp / "universe_export"
        for name in slices:
            folder = root / f"py9-s{name[1]}"
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "slice.json").write_text(json.dumps({
                "universe": "py9" if name == "S5" else f"py9-s{name[1]}", "cutoff": cutoff or CUTOFFS[name]}))
            if database:
                (folder / "search.sqlite").write_bytes(b"")
        root.mkdir(parents=True, exist_ok=True)
        return root

    def fresh_learnings(self):
        """A private copy of the register, so no test writes into the real learnings folder.

        The copy starts with no report recorded: the real register gains hits with every filed
        portal report, and a test that counts hits must not depend on how many there are."""
        self.learnings.mkdir(parents=True, exist_ok=True)
        register.save(unrecorded_register(), self.learnings / "rule_register.json")
        return self.learnings

    def tree(self, folder):
        return {str(p.relative_to(folder)): p.read_bytes() for p in sorted(Path(folder).rglob("*")) if p.is_file()}


def unrecorded_register():
    """The real register with every rule's record of portal reports cleared (hits, dates, examples)."""
    data = copy.deepcopy(register.load(REGISTER))
    for rule in data["rules"]:
        rule.update(hits=0, first_seen=None, last_seen=None, examples=[])
    return data


# ---------------------------------------------------------------------------- a small made-up slice
# A stand-in for a downloaded slice: the real schema.json (it is tracked in git) and a handful of
# MADE-UP rows. Every person, id and message below is invented for the tests, except the names,
# addresses and Slack ids of two S1 seats, which the visibility rules need to be true to the data.

import hashlib  # noqa: E402
import sqlite3  # noqa: E402

REAL_SCHEMA = BUNDLE.parent / "universe_export" / "py9-s1" / "_schema" / "schema.json"
DAVID, COREY, BETTY = "UFFHG1MGS6T", "UMQQFP6BKKN", "UZ2D7J19ILI"
CH_GROWTH, CH_EXEC, CH_DM = "C01GROWTH01", "C01EXEC0001", "D01DAVIDCOR"
REPO = "Quillfern Systems/Quillfern Systems-repo-01"
THREAD = "corey.combs2@gmail.com/1665189674122799084"


def slack_id(channel, ts):
    return hashlib.sha256(f"{channel}|{ts}".encode()).hexdigest()[:32]


PARENT_TS, REPLY_TS, EXEC_TS = "1618617996.002800", "1618706210.003300", "1618600000.000100"
PARENT, REPLY, EXEC_MSG = slack_id(CH_GROWTH, PARENT_TS), slack_id(CH_GROWTH, REPLY_TS), slack_id(CH_EXEC, EXEC_TS)
MAIL_TO_DAVID, MAIL_PRIVATE = "corey.combs2@gmail.com/<a1@mail.example>", "corey.combs2@gmail.com/<a2@mail.example>"


def made_up_rows():
    def message(channel, ts, user, text, created, parent=None, parent_ts=None, replies=0):
        return {"id": slack_id(channel, ts), "ts": ts, "channel_id": channel, "type": "message", "user_id": user, "text": text,
                "thread_parent_id": parent, "thread_ts_legacy": parent_ts, "reply_count": replies, "reply_users_count": replies,
                "is_activity_message": 0, "reactions_json": "[]", "files_json": "[]", "attachments_json": "[]",
                "created_at": created, "metadata_json": "{}"}

    def mail(mid, sender, to, subject, body, date, labels):
        return {"id": mid, "thread_id": THREAD, "user_email": "corey.combs2@gmail.com", "label_ids_json": json.dumps(labels),
                "internal_date": int(__import__("datetime").datetime.fromisoformat(date).timestamp() * 1000), "date": date,
                "subject": subject, "from_email": sender, "to_json": json.dumps([{"email": a} for a in to]), "cc_json": "[]",
                "bcc_json": "[]", "body_text": body}

    def drive(fid, name, shared, visibility="private"):
        return {"id": fid, "name": name, "mime_type": "application/vnd.google-apps.spreadsheet", "parents_json": "[]",
                "owner_email": "Resource: 1", "shared_with_emails_json": json.dumps(shared), "visibility": visibility,
                "created_time": "2021-03-01T10:00:00+00:00", "modified_time": "2021-03-02T10:00:00+00:00", "trashed": 0}

    return {
        "slack.slack_users": [
            {"id": DAVID, "name": "", "real_name": "David A. Black", "email": "david.a.black@quillfern.com"},
            {"id": COREY, "name": "", "real_name": "Corey I. Combs", "email": "corey.combs2@quillfern.com"},
            {"id": BETTY, "name": "", "real_name": "Betty R. Hamilton", "email": "betty.hamilton@quillfern.com"}],
        "slack.slack_channels": [
            {"id": CH_GROWTH, "name": "growth", "is_channel": 1, "is_private": 0, "is_im": 0, "is_mpim": 0, "num_members": 2,
             "created_ts": 1584569671.0, "members_json": json.dumps([DAVID, COREY])},
            {"id": CH_EXEC, "name": "exec", "is_channel": 1, "is_private": 1, "is_im": 0, "is_mpim": 0, "num_members": 2,
             "created_ts": 1584569671.0, "members_json": json.dumps([COREY, BETTY])},
            {"id": CH_DM, "name": CH_DM, "is_channel": 0, "is_private": 1, "is_im": 1, "is_mpim": 0, "num_members": 2,
             "created_ts": 1584569671.0, "members_json": json.dumps([DAVID, COREY])}],
        "slack.slack_messages": [
            message(CH_GROWTH, PARENT_TS, COREY, "kpi scoreboard targets for the staffing test are in the sheet", "2021-04-16T23:26:36+00:00", replies=1),
            message(CH_GROWTH, REPLY_TS, DAVID, "marketplace signups revised to 38 after the recount", "2021-04-18T00:36:50+00:00", PARENT, PARENT_TS),
            message(CH_EXEC, EXEC_TS, COREY, "scoreboard numbers for the board only, do not share", "2021-04-16T18:26:40+00:00")],
        "gmail.gmail_users": [{"email_address": "corey.combs2@gmail.com"}, {"email_address": "betty.hamilton@quillfern.com"}],
        "gmail.gmail_threads": [{"id": THREAD, "user_email": "corey.combs2@gmail.com"}],
        "gmail.gmail_messages": [
            mail(MAIL_TO_DAVID, "corey.combs2@gmail.com", ["david.a.black@quillfern.com"], "KPI scoreboard week 3",
                 "the four targets for week 3 are attached, staffing is at 5 of 5", "2021-04-10T15:00:00+00:00", ["SENT"]),
            mail(MAIL_PRIVATE, "investor@fund.example", ["corey.combs2@gmail.com"], "Private note on the scoreboard",
                 "between us, the marketplace scoreboard worries me", "2021-04-11T15:00:00+00:00", ["INBOX"])],
        "gdrive.drive_files": [drive("f_aaaaaaaaaaaaaaaaaaaaaa", "Scoreboard sheet", ["corey.combs2@gmail.com"]),
                               drive("f_bbbbbbbbbbbbbbbbbbbbbb", "Scoreboard memo", [], "domain"),
                               drive("f_cccccccccccccccccccccc", "David notes", ["david.a.black@quillfern.com"]),
                               drive("f_dddddddddddddddddddddd", "Offer letter", ["corey.combs2@gmail.com"])],
        "gdocs.docs_documents": [{"document_id": "f_bbbbbbbbbbbbbbbbbbbbbb", "title": "Scoreboard memo", "owner_email": "Resource: 1",
                                  "shared_with_emails_json": "[]", "visibility": "domain", "body_text": "scoreboard memo body",
                                  "drive_file_id": "f_bbbbbbbbbbbbbbbbbbbbbb", "created_time": "2021-03-01T10:00:00+00:00",
                                  "modified_time": "2021-03-02T10:00:00+00:00"},
                                 {"document_id": "f_dddddddddddddddddddddd", "title": "Offer letter", "owner_email": "Resource: 1",
                                  "shared_with_emails_json": "[\"corey.combs2@gmail.com\"]", "visibility": "domain",
                                  "body_text": "offer letter body", "drive_file_id": "f_dddddddddddddddddddddd",
                                  "created_time": "2021-03-01T10:00:00+00:00", "modified_time": "2021-03-02T10:00:00+00:00"}],
        "github.github_repositories": [{"id": REPO, "full_name": REPO, "name": "repo-01", "owner_login": "quillfern"}],
        "github.github_pull_requests": [{"id": f"{REPO}#744", "repo_id": REPO, "number": 744, "title": "Scoreboard export", "state": "closed",
                                         "merged": 1, "author_login": "betty", "body": "adds the scoreboard export",
                                         "created_at": "2021-04-05T21:37:33+00:00", "updated_at": "2021-04-05T21:51:13+00:00"}],
        "gcal.gcal_calendars": [{"calendar_id": "cal_david", "owner_email": "david.a.black@quillfern.com", "summary": "David"}],
        "gcal.gcal_events": [{"event_id": "evt_1", "calendar_id": "cal_david", "summary": "Scoreboard review",
                              "start_ts": "2021-04-12T17:00:00+00:00", "attendees_json": "[]"}],
    }


def stored_report_problem(report, sha256):
    """None when `report` (a path from the repo root) is a stored portal report under tasks/ whose bytes still
    hash to `sha256`; otherwise what is wrong. Keeps fixture evidence out of the committed learnings files."""
    import hashlib
    path = BUNDLE.parent / report
    if not str(report).startswith("Task_Authoring/tasks/") or "/portal_reports/" not in str(report):
        return f"{report} is not a stored portal report under Task_Authoring/tasks/*/portal_reports/"
    if not path.is_file():
        return f"{report} does not exist"
    if hashlib.sha256(path.read_bytes()).hexdigest() != sha256:
        return f"{report} no longer hashes to {sha256[:12]}"
    return None


def build_slice(root, name="S1", rows=None, cutoff=None):
    """Write <root>/py9-sN with slice.json, the real schema.json and a search.sqlite holding `rows`."""
    folder = Path(root) / f"py9-s{name[1]}"
    (folder / "_schema").mkdir(parents=True, exist_ok=True)
    shutil.copy(REAL_SCHEMA, folder / "_schema" / "schema.json")
    cutoff = cutoff or CUTOFFS[name]
    (folder / "slice.json").write_text(json.dumps({"slice": name.lower(), "universe": "py9" if name == "S5" else f"py9-s{name[1]}",
                                                   "cutoff": cutoff}))
    schema = json.loads(REAL_SCHEMA.read_text(encoding="utf-8"))
    names = [t["table"] for t in schema]
    path = folder / "search.sqlite"
    if path.exists():
        path.unlink()
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE _catalog (pg_name TEXT, sqlite_name TEXT, rows INTEGER, primary_key TEXT, columns TEXT)")
    db.execute("CREATE TABLE _meta (key TEXT, value TEXT)")
    db.execute("INSERT INTO _meta VALUES ('cutoff_utc', ?)", (cutoff,))
    db.execute("CREATE VIRTUAL TABLE search USING fts5(service UNINDEXED, kind UNINDEXED, ref UNINDEXED, at UNINDEXED, "
               "scope UNINDEXED, who, title, body, tokenize = 'porter unicode61 remove_diacritics 2')")
    rows = made_up_rows() if rows is None else rows
    kinds = {"integer": "INTEGER", "bigint": "INTEGER", "boolean": "INTEGER", "double precision": "REAL"}
    for table in schema:
        pg_name = f"{table['schema']}.{table['table']}"
        stored = table["table"] if names.count(table["table"]) == 1 and not table["table"].startswith("_") else f"{table['schema']}_{table['table']}"
        columns = [c["name"] for c in table["columns"]]
        db.execute(f'CREATE TABLE "{stored}" (' + ", ".join(f'"{c["name"]}" {kinds.get(c["type"], "TEXT")}' for c in table["columns"]) + ")")
        given = rows.get(pg_name, [])
        for row in given:
            unknown = set(row) - set(columns)
            assert not unknown, f"{pg_name} has no column(s) {unknown}"
            db.execute(f'INSERT INTO "{stored}" (' + ", ".join(f'"{c}"' for c in row) + ") VALUES (" + ", ".join("?" * len(row)) + ")",
                       list(row.values()))
        db.execute("INSERT INTO _catalog VALUES (?, ?, ?, ?, ?)", (pg_name, stored, len(given), "[]", json.dumps(columns)))
    index = []
    for r in rows.get("slack.slack_messages", []):
        index.append(("slack", "slack_messages", r["id"], r["created_at"].replace("+00:00", "Z"), "#" + r["channel_id"], r["user_id"], "", r["text"]))
    for r in rows.get("gmail.gmail_messages", []):
        index.append(("gmail", "gmail_messages", r["id"], r["date"].replace("+00:00", "Z"), "mailbox " + r["user_email"], r["from_email"], r["subject"], r["body_text"]))
    for r in rows.get("gdrive.drive_files", []):
        index.append(("gdrive", "drive_files", r["id"], r["modified_time"].replace("+00:00", "Z"), "owner", "", r["name"], ""))
    for r in rows.get("github.github_pull_requests", []):
        index.append(("github", "github_pull_requests", r["id"], r["created_at"].replace("+00:00", "Z"), r["repo_id"], r["author_login"], r["title"], r["body"]))
    for r in rows.get("gcal.gcal_events", []):
        index.append(("gcal", "gcal_events", r["event_id"], r["start_ts"].replace("+00:00", "Z"), "calendar", "", r["summary"], ""))
    db.executemany("INSERT INTO search VALUES (?, ?, ?, ?, ?, ?, ?, ?)", index)
    db.commit()
    db.close()
    return Path(root)


# ---------------------------------------------------------------------------- made-up run files
# A run file in the stream-event shape the trajectory reader was built on. Every call, result and
# reply written by these helpers is invented.

FABLE, ASTRA = "claude-fable-5-2", "gpt-6.2-astra"


def made_up_run(path, model=FABLE, steps=(), final="All done.", finished=True, subtype="success", extra_events=()):
    """steps: (tool name, input, result[, is_error]). A result that is not a string is wrapped the way the tools wrap it."""
    events = [{"type": "system", "subtype": "init", "model": model, "claude_code_version": "0.0.0-made-up"}]
    for n, step in enumerate(steps, 1):
        name, given, result = step[:3]
        events.append({"type": "assistant", "parent_tool_use_id": None, "timestamp": f"2026-12-01T10:{n:02d}:00Z",
                       "message": {"model": model, "content": [{"type": "tool_use", "id": f"toolu_{n}", "name": name, "input": given}]}})
        block = {"type": "tool_result", "tool_use_id": f"toolu_{n}",
                 "content": result if isinstance(result, str) else json.dumps({"result": json.dumps(result)})}
        if len(step) > 3 and step[3]:
            block["is_error"] = True
        events.append({"type": "user", "parent_tool_use_id": None, "message": {"content": [block]}})
    events += list(extra_events)
    events.append({"type": "assistant", "parent_tool_use_id": None, "message": {"model": model, "content": [{"type": "text", "text": final}]}})
    if finished:
        events.append({"type": "result", "subtype": subtype, "is_error": subtype != "success", "num_turns": len(steps) + 1, "result": final})
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(events), encoding="utf-8")
    return path


def made_up_task(case, label="made_up_task", learnings=True):
    """A ready task on the made-up slice, inside the test's temporary folder. -> (task folder, universe root, learnings folder)"""
    import task_new
    root = build_slice(case.tmp / "universe_export")
    learn = case.fresh_learnings() if learnings else None
    task_new.run(label, FIXTURES / "assignment_s1_builder_layout_PASTED.md", case.tasks, TEMPLATE, REFERENCES, root)
    return case.tasks / label, root, learn
