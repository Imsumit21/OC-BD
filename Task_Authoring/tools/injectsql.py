"""Read injection SQL: BEGIN / COMMIT, INSERT ... VALUES, UPDATE ... SET ... WHERE, DELETE FROM ... WHERE.

It is a reader for the small, literal SQL that data seeding uses, not a Postgres parser. Whatever it
cannot read is returned as a statement of kind "other" with the reason, never guessed at.

    statements, problems = parse(text)

Statement (dict)
  kind      begin | commit | insert | update | delete | other
  line      line of its first word
  table     "service.table" as written (lower-cased), or None; `qualified` is False when the schema is missing
  insert    columns [names], rows [[value, ...], ...], on_conflict (bool)
  update    set {column: value}, where
  delete    where
  where     {"equals": {column: [values]}, "simple": bool}   simple = only  col = literal  and  col IN (literals), AND-ed
  reason    for "other": why it was not read

Value (dict)   kind: string | number | null | bool | expr     value: the Python value (None for expr)
               raw: the SQL text     cast: the ::type written after it, or None
An `expr` is anything that is not a plain literal: now(), 'a' || 'b', a sub-select.
"""

import re

RX_TOKEN = re.compile(r"""
    (?P<space>\s+)
  | (?P<line_comment>--[^\n]*)
  | (?P<block_comment>/\*.*?\*/)
  | (?P<dollar>\$(?P<tag>[A-Za-z_]*)\$.*?\$(?P=tag)\$)
  | (?P<string>[eE]?'(?:[^']|'')*')
  | (?P<number>[+-]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][+-]?\d+)?)
  | (?P<quoted>"(?:[^"]|"")*")
  | (?P<word>[A-Za-z_][A-Za-z0-9_$]*)
  | (?P<cast>::)
  | (?P<punct>[(),.;=*<>!|+\-/%\[\]:])
""", re.S | re.X)


def tokens(text):
    """-> [(kind, text, line)] without whitespace and comments. An unreadable character becomes ("bad", ch, line)."""
    out, pos, line = [], 0, 1
    while pos < len(text):
        m = RX_TOKEN.match(text, pos)
        if not m:
            out.append(("bad", text[pos], line))
            pos += 1
            continue
        kind = m.lastgroup if m.lastgroup != "tag" else "dollar"
        for name in ("space", "line_comment", "block_comment", "dollar", "string", "number", "quoted", "word", "cast", "punct"):
            if m.group(name) is not None:
                kind = name
                break
        if kind not in ("space", "line_comment", "block_comment"):
            out.append((kind, m.group(0), line))
        line += m.group(0).count("\n")
        pos = m.end()
    return out


def split(text):
    """-> [[token, ...], ...], one list per statement (split on ';' outside strings and brackets)."""
    statements, current, depth = [], [], 0
    for token in tokens(text):
        if token[0] == "punct" and token[1] == "(":
            depth += 1
        elif token[0] == "punct" and token[1] == ")":
            depth = max(0, depth - 1)
        if token[0] == "punct" and token[1] == ";" and depth == 0:
            if current:
                statements.append(current)
            current = []
        else:
            current.append(token)
    if current:
        statements.append(current)
    return statements


def _unquote(text):
    if text[:1] in "eE":
        body = text[2:-1].replace("''", "'")
        return re.sub(r"\\(.)", lambda m: {"n": "\n", "t": "\t", "r": "\r"}.get(m.group(1), m.group(1)), body)
    return text[1:-1].replace("''", "'")


# PostgreSQL's reserved key words (appendix C, "reserved"): unquoted, they cannot name a column.
RESERVED = frozenset("""all analyse analyze and any array as asc asymmetric both case cast check collate column constraint
create current_catalog current_date current_role current_time current_timestamp current_user default deferrable desc
distinct do else end except false fetch for foreign from grant group having in initially intersect into lateral leading
limit localtime localtimestamp not null offset on only or order placing primary references returning select session_user
some symmetric table then to trailing true union unique user using variadic when where window with""".split())


def _unquoted_reserved(tokens):
    """Column-name tokens written without quotes that PostgreSQL reserves."""
    return [t[1].lower() for t in tokens if t[0] == "word" and t[1].lower() in RESERVED]


def _name(token):
    return token[1][1:-1].replace('""', '"') if token[0] == "quoted" else token[1].lower()


def _value(parts):
    """Tokens of one value -> Value."""
    raw = " ".join(t[1] for t in parts)
    cast = None
    if len(parts) >= 3 and parts[-2][0] == "cast":
        cast = parts[-1][1].lower()
        parts = parts[:-2]
    elif len(parts) >= 4 and parts[1][0] == "cast":            # 'x'::timestamp with time zone
        cast = " ".join(t[1].lower() for t in parts[2:])
        parts = parts[:1]
    if len(parts) == 1:
        kind, text, _ = parts[0]
        if kind == "string":
            return {"kind": "string", "value": _unquote(text), "raw": raw, "cast": cast}
        if kind == "dollar":
            return {"kind": "string", "value": re.sub(r"^\$[A-Za-z_]*\$|\$[A-Za-z_]*\$$", "", text), "raw": raw, "cast": cast}
        if kind == "number":
            number = float(text)
            return {"kind": "number", "value": int(number) if re.fullmatch(r"[+-]?\d+", text) else number, "raw": raw, "cast": cast}
        if kind == "word" and text.upper() == "NULL":
            return {"kind": "null", "value": None, "raw": raw, "cast": cast}
        if kind == "word" and text.upper() in ("TRUE", "FALSE"):
            return {"kind": "bool", "value": text.upper() == "TRUE", "raw": raw, "cast": cast}
    return {"kind": "expr", "value": None, "raw": raw, "cast": cast}


def _split_commas(parts):
    """Split a token list on top-level commas."""
    out, current, depth = [], [], 0
    for token in parts:
        if token[0] == "punct" and token[1] in "([":
            depth += 1
        elif token[0] == "punct" and token[1] in ")]":
            depth -= 1
        if token[0] == "punct" and token[1] == "," and depth == 0:
            out.append(current)
            current = []
        else:
            current.append(token)
    out.append(current)
    return out


def _group(parts, start):
    """The tokens inside the bracket that opens at parts[start]. -> (inner tokens, index after the closing bracket)"""
    depth = 0
    for i in range(start, len(parts)):
        if parts[i][0] == "punct" and parts[i][1] == "(":
            depth += 1
        elif parts[i][0] == "punct" and parts[i][1] == ")":
            depth -= 1
            if depth == 0:
                return parts[start + 1:i], i + 1
    return None, len(parts)


def _table(parts, i):
    """A table name at parts[i]: schema.table or table. -> (name, qualified, next index)"""
    if i >= len(parts) or parts[i][0] not in ("word", "quoted"):
        return None, False, i
    first = _name(parts[i])
    if i + 2 < len(parts) and parts[i + 1][1] == "." and parts[i + 2][0] in ("word", "quoted"):
        return f"{first}.{_name(parts[i + 2])}", True, i + 3
    return first, False, i + 1


def _where(parts):
    equals, simple = {}, True
    if not parts:
        return {"equals": {}, "simple": False}
    clauses, current, depth = [], [], 0
    for token in parts:
        if token[0] == "punct" and token[1] == "(":
            depth += 1
        elif token[0] == "punct" and token[1] == ")":
            depth -= 1
        if token[0] == "word" and token[1].upper() == "AND" and depth == 0:
            clauses.append(current)
            current = []
        else:
            current.append(token)
    clauses.append(current)
    for clause in clauses:
        if len(clause) >= 3 and clause[0][0] in ("word", "quoted") and clause[1][1] == "=":
            value = _value(clause[2:])
            if value["kind"] in ("string", "number", "bool"):
                equals.setdefault(_name(clause[0]), []).append(value["value"])
                continue
        if (len(clause) >= 4 and clause[0][0] in ("word", "quoted") and clause[1][0] == "word"
                and clause[1][1].upper() == "IN" and clause[2][1] == "("):
            inner, after = _group(clause, 2)
            values = [_value(v) for v in _split_commas(inner or [])]
            if inner is not None and after == len(clause) and all(v["kind"] in ("string", "number") for v in values):
                equals.setdefault(_name(clause[0]), []).extend(v["value"] for v in values)
                continue
        simple = False
    return {"equals": equals, "simple": simple}


def _statement(parts):
    first = parts[0][1].upper() if parts[0][0] == "word" else ""
    out = {"kind": "other", "line": parts[0][2], "table": None, "qualified": False, "raw": " ".join(t[1] for t in parts)[:300]}
    words = [t[1].upper() for t in parts if t[0] == "word"]
    if any(t[0] == "bad" for t in parts):
        return {**out, "reason": "it contains a character that is not SQL: " + next(t[1] for t in parts if t[0] == "bad")}
    if first in ("BEGIN", "START") and len(parts) <= 3:
        return {**out, "kind": "begin"}
    if first in ("COMMIT", "END") and len(parts) <= 2:
        return {**out, "kind": "commit"}
    if first == "INSERT" and len(parts) > 2 and parts[1][1].upper() == "INTO":
        table, qualified, i = _table(parts, 2)
        out.update(table=table, qualified=qualified)
        if i >= len(parts) or parts[i][1] != "(":
            return {**out, "reason": "INSERT without a column list; name the columns"}
        inner, i = _group(parts, i)
        if inner is None:
            return {**out, "reason": "the column list is not closed"}
        columns = [_name(c[0]) for c in _split_commas(inner) if c]
        out["reserved"] = _unquoted_reserved([c[0] for c in _split_commas(inner) if c])
        if i >= len(parts) or parts[i][1].upper() != "VALUES":
            return {**out, "reason": "INSERT without VALUES (INSERT ... SELECT is not read; write the rows out)"}
        i += 1
        rows = []
        while i < len(parts) and parts[i][1] == "(":
            inner, i = _group(parts, i)
            if inner is None:
                return {**out, "reason": "a VALUES row is not closed"}
            rows.append([_value(v) for v in _split_commas(inner)])
            if i < len(parts) and parts[i][1] == ",":
                i += 1
        tail = [t[1].upper() for t in parts[i:] if t[0] == "word"]
        return {**out, "kind": "insert", "columns": columns, "rows": rows, "on_conflict": "CONFLICT" in tail,
                "tail": " ".join(t[1] for t in parts[i:])}
    if first == "UPDATE":
        table, qualified, i = _table(parts, 1)
        out.update(table=table, qualified=qualified)
        if i >= len(parts) or parts[i][1].upper() != "SET":
            return {**out, "reason": "UPDATE without SET"}
        end = next((j for j in range(i, len(parts)) if parts[j][0] == "word" and parts[j][1].upper() == "WHERE"), len(parts))
        assignments = {}
        out["reserved"] = _unquoted_reserved([item[0] for item in _split_commas(parts[i + 1:end]) if item])
        for item in _split_commas(parts[i + 1:end]):
            if len(item) < 3 or item[1][1] != "=":
                return {**out, "reason": "a SET item is not 'column = value'"}
            assignments[_name(item[0])] = _value(item[2:])
        return {**out, "kind": "update", "set": assignments, "where": _where(parts[end + 1:]), "has_where": end < len(parts)}
    if first == "DELETE" and len(parts) > 2 and parts[1][1].upper() == "FROM":
        table, qualified, i = _table(parts, 2)
        out.update(table=table, qualified=qualified)
        has_where = i < len(parts) and parts[i][1].upper() == "WHERE"
        return {**out, "kind": "delete", "where": _where(parts[i + 1:] if has_where else []), "has_where": has_where}
    reason = ("it changes the structure of the database" if first in ("CREATE", "ALTER", "DROP", "TRUNCATE", "GRANT", "REVOKE")
              else f"{first or parts[0][1]} statements are not read")
    return {**out, "reason": reason, "structure": first in ("CREATE", "ALTER", "DROP", "TRUNCATE", "GRANT", "REVOKE"),
            "words": words[:6]}


def parse(text):
    """-> [Statement]. Never raises on content."""
    return [_statement(parts) for parts in split(text.replace("\r\n", "\n")) if parts]
