#!/usr/bin/env python3
"""Read a task's 00_Assignment.md and check it against the reference material.

    python3 -I Task_Authoring/tools/assignment.py <path to 00_Assignment.md> [--json]

The layout it is built for is the task builder's "task assigned inputs" block, as pasted by the
user on 2026-12-08 (tests/fixtures/assignment_s1_builder_layout_PASTED.md):

    🕒 Time Slice: S1 · 2021-04-18 01:55 UTC (py9-s1)
    <the slice's one-line description>
    📖 Storyline: S1-38 — <title>
    👤 Assigned Persona (auto-set): <name> — <role>
    Email: <address> (auto-wired …)
    🎯 Competency & Task Skill: <competency> · <task type>
    ⏱️ Horizon: medium
    <legend of the three horizons>
    🪤 Planted Failure Mode: <category> — <sub-type>
    Task Characteristic: <characteristic>
    🧩 Required Apps: Gmail, Slack

It also accepts "- Label (keys): value" lines, bare "key: value" lines (time_slice: S1), two-column
Markdown table rows and a JSON object. Anything it cannot place is returned in `unparsed`; nothing
is dropped. The attempt id is not part of the builder's block: add a line "Platform attempt ID: <id>".

The slice is read, never inferred. A clock or a universe id without an explicit S1–S5 is an error.

Allowed values come from tools/reference.py, which reads them from references/ on every run.
Each finding names the rule in learnings/rule_register.json that it applies (CHECKS below).
"""

import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import reference  # noqa: E402
from common import TEMPLATE, UNIVERSE, key, norm, rel  # noqa: E402

# check code -> the register rule it implements (the register's `mechanised` field points back here)
CHECKS = {
    "assignment.slice": "assignment.slice_single",
    "assignment.clock": "assignment.clock_and_universe",
    "assignment.universe_id": "assignment.clock_and_universe",
    "assignment.persona_seat": "assignment.persona_is_seat",
    "assignment.apps_at_slice": "assignment.apps_exist_at_slice",
    "assignment.apps_unused": "universe.retired_services",
    "assignment.failure_mode": "assignment.failure_mode_one_of_9",
    "assignment.horizon": "assignment.horizon_valid",
    "assignment.task_type": "assignment.task_type_valid",
    "assignment.competency": "assignment.competency_valid",
    "assignment.characteristic": "assignment.characteristic_valid",
    "assignment.single_valued": "assignment.single_vs_stackable",
    "assignment.axis_missing": "assignment.all_axes_fixed",
    "assignment.account_coverage": "universe.account_coverage",
    "assignment.single_service": "design.cross_service",
    "assignment.acl_with_errors": "design.acl_and_errors_do_not_mix",
}

RAW_KEYS = {
    "time_slice": "slice", "current_datetime_utc": "clock", "universe_id": "universe_id",
    "storyline_id": "storyline_id", "storyline_title": "storyline_title",
    "persona_name": "persona_name", "persona_role": "persona_role", "persona_email": "persona_email",
    "competency": "competency", "task_type": "task_type", "task_skill": "task_type", "horizon": "horizon",
    "task_characteristic": "task_characteristic", "failure_mode_category": "failure_mode_category",
    "failure_mode_subtype": "failure_mode_subtype", "planted_failure_mode": "failure_mode",
    "planted_failure_modes": "failure_mode", "tool_call_distribution": "required_apps",
    "required_apps": "required_apps", "attempt_id": "attempt_id", "platform_attempt_id": "attempt_id",
}
AXES = ("slice", "clock", "storyline", "persona_name", "persona_role", "persona_email", "competency",
        "task_type", "horizon", "task_characteristic", "failure_mode", "required_apps")
RX_EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
RX_SLICE = re.compile(r"(?<![\w-])S([1-5])(?![\w-])", re.I)
RX_UNIVERSE = re.compile(r"(?<![\w-])py9(?:-s[1-5])?(?![\w-])", re.I)
RX_ISO = re.compile(r"(\d{4})-(\d\d)-(\d\d)(?:[T ]+(\d{1,2}):(\d\d)(?::(\d\d)(?:\.\d+)?)?)?"
                    r"\s*(Z\b|UTC\b|GMT\b|[+-]\d\d(?::?\d\d)?(?!\d))?", re.I)
RX_LONG = re.compile(r"\b([A-Z][a-z]+)\.? (\d{1,2})(?:st|nd|rd|th)?,? (\d{4})"
                     r"(?:,? (?:at )?(\d{1,2}):(\d\d)(?::(\d\d))?)?\s*(Z\b|UTC\b|GMT\b)?")
SEPARATOR = r"\s*(?:—|–|->|\|| - )\s*"


# ---------------------------------------------------------------------------------------- reading

def _classify(label):
    raw = label.strip().casefold().replace(" ", "_")
    if raw in RAW_KEYS:                   # a bare key such as persona_role; "Persona & Role" is not one
        return RAW_KEYS[raw]
    words = " " + re.sub(r"[^a-z0-9]+", " ", re.sub(r"\([^)]*\)", " ", label).casefold()).strip() + " "
    has = lambda *terms: any(f" {t} " in words for t in terms)  # noqa: E731
    if has("attempt"):
        return "attempt_id"
    if has("persona") and re.search(r"&|\band\b|,|/", re.sub(r"\([^)]*\)", " ", label), re.I):
        return "persona"                  # "Persona & Role": one line carrying name, role and email
    if has("email"):
        return "persona_email"
    if words.strip() in ("role", "persona role"):
        return "persona_role"
    if words.strip() in ("name", "persona name"):
        return "persona_name"
    if has("persona"):
        return "persona"
    if has("storyline"):
        return "storyline_id" if words.rstrip().endswith(" id") else "storyline_title" if has("title") else "storyline"
    if has("failure mode", "failure modes"):
        return "failure_mode_category" if has("category") else "failure_mode_subtype" if has("subtype") else "failure_mode"
    if has("characteristic", "characteristics"):
        return "task_characteristic"
    if has("competency") and has("task type", "task types", "task skill", "task skills"):
        return "competency_task"          # "Competency & Task Skill: Leadership · Analysis and synthesis"
    if has("competency"):
        return "competency"
    if has("task type", "task types", "task skill"):
        return "task_type"
    if has("horizon"):
        return "horizon"
    if has("apps", "tool call distribution"):
        return "required_apps"
    if has("slice"):
        return "slice_line"
    if has("universe"):
        return "universe_id"
    if has("datetime", "utc date", "clock", "date"):
        return "clock"
    return None


def _split_label(line):
    depth = 0
    for i, ch in enumerate(line):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif ch == ":" and depth == 0:
            return line[:i].strip(), line[i + 1:].strip()
    return None


def _flatten(value, prefix=""):
    for name, item in value.items():
        label = f"{prefix}_{name}" if prefix else str(name)
        if isinstance(item, dict) and _classify(label) is None:
            yield from _flatten(item, label)
        elif isinstance(item, dict):
            yield label, "; ".join(str(k) for k in item)
        elif isinstance(item, (list, tuple)):
            yield label, "; ".join(str(i) for i in item)
        elif item is not None:
            yield label, str(item)


def parse(text, template_text=None):
    """-> {"entries": [(field, value, line number)], "unparsed": [(line number, text)]}"""
    entries, unparsed = [], []
    block = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
    candidate = block.group(1) if block else text.strip()
    if candidate.startswith("{"):
        try:
            data = json.loads(candidate)
        except ValueError:
            data = None
        if isinstance(data, dict):
            for label, value in _flatten(data):
                field = _classify(label)
                if not field:
                    unparsed.append((0, f"{label}: {value}"))
                elif value.strip():
                    entries.append((field, value.strip(), 0))
            return {"entries": entries, "unparsed": unparsed}
    boilerplate = {norm(line) for line in (template_text or "").splitlines()}
    for number, original in enumerate(text.splitlines(), 1):
        line = original.strip()
        if not line or line.startswith(("#", ">", "```", "<!--")) or norm(line) in boilerplate:
            continue
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                continue
            pair = (cells[0], cells[1]) if len(cells) == 2 else None
        else:
            line = re.sub(r"^(?:[-*•]|\d+[.)])\s+", "", line)
            pair = _split_label(line.replace("**", "").replace("`", ""))
        field = _classify(pair[0]) if pair else None
        if not field:
            unparsed.append((number, original.strip()))
        elif pair[1]:
            entries.append((field, pair[1].replace("**", "").replace("`", "").strip(), number))
    return {"entries": entries, "unparsed": unparsed}


def _items(value, also=""):
    parts = re.split(r"[;,|·\n]|\s\+\s" + also, value.strip().strip("[]{}"))
    out = []
    for part in parts:
        part = re.sub(r"\s*[:=]\s*[\d.]+\s*%?\s*$", "", part.strip().strip("\"'")).strip()
        part = re.sub(r"\s*\(\s*[\d.]+\s*%?\s*\)\s*$", "", part)
        if part and part not in out:
            out.append(part)
    return out


def _clock(value):
    """Every date or date-time in the text -> {"raw", "date", "utc" (to the minute, or None), "seconds", "tz"}."""
    found = []
    for m in RX_ISO.finditer(value):
        found.append((m.start(), m.group(0).strip(), int(m.group(1)), int(m.group(2)), int(m.group(3)),
                      m.group(4), m.group(5), m.group(6), m.group(7)))
    for m in RX_LONG.finditer(value):
        month = reference.MONTHS.get(m.group(1)) or next(
            (n for name, n in reference.MONTHS.items() if name.startswith(m.group(1)) and len(m.group(1)) >= 3), None)
        if month:
            found.append((m.start(), m.group(0).strip(), int(m.group(3)), month, int(m.group(2)),
                          m.group(4), m.group(5), m.group(6), m.group(7)))
    out = []
    for _, raw, year, month, day, hour, minute, second, tz in sorted(found):
        try:
            if hour is None:
                datetime(year, month, day)
                out.append({"raw": raw, "date": f"{year:04d}-{month:02d}-{day:02d}", "utc": None,
                            "seconds": None, "tz": None})
                continue
            moment = datetime(year, month, day, int(hour), int(minute), tzinfo=timezone.utc)
        except ValueError:
            continue
        offset = re.fullmatch(r"([+-])(\d\d):?(\d\d)?", tz or "")
        if offset:
            delta = timedelta(hours=int(offset.group(2)), minutes=int(offset.group(3) or 0))
            moment = moment - delta if offset.group(1) == "+" else moment + delta
        out.append({"raw": raw, "date": moment.strftime("%Y-%m-%d"), "utc": moment.strftime("%Y-%m-%dT%H:%M:00Z"),
                    "seconds": second, "tz": tz})
    return out


def _persona(value):
    email = RX_EMAIL.search(value)
    rest = (value[:email.start()] + " " + value[email.end():]) if email else value
    rest = re.sub(r"[<>]", " ", rest).strip(" ,;|·—–-")
    parts = re.split(r"\s*(?:[|·;,]| — | – | - )\s*", rest, maxsplit=1)
    name, role = parts[0].strip(), (parts[1].strip(" ,;|·—–-") if len(parts) > 1 else "")
    paren = re.fullmatch(r"(.+?)\s*\((.+?)\)?", name)
    if not role and paren:
        name, role = paren.group(1).strip(), paren.group(2).strip()
    return name, role, email.group(0) if email else ""


def collect(parsed):
    """Expand the lines that carry several values. -> {field: [(value, line number), ...]}"""
    got = {}

    def add(field, value, line):
        value = value.strip() if isinstance(value, str) else value
        if value and (value, line) not in got.setdefault(field, []):
            got[field].append((value, line))

    for field, value, line in parsed["entries"]:
        if field == "slice_line":
            for m in RX_SLICE.finditer(value):
                add("slice", m.group(0).upper(), line)
            for stamp in _clock(value):
                add("clock", stamp["raw"], line)
            for m in RX_UNIVERSE.finditer(value):
                add("universe_id", m.group(0).lower(), line)
            add("slice_line", value, line)
        elif field == "slice":
            tokens = [m.group(0).upper() for m in RX_SLICE.finditer(value)]
            for token in tokens or [value]:
                add("slice", token, line)
        elif field == "persona_email":
            address = RX_EMAIL.search(value)          # "david@… (auto-wired into agent runs …)"
            add(field, address.group(0) if address else value, line)
        elif field == "persona":
            name, role, email = _persona(value)
            add("persona_name", name, line), add("persona_role", role, line), add("persona_email", email, line)
        elif field == "storyline":
            parts = re.split(SEPARATOR + r"|\s*:\s+", value, maxsplit=1)
            if len(parts) == 2:
                add("storyline_id", parts[0], line), add("storyline_title", parts[1], line)
            else:
                add("storyline_title", value, line)
            add("storyline", value, line)
        elif field in ("storyline_id", "storyline_title"):
            add(field, value, line), add("storyline", value, line)
        elif field == "failure_mode":
            for entry in re.split(r"[;\n]|\s\+\s|,", value):
                add("failure_mode", entry, line)
        else:
            add(field, value, line)
    categories = [v for v, _ in got.pop("failure_mode_category", [])]
    for i, (subtype, line) in enumerate(got.pop("failure_mode_subtype", [])):
        subs, cats = _items(subtype), _items(categories[i]) if i < len(categories) else []
        for j, sub in enumerate(subs):
            add("failure_mode", (cats[j] + " — " if j < len(cats) else "") + sub, line)
    return got


# ------------------------------------------------------------------------------------- validating

def _finding(level, check, field, message):
    return {"level": level, "check": check, "rule": CHECKS.get(check), "field": field, "message": message}


def _one(got, field, findings, what):
    """The single value of a single-valued field, or None with a finding when it is missing or repeated."""
    values = []
    for value, _ in got.get(field, []):
        if key(value) not in [key(v) for v in values]:
            values.append(value)
    if len(values) > 1:
        findings.append(_finding("error", "assignment.single_valued", field,
                                 f"{what} is given more than once with different values: {', '.join(values)}. "
                                 "It is single-valued; fix 00_Assignment.md so it says one."))
        return None
    return values[0] if values else None


def _choices(got, field, allowed, check, what, findings, also=""):
    chosen = []
    for value, _ in got.get(field, []):
        for item in _items(value, also):
            hit = next((a for a in allowed if key(a) == key(item)), None)
            if hit is None:
                findings.append(_finding("error", check, field,
                                         f"{what} '{item}' is not an allowed value. Allowed: {', '.join(allowed)}."))
            elif hit not in chosen:
                chosen.append(hit)
    return chosen


def _slice_data(name, ref, universe_root, findings):
    folder = Path(universe_root) / f"py9-s{name[1]}"
    info = {"folder": rel(folder), "downloaded": False, "search_db": None, "cutoff": None, "universe": None}
    meta, database = folder / "slice.json", folder / "search.sqlite"
    if meta.is_file():
        try:
            recorded = json.loads(meta.read_text(encoding="utf-8"))
        except ValueError:
            recorded = {}
        info["cutoff"], info["universe"] = recorded.get("cutoff"), recorded.get("universe")
        stamps = _clock(str(info["cutoff"] or ""))
        if not stamps or stamps[0]["utc"] != ref["slices"][name]["clock_utc"]:
            findings.append(_finding("error", "slice_data.cutoff", "slice",
                                     f"{rel(meta)} records cutoff {info['cutoff']!r}, but the reference clock for "
                                     f"{name} is {ref['slices'][name]['clock_utc']}. Do not use this download."))
        if info["universe"] and info["universe"] != ref["slices"][name]["universe_id"]:
            findings.append(_finding("error", "slice_data.universe", "slice",
                                     f"{rel(meta)} is universe {info['universe']!r}, but {name} is "
                                     f"{ref['slices'][name]['universe_id']!r}."))
    if meta.is_file() and database.is_file():
        info["downloaded"], info["search_db"] = True, rel(database)
    else:
        findings.append(_finding("error", "slice_data.not_downloaded", "slice",
                                 f"{name} has not been downloaded: {rel(database)} is missing. Stop here; collect the "
                                 "slice with universe_export/tools/grab.py before any research. Only its own data "
                                 "may be used."))
    return info


def validate(got, ref, universe_root=UNIVERSE):
    """-> (assignment, findings, slice_data). `assignment` holds the values as checked; None where unusable."""
    findings = []
    out = {"slice": None, "clock_utc": None, "universe_id": None, "storyline": None, "persona": None,
           "competency": [], "task_type": [], "horizon": None, "horizon_hours": None, "task_characteristic": [],
           "failure_modes": [], "required_apps": [], "attempt_id": None}
    # one line carrying both axes: each item is placed by which list it belongs to
    for value, line in got.get("competency_task", []):
        for item in _items(value):
            if any(key(item) == key(c) for c in ref["competencies"]):
                got.setdefault("competency", []).append((item, line))
            elif any(key(item) == key(t) for t in ref["task_types"]):
                got.setdefault("task_type", []).append((item, line))
            else:
                findings.append(_finding("error", "assignment.competency", "competency_task",
                                         f"'{item}' on the competency and task skill line is neither. Competencies: "
                                         f"{', '.join(ref['competencies'])}. Task types: {', '.join(ref['task_types'])}."))
    for axis in AXES:
        if not got.get(axis):
            label = axis.replace("_", " ")
            extra = (" The slice is never inferred from the clock or the universe id; ask for it."
                     if axis == "slice" else "")
            findings.append(_finding("error", "assignment.slice" if axis == "slice" else "assignment.axis_missing",
                                     axis, f"{label} is missing from the assignment.{extra}"))

    # slice, clock, universe
    name = _one(got, "slice", findings, "The time slice")
    if name and name not in ref["slices"]:
        findings.append(_finding("error", "assignment.slice", "slice",
                                 f"'{name}' is not a time slice. Allowed: {', '.join(ref['slices'])}."))
        name = None
    out["slice"] = name
    info = None
    if name:
        expected = ref["slices"][name]
        # the same moment written two ways ("2021-04-18 01:55 UTC", "2021-04-18T01:55:00Z") is one value
        moments = {}
        for value, _ in got.get("clock", []):
            first = (_clock(value) or [{}])[0]
            moments.setdefault(first.get("utc") or first.get("date") or key(value), value)
        raw_clock = next(iter(moments.values()), None)
        if len(moments) > 1:
            findings.append(_finding("error", "assignment.single_valued", "clock",
                                     "current_datetime_utc is given more than once with different values: "
                                     f"{', '.join(moments.values())}."))
            raw_clock = None
        stamps = _clock(raw_clock) if raw_clock else []
        if raw_clock and not stamps:
            findings.append(_finding("error", "assignment.clock", "clock",
                                     f"cannot read a date and time from '{raw_clock}'. {name} is {expected['clock_utc']}."))
        elif stamps:
            stamp = stamps[0]
            if stamp["utc"] is None and stamp["date"] == expected["clock_utc"][:10]:
                out["clock_utc"] = expected["clock_utc"]
                findings.append(_finding("warn", "assignment.clock", "clock",
                                         f"'{raw_clock}' has no time of day; the date matches {name}. The slice clock "
                                         f"is {expected['clock_utc']}."))
            elif stamp["utc"] == expected["clock_utc"]:
                out["clock_utc"] = expected["clock_utc"]
                if stamp["tz"] is None:
                    findings.append(_finding("info", "assignment.clock", "clock",
                                             f"'{raw_clock}' states no time zone; read as UTC."))
                if stamp["seconds"] not in (None, "00"):
                    findings.append(_finding("info", "assignment.clock", "clock",
                                             f"'{raw_clock}' carries seconds; the references give the clock to the minute."))
            else:
                findings.append(_finding("error", "assignment.clock", "clock",
                                         f"current_datetime_utc '{raw_clock}' is not the {name} clock "
                                         f"{expected['clock_utc']} ({expected['weekday']})."))
        raw_universe = _one(got, "universe_id", findings, "universe_id")
        if raw_universe is None:
            findings.append(_finding("warn", "assignment.universe_id", "universe_id",
                                     f"universe_id is not in the assignment; {name} uses '{expected['universe_id']}'."))
        else:
            token = RX_UNIVERSE.search(raw_universe)
            given = token.group(0).lower() if token else raw_universe
            if given == expected["universe_id"]:
                out["universe_id"] = given
            elif given == f"py9-s{name[1]}":
                out["universe_id"] = expected["universe_id"]
                findings.append(_finding("warn", "assignment.universe_id", "universe_id",
                                         f"universe_id '{given}': the guidelines name the {name} universe "
                                         f"'{expected['universe_id']}'. See the conflict 'universe-id-s5' in the rule register."))
            else:
                findings.append(_finding("error", "assignment.universe_id", "universe_id",
                                         f"universe_id '{raw_universe}' does not belong to {name}, which is "
                                         f"'{expected['universe_id']}'."))
        info = _slice_data(name, ref, universe_root, findings)

    # storyline: recorded, not checked (the references hold no storyline catalogue for S1–S4)
    if got.get("storyline"):
        out["storyline"] = {"id": _one(got, "storyline_id", findings, "storyline_id"),
                            "title": _one(got, "storyline_title", findings, "storyline_title")}
        findings.append(_finding("info", "assignment.storyline", "storyline",
                                 "the storyline is recorded but not checked: the references hold no storyline "
                                 "catalogue to check it against."))
        prefix = re.match(r"(S[1-5])-", out["storyline"]["id"] or "", re.I)
        if prefix and name and prefix.group(1).upper() != name:
            findings.append(_finding("warn", "assignment.storyline", "storyline",
                                     f"storyline id '{out['storyline']['id']}' begins with {prefix.group(1).upper()}, "
                                     f"but the slice is {name}. Check that both lines come from the same assignment."))

    # persona
    person, role, email = (_one(got, f, findings, f) for f in ("persona_name", "persona_role", "persona_email"))
    out["persona"] = {"name": person, "role": role, "email": email, "seat": None} if (person or email) else None
    if name and person:
        seats = ref["slices"][name]["seats"]
        seat = next((s for s in seats if key(s["name"]) == key(person)), None)
        if seat is None:
            ends = lambda n: (key(n.split()[0]), key(n.split()[-1]))  # noqa: E731
            near = [s for s in seats if ends(s["name"]) == ends(person) or key(s["name"]) in key(person)]
            if len(near) == 1:
                seat = near[0]
                findings.append(_finding("warn", "assignment.persona_seat", "persona_name",
                                         f"persona '{person}' is read as the {name} seat '{seat['name']}'; the "
                                         "spelling differs."))
        if seat is None:
            elsewhere = [s for s, d in ref["slices"].items() if any(key(x["name"]) == key(person) for x in d["seats"])]
            aside = (f" {person} is a seat at {', '.join(elsewhere)}." if elsewhere else
                     f" {person} appears in the records around {name} but is not a seat."
                     if any(key(o) == key(person) for o in ref["slices"][name]["others_in_records"]) else "")
            findings.append(_finding("error", "assignment.persona_seat", "persona_name",
                                     f"persona '{person}' is not a seat at {name}.{aside} Seats at {name}: "
                                     f"{', '.join(s['name'] for s in seats)}."))
        else:
            out["persona"]["seat"] = seat
            out["persona"]["name"] = seat["name"]
            if email and email.casefold() != seat["email"].casefold():
                other = [s for s, d in ref["slices"].items()
                         if any(x["email"].casefold() == email.casefold() and key(x["name"]) == key(seat["name"])
                                for x in d["seats"])]
                aside = f" That address is the one used at {', '.join(other)}." if other else ""
                findings.append(_finding("error", "assignment.persona_seat", "persona_email",
                                         f"persona_email '{email}' is not the address {seat['name']} acts through at "
                                         f"{name}, which is '{seat['email']}'.{aside}"))
            if role and key(role) != key(seat["role"]):
                findings.append(_finding("warn", "assignment.persona_seat", "persona_role",
                                         f"persona_role '{role}' differs from the seat's role at {name}, "
                                         f"'{seat['role']}'. Use the assignment's wording; check it is the same seat."))

    # the stackable axes and the horizon
    out["competency"] = _choices(got, "competency", ref["competencies"], "assignment.competency", "competency", findings)
    out["task_type"] = _choices(got, "task_type", ref["task_types"], "assignment.task_type", "task type", findings)
    out["task_characteristic"] = _choices(got, "task_characteristic", ref["task_characteristics"],
                                          "assignment.characteristic", "task characteristic", findings)
    horizons = []
    for value, _ in got.get("horizon", []):
        for item in _items(value, also=r"|/"):
            item = re.sub(r"\s*\(.*$", "", item)
            hit = next((h for h in ref["horizons"] if key(h) == key(item)), None)
            if hit is None:
                findings.append(_finding("error", "assignment.horizon", "horizon",
                                         f"horizon '{item}' is not an allowed value. Allowed: {', '.join(ref['horizons'])}."))
            elif hit not in horizons:
                horizons.append(hit)
    if len(horizons) > 1:
        findings.append(_finding("error", "assignment.single_valued", "horizon",
                                 f"more than one horizon is given ({', '.join(horizons)}); a task has exactly one."))
    elif horizons:
        out["horizon"], out["horizon_hours"] = horizons[0], ref["horizons"][horizons[0]]

    # failure modes
    subtypes = {key(m["subtype"]): m for m in ref["failure_modes"]}
    categories = {key(m["category"]): m["category"] for m in ref["failure_modes"]}
    for value, _ in got.get("failure_mode", []):
        parts = [p.strip(" ()") for p in re.split(SEPARATOR + r"|\s*[:(]\s*", value) if p.strip(" ()")]
        mode = next((subtypes[key(p)] for p in parts if key(p) in subtypes), None)
        if mode is None:
            findings.append(_finding("error", "assignment.failure_mode", "failure_mode",
                                     f"failure mode '{value}' names none of the {len(subtypes)} sub-types. Allowed: "
                                     + "; ".join(f"{m['category']} — {m['subtype']}" for m in ref["failure_modes"]) + "."))
            continue
        stated = next((categories[key(p)] for p in parts if key(p) in categories and key(p) != key(mode["subtype"])), None)
        loose = [p for p in parts if key(p) != key(mode["subtype"]) and key(p) not in categories]
        if (stated and stated != mode["category"]) or loose:
            findings.append(_finding("warn", "assignment.failure_mode", "failure_mode",
                                     f"'{value}': guideline 04 puts the sub-type '{mode['subtype']}' under the category "
                                     f"'{mode['category']}', but the assignment gives '{stated or loose[0]}'."))
        entry = {"category": mode["category"], "subtype": mode["subtype"]}
        if entry not in out["failure_modes"]:
            out["failure_modes"].append(entry)

    # required apps
    aliases, unused = reference.app_aliases(ref), reference.unused_aliases(ref)
    named = 0
    for value, _ in got.get("required_apps", []):
        for item in _items(value, also=r"|/"):
            named += 1
            app = aliases.get(key(item))
            if app is None and key(item) in unused:
                findings.append(_finding("error", "assignment.apps_unused", "required_apps",
                                         f"required app '{item}' ({unused[key(item)]}) is not used in PY-9."))
            elif app is None:
                findings.append(_finding("error", "assignment.apps_at_slice", "required_apps",
                                         f"required app '{item}' is not one of the PY-9 services: "
                                         f"{', '.join(a['name'] for a in ref['apps'].values())}."))
            elif name and name not in ref["apps"][app]["slices"]:
                where = ref["apps"][app]["slices"]
                findings.append(_finding("error", "assignment.apps_at_slice", "required_apps",
                                         f"required app {ref['apps'][app]['name']} does not exist at {name}; it exists "
                                         f"in {where[0]}–{where[-1]} only."))
            elif app not in out["required_apps"]:
                out["required_apps"].append(app)
    if named == 1 and len(out["required_apps"]) == 1:
        findings.append(_finding("warn", "assignment.single_service", "required_apps",
                                 "only one required app is assigned; the depth bar asks for a task that is genuinely "
                                 "cross-service (guideline 03 section 6)."))
    seat = (out["persona"] or {}).get("seat")
    if seat:
        for app in out["required_apps"]:
            holder = "drive" if app in ("docs", "sheets") else app
            if ref["apps"][app]["acl"] == "scoped" and holder not in seat["accounts"]:
                findings.append(_finding("warn", "assignment.account_coverage", "required_apps",
                                         f"{seat['name']} has no {ref['apps'][holder]['name']} account listed on the "
                                         f"overview page, and {ref['apps'][app]['name']} is a scoped service: this "
                                         "persona may see nothing there. Check in the slice data before designing on it."))
    if {"ACL", "Error Recovery"} <= set(out["task_characteristic"]):
        findings.append(_finding("warn", "assignment.acl_with_errors", "task_characteristic",
                                 "ACL and Error Recovery are both assigned; guideline 10 section 7 says a forced error "
                                 "on a scoped service looks like an ACL denial. Raise it in the War Room before designing."))

    out["attempt_id"] = _one(got, "attempt_id", findings, "The platform attempt id")
    if out["attempt_id"] is None:
        findings.append(_finding("warn", "assignment.attempt_id", "attempt_id",
                                 "no platform attempt id. It is on the task page, not in the builder's block: add a "
                                 "line 'Platform attempt ID: <id>' to 00_Assignment.md, or reports cannot be bound to "
                                 "this task."))
    return out, findings, info


def context_lines(unparsed, ref, name, findings):
    """Lines of the builder's block that carry no value: the slice's description and the horizon legend.
    They are recognised from the reference, checked, and taken out of `unparsed`. -> (still unparsed, context)"""
    kept, context = [], {}
    for number, text in unparsed:
        described = next((s for s, d in ref["slices"].items() if key(d["headline"]) == key(text)), None)
        named = [h for h in ref["horizons"] if re.search(rf"\b{re.escape(h)}\b", text, re.I)]
        if described:
            context["slice_description"] = text
            if name and described != name:
                findings.append(_finding("error", "assignment.slice", "slice",
                                         f"line {number} is the overview page's description of {described}, but the "
                                         f"slice line says {name}. The paste mixes two assignments."))
        elif len(named) == len(ref["horizons"]):
            context["horizon_legend"] = text
            shown = {m.group(1).lower(): [int(m.group(2)), int(m.group(3))]
                     for m in re.finditer(r"([A-Za-z]+) (\d+)\s*[–-]\s*(\d+)\s*h\b", text)}
            differs = [f"{h} {shown[h][0]}–{shown[h][1]} h (guideline 06: {ref['horizons'][h][0]}–{ref['horizons'][h][1]} h)"
                       for h in ref["horizons"] if h in shown and shown[h] != ref["horizons"][h]]
            if differs:
                findings.append(_finding("warn", "assignment.horizon", "horizon",
                                         "the builder's horizon legend differs from the guideline: " + "; ".join(differs)))
        else:
            kept.append((number, text))
    return kept, context


def status_of(got, findings):
    if not any(got.get(axis) for axis in AXES):
        return "no_assignment"
    errors = [f for f in findings if f["level"] == "error"]
    if not errors:
        return "ready"
    return "blocked" if all(f["check"].startswith("slice_data.") for f in errors) else "invalid"


def read(path, references_dir=reference.REFERENCES, universe_root=UNIVERSE, template_dir=TEMPLATE):
    """Parse and validate one assignment file. -> dict with status, assignment, findings, raw, unparsed, slice_data."""
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    template = Path(template_dir) / "00_Assignment.md"
    parsed = parse(text, template.read_text(encoding="utf-8") if template.is_file() else None)
    got = collect(parsed)
    ref = reference.load(references_dir)
    assignment, findings, info = validate(got, ref, universe_root)
    parsed["unparsed"], context = context_lines(parsed["unparsed"], ref, assignment["slice"], findings)
    status = status_of(got, findings)
    if status == "no_assignment":
        findings = [_finding("error", "assignment.axis_missing", "assignment",
                             "00_Assignment.md has no values yet. Paste the assignment from the task builder into it.")]
    name = assignment["slice"]
    snapshot = None
    if name:
        s = ref["slices"][name]
        snapshot = {"slice": name, "universe_id": s["universe_id"], "clock_utc": s["clock_utc"], "weekday": s["weekday"],
                    "apps": [{"key": a, **{k: ref["apps"][a][k] for k in ("name", "acl", "server")}} for a in s["apps"]],
                    "seats": [seat["name"] for seat in s["seats"]],
                    "sources": ref["sources"][f"slice.{name}"]}
    return {"status": status, "assignment": assignment, "findings": findings,
            "raw": {field: [v for v, _ in values] for field, values in got.items()},
            "unparsed": [{"line": n, "text": t} for n, t in parsed["unparsed"]],
            "context_lines": context, "slice_data": info, "reference": snapshot}


def render(result):
    lines = [f"ASSIGNMENT: {result['status'].upper()}"]
    a = result["assignment"]
    persona = a["persona"] or {}
    lines += [
        f"  slice      {a['slice'] or '-'}   clock {a['clock_utc'] or '-'}   universe {a['universe_id'] or '-'}",
        f"  persona    {persona.get('name') or '-'} | {persona.get('role') or '-'} | {persona.get('email') or '-'}",
        f"  storyline  {(a['storyline'] or {}).get('id') or '-'} — {(a['storyline'] or {}).get('title') or '-'}",
        f"  competency {', '.join(a['competency']) or '-'}   task type {', '.join(a['task_type']) or '-'}",
        f"  horizon    {a['horizon'] or '-'}" + (f" ({a['horizon_hours'][0]}–{a['horizon_hours'][1]} h)" if a["horizon_hours"] else "")
        + f"   characteristic {', '.join(a['task_characteristic']) or '-'}",
        "  failure    " + ("; ".join(f"{m['category']} — {m['subtype']}" for m in a["failure_modes"]) or "-"),
        f"  apps       {', '.join(a['required_apps']) or '-'}   attempt {a['attempt_id'] or '-'}",
    ]
    for level in ("error", "warn", "info"):
        for f in (f for f in result["findings"] if f["level"] == level):
            rule = f" [{f['rule']}]" if f["rule"] else ""
            lines.append(f"  {level.upper():<5} {f['message']}{rule}")
    for item in result["unparsed"]:
        lines.append(f"  NOT READ  line {item['line']}: {item['text'][:100]}")
    return "\n".join(lines)


def main(argv):
    paths = [a for a in argv if not a.startswith("--")]
    if len(paths) != 1:
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    try:
        result = read(paths[0])
    except (OSError, reference.ReferenceProblem) as problem:
        print(f"cannot read the assignment: {problem}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=1, ensure_ascii=False) if "--json" in argv else render(result))
    return 0 if result["status"] == "ready" else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
