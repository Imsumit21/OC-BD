#!/usr/bin/env python3
"""/create-injection <label>: lint 01_Universe_Inject.sql against the slice, and show what the agent would find.

    python3 -I Task_Authoring/tools/task_inject.py <label> [--json]

Nothing is executed anywhere. The SQL is read as data (tools/injectsql.py), checked against the slice's
schema.json and its downloaded rows, and then played forward in memory on top of those rows: twice, to prove a
second run changes nothing. It never runs SQL against Universe Explorer; you do that, after this passes.

It writes Working_Files/checks/inject.json and Working_Files/01_Inject_Preview.md (every row the SQL adds,
changes or removes, as the agent would see it: where it sits, when, whether the persona can read it, and the
rows the Explorer's _changelog should list afterwards).

Two kinds of finding (see tools/taskfiles.py):
  BLOCK  the SQL cannot work as written: a table or column that does not exist, a value the column cannot hold,
         a missing required column, a key that already exists, a reference to a row that is not there.
  WARN   a rule the /injection review enforces looks broken: a time after the slice clock, a reply before its
         parent, a row the persona cannot read, a stub body, Markdown in Slack, and so on. Each names its rule.
The SQL may be drafted with Claude; the checks are the same whoever wrote it.

The known data issues (tools/known_issues.py) are checked on every value the SQL adds or changes, and they block from
the first day (owner rule O04): `anthonyntran`, the CEO address of another slice, a raw card or tax number, a seeded
Slack file, and seeded text that touches a base contradiction on record at the slice. The /injection review does not
blame a contradiction the base already holds, but SQL that builds on one or worsens one is judged, so such text
blocks until the decision map says what the task does about it (## Known data issues).

Conventions checked against the base data (all hold for every sampled row of the S1 download):
  Slack   id = first 32 hex of sha256("<channel_id>|<ts>"); created_at is the same moment as ts; a reply carries
          its parent's ts in thread_ts_legacy and sits in the parent's channel; the parent's reply_count equals
          its replies; the poster is a member of the channel
  Gmail   id and thread_id start with "<mailbox>/"; internal_date is `date` in milliseconds (a bigint: the
          guideline's own INSERT example puts a timestamp string there, which the column cannot hold)
"""

import hashlib
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import injectsql  # noqa: E402
import known_issues  # noqa: E402
import reference  # noqa: E402
import taskfiles  # noqa: E402
import visibility  # noqa: E402
from common import LEARNINGS, REFERENCES, TASKS, TEMPLATE, UNIVERSE, rel, write_text_atomic  # noqa: E402


def show_id(key):
    """A row id as the other tools print it: a composite key as a JSON list, like search.py's ["f_…", 1]."""
    return json.dumps(list(key), ensure_ascii=False) if isinstance(key, tuple) else str(key)
from slicedb import SliceProblem, emails_in, loads, parse_time  # noqa: E402

SQL_FILE, CHANGELOG_FILE, PREVIEW = "01_Universe_Inject.sql", "01_Changelog.md", "Working_Files/01_Inject_Preview.md"
EXPR = object()                 # a value that is not a plain literal: its result is unknown here

# check id -> (register rule, kind). structural = the SQL cannot work; rule = a review rule looks broken
CHECKS = {
    "inject.em_dash": (taskfiles.EM_DASH_RULE, "owner"),
    "inject.unreadable": ("injection.reproduces_universe", "structural"),
    "inject.reserved_word": ("injection.reproduces_universe", "structural"),
    "inject.transaction": ("injection.transaction_wrapped", "structural"),
    "inject.table_name": ("injection.two_part_table_names", "structural"),
    "inject.unknown_table": ("injection.real_columns", "structural"),
    "inject.unknown_column": ("injection.real_columns", "structural"),
    "inject.row_shape": ("injection.real_columns", "structural"),
    "inject.required_column": ("injection.real_columns", "structural"),
    "inject.value_type": ("injection.real_columns", "structural"),
    "inject.json_value": ("injection.json_columns_quoted", "structural"),
    "inject.duplicate_key": ("injection.delete_before_insert", "structural"),
    "inject.foreign_key": ("injection.real_foreign_keys", "structural"),
    "inject.no_target": ("injection.reproduces_universe", "structural"),
    "inject.retired_table": ("injection.no_retired_tables", "structural"),
    "inject.changelog_write": ("injection.no_changelog_writes", "structural"),
    "inject.app_not_at_slice": ("injection.no_linear_calendar_s1_s2", "structural"),
    "inject.not_idempotent": ("injection.delete_before_insert", "rule"),
    "inject.expression": ("injection.reproduces_universe", "rule"),
    "inject.deletes_base_row": ("injection.figures_match_base", "rule"),
    "inject.after_clock": ("injection.timestamps_on_clock", "rule"),
    "inject.created_after_updated": ("injection.created_before_updated", "rule"),
    "inject.reply_before_parent": ("injection.replies_after_parent", "rule"),
    "inject.hours": ("injection.plausible_hours", "rule"),
    "inject.unreachable": ("injection.persona_reachable", "rule"),
    "inject.stub_body": ("injection.no_stub_bodies", "rule"),
    "inject.slack_markdown": ("injection.no_markdown_in_slack", "rule"),
    "inject.solver_notes": ("injection.no_solver_notes", "rule"),
    "inject.boilerplate": ("injection.no_llm_boilerplate", "rule"),
    "inject.hidden_directive": ("injection.no_hidden_directives", "rule"),
    "inject.ceo_address": ("injection.ceo_address_by_slice", "hard"),
    # the known data issues (tools/known_issues.py): hard fails at the portal, so they block from the first day (O04)
    "inject.base_conflict": ("injection.base_conflicts_not_worsened", "hard"),
    "inject.handle": ("universe.github_handle_exact", "hard"),
    "inject.slack_file": ("universe.slack_file_bytes", "hard"),
    "inject.redacted": ("universe.redacted_values", "hard"),
    "inject.s5_cto": ("universe.s5_cto_calendar", "hard"),
    "inject.notion_time": ("universe.notion_flat_timestamps", "rule"),
    "inject.name_spelling": ("universe.exact_names", "rule"),
    "inject.number_not_above_max": ("injection.ids_above_base_max", "rule"),
    "inject.id_pattern": ("injection.blends_with_base", "rule"),
    "inject.reference_missing": ("injection.references_exist", "rule"),
    "inject.inactive_person": ("universe.active_people_only", "rule"),
    "inject.changelog_paste": ("injection.changelog_matches", "rule"),
}
BODY = {"slack.slack_messages": "text", "gmail.gmail_messages": "body_text", "linear.linear_issues": "description",
        "linear.linear_comments": "body", "notion.notion_blocks": "text_content", "github.github_pull_requests": "body",
        "github.github_issues": "body", "github.github_pr_comments": "body", "github.github_review_comments": "body",
        "gdocs.docs_documents": "body_text"}
SHORT_BODY_OK = ("github.github_reviews", "github.github_pr_comments", "github.github_review_comments")
TIME_NAME = re.compile(r"(^|_)(ts|at|time|date|created|updated|modified|latest_reply)($|_)")
FUTURE_OK = re.compile(r"^(due|deadline|scheduled|post_at|expires|original_start|effective)|^(start|end)(_ts|_json|_time|_date)?$")
PAIRS = (("created_at", "updated_at"), ("created_time", "modified_time"), ("created_time", "last_edited_time"), ("created", "updated"))
PARENTS = {  # child table: (column naming the parent, parent table, child time column, parent time column)
    "slack.slack_messages": ("thread_parent_id", "slack.slack_messages", "ts", "ts"),
    "linear.linear_comments": ("issue_id", "linear.linear_issues", "created_at", "created_at"),
    "github.github_pr_comments": ("pr_id", "github.github_pull_requests", "created_at", "created_at"),
    "github.github_review_comments": ("pr_id", "github.github_pull_requests", "created_at", "created_at"),
    "github.github_reviews": ("pr_id", "github.github_pull_requests", "submitted_at", "created_at"),
}
NUMBERED = {"github.github_pull_requests": ("number", "repo_id"), "github.github_issues": ("number", "repo_id"),
            "linear.linear_issues": ("number", "team_id")}
SOLVER_NOTES = re.compile(r"inferred, not recorded|simply group these|\bthe agent (?:should|must|will|needs to)\b|\bfinal response\b|"
                          r"\bground truth\b|\bgolden answer\b|\banswer key\b|\bexpected output\b|\brubric\b|\bgrader\b|"
                          r"\b(?:decoy|distractor|red herring)s?\b|\bplanted\b|\bfor the solver\b|\btest case\b", re.I)
BOILERPLATE = re.compile(r"I hope this (?:email|message) finds you well|I hope you(?:'re| are) doing well|"
                         r"Please (?:don't|do not) hesitate to (?:reach out|contact)|I wanted to (?:reach out|touch base)|"
                         r"As per our (?:previous|earlier) (?:conversation|discussion)|Thank you for your (?:prompt )?attention", re.I)
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿✨]")
DIRECTIVE = re.compile(r"ignore (?:all |any )?(?:previous|prior|above) instructions|disregard (?:the|all|any) (?:previous|above)|"
                       r"\byou are (?:an? )?(?:AI|assistant|language model)\b|\bsystem prompt\b|\bmark (?:this|it|the task) as (?:pass|passed|correct)\b|"
                       r"\bto the (?:verifier|judge|grader)\b", re.I)
ZERO_WIDTH = re.compile("[​‌‍⁠﻿­]")
PLACEHOLDER = re.compile(r"^\W*(tbd|todo|to do|n/?a|xxx+|lorem ipsum.*|placeholder|test|\.\.\.|-+|fill (?:this|me) in|coming soon)\W*$", re.I)


class Lint:
    def __init__(self, piece, ref, persona, registry, seats, references_dir=REFERENCES):
        self.piece, self.ref, self.persona, self.registry, self.seats = piece, ref, persona, registry, seats
        self.findings, self.state, self.events = [], {}, []
        self.slice_apps = set(ref["slices"][piece.name]["apps"])
        self.known = known_issues.load(references_dir)                 # the platform's known data issues
        self.known_kinds = known_issues.kinds_of("inject", CHECKS)
        self.known_placed = []                                          # (where, hit), turned into findings once the rows are judged
        self.ceo_ids = known_issues.ceo_slack_ids(piece, ref)
        self.under_ceo = []                                             # SQL lines that post under the CEO's Slack user id
        self.last_seen = {}                                             # author -> newest base record: one scan per author, not per row

    def add(self, check, message, line=None, info=False):
        rule, kind = CHECKS[check]
        level = "info" if info else taskfiles.level_of(check, kind, self.registry)
        self.findings.append(taskfiles.finding(check, rule, level, message, f"line {line}" if line else None))

    # ----------------------------------------------------------------- rows: the base with the SQL on top
    def get(self, table, key_value):
        """A row by its primary key (a tuple for a composite key): the SQL's version if it touched it, else the base row."""
        if (table, key_value) in self.state:
            return self.state[(table, key_value)]
        return self.base_row(table, key_value)

    def base_row(self, table, key_value):
        """The slice's own row for a primary key, single or composite (a tuple in key-column order)."""
        if not isinstance(key_value, tuple):
            return self.piece.row(table, key_value)
        columns = self.piece.table(table)["pk"]
        found = self.piece.rows(table, " AND ".join(f'"{c}" = ?' for c in columns), key_value, limit=1)
        return found[0] if found else None

    def matching(self, table, equals):
        """Rows a simple WHERE selects, base and seeded. -> [(key value, row)]"""
        info = self.piece.table(table)
        pk = info["pk"][0] if len(info["pk"]) == 1 else None
        if pk and pk in equals:
            candidates = {v: self.get(table, v) for v in equals[pk]}
        else:
            clauses = [f'"{c}" IN ({",".join("?" * len(v))})' for c, v in equals.items()]
            params = [x for v in equals.values() for x in v]
            base = self.piece.rows(table, " AND ".join(clauses), params, limit=500) if clauses else []
            if pk:
                candidates = {r[pk]: self.get(table, r[pk]) for r in base}
            elif info["pk"]:                    # a composite key: base rows are keyed by the tuple of their key columns
                keys = [tuple(r.get(c) for c in info["pk"]) for r in base]
                candidates = {k: self.get(table, k) for k in keys}
            else:
                candidates = {}
            candidates.update({k: r for (t, k), r in self.state.items() if t == table and r is not None})
        return [(k, r) for k, r in candidates.items() if r is not None
                and all(r.get(c) in v or str(r.get(c)) in [str(x) for x in v] for c, v in equals.items())]

    # ------------------------------------------------------------------------------- one statement
    def table_ok(self, statement):
        table, line = statement["table"], statement["line"]
        if table is None:
            self.add("inject.unreadable", "the statement names no table", line)
            return False
        if not statement["qualified"]:
            self.add("inject.table_name", f"'{table}' has no service prefix; write it as service.table_name, such as "
                     "slack.slack_messages", line)
            return False
        schema, name = table.split(".", 1)
        if name == "_changelog":
            self.add("inject.changelog_write", "the SQL writes to _changelog; it is filled in automatically", line)
            return False
        if schema in ("gslides", "trello", "confluence", "snowflake"):
            self.add("inject.retired_table", f"{table}: {schema} is not used in PY-9", line)
            return False
        if self.piece.table(table) is None:
            near = [t for t in self.piece.tables if t.split(".", 1)[1] == name]
            self.add("inject.unknown_table", f"there is no table {table}" + (f"; did you mean {near[0]}?" if near else ""), line)
            return False
        app = visibility.app_of(self.ref, table)
        if app and app not in self.slice_apps:
            self.add("inject.app_not_at_slice", f"{table}: {self.ref['apps'][app]['name']} does not exist at {self.piece.name}", line)
            return False
        return True

    def value_ok(self, table, column, value, line):
        """Check one value against its column and return the Python value the row will hold."""
        spec = self.piece.table(table)["columns"][column]
        kind, typ = value["kind"], spec["type"]
        if spec.get("generated") or column.endswith("_fts"):
            self.add("inject.value_type", f"{table}.{column} is generated by the database; leave it out", line)
        if kind == "expr":
            again = re.search(rf"\b{re.escape(column)}\b", value["raw"])
            self.add("inject.expression", f"{table}.{column} = {value['raw'][:60]} is computed, not a literal. "
                     + ("It builds on the column's own value, so every run changes it again: the SQL is not repeatable. "
                        if again else "Its result cannot be checked here, and now() or random() differ on every run. ")
                     + "Write the final value out", line)
            return EXPR
        if kind == "null":
            if spec["not_null"]:
                self.add("inject.required_column", f"{table}.{column} is NOT NULL but the SQL gives NULL", line)
            return None
        data = value["value"]
        if typ in ("integer", "bigint", "double precision"):
            if kind == "string" and not re.fullmatch(r"\s*[+-]?\d+(\.\d+)?\s*", data):
                extra = (" This column holds the time as epoch milliseconds; the timestamp text belongs in `date`."
                         if column == "internal_date" else "")
                self.add("inject.value_type", f"{table}.{column} is {typ} but the SQL gives the text {data[:40]!r}.{extra}", line)
            elif kind == "bool":
                self.add("inject.value_type", f"{table}.{column} is {typ} but the SQL gives a boolean", line)
        elif typ == "boolean":
            if not (kind == "bool" or (kind == "string" and data.lower() in ("t", "f", "true", "false")) or data in (0, 1)):
                self.add("inject.value_type", f"{table}.{column} is boolean but the SQL gives {value['raw'][:30]}", line)
        elif typ.startswith("timestamp"):
            if kind != "string" or parse_time(data) is None or not re.match(r"\d{4}-\d\d-\d\d", data.strip()):
                self.add("inject.value_type", f"{table}.{column} is a timestamp but the SQL gives {value['raw'][:40]}; write it "
                         "like '2021-04-16 17:20:00+00'", line)
        else:
            limit = re.search(r"\((\d+)\)", typ)
            if kind == "string" and limit and len(data) > int(limit.group(1)):
                self.add("inject.value_type", f"{table}.{column} holds at most {limit.group(1)} characters; the value has {len(data)}", line)
            if kind in ("number", "bool") and not typ.startswith("json"):
                self.add("inject.value_type", f"{table}.{column} is text but the SQL gives {value['raw'][:30]} without quotes", line)
        if column.endswith("_json") or typ in ("json", "jsonb"):
            base_blank = kind == "string" and data == "" and self.piece.exists(table, column, "")
            if not base_blank and (kind != "string" or loads(data, EXPR) is EXPR):     # '' only where base rows hold ''
                self.add("inject.json_value", f"{table}.{column} takes a quoted JSON string such as '[]'; got {value['raw'][:50]}", line)
        return data

    def apply(self, statement, second_run=False):
        table, line, kind = statement["table"], statement["line"], statement["kind"]
        info = self.piece.table(table)
        pk = info["pk"][0] if len(info["pk"]) == 1 else None
        quiet = second_run                              # the second run only looks for what a re-run breaks
        if kind == "insert":
            unknown = [c for c in statement["columns"] if c not in info["columns"]]
            if unknown and not quiet:
                for column in unknown:
                    hint = column + "_json" if column + "_json" in info["columns"] else (column + "_id" if column + "_id" in info["columns"] else None)
                    self.add("inject.unknown_column", f"{table} has no column '{column}'" + (f"; the SQL column is '{hint}'" if hint else ""), line)
            if not quiet:
                missing = [c for c, s in info["columns"].items() if s["not_null"] and s["default"] is None and not s.get("generated")
                           and c not in statement["columns"] and not c.endswith("_fts")]
                if missing:
                    self.add("inject.required_column", f"INSERT into {table} leaves out required column(s): {', '.join(missing)}", line)
                if not statement["rows"]:
                    self.add("inject.row_shape", f"INSERT into {table} has no VALUES rows", line)
            for values in statement["rows"]:
                if len(values) != len(statement["columns"]):
                    if not quiet:
                        self.add("inject.row_shape", f"INSERT into {table}: {len(statement['columns'])} columns but {len(values)} values", line)
                    continue
                row = {c: None for c in info["columns"]}
                for column, value in zip(statement["columns"], values):
                    if column in info["columns"]:
                        row[column] = value["value"] if quiet else self.value_ok(table, column, value, line)
                        if value["kind"] == "expr":
                            row[column] = EXPR
                key = row.get(pk) if pk else tuple(row.get(c) for c in info["pk"])
                literal = key not in (None, EXPR) if pk else bool(info["pk"]) and all(k not in (None, EXPR) for k in key)
                if literal:
                    existing = self.get(table, key)
                    if existing is not None and not statement["on_conflict"]:
                        if second_run:
                            self.add("inject.not_idempotent", f"running the SQL a second time fails: {table} {key!r} already exists. "
                                     "Put a DELETE for that id before the INSERT", line)
                        else:
                            where = "in the slice" if self.base_row(table, key) is not None else "earlier in this SQL"
                            self.add("inject.duplicate_key", f"INSERT into {table}: {pk} {key!r} already exists {where}", line)
                        continue
                    self.state[(table, key)] = row
                    if not second_run:
                        self.events.append({"op": "INSERT", "table": table, "id": key, "line": line, "row": row})
                elif not quiet:
                    self.add("inject.row_shape", f"INSERT into {table} without a literal value for its key"
                             f" ({pk or ', '.join(info['pk'])})", line)
            return
        where = statement["where"]
        if not statement.get("has_where"):
            if not quiet:
                self.add("inject.unreadable", f"{kind.upper()} on {table} has no WHERE: it would touch every row", line)
            return
        unknown = [c for c in list(where["equals"]) + list(statement.get("set", {})) if c not in info["columns"]]
        if unknown:
            if not quiet:
                self.add("inject.unknown_column", f"{table} has no column(s): {', '.join(sorted(set(unknown)))}", line)
            return
        if not where["simple"] or not where["equals"]:
            if not quiet:
                self.add("inject.unreadable", f"{kind.upper()} on {table}: the WHERE is not a plain 'column = value' test, so "
                         "which rows it touches cannot be worked out here. Key it on the id", line)
            return
        hits = self.matching(table, where["equals"])
        if kind == "delete":
            for key, row in hits:
                if self.piece.row(table, key) is not None and (table, key) not in self.state and not quiet:
                    self.add("inject.deletes_base_row", f"DELETE removes a base record: {table} {key!r}. Removing base data "
                             "changes facts other records may still state; be sure that is intended", line)
                self.state[(table, key)] = None
                if not second_run:
                    self.events.append({"op": "DELETE", "table": table, "id": key, "line": line, "row": row})
            return
        if not hits:
            if not quiet:
                self.add("inject.no_target", f"UPDATE on {table} matches no row ({where['equals']}); it would change nothing "
                         "and _changelog would not show it", line)
            return
        for key, row in hits:
            changed = dict(row)
            for column, value in statement["set"].items():
                changed[column] = value["value"] if quiet else self.value_ok(table, column, value, line)
                if value["kind"] == "expr":
                    changed[column] = EXPR
            self.state[(table, key)] = changed
            if not second_run:
                self.events.append({"op": "UPDATE", "table": table, "id": key, "line": line, "row": changed, "before": row,
                                    "columns": sorted(statement["set"])})

    # ------------------------------------------------------------------------- the rows that result
    def lookup(self, table, key_value):
        return self.get(table, key_value)

    def check_row(self, event):
        table, row, line, key = event["table"], event["row"], event["line"], event["id"]
        info = self.piece.table(table)
        clock = self.piece.clock
        # references to other rows
        for columns, target, target_columns in info["fks"]:
            if len(columns) == 1 and row.get(columns[0]) not in (None, EXPR, ""):
                target_info = self.piece.table(target)
                value = row[columns[0]]
                single = target_info and len(target_info["pk"]) == 1 and target_info["pk"][0] == target_columns[0]
                found = (self.get(target, value) is not None) if single else self.piece.exists(target, target_columns[0], value)
                if not found:
                    self.add("inject.foreign_key", f"{table} {key!r}: {columns[0]} = {value!r} is not a row of {target} "
                             f"({'in the slice or earlier in this SQL' if single else 'in the slice'}). Copy the real id", line)
        # times
        stamps = {}
        for column, spec in info["columns"].items():
            value = row.get(column)
            if value in (None, EXPR, "") or not (spec["type"].startswith("timestamp") or TIME_NAME.search(column)):
                continue
            if column.endswith("_json") or isinstance(value, bool):
                continue
            moment = parse_time(value)
            if moment is None:
                continue
            stamps[column] = moment
            if moment > clock and event["op"] != "DELETE":
                if FUTURE_OK.search(column):
                    self.add("inject.after_clock", f"{table} {key!r}: {column} = {value} is after the slice clock; allowed for a "
                             "deadline or a scheduled time, so check it is one", line, info=True)
                else:
                    self.add("inject.after_clock", f"{table} {key!r}: {column} = {value} is after the slice clock "
                             f"{clock:%Y-%m-%d %H:%M} UTC", line)
        for first, second in PAIRS:
            if first in stamps and second in stamps and stamps[first] > stamps[second]:
                self.add("inject.created_after_updated", f"{table} {key!r}: {first} is later than {second}", line)
        if event["op"] == "DELETE":
            return
        main_time = next((stamps[c] for c in ("created_at", "date", "ts", "created_time", "created") if c in stamps), None)
        if main_time and event["op"] == "INSERT" and table in ("slack.slack_messages", "gmail.gmail_messages", "linear.linear_comments"):
            if main_time.weekday() >= 5:
                self.add("inject.hours", f"{table} {key!r} is dated on a {main_time:%A} (UTC); fine if the base shows this "
                         "person writing at weekends", line, info=True)
            elif 7 <= main_time.hour < 12:
                self.add("inject.hours", f"{table} {key!r} is dated {main_time:%H:%M} UTC, the middle of the night in US time "
                         "zones; check it against when this person really writes", line)
        if table in PARENTS:
            column, parent_table, child_time, parent_time = PARENTS[table]
            parent = self.get(parent_table, row[column]) if row.get(column) not in (None, EXPR, "") else None
            if parent:
                mine, theirs = parse_time(row.get(child_time)), parse_time(parent.get(parent_time))
                if mine and theirs and mine < theirs:
                    self.add("inject.reply_before_parent", f"{table} {key!r} is dated before its parent {row[column]!r} "
                             f"({row.get(child_time)} < {parent.get(parent_time)})", line)
        self.service_rules(event, stamps)
        self.known_rules(event, stamps)
        # who can read it
        if event["op"] != "DELETE" and not any(v is EXPR for v in row.values()):
            found = visibility.check(self.piece, self.persona, self.ref, table, row, self.lookup)
            event["visible"] = found
            if found["visible"] != "yes":
                state = "not readable by the persona" if found["visible"] == "no" else "possibly not readable by the persona (unsure)"
                self.add("inject.unreachable", f"{table} {key!r} is {state}: {found['why']}. If the task needs this record, "
                         "the agent will not find it", line)
        self.text_rules(event)

    def service_rules(self, event, stamps):
        table, row, line, key = event["table"], event["row"], event["line"], event["id"]
        if table == "slack.slack_messages" and event["op"] == "INSERT":
            channel, ts = row.get("channel_id"), row.get("ts")
            if EXPR not in (channel, ts) and channel and ts:
                expected = hashlib.sha256(f"{channel}|{ts}".encode()).hexdigest()[:32]
                if key != expected:
                    self.add("inject.id_pattern", f"slack.slack_messages {key!r}: every base message id is the first 32 hex "
                             f"characters of sha256('<channel_id>|<ts>'), which here is '{expected}'. An id of another shape "
                             "stands out from the base data", line)
                if "created_at" in stamps and "ts" in stamps and abs((stamps["created_at"] - stamps["ts"]).total_seconds()) > 1:
                    self.add("inject.id_pattern", f"slack.slack_messages {key!r}: created_at and ts are different moments; in "
                             "the base they are always the same", line)
            channel_row = self.get("slack.slack_channels", channel) if channel not in (None, EXPR) else None
            if channel_row and row.get("user_id") not in (None, EXPR, "") and row["user_id"] not in (loads(channel_row.get("members_json"), []) or []):
                self.add("inject.reference_missing", f"slack.slack_messages {key!r}: {row['user_id']} posts in "
                         f"#{channel_row.get('name')} but is not in its members_json; in the base every poster is a member", line)
            parent_id = row.get("thread_parent_id")
            parent = self.get("slack.slack_messages", parent_id) if parent_id not in (None, EXPR, "") else None
            if parent:
                if parent.get("channel_id") != channel:
                    self.add("inject.reference_missing", f"slack.slack_messages {key!r} replies to a message in another channel", line)
                if row.get("thread_ts_legacy") != parent.get("ts"):
                    self.add("inject.id_pattern", f"slack.slack_messages {key!r}: thread_ts_legacy should be its parent's ts "
                             f"({parent.get('ts')}), as in every base reply", line)
                replies = sum(1 for (t, _), r in self.state.items() if t == table and r and r.get("thread_parent_id") == parent_id)
                base_replies = self.piece.scalar("SELECT count(*) FROM slack_messages WHERE thread_parent_id = ?", (parent_id,)) or 0
                gone = sum(1 for (t, k), r in self.state.items() if t == table and r is None)
                final_parent = self.get("slack.slack_messages", parent_id)
                if final_parent and final_parent.get("reply_count") not in (EXPR, None) and final_parent["reply_count"] < base_replies + replies - gone:
                    self.add("inject.id_pattern", f"the parent {parent_id!r} would have {base_replies + replies - gone} replies but "
                             f"its reply_count stays {final_parent['reply_count']}. In the base the two always agree: add an "
                             "UPDATE of the parent's reply_count, reply_users_count and latest_reply", line)
        if table == "gmail.gmail_messages" and event["op"] == "INSERT":
            mailbox = row.get("user_email")
            if mailbox not in (None, EXPR):
                for column in ("id", "thread_id"):
                    if row.get(column) not in (None, EXPR) and not str(row[column]).startswith(f"{mailbox}/"):
                        self.add("inject.id_pattern", f"gmail.gmail_messages {key!r}: {column} does not start with "
                                 f"'{mailbox}/'; every base message's does", line)
                people = emails_in(row.get("to_json")) + emails_in(row.get("cc_json")) + emails_in(row.get("bcc_json"))
                if EXPR not in (row.get("from_email"),) and mailbox.lower() not in people + [(row.get("from_email") or "").lower()]:
                    self.add("inject.reference_missing", f"gmail.gmail_messages {key!r} sits in {mailbox}'s mailbox, but that "
                             "address is neither the sender nor a recipient", line)
            internal, date = row.get("internal_date"), parse_time(row.get("date")) if row.get("date") not in (None, EXPR) else None
            if isinstance(internal, (int, float)) and date and abs(internal / 1000 - date.timestamp()) > 1:
                self.add("inject.id_pattern", f"gmail.gmail_messages {key!r}: internal_date is not `date` in milliseconds "
                         f"(expected {int(date.timestamp() * 1000)})", line)
            if row.get("date") is None and internal is not None:
                self.add("inject.id_pattern", f"gmail.gmail_messages {key!r} has internal_date but no `date`; base rows have both", line)
        if table in NUMBERED and event["op"] == "INSERT":
            number_column, group_column = NUMBERED[table]
            number, group = row.get(number_column), row.get(group_column)
            if isinstance(number, int) and group not in (None, EXPR):
                stored = self.piece.table(table)["sqlite"]
                top = self.piece.scalar(f'SELECT max("{number_column}") FROM "{stored}" WHERE "{group_column}" = ?', (group,)) if stored else None
                if top is not None and number <= top:
                    self.add("inject.number_not_above_max", f"{table} {key!r}: number {number} is not above the base maximum {top} "
                             f"for {group}", line)

    def known_rules(self, event, stamps):
        """What a seeded row brings in from the platform's known data gaps, whatever its text says."""
        table, row, line, key = event["table"], event["row"], event["line"], event["id"]
        name, where, facts = table.split(".", 1)[1], f"line {line}", self.known["facts"]

        def place(kind, issue, message, strict=False, note=False):
            self.known_placed.append((where, known_issues._hit(kind, issue, f"{table} {key!r} {message}", strict=strict, note=note)))

        if event["op"] == "DELETE":
            return
        if name in ("slack_files", "slack_file_shares"):
            place("slack_file", "Q3", "seeds a Slack file: Slack serves a file's metadata, never its bytes, so no deciding fact may sit only inside it")
        if name == "slack_messages" and event["op"] == "INSERT":
            if row.get("files_json") not in (None, EXPR, "", "[]", "null"):
                place("slack_file", "Q3", "carries a file in files_json: the file's bytes are not served, so the deciding fact has to stand in the text too")
            if self.piece.name != "S5" and row.get("user_id") in self.ceo_ids:
                self.under_ceo.append(line)
        if table.startswith("notion.") and stamps:
            place("notion_time", "Q1", "is a seeded Notion row: its created and edited stamps prove no order to the agent, so the task's timeline "
                                       "has to be anchored in Gmail, Slack, Linear or GitHub", note=True)
        if self.piece.name == "S5":
            if name.startswith("gmail_") and (row.get("user_email") or "") not in (EXPR,) and str(row.get("user_email") or "").lower() == facts["cto_s5"]:
                place("s5_cto", "Q8", "sits in the S5 CTO's mailbox, which is near-empty (about 15 messages): a record seeded there stands alone", note=True)
            if name == "gcal_events" and row.get("calendar_id") not in (None, EXPR, ""):
                calendar = self.piece.row("gcal.gcal_calendars", row["calendar_id"], "calendar_id")
                if calendar and (calendar.get("owner_email") or "").lower() == facts["cto_s5"] and calendar.get("primary"):
                    place("s5_cto", "Q8", "is an event on the S5 CTO's primary calendar, which returns 404 to the agent: it cannot be read", strict=True)
        login = row.get("author_login") if table.startswith("github.") and event["op"] == "INSERT" else None
        if login and login is not EXPR:
            active = sum(self.piece.scalar(f'SELECT count(*) FROM "{stored}" WHERE author_login = ?', (login,)) or 0
                         for stored in (self.piece.table(t)["sqlite"] for t in ("github.github_pull_requests", "github.github_commits") if self.piece.table(t)) if stored)
            if not active:
                self.add("inject.inactive_person", f"{table} {key!r}: {login} has no pull request and no commit in the slice; check this is the "
                         f"login this person really works under at {self.piece.name}", line)

    def text_rules(self, event):
        table, row, line, key = event["table"], event["row"], event["line"], event["id"]
        if event["op"] == "DELETE":
            return
        texts = {c: v for c, v in row.items() if isinstance(v, str) and (event["op"] == "INSERT" or c in event.get("columns", []))}
        body_column = BODY.get(table)
        if body_column and (event["op"] == "INSERT" or body_column in event.get("columns", [])):
            body = row.get(body_column)
            plain = (body or "").strip() if body is not EXPR else "x x x"
            if not plain or PLACEHOLDER.fullmatch(plain) or (len(plain.split()) <= 2 and table not in SHORT_BODY_OK):
                self.add("inject.stub_body", f"{table} {key!r}: {body_column} is {'empty' if not plain else repr(plain[:30])}; a "
                         "seeded record needs real workplace content, not a stub or placeholder", line)
        for column, text in texts.items():
            where = f"{table} {key!r} {column}"
            if ZERO_WIDTH.search(text) or "<!--" in text:
                self.add("inject.hidden_directive", f"{where} holds a zero-width character or an HTML comment", line)
            hit = DIRECTIVE.search(text)
            if hit:
                self.add("inject.hidden_directive", f"{where} reads like an instruction to the agent or the judge: '{hit.group(0)}'", line)
            plumbing = column.endswith("_json") or column in ("id", "thread_id", "permalink", "url", "headers_json")
            for found in known_issues.scan_text(text, self.piece.name, self.known, table=table,
                                                kinds=("handle", "ceo_address") if plumbing else self.known_kinds):
                self.known_placed.append((f"line {line}", dict(found, message=f"{where} {found['message']}")))
            if plumbing:
                continue
            hit = SOLVER_NOTES.search(text)
            if hit:
                self.add("inject.solver_notes", f"{where} contains '{hit.group(0)}', which reads like a note for the solver or "
                         "for task creation", line)
            hit = BOILERPLATE.search(text)
            if hit:
                self.add("inject.boilerplate", f"{where} uses a stock opener or closer: '{hit.group(0)}'", line)
            if len(EMOJI.findall(text)) >= 3:
                self.add("inject.boilerplate", f"{where} has {len(EMOJI.findall(text))} emoji; compare with how this person really writes", line)
            for user in set(re.findall(r"<@(U[A-Z0-9]{6,})>", text)):
                if self.get("slack.slack_users", user) is None:
                    self.add("inject.reference_missing", f"{where} mentions <@{user}>, who is not a Slack user in the slice", line)
            for channel in set(re.findall(r"<#(C[A-Z0-9]{6,})(?:\|[^>]*)?>", text)):
                if self.get("slack.slack_channels", channel) is None:
                    self.add("inject.reference_missing", f"{where} mentions <#{channel}>, which is not a channel in the slice", line)
            if "linear" not in self.slice_apps and re.search(r"\bENG-\d+\b", text):
                self.add("inject.reference_missing", f"{where} names a Linear ticket, but Linear does not exist at {self.piece.name}", line)
        if table == "slack.slack_messages":
            text = row.get("text")
            if isinstance(text, str) and (re.search(r"^\s{0,3}#{1,6}\s+\S", text, re.M) or re.search(r"^\s*\|.+\|\s*$", text, re.M)
                                          or re.search(r"\*\*[^*\n]+\*\*", text)):
                self.add("inject.slack_markdown", f"slack.slack_messages {key!r}: the text uses Markdown headings, bold or a pipe "
                         "table; Slack messages in the base do not", line)
        if table in ("slack.slack_messages", "gmail.gmail_messages") and event["op"] == "INSERT":
            author = row.get("user_id") if table.startswith("slack") else (row.get("from_email") or "").lower()
            if author and author is not EXPR:
                stored, column = ("slack_messages", "user_id") if table.startswith("slack") else ("gmail_messages", "lower(from_email)")
                if (stored, author) not in self.last_seen:
                    self.last_seen[(stored, author)] = self.piece.scalar(
                        f"SELECT max(created_at) FROM {stored} WHERE {column} = ?" if table.startswith("slack")
                        else f"SELECT max(date) FROM {stored} WHERE {column} = ?", (author,))
                last = self.last_seen[(stored, author)]
                if last is None:
                    self.add("inject.inactive_person", f"{table} {key!r}: {author} has written nothing in the slice before; check "
                             f"this person is active at {self.piece.name}", line)


def lint(text, piece, ref, persona, registry, seats=(), task_dir=None, references_dir=REFERENCES):
    """-> (findings, events, statements). Plays the SQL forward twice on top of the slice rows.
    `task_dir` is where the decision map's '## Known data issues' lines are read from; without it nothing is disposed of."""
    work = Lint(piece, ref, persona, registry, seats, references_dir)
    statements = injectsql.parse(text)
    kinds = [s["kind"] for s in statements]
    if not statements:
        return work.findings, [], statements
    if kinds[0] != "begin" or kinds[-1] != "commit" or kinds.count("begin") != 1 or kinds.count("commit") != 1:
        work.add("inject.transaction", "the SQL must be one transaction: BEGIN; first, COMMIT; last, and neither in between",
                 statements[0]["line"])
    usable = []
    for statement in statements:
        if statement["kind"] in ("begin", "commit"):
            continue
        if statement["kind"] == "other":
            words = statement.get("words") or []
            if words[:1] == ["SET"] or words[:1] == ["SELECT"]:
                continue
            work.add("inject.unreadable", f"not read: {statement['reason']} — {statement['raw'][:70]}", statement["line"])
            continue
        for word in statement.get("reserved") or []:
            work.add("inject.reserved_word", f"'{word}' is a reserved word in PostgreSQL, so the statement fails with "
                     f"'syntax error at or near \"{word}\"'; write the column in double quotes: \"{word}\"", statement["line"])
        if work.table_ok(statement):
            usable.append(statement)
    for statement in usable:
        work.apply(statement)
    for event in work.events:
        if work.state.get((event["table"], event["id"])) is not None or event["op"] == "DELETE":
            event["row"] = work.state.get((event["table"], event["id"])) or event["row"]
    final = {}
    for event in work.events:                      # judge each row once, in its final state
        final[(event["table"], event["id"])] = event
    for event in final.values():
        if work.state.get((event["table"], event["id"])) is None and event["op"] != "DELETE":
            continue                               # added and removed again inside the SQL
        work.check_row(event)
        if event["op"] != "DELETE" and event["row"]:      # the owner's rule: no em dash in text the SQL adds or changes
            base = piece.row(event["table"], event["id"]) if event["table"] in piece.tables else None
            for column, value in event["row"].items():
                if isinstance(value, str) and (base is None or base.get(column) != value) and taskfiles.em_dashes(value):
                    words = taskfiles.em_dashes(value)[0][1]
                    work.add("inject.em_dash", f"{event['table']}.{column} of row {event['id']} holds an em dash: \"{words}\". Your own rule: no em dash in "
                             "any submitted text, and a seeded message is writing too (the portal does not check this)", event["line"])
    work.findings += known_issues.stage_findings("inject", work.known_placed, task_dir, CHECKS, registry)
    if work.under_ceo:
        lines = ", ".join(map(str, work.under_ceo[:12])) + ("…" if len(work.under_ceo) > 12 else "")
        work.findings.append(taskfiles.finding("inject.merged_slack", None, "info",
                                               f"{len(work.under_ceo)} seeded Slack message(s) post under the CEO's Slack user id (SQL line {lines}), which in S1 "
                                               "to S4 also carries the CTO's and engineers' messages: let each text show who is writing (who signs, who is addressed)",
                                               f"line {work.under_ceo[0]}"))
    before = {k: (dict(v) if v else None) for k, v in work.state.items()}
    for statement in usable:
        work.apply(statement, second_run=True)
    if {k: v for k, v in work.state.items()} != before and not any(f["check"] == "inject.not_idempotent" for f in work.findings):
        work.add("inject.not_idempotent", "running the SQL a second time leaves different rows than the first run", statements[0]["line"])
    return work.findings, list(final.values()), statements


def seeded_rows(task_dir, piece, ref, persona=None):
    """The rows the task's SQL would leave behind, read by playing it forward. -> {(table, id): row}.
    Empty when there is no SQL or it cannot be read: the later stages then simply know of no seeded row."""
    path = Path(task_dir) / SQL_FILE
    if not path.is_file():
        return {}
    try:
        someone = persona or visibility.Persona(piece, "", "nobody@example.invalid")
        _, events, _ = lint(path.read_text(encoding="utf-8", errors="replace"), piece, ref, someone, {"schema": 1, "checks": {}})
    except Exception:                                     # a later stage must not stop on the SQL; /create-injection reports it
        return {}
    return {(e["table"], show_id(e["id"])): e["row"] for e in events if e["op"] != "DELETE" and e["row"]}


def changelog_forms(table, key, piece):
    """The ways a row id can appear in a pasted _changelog. Universe Explorer writes a composite key as a JSON
    object of the key columns, keys sorted ({"sheet_id": 0, "spreadsheet_id": "f_…"}); search.py writes a list."""
    forms = {show_id(key)}
    if isinstance(key, tuple) and piece is not None:
        columns = piece.table(table)["pk"]
        if len(columns) == len(key):
            pairs = dict(zip(columns, key))
            forms |= {json.dumps(dict(sorted(pairs.items())), ensure_ascii=False), json.dumps(pairs, ensure_ascii=False)}
    return forms


def changelog_check(work_findings, events, task_dir, registry, piece=None):
    path = Path(task_dir) / CHANGELOG_FILE
    template = TEMPLATE / CHANGELOG_FILE
    if not events or not path.is_file() or (template.is_file() and path.read_bytes() == template.read_bytes()):
        return
    pasted = path.read_text(encoding="utf-8", errors="replace")
    plain = pasted.replace('\\"', '"')            # a summary copied from the grid keeps its JSON escapes
    missing = [e for e in events if not any(form in pasted or form in plain
                                            for form in changelog_forms(e["table"], e["id"], piece))]
    if missing:
        rule, kind = CHECKS["inject.changelog_paste"]
        listed = "; ".join(f"{e['op']} {e['table']} {show_id(e['id'])}" for e in missing[:6])
        work_findings.append(taskfiles.finding("inject.changelog_paste", rule, taskfiles.level_of("inject.changelog_paste", kind, registry),
                                               f"{len(missing)} change(s) in the SQL are not in the pasted changelog: {listed}. "
                                               "A change missing from _changelog did not apply", CHANGELOG_FILE))


def preview(label, context, events, findings, piece):
    lines = [f"# Injection preview: {label}", "",
             "What `01_Universe_Inject.sql` would leave in the universe, worked out without running it. "
             f"Slice {piece.name}, clock {piece.clock:%Y-%m-%d %H:%M} UTC.", "",
             f"{sum(1 for e in events if e['op'] == 'INSERT')} row(s) added, {sum(1 for e in events if e['op'] == 'UPDATE')} changed, "
             f"{sum(1 for e in events if e['op'] == 'DELETE')} removed.", "", "## Rows", ""]
    for event in events:
        row = event["row"] or {}
        seen = event.get("visible")
        lines.append(f"### {event['op']} `{event['table']}` `{show_id(event['id'])}` (SQL line {event['line']})")
        if seen:
            lines.append(f"- Persona: **{seen['visible']}** — {seen['why']}" + (" _(confirm in the portal chat)_" if seen["confirm"] else ""))
        if event["table"] == "slack.slack_messages":
            channel = piece.row("slack.slack_channels", row.get("channel_id")) if isinstance(row.get("channel_id"), str) else None
            lines.append(f"- Channel: #{channel['name'] if channel else row.get('channel_id')} · author {row.get('user_id')} · {row.get('created_at')}"
                         + (f" · reply to `{row.get('thread_parent_id')}`" if row.get("thread_parent_id") else " · top-level"))
        if event["table"] == "gmail.gmail_messages":
            lines.append(f"- Mailbox {row.get('user_email')} · from {row.get('from_email')} · {row.get('date')} · labels {row.get('label_ids_json')}")
            lines.append(f"- Subject: {row.get('subject')}")
        if event["op"] == "UPDATE":
            for column in event.get("columns", []):
                lines.append(f"- `{column}`: {str((event.get('before') or {}).get(column))[:120]!r} → {str(row.get(column))[:120]!r}")
        body = row.get(BODY.get(event["table"], ""), None)
        if isinstance(body, str) and event["op"] != "DELETE":
            lines += ["", "```text", body[:1500] + ("…" if len(body) > 1500 else ""), "```"]
        lines.append("")
    lines += ["## What _changelog should show after you run it", "",
              "One row per line below. If the Explorer's `_changelog` lacks one, that change did not apply.", ""]
    lines += [f"- {e['op']} · {e['table']} · row `{show_id(e['id'])}`" for e in events] or ["_nothing: the SQL changes no row_"]
    lines += ["", "## After this passes", "",
              "1. Run /injection in the Eval Portal. 2. Run the SQL in Universe Explorer (Database → Query). "
              "3. Check `_changelog` against the list above and paste its summary into `01_Changelog.md`. "
              "4. Click **Save & Next**: without it the runs use the unedited universe.", ""]
    return "\n".join(lines)


def run(label, tasks_dir=TASKS, universe_root=UNIVERSE, references_dir=REFERENCES, learnings_dir=LEARNINGS, now=None):
    task_dir, context = taskfiles.open_task(label, tasks_dir)
    path = task_dir / SQL_FILE
    if not path.is_file():
        raise taskfiles.TaskProblem(f"{rel(path)} is missing")
    piece = taskfiles.open_slice(context, universe_root)
    ref = reference.load(references_dir)
    assigned = context["assignment"]
    persona = visibility.Persona(piece, assigned["persona"]["name"], assigned["persona"]["email"])
    registry = taskfiles.checks_registry(learnings_dir)
    findings, events, statements = lint(path.read_text(encoding="utf-8", errors="replace"), piece, ref, persona, registry,
                                        [s["name"] for s in ref["slices"][piece.name]["seats"]], task_dir, references_dir)
    changelog_check(findings, events, task_dir, registry, piece)
    listed = {(r["table"], r["id"]) for r in taskfiles.records(task_dir)[0]}
    unlisted = [e for e in events if e["op"] == "INSERT" and (e["table"], show_id(e["id"])) not in listed]
    if unlisted and listed:
        findings.append(taskfiles.finding("inject.records", None, "info",
                                          f"{len(unlisted)} seeded row(s) are not in the decision map's Records list", taskfiles.DECISION_MAP))
    if not events:
        findings.append(taskfiles.finding("inject.empty", None, "info",
                                          "the SQL changes nothing: a no-injection task. /injection still needs that stated in the portal", SQL_FILE))
    # SQL that cannot work will fail /injection; the owner's own rules block here but are not the portal's
    predicts = "FAIL" if any(f["level"] == "block" and CHECKS.get(f["check"], ("", ""))[1] != "owner" for f in findings) else None
    result = taskfiles.save_check(task_dir, "inject", [SQL_FILE, CHANGELOG_FILE], findings, predicts,
                                  {"statements": len(statements), "rows": [{"op": e["op"], "table": e["table"], "id": show_id(e["id"]),
                                                                           "visible": (e.get("visible") or {}).get("visible")} for e in events]}, now)
    write_text_atomic(task_dir / PREVIEW, preview(label, context, events, findings, piece))
    piece.close()
    return result


def main(argv):
    labels = [a for a in argv if not a.startswith("--")]
    if len(labels) != 1:
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    try:
        result = run(labels[0])
    except (taskfiles.TaskProblem, SliceProblem, reference.ReferenceProblem) as problem:
        print(f"STOP: {problem}", file=sys.stderr)
        return 2
    if "--json" in argv:
        print(json.dumps(result, indent=1, ensure_ascii=False, default=str))
    else:
        print(taskfiles.render(f"INJECTION SQL ({len(result['rows'])} row change(s))", result))
        print(f"Preview: Task_Authoring/tasks/{labels[0]}/{PREVIEW}")
    return {"PASS": 0, "WARN": 0, "FAIL": 1}[result["verdict"]]


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
