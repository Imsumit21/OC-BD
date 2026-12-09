"""Read-only access to one downloaded slice: its search.sqlite and its schema.json.

Every local lookup in the pipeline goes through here, so two rules hold everywhere: the database
is opened read-only, and a task only ever opens its own slice (the folder is chosen by the slice
name in the task context, never by "whatever is downloaded").

    from slicedb import Slice
    s = Slice("S1")
    s.row("slack.slack_messages", "c26cb6722d24...")     -> dict or None
    s.table("gmail.gmail_messages")["columns"]["internal_date"]["type"]  -> "bigint"

Table names are the Postgres ones ("service.table"), as injection SQL writes them. search.sqlite
stores each under a plain name (its _catalog table maps the two); callers never need that name.
"""

import json
import re
import sqlite3
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import UNIVERSE, rel  # noqa: E402

RX_STAMP = re.compile(r"(\d{4})-(\d\d)-(\d\d)(?:[T ](\d\d):(\d\d)(?::(\d\d)(?:\.\d+)?)?)?\s*(Z|[+-]\d\d(?::?\d\d)?)?")


class SliceProblem(Exception):
    """The slice is not downloaded, not built, or does not match its own records."""


def parse_time(value):
    """Any timestamp the tables or injection SQL use -> aware UTC datetime, or None.

    Accepts ISO text with or without a zone (no zone is read as UTC), Slack 'ts' strings
    ('1618706220.003500'), epoch seconds and epoch milliseconds.
    """
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)) or re.fullmatch(r"\d{9,13}(\.\d+)?", str(value).strip()):
        number = float(value)
        if number <= 0:
            return None
        try:
            return datetime.fromtimestamp(number / 1000 if number > 1e11 else number, timezone.utc)
        except (OverflowError, OSError, ValueError):
            return None
    m = RX_STAMP.match(str(value).strip())
    if not m:
        return None
    year, month, day, hour, minute, second, zone = m.groups()
    try:
        moment = datetime(int(year), int(month), int(day), int(hour or 0), int(minute or 0), int(second or 0),
                          tzinfo=timezone.utc)
    except ValueError:
        return None
    offset = re.fullmatch(r"([+-])(\d\d):?(\d\d)?", zone or "")
    if offset:
        delta = timedelta(hours=int(offset.group(2)), minutes=int(offset.group(3) or 0))
        moment = moment - delta if offset.group(1) == "+" else moment + delta
    return moment


def loads(text, default=None):
    try:
        return json.loads(text) if text not in (None, "") else default
    except (TypeError, ValueError):
        return default


def emails_in(value):
    """Addresses in a to_json / cc_json / shared_with value, lower-cased. Tolerates lists of str or of dict."""
    data = loads(value, value) if isinstance(value, str) else value
    found = []
    if isinstance(data, dict):
        data = list(data.keys()) + [v for v in data.values() if isinstance(v, (str, dict))]
    if isinstance(data, list):
        for item in data:
            if isinstance(item, dict):
                item = item.get("email") or item.get("emailAddress") or item.get("address") or ""
            if isinstance(item, str) and "@" in item:
                found.append(item.strip().lower())
    elif isinstance(data, str):
        found += [m.lower() for m in re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", data)]
    return found


class Slice:
    def __init__(self, name, universe_root=UNIVERSE):
        name = str(name).upper()
        if not re.fullmatch(r"S[1-5]", name):
            raise SliceProblem(f"'{name}' is not a slice; expected S1 to S5")
        self.name = name
        self.folder = Path(universe_root) / f"py9-s{name[1]}"
        database, schema, meta = self.folder / "search.sqlite", self.folder / "_schema" / "schema.json", self.folder / "slice.json"
        if not (database.is_file() and schema.is_file() and meta.is_file()):
            raise SliceProblem(f"{name} is not downloaded and built here: {rel(database)} (or its schema.json or "
                               "slice.json) is missing. Collect it with universe_export/tools/grab.py, then build the "
                               "search database. No other slice's data may stand in for it.")
        self.info = json.loads(meta.read_text(encoding="utf-8"))
        self.clock = parse_time(self.info.get("cutoff"))
        if self.clock is None:
            raise SliceProblem(f"{rel(meta)} has no readable cutoff")
        self.db = sqlite3.connect(f"file:{database}?mode=ro", uri=True)
        self.db.row_factory = sqlite3.Row
        try:
            catalog = {r["pg_name"]: r for r in self.db.execute("SELECT * FROM _catalog")}
        except sqlite3.DatabaseError as problem:
            raise SliceProblem(f"{rel(database)} is not a built search database: {problem}") from None
        self.tables = {}
        for entry in json.loads(schema.read_text(encoding="utf-8")):
            pg_name = f"{entry['schema']}.{entry['table']}"
            listed = catalog.get(pg_name)
            keys = {"pk": [], "fks": [], "unique": []}
            for text in entry.get("keys", []):
                cols = re.search(r"\(([^)]*)\)", text)
                names = [c.strip() for c in cols.group(1).split(",")] if cols else []
                if text.startswith("PRIMARY KEY"):
                    keys["pk"] = names
                elif text.startswith("UNIQUE"):
                    keys["unique"].append(names)
                elif text.startswith("FOREIGN KEY"):
                    target = re.search(r"REFERENCES\s+([\w.]+)\(([^)]*)\)", text)
                    if target:
                        keys["fks"].append((names, target.group(1), [c.strip() for c in target.group(2).split(",")]))
            self.tables[pg_name] = {
                "schema": entry["schema"], "name": entry["table"],
                "sqlite": listed["sqlite_name"] if listed else None,
                "rows": listed["rows"] if listed else 0,
                "columns": {c["name"]: {"type": c["type"], "not_null": bool(c["not_null"]), "default": c["default"],
                                        "generated": c.get("generated")} for c in entry["columns"]},
                **keys,
            }

    def close(self):
        self.db.close()

    def table(self, pg_name):
        return self.tables.get(pg_name)

    def _stored(self, pg_name):
        table = self.tables.get(pg_name)
        return table["sqlite"] if table and table["sqlite"] else None

    def rows(self, pg_name, where="", params=(), limit=None, columns="*"):
        """Rows of a table as dicts. `where` is SQL over this table's own columns, with ? parameters."""
        stored = self._stored(pg_name)
        if not stored:
            return []
        sql = f'SELECT {columns} FROM "{stored}"' + (f" WHERE {where}" if where else "") + (f" LIMIT {int(limit)}" if limit else "")
        try:
            return [dict(r) for r in self.db.execute(sql, params)]
        except sqlite3.OperationalError:
            return []                     # a column the built database does not hold (generated or dropped)

    def row(self, pg_name, key_value, key_column=None):
        table = self.tables.get(pg_name)
        if not table:
            return None
        column = key_column or (table["pk"][0] if len(table["pk"]) == 1 else None)
        if not column:
            return None
        found = self.rows(pg_name, f'"{column}" = ?', (key_value,), limit=1)
        return found[0] if found else None

    def exists(self, pg_name, column, value):
        return bool(self.rows(pg_name, f'"{column}" = ?', (value,), limit=1, columns="1"))

    def scalar(self, sql, params=()):
        """One value from a query over the stored (plain) table names. Used for maxima and counts."""
        try:
            found = self.db.execute(sql, params).fetchone()
        except sqlite3.OperationalError:
            return None
        return found[0] if found else None

    def search(self, query, services=None, before=None, limit=40):
        """Full-text search. -> [{"service","kind","ref","at","scope","who","title","snippet"}], best first."""
        terms = []
        for part in re.findall(r'"[^"]*"|\S+', query):
            if part in ("AND", "OR", "NOT"):
                terms.append(part)
                continue
            core = part.strip('"').replace('"', '""')
            if core:
                terms.append(f'"{core}"')
        if not terms:
            return []
        sql = ("SELECT service, kind, ref, at, scope, who, title, snippet(search, 7, '', '', ' … ', 24) AS snippet "
               "FROM search WHERE search MATCH ?")
        params = [" ".join(terms)]
        if services:
            sql += f" AND service IN ({','.join('?' * len(services))})"
            params += list(services)
        if before:
            sql += " AND (at IS NULL OR at = '' OR at <= ?)"
            params.append(before)
        sql += " ORDER BY bm25(search, 0, 0, 0, 0, 0, 3.0, 6.0, 1.0) LIMIT ?"
        params.append(int(limit))
        try:
            return [dict(r) for r in self.db.execute(sql, params)]
        except sqlite3.OperationalError:
            return []
