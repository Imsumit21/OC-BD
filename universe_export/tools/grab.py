#!/usr/bin/env python3
"""Download the database tables of a PY-9 slice from Universe Explorer (pgweb), verified end to end.

Full instructions are in ../README.md. Run from the universe_export folder:

    python3 -I tools/grab.py start s2     choose the slice and get the first query
    python3 -I tools/grab.py save         check and store new downloads, get the next query
    python3 -I tools/grab.py next         put the pending query on the clipboard again
    python3 -I tools/grab.py status       progress of every slice
    python3 -I tools/grab.py assemble     rebuild raw/ and manifest.json (also runs by itself at the end)
    python3 -I tools/grab.py plan --target-mb 10 --max-rows 20000 [--force]    change the download size

Sharing (see "Share it and collect every slice" in the README):

    python3 -I tools/grab.py kit          zip this tool and its README to give to someone else
    python3 -I tools/grab.py pack         zip a finished slice so it can be sent to someone
    python3 -I tools/grab.py import FILE  check a received slice zip and add it here

Every query is a read-only SELECT that ends with a check row computed by Postgres: the slice folder,
the query id, the row count, an md5 of all rows, and a fingerprint of the database. A download that
is incomplete, altered, or taken from a different database is rejected instead of saved.
"""

import csv
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ACTIVE = ROOT / ".active"
LEDGER = ROOT / ".downloads_seen.json"
OUTBOX = ROOT / "outbox"
MAX_SQL = 3800            # pgweb's CSV button sends the query in the URL; longer queries are refused
DEFAULT_TARGET_MB = 20    # largest download
DEFAULT_MAX_ROWS = 50_000
EXPORT_KINDS = ("pack", "slice")
# _clock_binding is per-environment gateway plumbing; _files is the raw file store (bytea, several GB).
SKIP_TABLES = {"_clock_binding", "_files"}
# slice -> (default folder, base universe shown in Universe Explorer, frozen clock in UTC)
SLICES = {
    "s1": ("py9-s1", "py9-s1", "2021-04-18 01:55:00+00"),
    "s2": ("py9-s2", "py9-s2", "2022-05-25 16:35:00+00"),
    "s3": ("py9-s3", "py9-s3", "2023-04-12 15:00:00+00"),
    "s4": ("py9-s4", "py9-s4", "2024-04-07 20:06:00+00"),
    "s5": ("py9-s5", "py9", "2025-07-14 14:21:00+00"),
}
TS_RE = re.compile(r"^(\d{4})-(\d\d)-(\d\d)[T ](\d\d):(\d\d):(\d\d)(?:\.(\d+))?(Z|[+-]\d\d(?::?\d\d)?)?$")
TEXT_DATE_RE = re.compile(r"(_at|_time)$")


class Reject(Exception):
    """A download that must not be saved."""


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def read_json(path, default=None):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def open_w(path):
    """A text file for writing, with LF endings on every operating system.

    Manifest hashes are computed over these bytes, so an assemble must write the same bytes on
    Windows and Unix. Without newline='\n' Python translates to CRLF on Windows. (Chunk md5s are
    different: Postgres computes them over the rows joined by '\n', without the final newline.)"""
    return open(path, "w", encoding="utf-8", newline="\n")


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open_w(path) as handle:
        handle.write(json.dumps(data, indent=1, ensure_ascii=False))


def parse_ts(value):
    """Postgres / ISO timestamp text -> aware datetime, or None."""
    m = TS_RE.match(value) if isinstance(value, str) else None
    if not m:
        return None
    y, mo, d, h, mi, s, frac, off = m.groups()
    try:
        dt = datetime(int(y), int(mo), int(d), int(h), int(mi), int(s), int((frac or "0").ljust(6, "0")[:6]),
                      tzinfo=timezone.utc)
    except ValueError:
        return None
    if off and off != "Z":
        digits = off[1:].replace(":", "")
        delta = timedelta(hours=int(digits[:2]), minutes=int(digits[2:] or 0))
        dt = dt - delta if off[0] == "+" else dt + delta
    return dt


# ---------------------------------------------------------------- one slice download

class Job:
    def __init__(self, tag):
        self.tag = tag
        self.dir = ROOT / tag
        self.queries = self.dir / "queries"
        self.chunks = self.dir / "chunks"
        self.plan_path = self.queries / "plan.json"
        self.info_path = self.dir / "slice.json"

    def info(self):
        return read_json(self.info_path, {})

    def plan(self):
        return read_json(self.plan_path, [])

    def saved(self):
        return {p.stem for p in self.chunks.glob("*.jsonl")}

    def metas(self):
        return {p.name[:-len(".meta.json")]: read_json(p) for p in self.chunks.glob("*.meta.json")}

    def lines(self, chunk_id):
        return [l for l in (self.chunks / f"{chunk_id}.jsonl").read_text(encoding="utf-8").split("\n") if l]

    def tables(self):
        data = read_json(self.dir / "_schema" / "schema.json")
        if data is None:
            raise SystemExit(f"{self.tag}: the schema isn't saved yet.")
        return {f"{t['schema']}.{t['table']}": t for t in data if t["table"] not in SKIP_TABLES}

    def sizing(self):
        """table -> {rows, bytes, max}, where bytes counts the exported lines."""
        out, plan, done = {}, self.plan(), self.saved()
        for p in plan:
            if p["kind"] == "size" and p["id"] in done:
                for d in map(json.loads, self.lines(p["id"])):
                    wrap = 18 + len(d["t"])     # {"t" : "<name>", "r" : <row>}
                    out[d["t"]] = {"rows": d["rows"], "bytes": d["row_bytes"] + d["rows"] * wrap,
                                   "max": d["max_row"] + wrap if d["rows"] else 0}
        if not out and (self.chunks / "sizing.jsonl").exists():      # first S1 download
            out = {d["t"]: d for d in map(json.loads, self.lines("sizing"))}
        return out


def active_job(args):
    tag = args[args.index("--slice") + 1] if "--slice" in args[:-1] else None
    tag = tag or (ACTIVE.read_text(encoding="utf-8").strip() if ACTIVE.exists() else None)
    if not tag:
        raise SystemExit("No slice chosen yet. Start one, for example: python3 -I tools/grab.py start s2")
    tag = SLICES[tag.lower()][0] if tag.lower() in SLICES else tag
    job = Job(tag)
    if not job.info_path.exists():
        raise SystemExit(f"There is no download folder '{tag}' here. Run 'status' to see the ones that exist.")
    return job


# ---------------------------------------------------------------- SQL

def q(name):
    return '"' + name.replace('"', '""') + '"'


def lit(text):
    return "'" + text.replace("'", "''") + "'"


def pk(t):
    if t.get("pk"):
        return t["pk"]
    for key in t.get("keys") or []:
        if key.startswith("PRIMARY KEY ("):
            return [c.strip().strip('"') for c in key[len("PRIMARY KEY ("):-1].split(",")]
    return []


def source(t):
    table = f"{q(t['schema'])}.{q(t['table'])}"
    if any(c["generated"] for c in t["columns"]):      # generated columns are left out
        cols = ", ".join(q(c["name"]) for c in t["columns"] if not c["generated"])
        return f"(SELECT {cols} FROM {table}) t"
    return f"{table} t"


def keyed(name, t):
    """Rows of one table as (k0.., j): j is the exported JSON line, k* give a fixed order."""
    keys = ", ".join(f"t.{q(c)} AS k{i}" for i, c in enumerate(pk(t))) or "md5(row_to_json(t)::text) AS k0"
    return f"SELECT {keys}, json_build_object('t', {lit(name)}, 'r', row_to_json(t))::text AS j FROM {source(t)}"


def korder(t):
    return ", ".join(f"k{i}" for i in range(len(pk(t)) or 1))


def finish(tag, chunk_id, body):
    return (f"WITH c AS (\n{body}\n)\nSELECT j FROM (\n"
            "  SELECT p, n, j FROM c\n  UNION ALL\n"
            f"  SELECT 2147483647, 0, json_build_object('slice', {lit(tag)}, 'chunk', {lit(chunk_id)}, "
            "'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\\n' ORDER BY p, n), '')), "
            "'env', (SELECT count(*)::text FROM \"gmail\".\"gmail_threads\") || ':' || "
            "(SELECT count(*)::text FROM \"public\".\"_changelog\"))::text FROM c\n"
            ") x\nORDER BY p, n;\n")


def schema_sql(tag):
    body = (
        "  SELECT 1 AS p, row_number() OVER (ORDER BY ns.nspname, cl.relname) AS n, json_build_object(\n"
        "    'schema', ns.nspname, 'table', cl.relname, 'est_rows', cl.reltuples::bigint,\n"
        "    'size', pg_size_pretty(pg_total_relation_size(cl.oid)),\n"
        "    'columns', (SELECT json_agg(json_build_object('name', a.attname,\n"
        "        'type', format_type(a.atttypid, a.atttypmod), 'not_null', a.attnotnull,\n"
        "        'generated', a.attgenerated = 's', 'default', pg_get_expr(d.adbin, d.adrelid)) ORDER BY a.attnum)\n"
        "      FROM pg_attribute a LEFT JOIN pg_attrdef d ON d.adrelid = a.attrelid AND d.adnum = a.attnum\n"
        "      WHERE a.attrelid = cl.oid AND a.attnum > 0 AND NOT a.attisdropped),\n"
        "    'keys', (SELECT json_agg(pg_get_constraintdef(con.oid) ORDER BY con.oid) FROM pg_constraint con\n"
        "      WHERE con.conrelid = cl.oid AND con.contype IN ('p', 'u', 'f')),\n"
        "    'pk', (SELECT json_agg(a.attname ORDER BY k.ord) FROM pg_constraint con\n"
        "      CROSS JOIN LATERAL unnest(con.conkey) WITH ORDINALITY AS k(attnum, ord)\n"
        "      JOIN pg_attribute a ON a.attrelid = con.conrelid AND a.attnum = k.attnum\n"
        "      WHERE con.conrelid = cl.oid AND con.contype = 'p'))::text AS j\n"
        "  FROM pg_class cl JOIN pg_namespace ns ON ns.oid = cl.relnamespace\n"
        "  WHERE cl.relkind IN ('r', 'p') AND ns.nspname NOT IN ('pg_catalog', 'information_schema', 'pg_toast')\n"
        "  UNION ALL\n"
        "  SELECT 2, 1, json_build_object('fingerprint', json_build_object(\n"
        "    'gmail_latest', (SELECT max(\"date\") FROM \"gmail\".\"gmail_messages\"), 'server', version()))::text")
    return finish(tag, "a-schema", body)


def size_sql(tag, chunk_id, parts):
    body = ("  SELECT p, 0::bigint AS n, json_build_object('t', tn, 'rows', r, 'row_bytes', coalesce(b, 0), "
            "'max_row', coalesce(m, 0))::text AS j FROM (\n" + "\n    UNION ALL\n".join(parts) + "\n  ) z")
    return finish(tag, chunk_id, body)


def size_part(i, name, t):
    return (f"    SELECT {i} AS p, {lit(name)}::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m "
            f"FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM {source(t)}) s")


def part_whole(p, name, t):
    return f"  SELECT {p} AS p, row_number() OVER (ORDER BY {korder(t)}) AS n, j FROM ({keyed(name, t)}) s"


def part_slice(name, t, k, n_chunks):
    o = korder(t)
    return ("  SELECT 1 AS p, n, j FROM (\n"
            f"    SELECT row_number() OVER (ORDER BY {o}) AS n, j,\n"
            f"           sum(octet_length(j)) OVER (ORDER BY {o}) - octet_length(j) AS start,\n"
            "           sum(octet_length(j)) OVER () AS total\n"
            f"    FROM ({keyed(name, t)}) s\n"
            f"  ) b WHERE (b.start * {n_chunks}) / b.total = {k}")


# ---------------------------------------------------------------- planning

def write_query(job, item_id, sql):
    if len(sql) > MAX_SQL:
        raise SystemExit(f"{item_id}: query is {len(sql)} characters, over the {MAX_SQL} limit of the CSV button.")
    job.queries.mkdir(parents=True, exist_ok=True)
    with open_w(job.queries / f"{item_id}.sql") as handle:
        handle.write(sql)


def plan_sizing(job):
    ts, items, group = job.tables(), [], []

    def flush():
        if group:
            item_id = f"b-size-{len(items) + 1:02d}"
            write_query(job, item_id, size_sql(job.tag, item_id, [part for _, part in group]))
            items.append({"id": item_id, "kind": "size", "tables": [name for name, _ in group]})
            group.clear()

    for i, (name, t) in enumerate(ts.items(), 1):
        part = size_part(i, name, t)
        if group and len(size_sql(job.tag, "b-size-00", [p for _, p in group] + [part])) > MAX_SQL:
            flush()
        group.append((name, part))
    flush()
    write_json(job.plan_path, [p for p in job.plan() if p["kind"] == "schema"] + items)
    print(f"Schema saved: {len(ts)} tables to download. Next come {len(items)} short sizing queries.")


def make_plan(job, target_mb=None, max_rows=None, force=False):
    info, ts, sizes = job.info(), job.tables(), job.sizing()
    missing = [name for name in ts if name not in sizes]
    if missing:
        raise SystemExit(f"{job.tag}: sizing isn't complete yet ({len(missing)} tables unmeasured).")
    params = info.get("params") or {}
    target_mb = target_mb or params.get("target_mb", DEFAULT_TARGET_MB)
    max_rows = max_rows or params.get("max_rows", DEFAULT_MAX_ROWS)
    target = int(target_mb * 1_000_000)
    old = list(job.chunks.glob("x*.jsonl"))
    if old and not force:
        raise SystemExit(f"{len(old)} downloads are already saved for {job.tag}; re-planning would mix layouts. "
                         "Add --force to discard them and download those again.")
    for f in old + list(job.chunks.glob("x*.meta.json")) + list(job.queries.glob("x*.sql")):
        f.unlink()
    items, pack, state = [], [], {"bytes": 0, "rows": 0}

    def pack_body(names):
        return "\n  UNION ALL\n".join(part_whole(i, n, ts[n]) for i, n in enumerate(names, 1))

    def emit(suffix, kind, names, body, **extra):
        item_id = f"x{len(items) + 1:03d}-{suffix}"
        write_query(job, item_id, finish(job.tag, item_id, body))
        items.append({"id": item_id, "kind": kind, "tables": names, **extra})

    def flush():
        if pack:
            emit("pack", "pack", list(pack), pack_body(pack), rows=state["rows"], bytes=state["bytes"])
            pack.clear()
            state["bytes"] = state["rows"] = 0

    for name, t in ts.items():
        s = sizes[name]
        if s["rows"] == 0:
            continue
        if s["bytes"] > target or s["rows"] > max_rows:
            flush()
            n_chunks = max(math.ceil(s["bytes"] / target), math.ceil(s["rows"] / max_rows))
            for k in range(n_chunks):
                emit(f"{name}-{k + 1}of{n_chunks}", "slice", [name], part_slice(name, t, k, n_chunks),
                     k=k, n_chunks=n_chunks)
            continue
        if pack and (state["bytes"] + s["bytes"] > target or state["rows"] + s["rows"] > max_rows
                     or len(finish(job.tag, "x000-pack", pack_body(pack + [name]))) > MAX_SQL):
            flush()
        pack.append(name)
        state["bytes"] += s["bytes"]
        state["rows"] += s["rows"]
    flush()
    write_json(job.plan_path, [p for p in job.plan() if p["kind"] not in EXPORT_KINDS] + items)
    info["params"] = {"target_mb": target_mb, "max_rows": max_rows}
    write_json(job.info_path, info)
    (job.dir / "manifest.json").unlink(missing_ok=True)
    total, rows = sum(s["bytes"] for s in sizes.values()), sum(s["rows"] for s in sizes.values())
    print(f"Sizing done: {rows:,} rows, {total / 1e6:.0f} MB. Planned {len(items)} downloads "
          f"(up to {target_mb:g} MB or {max_rows:,} rows each).")


# ---------------------------------------------------------------- clipboard and downloads

def clip_env():
    return {**os.environ, "LANG": "en_US.UTF-8", "LC_ALL": "en_US.UTF-8"}


def copy(text):
    """Put text on the clipboard (macOS, Windows, Linux). False when this computer has no clipboard tool."""
    if os.environ.get("GRAB_NO_CLIPBOARD"):
        return True
    for cmd in (["pbcopy"], ["clip"], ["wl-copy"], ["xclip", "-selection", "clipboard"], ["xsel", "--clipboard", "--input"]):
        if shutil.which(cmd[0]):
            try:
                subprocess.run(cmd, input=text.encode("utf-8"), env=clip_env(), check=True)
                return True
            except (OSError, subprocess.CalledProcessError):
                continue
    return False


def read_clipboard():
    for cmd in (["pbpaste"], ["powershell", "-NoProfile", "-Command", "Get-Clipboard -Raw"], ["wl-paste"],
                ["xclip", "-selection", "clipboard", "-o"], ["xsel", "--clipboard", "--output"]):
        if shutil.which(cmd[0]):
            try:
                return subprocess.run(cmd, capture_output=True, env=clip_env(), check=True).stdout.decode("utf-8", "replace")
            except (OSError, subprocess.CalledProcessError):
                continue
    raise Reject("this computer has no clipboard tool the script can read; pass the downloaded file instead")


def download_folders():
    custom = os.environ.get("GRAB_DOWNLOADS")
    if custom:
        return [Path(p).expanduser() for p in custom.split(os.pathsep) if p]
    return [Path.home() / "Downloads", ROOT.parent]      # browser default, and the workspace folder


def ledger_key(path):
    return f"{path.name}|{path.stat().st_size}"


def new_downloads():
    seen = read_json(LEDGER, {})
    files = [p for folder in download_folders() if folder.is_dir() for p in folder.glob("pgweb*")
             if p.suffix.lower() in (".csv", ".json") and ledger_key(p) not in seen]
    return sorted(files, key=lambda p: p.stat().st_mtime)


def remember(path, result):
    seen = read_json(LEDGER, {})
    seen[ledger_key(path)] = result
    write_json(LEDGER, seen)


def rows_from_file(path):
    if path.suffix.lower() == ".json":
        doc = json.loads(path.read_text(encoding="utf-8-sig"))
        if isinstance(doc, dict):
            doc = doc.get("rows", [])
        return [next(iter(r.values())) if isinstance(r, dict) else r[0] for r in doc]
    csv.field_size_limit(min(sys.maxsize, 2**31 - 1))   # Windows: a C long is 32-bit
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rows = [r[0] for r in csv.reader(fh) if r]
    return rows[1:] if rows and rows[0] == "j" else rows


def clipboard_candidates():
    raw = read_clipboard()
    lines = [l[:-1] if l.endswith("\r") else l for l in raw.split("\n")]
    lines = [l for l in lines if l.strip()]
    if lines and lines[0].lstrip().upper().startswith(("SELECT", "WITH")):
        raise Reject("the clipboard holds the query, not its result")
    unquoted = [l[1:-1].replace('""', '"') if len(l) > 1 and l[0] == '"' and l[-1] == '"' else l for l in lines]
    return [("as copied", lines), ("grid quoting removed", unquoted)]


def verify(candidates):
    problem = "it has no result rows from this tool's queries"
    for _, rows in candidates:
        rows = [r for r in rows if isinstance(r, str) and r.startswith("{")]
        if not rows:
            continue
        try:
            check = json.loads(rows[-1])
        except ValueError:
            check = None
        if not isinstance(check, dict) or "md5" not in check:
            problem = "its last row isn't the check row, so the result is incomplete"
            continue
        data = rows[:-1]
        digest = hashlib.md5("\n".join(data).encode("utf-8")).hexdigest()
        if len(data) == check["rows"] and digest == check["md5"]:
            return check, data
        problem = (f"query '{check.get('chunk')}' has {len(data)} of {check['rows']} rows and its md5 "
                   f"{'matches' if digest == check['md5'] else 'does not match'}: rows or characters were lost")
    raise Reject(problem)


# ---------------------------------------------------------------- saving

def accept_schema(job, info, check, data):
    threads, _, edits = (check.get("env") or "").partition(":")
    if edits != "0":
        raise Reject(f"this database has {edits} recorded edits in _changelog. Download from an unedited base "
                     "universe: the Explorer header must show 'Snapshot: None'")
    others = [c for c in job.saved() if c != "a-schema"]
    if others and info.get("env") and info["env"] != check["env"]:
        raise Reject("the database is not the one this slice's download started on "
                     f"(fingerprint {check['env']}, expected {info['env']})")
    rows = [json.loads(l) for l in data]
    finger = next((r["fingerprint"] for r in rows if "fingerprint" in r), {})
    latest = parse_ts(finger.get("gmail_latest"))
    order = list(SLICES)
    cut = parse_ts(info["cutoff"])
    before = parse_ts(SLICES[order[order.index(info["slice"]) - 1]][2]) if order.index(info["slice"]) else None
    label = info["slice"].upper()
    if latest is None:
        raise Reject("the database has no dated Gmail messages, so its slice can't be confirmed")
    if latest > cut:
        raise Reject(f"this is not an {label} database: its newest email is dated {finger['gmail_latest']}, after the "
                     f"{label} clock ({info['cutoff']}). Open an environment whose Base universe is {info['universe']}")
    if before and latest <= before:
        raise Reject(f"this is not an {label} database: its newest email is dated {finger['gmail_latest']}, which "
                     f"belongs to an earlier slice. Open an environment whose Base universe is {info['universe']}")
    tables = sorted((r for r in rows if "table" in r), key=lambda r: (r["schema"], r["table"]))
    write_json(job.dir / "_schema" / "schema.json", tables)
    info.update(env=check["env"], gmail_latest=finger.get("gmail_latest"), server=finger.get("server"))
    write_json(job.info_path, info)


def ingest(source, candidates):
    check, data = verify(candidates)
    tag, cid = check.get("slice"), check.get("chunk")
    if not tag:
        raise Reject("it comes from an older version of this tool (its check row names no slice)")
    job = Job(tag)
    if not job.info_path.exists():
        raise Reject(f"it belongs to a download folder '{tag}' that doesn't exist here")
    if cid not in {p["id"] for p in job.plan()}:
        raise Reject(f"query '{cid}' isn't in the current plan for {tag} (the plan was changed after it was copied)")
    info = job.info()
    if cid == "a-schema":
        accept_schema(job, info, check, data)
    elif info.get("env") != check.get("env"):
        raise Reject(f"it was taken from a different database than the one {tag} started on "
                     f"(fingerprint {check.get('env')}, expected {info.get('env')}). Check the Explorer shows "
                     f"Base universe {info['universe']} and Snapshot: None")
    job.chunks.mkdir(parents=True, exist_ok=True)
    with open_w(job.chunks / f"{cid}.jsonl") as handle:
        handle.write("".join(l + "\n" for l in data))
    size = sum(len(l.encode("utf-8")) for l in data)
    write_json(job.chunks / f"{cid}.meta.json", {"rows": check["rows"], "md5": check["md5"], "bytes": size,
                                                  "env": check.get("env"), "source": source, "saved_utc": now()})
    (job.dir / "manifest.json").unlink(missing_ok=True)
    print(f"Saved {tag} '{cid}': {len(data):,} rows, {size / 1e6:.2f} MB, checksum verified.")
    return job


def save(args):
    paths = [Path(a).expanduser() for a in args if not a.startswith("--")]
    if "--clip" in args:
        sources = [None]
    else:
        sources = paths or new_downloads()
        if not sources:
            where = " or ".join(str(f) for f in download_folders())
            raise SystemExit(f"No new pgweb export file (pgweb-....csv) in {where}.\n"
                             "Click CSV in the Explorer and wait for the download, then run 'save' again.")
    job, failed = None, 0
    for path in sources:
        label = path.name if path else "clipboard"
        try:
            job = ingest(label, clipboard_candidates() if path is None else [(label, rows_from_file(path))])
            result = f"saved to {job.tag}"
        except Reject as problem:
            failed += 1
            result = f"rejected: {problem}"
            print(f"NOT saved ({label}): {problem}.")
        except (OSError, ValueError, csv.Error) as problem:
            failed += 1
            result = f"unreadable: {problem}"
            print(f"NOT saved ({label}): the file could not be read ({problem}).")
        if path is not None and path.exists():
            remember(path, result)
    if job:
        with open_w(ACTIVE) as handle:
            handle.write(job.tag)
        next_item(job)
    elif failed:
        raise SystemExit(1)


# ---------------------------------------------------------------- progress

def next_item(job):
    plan, done = job.plan(), job.saved()
    if "a-schema" in done and not any(p["kind"] == "size" for p in plan):
        plan_sizing(job)
        plan = job.plan()
    sizes = [p for p in plan if p["kind"] == "size"]
    if sizes and all(p["id"] in done for p in sizes) and not any(p["kind"] in EXPORT_KINDS for p in plan):
        make_plan(job)
        plan = job.plan()
    todo = [p for p in plan if p["id"] not in done]
    if todo:
        item = todo[0]
        path = job.queries / f"{item['id']}.sql"
        where = "is on your clipboard" if copy(path.read_text(encoding="utf-8")) else \
            f"could not be put on the clipboard. Open this file, select all and copy:\n  {path}\n "
        print(f"[{job.tag} {len(plan) - len(todo) + 1}/{len(plan)}] Query '{item['id']}' {where}.\n"
              "  In the Explorer Query box: select all, paste (Cmd+A, Cmd+V; on Windows Ctrl+A, Ctrl+V), then click CSV.\n"
              "  When the file has downloaded, run: python3 -I tools/grab.py save")
        return
    if not (job.dir / "manifest.json").exists():
        assemble(job)
    else:
        print(f"{job.tag} is complete. Its tables are in {job.dir / 'raw'}.")


def stage(job):
    plan, done = job.plan(), job.saved()
    export = [p for p in plan if p["kind"] in EXPORT_KINDS]
    manifest = read_json(job.dir / "manifest.json")
    if manifest and all(p["id"] in done for p in plan):
        rows = sum(t["rows"] for t in manifest["tables"].values())
        return f"complete, {manifest['row_count_check']}: {len(manifest['tables'])} tables, {rows:,} rows"
    if export:
        return f"downloading: {sum(p['id'] in done for p in export)}/{len(export)} downloads saved"
    if any(p["kind"] == "size" for p in plan):
        return "sizing the tables"
    return "waiting for the schema query"


def status():
    jobs = [Job(p.parent.name) for p in sorted(ROOT.glob("*/slice.json"))]
    if not jobs:
        print("No slice download started yet. Start one, for example: python3 -I tools/grab.py start s2")
        return
    current = ACTIVE.read_text(encoding="utf-8").strip() if ACTIVE.exists() else ""
    for job in jobs:
        info = job.info()
        mark = "*" if job.tag == current else " "
        origin = f"  (received in {info['imported']['file']})" if info.get("imported") else ""
        print(f"{mark} {job.tag:<12} {info['slice'].upper()}  {stage(job)}{origin}")
    print("(* = the slice that 'next' and 'plan' act on; 'save' files each download under its own slice)")


# ---------------------------------------------------------------- assembling

def date_columns(name, t):
    out = []
    for c in t["columns"]:
        if c["generated"]:
            continue
        if c["type"] == "timestamp with time zone" or (
                name.split(".")[0] in ("linear", "notion") and c["type"].startswith("character varying")
                and TEXT_DATE_RE.search(c["name"])):
            out.append(c["name"])
    return out


def assemble(job):
    plan, sizes, ts, info = job.plan(), job.sizing(), job.tables(), job.info()
    export = [p for p in plan if p["kind"] in EXPORT_KINDS]
    missing = [p["id"] for p in plan if p["id"] not in job.saved()]
    if not export or missing:
        raise SystemExit(f"{job.tag} is not ready: {len(missing)} of {len(plan)} queries still unsaved "
                         f"(next: {missing[0] if missing else 'none planned yet'}).")
    raw_dir, cut = job.dir / "raw", parse_ts(info["cutoff"])
    counts, handles = {name: 0 for name in ts}, {}
    dates = {name: {col: [None, 0] for col in date_columns(name, t)} for name, t in ts.items()}
    try:
        for p in export:
            for l in job.lines(p["id"]):
                obj = json.loads(l)
                name, row = obj["t"], obj["r"]
                if name not in handles:
                    schema, table = name.split(".", 1)
                    (raw_dir / schema).mkdir(parents=True, exist_ok=True)
                    handles[name] = open_w(raw_dir / schema / f"{table}.jsonl")
                handles[name].write(json.dumps(row, ensure_ascii=False) + "\n")
                counts[name] += 1
                for col, seen in dates[name].items():
                    when = parse_ts(row.get(col))
                    if when:
                        seen[0] = when if seen[0] is None or when > seen[0] else seen[0]
                        seen[1] += when > cut
    finally:
        for h in handles.values():
            h.close()
    entries, late = {}, []
    for name, t in ts.items():
        schema, table = name.split(".", 1)
        path = raw_dir / schema / f"{table}.jsonl"
        if name not in handles:
            path.parent.mkdir(parents=True, exist_ok=True)
            with open_w(path) as handle:
                handle.write("")
        digest = hashlib.sha256()
        with open(path, "rb") as fh:
            for block in iter(lambda: fh.read(1 << 20), b""):
                digest.update(block)
        entries[name] = {"rows": counts[name], "expected_rows": sizes[name]["rows"],
                         "file_bytes": path.stat().st_size, "sha256": digest.hexdigest(), "primary_key": pk(t),
                         "columns": [c["name"] for c in t["columns"] if not c["generated"]]}
        for col, (latest, after) in dates[name].items():
            if after:
                late.append({"column": f"{name}.{col}", "rows_after_clock": after,
                             "latest": latest.isoformat(timespec="seconds")})
    bad = [f"{n}: {e['rows']} rows, expected {e['expected_rows']}" for n, e in entries.items()
           if e["rows"] != e["expected_rows"]]
    write_json(job.dir / "manifest.json", {
        "slice": info["slice"].upper(), "folder": job.tag, "base_universe": info["universe"],
        "cutoff_utc": info["cutoff"], "database_fingerprint": info.get("env"), "server": info.get("server"),
        "format": "one JSON object per line; keys are the exact SQL column names (row_to_json)",
        "excluded": "tables *._clock_binding and *._files (raw file bytes); generated columns",
        "assembled_utc": now(), "row_count_check": "FAIL" if bad else "PASS",
        "values_after_clock": late, "tables": entries})
    print(f"\n{job.tag} assembled: {len(entries)} tables, {sum(counts.values()):,} rows in {raw_dir}")
    print("Row counts match Postgres for every table." if not bad else "ROW COUNT MISMATCHES:\n  " + "\n  ".join(bad))
    if late:
        print(f"Columns holding times after the {info['slice'].upper()} clock (expected only for future-dated items "
              "such as scheduled events or due dates):")
        for item in late[:12]:
            print(f"  {item['column']}: {item['rows_after_clock']} rows, latest {item['latest']}")
    else:
        print(f"No timestamp is later than the {info['slice'].upper()} clock ({info['cutoff']}).")
    print("The pgweb-....csv files you downloaded for this slice can now be deleted.")


# ---------------------------------------------------------------- sharing

def file_sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def kit():
    """Zip the tool and its README (no data) for someone else to use."""
    OUTBOX.mkdir(exist_ok=True)
    target = OUTBOX / "universe-downloader-kit.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
        for rel in ("README.md", "tools/grab.py", "tools/search.py"):
            zf.write(ROOT / rel, f"universe_export/{rel}")
    print(f"Kit written: {target} ({target.stat().st_size / 1e3:.0f} KB). It holds the README and the two tools, no data.\n"
          "The other person unzips it, follows README.md for their slice, then runs 'pack' and sends you the zip.")


def pack(job):
    """Zip a finished slice (tables, schema, manifest) so it can be sent to someone."""
    manifest = read_json(job.dir / "manifest.json")
    if not manifest or manifest.get("row_count_check") != "PASS":
        raise SystemExit(f"{job.tag} is not a finished, verified download yet, so it can't be packed.")
    files = [("slice.json", job.info_path), ("manifest.json", job.dir / "manifest.json"),
             ("_schema/schema.json", job.dir / "_schema" / "schema.json")]
    for name, entry in manifest["tables"].items():
        schema, table = name.split(".", 1)
        path = job.dir / "raw" / schema / f"{table}.jsonl"
        if not path.exists() or file_sha256(path) != entry["sha256"]:
            raise SystemExit(f"{path} no longer matches the manifest. Run 'assemble' for {job.tag} first.")
        files.append((f"raw/{schema}/{table}.jsonl", path))
    OUTBOX.mkdir(exist_ok=True)
    target = OUTBOX / f"{job.tag}-export.zip"
    print(f"Packing {job.tag} ({len(manifest['tables'])} tables) ...")
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for rel, path in files:
            zf.write(path, f"{job.tag}/{rel}")
    print(f"Packed: {target} ({target.stat().st_size / 1e6:.0f} MB). Send this one file; the receiver runs:\n"
          f"  python3 -I tools/grab.py import {target.name}")


MEMBER_RE = re.compile(r"^(slice\.json|manifest\.json|_schema/schema\.json|raw/[A-Za-z0-9_]+/[A-Za-z0-9_]+\.jsonl)$")


def import_pack(args):
    """Check a received slice zip against its own manifest and install it as a slice folder."""
    names = [a for a in args if not a.startswith("--")]
    into = args[args.index("--into") + 1] if "--into" in args[:-1] else None
    if into in names:
        names.remove(into)
    if len(names) != 1:
        raise SystemExit("Usage: python3 -I tools/grab.py import <file.zip> [--into FOLDER] [--replace]")
    source = Path(names[0]).expanduser()
    if not source.exists() and (OUTBOX / source.name).exists():
        source = OUTBOX / source.name
    if not source.exists():
        raise SystemExit(f"No such file: {source}")
    try:
        zf = zipfile.ZipFile(source)
    except zipfile.BadZipFile:
        raise SystemExit(f"{source.name} is not a zip file (or the transfer damaged it).")
    with zf:
        members = [m for m in zf.infolist() if not m.is_dir()]
        tops = {m.filename.split("/", 1)[0] for m in members}
        if len(tops) != 1 or not re.fullmatch(r"[A-Za-z0-9._-]+", next(iter(tops))) or next(iter(tops)).startswith("."):
            raise SystemExit("This is not a slice export made by 'pack' (it must hold exactly one slice folder).")
        tag = next(iter(tops))
        inner = {m.filename.split("/", 1)[1]: m for m in members if "/" in m.filename}
        strange = [n for n in inner if not MEMBER_RE.fullmatch(n)]
        if strange or len(inner) != len(members):
            raise SystemExit(f"Refused: the zip holds files a slice export never contains, e.g. {(strange or ['(loose file)'])[0]!r}.")
        try:
            info, manifest = json.loads(zf.read(inner["slice.json"])), json.loads(zf.read(inner["manifest.json"]))
            json.loads(zf.read(inner["_schema/schema.json"]))
        except (KeyError, ValueError):
            raise SystemExit("Refused: slice.json, manifest.json or the schema is missing or unreadable in the zip.")
        if info.get("slice") not in SLICES or manifest.get("row_count_check") != "PASS":
            raise SystemExit("Refused: the export does not describe a finished, verified slice.")
        expected = {}
        for name, entry in manifest["tables"].items():
            schema, table = name.split(".", 1)
            expected[f"raw/{schema}/{table}.jsonl"] = entry
        absent = [n for n in expected if n not in inner]
        extra = [n for n in inner if n.startswith("raw/") and n not in expected]
        if absent or extra:
            raise SystemExit(f"Refused: tables don't match the manifest ({len(absent)} missing, {len(extra)} unexpected).")
        wrong_size = [n for n, e in expected.items() if inner[n].file_size != e["file_bytes"]]
        if wrong_size:
            raise SystemExit(f"Refused: {len(wrong_size)} table files have a different size than the manifest says, e.g. {wrong_size[0]}.")
        folder = into or tag
        if not re.fullmatch(r"[A-Za-z0-9._-]+", folder) or folder.startswith("."):
            raise SystemExit("--into takes a plain folder name.")
        target = ROOT / folder
        if target.exists() and "--replace" not in args:
            raise SystemExit(f"The folder '{folder}' already exists here. Add --into ANOTHER-NAME to keep both, "
                             "or --replace to set the existing one aside.")
        temp = ROOT / f".import-{folder}"
        shutil.rmtree(temp, ignore_errors=True)
        print(f"Checking {source.name}: {info['slice'].upper()}, {len(expected)} tables ...")
        bad = []
        for rel, member in inner.items():
            out = temp / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            digest, rows = hashlib.sha256(), 0
            with zf.open(member) as src, open(out, "wb") as dst:
                for block in iter(lambda: src.read(1 << 20), b""):
                    digest.update(block)
                    rows += block.count(b"\n")
                    dst.write(block)
            entry = expected.get(rel)
            if entry and (digest.hexdigest() != entry["sha256"] or rows != entry["rows"]):
                bad.append(rel)
    if bad:
        shutil.rmtree(temp, ignore_errors=True)
        raise SystemExit(f"Refused: {len(bad)} table files don't match the manifest's checksums, e.g. {bad[0]}. "
                         "The zip was damaged or changed; ask for it again.")
    info.update(folder=folder, imported={"file": source.name, "at": now(), "sha256": file_sha256(source)})
    write_json(temp / "slice.json", info)
    if target.exists():
        aside = ROOT / f"{folder}.replaced-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
        target.rename(aside)
        print(f"The previous '{folder}' was moved to {aside.name}.")
    temp.rename(target)
    rows = sum(e["rows"] for e in manifest["tables"].values())
    print(f"Imported {info['slice'].upper()} into {target}: {len(expected)} tables, {rows:,} rows, every checksum matches.\n"
          f"Make it searchable: python3 -I tools/search.py build {folder}")


# ---------------------------------------------------------------- commands

def start(args):
    names = [a for a in args if not a.startswith("--")]
    if "--into" in args[:-1]:
        names.remove(args[args.index("--into") + 1])
    if len(names) != 1 or names[0].lower() not in SLICES:
        raise SystemExit("Say which slice: python3 -I tools/grab.py start s1|s2|s3|s4|s5")
    key = names[0].lower()
    folder, universe, cutoff = SLICES[key]
    tag = args[args.index("--into") + 1] if "--into" in args[:-1] else folder
    job = Job(tag)
    if not job.info_path.exists():
        write_json(job.info_path, {"slice": key, "folder": tag, "universe": universe, "cutoff": cutoff,
                                   "started_utc": now()})
        write_query(job, "a-schema", schema_sql(tag))
        write_json(job.plan_path, [{"id": "a-schema", "kind": "schema", "tables": []}])
    elif job.info()["slice"] != key:
        raise SystemExit(f"The folder '{tag}' already holds an {job.info()['slice'].upper()} download.")
    with open_w(ACTIVE) as handle:
        handle.write(tag)
    print(f"Slice {key.upper()} -> folder {job.dir}\n"
          f"Before you start, check the Universe Explorer header shows Base universe '{universe}' and "
          "'Snapshot: None'.\n")
    next_item(job)


def main():
    args = sys.argv[1:] or ["status"]
    command, rest = args[0], args[1:]
    if command == "start":
        start(rest)
    elif command == "save":
        save(rest)
    elif command == "status":
        status()
    elif command == "next":
        next_item(active_job(rest))
    elif command == "assemble":
        assemble(active_job(rest))
    elif command == "kit":
        kit()
    elif command == "pack":
        pack(active_job(rest))
    elif command == "import":
        import_pack(rest)
    elif command == "plan":
        opts = {a: rest[i + 1] for i, a in enumerate(rest[:-1]) if a in ("--target-mb", "--max-rows")}
        job = active_job(rest)
        make_plan(job, float(opts["--target-mb"]) if "--target-mb" in opts else None,
                  int(opts["--max-rows"]) if "--max-rows" in opts else None, "--force" in rest)
        next_item(job)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
