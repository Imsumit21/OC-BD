#!/usr/bin/env python3
"""Who is this person, according to the slice's own roster?

    python3 -I Task_Authoring/tools/entity.py <label> resolve "<query>" [--json]
    python3 -I Task_Authoring/tools/entity.py <label> collisions [--json]

The roster is the slice itself: slack.slack_users (id, real_name, email), with
gmail.gmail_users (email_address) as an extra email source. There is no roster file. The OC join
ladder is adapted to these tables; the rungs run in order and stop at the first one that matches:

  1 exact_email          the Slack user's email equals the query, case-insensitive and trimmed. A
                         Gmail user whose address equals the query resolves to the Slack user with
                         the same email when one exists; otherwise it is reported as an email-only
                         entity: basis exact_email, user_id None.
  2 exact_name           real_name equals the query, case-insensitive and trimmed.
  3 name_plus_localpart  the query is an email and its localpart (before @) equals the real_name
                         with case, spaces and punctuation folded away (common.key), so
                         david.a.black@example.org matches David A. Black.
  4 unresolved           no rung matched.

Never join on a token number. Ids such as EMPLOYEE_0032, Resource: 1, bare numbers and hex ids are
values, not keys: a query made only of such tokens resolves nothing, and a token localpart is
never compared with a name.

visibility.Persona stays the single identity authority. This tool agrees with it: a seat it
resolves by email is a seat Persona finds by that email, and a seat it resolves by name is a seat
Persona finds by that name (tests/test_entity.py pins the agreement).

collisions lists groups of two or more Slack users sharing an email (ignoring case and surrounding
spaces) or a real_name exactly: two ways to write one person, or a data error to fix before a task
depends on the seat. With no collisions it prints one line, "no collisions".

A candidate line is "basis  user_id  real_name  email"; a missing part prints as "-", and a query
that resolves nothing prints "unresolved  query".

Exit: 0 when the lookup ran, even when it resolved nothing; 2 when refused (no task, no slice).
"""

import argparse
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import taskfiles  # noqa: E402
from common import TASKS, UNIVERSE, key, norm  # noqa: E402
from slicedb import SliceProblem  # noqa: E402

USERS, MAIL_USERS = "slack.slack_users", "gmail.gmail_users"
# A token that is a value, never a key: EMPLOYEE_0032, 42, N123, or a hex id.
RX_VALUE_TOKEN = re.compile(r"^(?:[a-z]{0,16}[_\-.:]?\d+|\d+[a-z]?|[0-9a-f]{8,})$", re.I)


def only_tokens(text):
    """True when every whitespace-separated part is a value token. Such a query is never a join."""
    parts = [p for p in str(text).split() if p]
    return bool(parts) and all(RX_VALUE_TOKEN.match(p) for p in parts)


def candidate(basis, user_id, real_name, email):
    return {"basis": basis, "user_id": user_id, "real_name": real_name or "", "email": (email or "").strip()}


def resolve(piece, query):
    """Candidates for one query, from the first rung that matches; [] when nothing matches.

    Rung order is the ladder in the module docstring. Each candidate is a dict with basis, user_id,
    real_name and email; an email-only Gmail entity has user_id None.
    """
    given = norm(str(query or ""))
    if not given or only_tokens(given):
        return []
    wanted = given.casefold()
    users = piece.rows(USERS)

    found = [candidate("exact_email", r["id"], r["real_name"], r["email"])
             for r in users if (r.get("email") or "").strip().casefold() == wanted]
    if found:
        return sorted(found, key=lambda c: c["user_id"])

    for mail in piece.rows(MAIL_USERS):
        address = (mail.get("email_address") or "").strip()
        if address.casefold() == wanted:
            return [candidate("exact_email", None, mail.get("name"), address)]

    found = [candidate("exact_name", r["id"], r["real_name"], r["email"])
             for r in users if (r.get("real_name") or "").strip().casefold() == wanted]
    if found:
        return sorted(found, key=lambda c: c["user_id"])

    if "@" in given:
        local = given.split("@", 1)[0].strip()
        if local and any(ch.isalpha() for ch in local) and not only_tokens(local):
            low, folded = local.casefold(), key(local)
            found = []
            for row in users:
                name = norm(row.get("real_name") or "")
                if name and (low == name.casefold() or (folded and folded == key(name))):
                    found.append(candidate("name_plus_localpart", row["id"], row["real_name"], row["email"]))
            if found:
                return sorted(found, key=lambda c: c["user_id"])
    return []


def collisions(piece):
    """Slack users sharing an email (case-insensitive) or a real_name (exact). -> groups of 2 or more."""
    groups = []
    users = piece.rows(USERS)
    for kind, column, fold in (("email", "email", str.casefold), ("name", "real_name", str.strip)):
        seen = {}
        for row in users:
            value = (row.get(column) or "").strip()
            if value:
                seen.setdefault(fold(value), []).append((value, row["id"]))
        for bucket in seen.values():
            ids = sorted({user_id for _value, user_id in bucket})
            if len(ids) > 1:
                groups.append({"kind": kind, "value": bucket[0][0], "ids": ids})
    return sorted(groups, key=lambda g: (g["kind"], g["value"].casefold()))


def render(found, query):
    """One line per candidate, or the unresolved line. The CLI format in the contract."""
    if not found:
        return [f"unresolved  {query}"]
    return [f"{c['basis']}  {c['user_id'] or '-'}  {c['real_name'] or '-'}  {c['email'] or '-'}" for c in found]


def render_collisions(found):
    if not found:
        return ["no collisions"]
    return [f"COLLISION  {g['kind']} {g['value']}: {', '.join(g['ids'])}" for g in found]


def run(argv):
    parser = argparse.ArgumentParser(description="Resolve a person against the slice's own roster.")
    parser.add_argument("label")
    parser.add_argument("action", choices=("resolve", "collisions"))
    parser.add_argument("query", nargs="?", default="")
    parser.add_argument("--json", action="store_true", help="print the candidates as JSON")
    parser.add_argument("--tasks-dir", default=str(TASKS), help=argparse.SUPPRESS)
    parser.add_argument("--universe-root", default=str(UNIVERSE), help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    if args.action == "resolve" and not args.query.strip():
        print("resolve needs a query", file=sys.stderr)
        return 2
    try:
        _task_dir, context = taskfiles.open_task(args.label, args.tasks_dir)
        piece = taskfiles.open_slice(context, args.universe_root)
    except (taskfiles.TaskProblem, SliceProblem) as problem:
        print(f"STOP: {problem}", file=sys.stderr)
        return 2
    try:
        if args.action == "resolve":
            found = resolve(piece, args.query)
            print(json.dumps(found, indent=1, ensure_ascii=False) if args.json else
                  "\n".join(render(found, norm(args.query))))
        else:
            found = collisions(piece)
            print(json.dumps(found, indent=1, ensure_ascii=False) if args.json else
                  "\n".join(render_collisions(found)))
    finally:
        piece.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
