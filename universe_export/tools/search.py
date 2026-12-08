#!/usr/bin/env python3
"""Search a downloaded slice on this computer. Full instructions are in ../README.md.

    python3 -I tools/search.py build s1                       build py9-s1/search.sqlite from raw/
    python3 -I tools/search.py find "workers comp"            full-text search across every service
    python3 -I tools/search.py get gmail_messages "<id>"      print one full record
    python3 -I tools/search.py sql "SELECT ..."               run a read-only SQL query
    python3 -I tools/search.py tables [name]                  list the tables, or one table's columns

find options:  --service gmail,slack    --kind slack_messages    --who betty
               --after 2021-01-01       --before 2021-04-01      --sort best|newest|oldest
               --limit 20               --json                   --raw (FTS5 syntax exactly as typed)
get / sql options:  --full (do not shorten long values)   --limit 200
Any command takes --slice s2 to use another slice.
"""

import html
import json
import os
import re
import shlex
import sqlite3
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import grab  # noqa: E402  (same folder: slice folders, schema helpers, timestamp parser)

FTS_COLUMNS = "service UNINDEXED, kind UNINDEXED, ref UNINDEXED, at UNINDEXED, scope UNINDEXED, who, title, body"
RANK = "bm25(search, 0, 0, 0, 0, 0, 3.0, 6.0, 1.0)"


def q(name):
    return '"' + name.replace('"', '""') + '"'


# ---------------------------------------------------------------- small text helpers

def iso(value):
    """Any timestamp the tables use -> 'YYYY-MM-DDTHH:MM:SSZ' (UTC), or None."""
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        seconds = value / 1000 if value > 1e11 else value
        if seconds <= 0:
            return None
        when = datetime.fromtimestamp(seconds, timezone.utc)
    else:
        when = grab.parse_ts(value)
    return when.strftime("%Y-%m-%dT%H:%M:%SZ") if when else None


def loads(text):
    try:
        return json.loads(text) if isinstance(text, str) and text else None
    except ValueError:
        return None


def people(text):
    """A JSON list of {email, name} (or plain strings) -> 'Name <email>, ...'."""
    out = []
    for item in loads(text) or []:
        if isinstance(item, dict):
            email = item.get("email") or ""
            name = item.get("name") or item.get("displayName") or ""
            out.append(f"{name} <{email}>".strip() if name and name != email else email)
        elif item:
            out.append(str(item))
    return ", ".join(o for o in out if o)


def leaves(text):
    """Every string and number inside a JSON value, as plain text."""
    out, stack = [], [loads(text)]
    while stack:
        node = stack.pop()
        if isinstance(node, dict):
            stack.extend(reversed(list(node.values())))
        elif isinstance(node, list):
            stack.extend(reversed(node))
        elif node is not None and not isinstance(node, bool):
            out.append(str(node))
    return " ".join(out)


def strip_html(text):
    text = re.sub(r"(?is)<(script|style).*?</\1>", " ", text or "")
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"(?s)<[^>]+>", " ", text))).strip()


def join(*parts, sep="\n"):
    return sep.join(str(p) for p in parts if p not in (None, ""))


# ---------------------------------------------------------------- building

def affinity(pg_type):
    if pg_type in ("integer", "bigint", "smallint", "boolean"):
        return "INTEGER"
    if pg_type in ("double precision", "real") or pg_type.startswith("numeric"):
        return "REAL"
    return "TEXT"


def cell(value):
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False)
    return int(value) if isinstance(value, bool) else value


def load_tables(db, job, tables):
    """Copy every raw table into SQLite. Returns {postgres name: sqlite name}."""
    seen = Counter(t["table"] for t in tables.values())
    names = {name: t["table"] if seen[t["table"]] == 1 else f"{t['schema']}_{t['table']}" for name, t in tables.items()}
    db.execute("CREATE TABLE _catalog (pg_name TEXT PRIMARY KEY, sqlite_name TEXT, rows INTEGER, primary_key TEXT, columns TEXT)")
    for name, t in tables.items():
        cols = [c for c in t["columns"] if not c["generated"]]
        keys = grab.pk(t)
        ddl = ", ".join(f"{q(c['name'])} {affinity(c['type'])}" for c in cols)
        if keys:
            ddl += f", PRIMARY KEY ({', '.join(q(k) for k in keys)})"
        db.execute(f"CREATE TABLE {q(names[name])} ({ddl})")
        insert = f"INSERT INTO {q(names[name])} VALUES ({', '.join('?' * len(cols))})"
        path = job.dir / "raw" / t["schema"] / f"{t['table']}.jsonl"
        rows, batch = 0, []
        with open(path, encoding="utf-8", newline="\n") as fh:
            for line in fh:
                if not line.strip():
                    continue
                row = json.loads(line)
                batch.append([cell(row.get(c["name"])) for c in cols])
                if len(batch) >= 2000:
                    db.executemany(insert, batch)
                    rows += len(batch)
                    batch.clear()
        db.executemany(insert, batch)
        rows += len(batch)
        for c in cols:      # look-up columns worth an index
            if (c["name"].endswith("_id") or c["name"] in ("user_email", "owner_email", "number", "identifier")) \
                    and [c["name"]] != keys[:1]:
                db.execute(f"CREATE INDEX {q('ix_' + names[name] + '_' + c['name'])} ON {q(names[name])} ({q(c['name'])})")
        db.execute("INSERT INTO _catalog VALUES (?, ?, ?, ?, ?)",
                   (name, names[name], rows, json.dumps(keys), json.dumps([c["name"] for c in cols])))
    return names


def index_documents(db):
    """Fill the full-text index. Each entry: service, kind (= table), SQL, and a row -> fields function."""
    db.row_factory = sqlite3.Row
    have = {r[0] for r in db.execute("SELECT sqlite_name FROM _catalog WHERE rows > 0")}

    def lookup(sql):
        try:
            return dict(db.execute(sql).fetchall())
        except sqlite3.OperationalError:
            return {}

    users = lookup("SELECT id, coalesce(nullif(real_name, ''), nullif(display_name, ''), name) FROM slack_users")
    channels = {r["id"]: r for r in db.execute("SELECT * FROM slack_channels")} if "slack_channels" in have else {}
    page_titles = lookup("SELECT page_id, title_text FROM notion_property_values WHERE property_type = 'title' AND title_text <> ''")
    sheet_books = {r["spreadsheet_id"]: r for r in db.execute("SELECT * FROM sheets_spreadsheets")} if "sheets_spreadsheets" in have else {}
    lin_users = lookup("SELECT id, name FROM linear_users")
    lin_teams = lookup("SELECT id, key FROM linear_teams")
    lin_issues = lookup("SELECT id, identifier FROM linear_issues")

    def channel(cid):
        c = channels.get(cid)
        if c is None:
            return f"channel {cid}"
        if c["name"] and c["name"] != cid and not c["is_im"] and not c["is_mpim"]:
            return ("#" + c["name"]) + (" (private)" if c["is_private"] else "")
        members = [users.get(m, m) for m in loads(c["members_json"]) or []]
        label = "group DM" if c["is_mpim"] else "DM"
        return f"{label} {cid}: " + ", ".join(members[:8]) if members else f"{label} {cid}"

    def notion_parent(text):
        parent = loads(text) or {}
        pid = parent.get("page_id") or parent.get("database_id") or parent.get("block_id")
        return pid, page_titles.get(pid)

    def mail(r):
        who = join(join(r["from_name"], f"<{r['from_email']}>" if r["from_email"] else "", sep=" "),
                   "to " + people(r["to_json"]) if people(r["to_json"]) else "",
                   "cc " + people(r["cc_json"]) if people(r["cc_json"]) else "", sep=" | ")
        body = r["body_text"] or strip_html(r["body_html"]) or r["snippet"]
        return r["id"], r["date"], "mailbox " + r["user_email"], who, r["subject"], body

    def block(r):
        pid, title = notion_parent(r["parent_json"])
        return r["id"], r["last_edited_time"], f"in {pid}", "", title, r["text_content"]

    def sheet(r):
        book = sheet_books.get(r["spreadsheet_id"])
        return (json.dumps([r["spreadsheet_id"], r["sheet_id"]]), book["modified_time"] if book else None,
                "owner " + (book["owner_email"] or "") if book else "", book["owner_email"] if book else "",
                join(book["title"] if book else "", r["title"], sep=" / "), leaves(r["grid_json"]))

    specs = [
        ("gmail", "gmail_messages", "SELECT * FROM gmail_messages", mail),
        ("gmail", "gmail_attachments",
         "SELECT a.id, a.filename, a.mime_type, m.date, m.user_email, m.subject FROM gmail_attachments a "
         "LEFT JOIN gmail_messages m ON m.id = a.message_id",
         lambda r: (r["id"], r["date"], "mailbox " + (r["user_email"] or "?"), "", r["filename"],
                    join("attachment", r["mime_type"], "on email:", r["subject"], sep=" "))),
        ("slack", "slack_messages", "SELECT * FROM slack_messages",
         lambda r: (r["id"], r["created_at"], channel(r["channel_id"]), users.get(r["user_id"]) or r["user_id"] or r["bot_id"],
                    "", join(r["text"], r["attachment_text"]))),
        ("slack", "slack_files", "SELECT * FROM slack_files",
         lambda r: (r["id"], r["created"], channel(r["channel_id"]) if r["channel_id"] else "", users.get(r["user_id"]) or r["user_id"],
                    join(r["title"], r["name"] if r["name"] != r["title"] else "", sep=" / "),
                    join(r["preview"], r["content_inline"]))),
        ("slack", "slack_channels", "SELECT * FROM slack_channels",
         lambda r: (r["id"], r["created_ts"], channel(r["id"]), users.get(r["creator_id"]) or "", channel(r["id"]),
                    join(r["topic"], r["purpose"], f"{r['num_members']} members"))),
        ("gdrive", "drive_files", "SELECT * FROM drive_files",
         lambda r: (r["id"], r["modified_time"], "owner " + (r["owner_email"] or "?"), r["owner_email"],
                    r["name"], join(r["description"], r["content_text"], r["mime_type"] if not r["content_text"] else ""))),
        ("gdocs", "docs_documents", "SELECT * FROM docs_documents",
         lambda r: (r["document_id"], r["modified_time"], "owner " + (r["owner_email"] or "?"), r["owner_email"],
                    r["title"], r["body_text"])),
        ("gsheets", "sheets_spreadsheets", "SELECT * FROM sheets_spreadsheets",
         lambda r: (r["spreadsheet_id"], r["modified_time"], "owner " + (r["owner_email"] or "?"), r["owner_email"], r["title"], "")),
        ("gsheets", "sheets_sheets", "SELECT * FROM sheets_sheets", sheet),
        ("gslides", "slides_presentations", "SELECT * FROM slides_presentations",
         lambda r: (r["presentation_id"], r["modified_time"], "owner " + (r["owner_email"] or "?"), r["owner_email"], r["title"], "")),
        ("notion", "notion_pages", "SELECT * FROM notion_pages",
         lambda r: (r["id"], r["last_edited_time"], f"in {notion_parent(r['parent_json'])[0]}", "", page_titles.get(r["id"]), "")),
        ("notion", "notion_databases", "SELECT * FROM notion_databases",
         lambda r: (r["id"], r["last_edited_time"], f"in {notion_parent(r['parent_json'])[0]}", "", r["title_text"],
                    leaves(r["description_json"]) if r["description_json"] not in ("[]", "null", "") else "")),
        ("notion", "notion_blocks", "SELECT * FROM notion_blocks WHERE text_content <> ''", block),
        ("gcal", "gcal_events", "SELECT * FROM gcal_events",
         lambda r: (r["event_id"], r["start_ts"], "calendar " + r["calendar_id"],
                    join(r["organizer_email"], people(r["attendees_json"]), sep=" | "), r["summary"],
                    join(r["description"], r["location"]))),
        ("gcal", "gcal_calendars", "SELECT * FROM gcal_calendars",
         lambda r: (r["calendar_id"], None, "owner " + (r["owner_email"] or "?"), r["owner_email"], r["summary"], r["description"])),
        ("github", "github_pull_requests", "SELECT * FROM github_pull_requests",
         lambda r: (r["id"], r["created_at"], r["repo_id"], r["author_login"],
                    f"PR #{r['number']} {r['title'] or ''} [{'merged' if r['merged'] else r['state']}]", r["body"])),
        ("github", "github_issues", "SELECT * FROM github_issues",
         lambda r: (r["id"], r["created_at"], r["repo_id"], r["author_login"],
                    f"Issue #{r['number']} {r['title'] or ''} [{r['state']}]", r["body"])),
        ("github", "github_pr_comments", "SELECT * FROM github_pr_comments",
         lambda r: (r["id"], r["created_at"], r["pr_id"], r["author_login"], f"comment on {r['pr_id']}", r["body"])),
        ("github", "github_review_comments", "SELECT * FROM github_review_comments",
         lambda r: (r["id"], r["created_at"], r["pr_id"], r["author_login"],
                    join(f"review comment on {r['pr_id']}", r["path"], sep=" · "), r["body"])),
        ("github", "github_reviews", "SELECT * FROM github_reviews",
         lambda r: (r["id"], r["submitted_at"], r["pr_id"], r["author_login"],
                    f"review {r['state'] or ''} on {r['pr_id']}", r["body"])),
        ("github", "github_commits", "SELECT * FROM github_commits",
         lambda r: (r["sha"], r["authored_date"], r["repo_id"],
                    join(r["author_name"], r["author_login"], r["author_email"], sep=" "),
                    (r["message"] or "").split("\n", 1)[0][:200], r["message"])),
        ("github", "github_repositories", "SELECT * FROM github_repositories",
         lambda r: (r["id"], r["created_at"], r["full_name"], r["owner_login"], r["full_name"],
                    join(r["description"], r["language"], f"default branch {r['default_branch']}"))),
        ("github", "github_releases", "SELECT * FROM github_releases",
         lambda r: (r["id"], r["created_at"], r["repo_id"], r["author_login"], join(r["tag_name"], r["name"], sep=" "), r["body"])),
        ("contacts", "contacts", "SELECT * FROM contacts",
         lambda r: (r["contact_id"], r["created_at"], "owner " + r["owner_email"] if r["owner_email"] else (r["source"] or ""),
                    r["email"], join(r["first_name"], r["last_name"], sep=" "),
                    join(r["job"], r["description"], r["email"], r["phone"], r["address"], r["city_living"], r["country"], r["status"]))),
        ("linear", "linear_issues", "SELECT * FROM linear_issues",
         lambda r: (r["id"], r["created_at"], "team " + lin_teams.get(r["team_id"], r["team_id"] or "?"),
                    join(lin_users.get(r["creator_id"]), lin_users.get(r["assignee_id"]), sep=" | "),
                    join(r["identifier"], r["title"], sep=" "), r["description"])),
        ("linear", "linear_comments", "SELECT * FROM linear_comments",
         lambda r: (r["id"], r["created_at"], "on " + lin_issues.get(r["issue_id"], r["issue_id"]), lin_users.get(r["author_id"]),
                    "comment on " + lin_issues.get(r["issue_id"], r["issue_id"]), r["body"])),
        ("linear", "linear_projects", "SELECT * FROM linear_projects",
         lambda r: (r["id"], r["created_at"], "team " + lin_teams.get(r["team_id"], r["team_id"] or "?"), lin_users.get(r["lead_id"]),
                    r["name"], join(r["summary"], r["description"], r["state"]))),
        ("linear", "linear_documents", "SELECT * FROM linear_documents",
         lambda r: (r["id"], r["created_at"], "", lin_users.get(r["creator_id"]), r["title"], r["content"])),
    ]
    db.execute(f"CREATE VIRTUAL TABLE search USING fts5({FTS_COLUMNS}, tokenize = 'porter unicode61 remove_diacritics 2')")
    counts, skipped = Counter(), []
    for service, kind, sql, fields in specs:
        if kind not in have:
            continue
        try:
            batch = []
            for row in db.execute(sql):
                ref, at, scope, who, title, body = fields(row)
                batch.append((service, kind, str(ref), iso(at), scope or "", who or "", title or "", body or ""))
            db.executemany("INSERT INTO search VALUES (?, ?, ?, ?, ?, ?, ?, ?)", batch)
            counts[service] += len(batch)
        except (sqlite3.OperationalError, IndexError, KeyError) as problem:
            skipped.append(f"{kind}: {problem}")
    db.execute("INSERT INTO search(search) VALUES ('optimize')")
    db.row_factory = None
    return counts, skipped


def build(job):
    manifest = grab.read_json(job.dir / "manifest.json")
    if not manifest or manifest.get("row_count_check") != "PASS":
        raise SystemExit(f"{job.tag} is not a finished, verified download yet. Run: python3 -I tools/grab.py status")
    started, target = time.time(), job.dir / "search.sqlite"
    temp = job.dir / "search.sqlite.building"
    temp.unlink(missing_ok=True)
    db = sqlite3.connect(temp)
    db.executescript("PRAGMA journal_mode = OFF; PRAGMA synchronous = OFF; PRAGMA cache_size = -200000;")
    print(f"Building {target.name} for {job.tag}: copying tables ...")
    names = load_tables(db, job, job.tables())
    print("Indexing text for search ...")
    counts, skipped = index_documents(db)
    info = job.info()
    db.execute("CREATE TABLE _meta (key TEXT PRIMARY KEY, value TEXT)")
    db.executemany("INSERT INTO _meta VALUES (?, ?)", [
        ("slice", info["slice"].upper()), ("folder", job.tag), ("base_universe", info["universe"]),
        ("cutoff_utc", info["cutoff"]), ("built_utc", grab.now()), ("manifest_assembled_utc", manifest["assembled_utc"])])
    db.commit()
    wrong = [n for n, e in manifest["tables"].items()
             if db.execute(f"SELECT count(*) FROM {q(names[n])}").fetchone()[0] != e["rows"]]
    db.execute("ANALYZE")
    db.commit()
    db.close()
    if wrong:
        temp.unlink()
        raise SystemExit(f"Row counts differ from the manifest for {wrong[:5]}; the database was not kept.")
    os.replace(temp, target)
    total = sum(e["rows"] for e in manifest["tables"].values())
    print(f"Done in {time.time() - started:.0f} s: {len(names)} tables, {total:,} rows, every count matches the manifest.")
    print(f"Search index: {sum(counts.values()):,} entries (" + ", ".join(f"{s} {n:,}" for s, n in counts.most_common()) + ")")
    for item in skipped:
        print(f"  not indexed: {item}")
    print(f"File: {target} ({target.stat().st_size / 1e6:.0f} MB)")


# ---------------------------------------------------------------- using

def pick_job(args):
    if "--slice" in args[:-1]:
        tag = args[args.index("--slice") + 1]
    elif grab.ACTIVE.exists() and (grab.ROOT / grab.ACTIVE.read_text().strip() / "search.sqlite").exists():
        tag = grab.ACTIVE.read_text().strip()
    else:
        built = sorted(p.parent.name for p in grab.ROOT.glob("*/search.sqlite"))
        if len(built) != 1:
            raise SystemExit("Say which slice with --slice s1 (built so far: " + (", ".join(built) or "none") + ").")
        tag = built[0]
    tag = grab.SLICES[tag.lower()][0] if tag.lower() in grab.SLICES else tag
    job = grab.Job(tag)
    if not job.info_path.exists():
        raise SystemExit(f"There is no slice folder '{tag}' here.")
    return job


def connect(job):
    path = job.dir / "search.sqlite"
    if not path.exists():
        raise SystemExit(f"{job.tag} has no search database yet. Build it: python3 -I tools/search.py build {job.info()['slice']}")
    db = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    manifest = grab.read_json(job.dir / "manifest.json") or {}
    built_from = db.execute("SELECT value FROM _meta WHERE key = 'manifest_assembled_utc'").fetchone()[0]
    if manifest.get("assembled_utc") != built_from:
        print(f"Note: {job.tag}'s tables were re-assembled after this database was built. Rebuild it to be safe.", file=sys.stderr)
    return db


def option(args, name, default=None):
    return args[args.index(name) + 1] if name in args[:-1] else default


def positionals(args, with_value):
    out, skip = [], False
    for a in args:
        if skip:
            skip = False
        elif a in with_value:
            skip = True
        elif not a.startswith("--"):
            out.append(a)
    return out


def fts_query(text):
    """Plain words and "phrases" -> a safe FTS5 query (every term must match; OR / NOT / word* are kept)."""
    out = []
    for part in re.findall(r'"[^"]*"|\S+', text):
        if part in ("AND", "OR", "NOT"):
            out.append(part)
            continue
        star = part.endswith("*") and not part.startswith('"')
        core = part.rstrip("*").strip('"').replace('"', '""')
        if core:
            out.append(f'"{core}"' + ("*" if star else ""))
    return " ".join(out)


VALUE_OPTIONS = ("--slice", "--service", "--kind", "--who", "--after", "--before", "--sort", "--limit")


def find(args):
    words = positionals(args, VALUE_OPTIONS)
    if not words:
        raise SystemExit('Say what to look for, for example: python3 -I tools/search.py find "workers comp"')
    db = connect(pick_job(args))
    match = " ".join(words) if "--raw" in args else fts_query(" ".join(words))
    if option(args, "--who"):
        match = f"({match}) AND who : ({fts_query(option(args, '--who'))})"
    where, params = ["search MATCH ?"], [match]
    for name, column in (("--service", "service"), ("--kind", "kind")):
        values = [v for v in (option(args, name) or "").split(",") if v]
        if values:
            where.append(f"{column} IN ({', '.join('?' * len(values))})")
            params += values
    if option(args, "--after"):
        where.append("at >= ?")
        params.append(option(args, "--after"))
    if option(args, "--before"):
        where.append("at < ?")
        params.append(option(args, "--before"))
    order = {"best": RANK, "newest": "at DESC", "oldest": "at IS NULL, at ASC"}.get(option(args, "--sort", "best"))
    if order is None:
        raise SystemExit("--sort takes best, newest or oldest.")
    limit = int(option(args, "--limit", 15))
    clause = " AND ".join(where)
    try:
        total = db.execute(f"SELECT count(*) FROM search WHERE {clause}", params).fetchone()[0]
        per = db.execute(f"SELECT service, count(*) FROM search WHERE {clause} GROUP BY service ORDER BY 2 DESC", params).fetchall()
        rows = db.execute(
            f"SELECT service, kind, ref, at, scope, who, highlight(search, 6, '[', ']') AS title, "
            f"snippet(search, 7, '[', ']', ' … ', 28) AS snippet "
            f"FROM search WHERE {clause} ORDER BY {order} LIMIT ?", params + [limit]).fetchall()
    except sqlite3.OperationalError as problem:
        raise SystemExit(f"The search text could not be read ({problem}). Put phrases in double quotes.")
    if "--json" in args:
        print(json.dumps({"total": total, "by_service": dict(per), "hits": [dict(r) for r in rows]}, ensure_ascii=False, indent=1))
        return
    print(f"{total:,} matches" + (" (" + ", ".join(f"{s} {n:,}" for s, n in per) + ")" if total else "")
          + (f"; showing {len(rows)}, {option(args, '--sort', 'best')} first" if total > len(rows) else ""))
    for i, r in enumerate(rows, 1):
        when = (r["at"] or "no date")[:16].replace("T", " ")
        print(f"\n{i:>3}  {r['service']} · {when} · {r['scope']}")
        if r["title"]:
            print(f"     {r['title'][:160]}")
        if r["who"]:
            print(f"     {r['who'][:160]}")
        if r["snippet"].strip():
            print(f"     {' '.join(r['snippet'].split())}")
        print(f"     get {r['kind']} {shlex.quote(r['ref'])}")


def shorten(value, full):
    if full or not isinstance(value, str) or len(value) <= 1500:
        return value
    return value[:1500] + f" … [{len(value):,} characters; add --full to see all]"


def get(args):
    words = positionals(args, VALUE_OPTIONS)
    if len(words) != 2:
        raise SystemExit('Usage: python3 -I tools/search.py get <table> "<id>"   (both are printed by find)')
    db = connect(pick_job(args))
    entry = db.execute("SELECT * FROM _catalog WHERE sqlite_name = ? OR pg_name = ?", (words[0], words[0])).fetchone()
    if not entry:
        raise SystemExit(f"No table named '{words[0]}'. See: python3 -I tools/search.py tables")
    keys = json.loads(entry["primary_key"])
    values = json.loads(words[1]) if len(keys) > 1 else [words[1]]
    if len(values) != len(keys):
        raise SystemExit(f"{entry['sqlite_name']} is identified by {keys}; give the id as a JSON list.")
    row = db.execute(f"SELECT * FROM {q(entry['sqlite_name'])} WHERE " + " AND ".join(f"{q(k)} = ?" for k in keys), values).fetchone()
    if row is None:
        raise SystemExit("No record with that id.")
    print(json.dumps({k: shorten(row[k], "--full" in args) for k in row.keys()}, ensure_ascii=False, indent=1))


def run_sql(args):
    words = positionals(args, VALUE_OPTIONS)
    if len(words) != 1:
        raise SystemExit('Usage: python3 -I tools/search.py sql "SELECT ... FROM gmail_messages ..."')
    db = connect(pick_job(args))
    limit = int(option(args, "--limit", 200))
    try:
        cursor = db.execute(words[0])
    except sqlite3.Error as problem:
        raise SystemExit(f"SQL error: {problem}")
    shown = 0
    for row in cursor:
        if shown >= limit:
            print(f"... stopped after {limit} rows (use --limit to see more)")
            break
        print(json.dumps({k: shorten(row[k], "--full" in args) for k in row.keys()}, ensure_ascii=False))
        shown += 1
    if not shown:
        print("(no rows)")


def list_tables(args):
    words = positionals(args, VALUE_OPTIONS)
    db = connect(pick_job(args))
    if words:
        entry = db.execute("SELECT * FROM _catalog WHERE sqlite_name = ? OR pg_name = ?", (words[0], words[0])).fetchone()
        if not entry:
            raise SystemExit(f"No table named '{words[0]}'.")
        print(f"{entry['sqlite_name']}  (Postgres: {entry['pg_name']}, {entry['rows']:,} rows, key: {', '.join(json.loads(entry['primary_key']))})")
        for column in db.execute(f"PRAGMA table_info({q(entry['sqlite_name'])})"):
            print(f"  {column['name']:<32} {column['type']}")
        return
    meta = dict(db.execute("SELECT key, value FROM _meta").fetchall())
    print(f"{meta['folder']} ({meta['slice']}, clock {meta['cutoff_utc']}), built {meta['built_utc']}")
    for entry in db.execute("SELECT * FROM _catalog WHERE rows > 0 ORDER BY pg_name"):
        print(f"  {entry['sqlite_name']:<34} {entry['rows']:>9,}   {entry['pg_name']}")
    empty = [e["sqlite_name"] for e in db.execute("SELECT sqlite_name FROM _catalog WHERE rows = 0 ORDER BY 1")]
    print(f"  empty: {', '.join(empty)}")
    print("  search (full-text): service, kind, ref, at, scope, who, title, body")


def main():
    args = sys.argv[1:]
    command, rest = (args[0], args[1:]) if args else ("help", [])
    if command == "build":
        names = positionals(rest, VALUE_OPTIONS)
        build(pick_job(["--slice", names[0]]) if names else pick_job_for_build(rest))
    elif command == "find":
        find(rest)
    elif command == "get":
        get(rest)
    elif command == "sql":
        run_sql(rest)
    elif command == "tables":
        list_tables(rest)
    else:
        raise SystemExit(__doc__)


def pick_job_for_build(args):
    if "--slice" in args[:-1]:
        return pick_job(args)
    done = sorted(p.parent.name for p in grab.ROOT.glob("*/manifest.json"))
    if len(done) != 1:
        raise SystemExit("Say which slice to build: python3 -I tools/search.py build s1 (finished: " + (", ".join(done) or "none") + ")")
    return grab.Job(done[0])


if __name__ == "__main__":
    main()
