#!/usr/bin/env python3
"""Allowed values for a PY-9 assignment, read from the reference material on every run.

Nothing here is a remembered list. Every value is extracted from a file under references/, and a
value that cannot be found raises ReferenceProblem instead of falling back to a default.

    python3 -I Task_Authoring/tools/reference.py            print what was extracted and from where
    python3 -I Task_Authoring/tools/reference.py --json     the same as JSON

What comes from where
  slices: universe id, clock, weekday   guideline 03 section 2; the clock must equal the overview page's slice tab
  apps and the slices they exist in     overview page, "Apps and Record Counts"; each slice tab must agree
  seats (who can be the persona)        overview page, each slice tab, "Seats: who can be your persona"
  each slice's one-line description     overview page, "Time Slices" table, "What happened"
  scoped / unscoped services            guideline 10 section 3
  services that are not used            guideline 03 section 4
  competency, task type, characteristic guideline 01 section 2
  horizons and their hour bands         guideline 06 section 3; the names must equal guideline 01 section 2
  failure-mode categories and sub-types guideline 04 section 2 (headings A to I)
  tool servers                          universe/agent_tools_*.json
"""

import functools
import html
import json
import re
import sys
from datetime import datetime
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import REFERENCES, key, norm  # noqa: E402

G01 = "Docs/text/01_what_is_unique.txt"
G03 = "Docs/text/03_universe_overview.txt"
G04 = "Docs/text/04_building_a_task_and_failure_modes.txt"
G06 = "Docs/text/06_horizon_human_time_buckets.txt"
G10 = "Docs/text/10_persona_acl_policy.txt"
OVERVIEW = "universe/quillfern_universe_overview.html"
TOOLS_GLOB = "universe/agent_tools_*.json"
SLICES = ("S1", "S2", "S3", "S4", "S5")
MONTHS = {name: i + 1 for i, name in enumerate(
    "January February March April May June July August September October November December".split())}


class ReferenceProblem(Exception):
    """A reference file is missing, or no longer says what the extractor expects."""


def _read(refs, relpath):
    path = Path(refs) / relpath
    if not path.is_file():
        raise ReferenceProblem(f"reference file is missing: {relpath}")
    # The guideline text keeps the PDF's page breaks as form feeds at the start of a line.
    return path.read_text(encoding="utf-8", errors="replace").replace("\x0c", "")


def _need(match, what, doc):
    if not match:
        raise ReferenceProblem(f"{doc}: could not find {what}. The document layout may have changed; "
                               "fix the extractor in tools/reference.py, do not type the values in.")
    return match


def _line(text, pos):
    return text.count("\n", 0, pos) + 1


def _cell(fragment):
    return norm(html.unescape(re.sub(r"<[^>]+>", "", fragment)))


def _rows(table):
    return [[_cell(c) for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S)]
            for row in re.findall(r"<tr[^>]*>(.*?)</tr>", table, re.S)]


def _column(header, name, doc):
    for i, title in enumerate(header):
        if title.casefold().startswith(name.casefold()):
            return i
    raise ReferenceProblem(f"{doc}: table has no '{name}' column (found {header})")


def _app_key(name):
    return re.sub(r"^google\s+", "", name.strip().casefold())


# ------------------------------------------------------------------ guideline 03: slices

RX_SLICE_ROW = re.compile(
    r"^[ \t]*(S[1-5])[ \t]+(py9(?:-s[1-5])?)[ \t]+(\d{4})-[ \t]+([A-Z][a-z]+day)\b[^\n]*\n"
    r"[ \t]+(\d\d-\d\d)\b[^\n]*\n[ \t]+(\d\d:\d\d)\b", re.M)


def _slices_from_guideline(refs, sources):
    text = _read(refs, G03)
    found = {}
    for m in RX_SLICE_ROW.finditer(text):
        name, universe, year, weekday, month_day, clock = m.groups()
        stamp = f"{year}-{month_day}T{clock}:00Z"
        actual = datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ").strftime("%A")
        if actual != weekday:
            raise ReferenceProblem(f"{G03}: {name} is printed as a {weekday}, but {stamp} is a {actual}")
        found[name] = {"universe_id": universe, "clock_utc": stamp, "weekday": weekday}
        sources[f"slice.{name}"] = [f"{G03}:{_line(text, m.start())}"]
    if tuple(sorted(found)) != SLICES:
        raise ReferenceProblem(f"{G03}: expected rows for {', '.join(SLICES)} in section 2, found {sorted(found)}")
    return found


def _unused_services(refs, sources):
    text = _read(refs, G03)
    flat = norm(text)
    m = _need(re.search(r"NOT USED IN PY-9 (.+?) do not exist in this environment; (.+?) is present in the "
                        r"environment but holds 0 records and is unused", flat),
              "the 'NOT USED IN PY-9' note in section 4", G03)
    names = [n for n in re.split(r",\s*(?:and\s+)?|\s+and\s+", m.group(1)) if n] + [m.group(2)]
    sources["unused_services"] = [f"{G03}:{_line(text, text.find('NOT USED IN PY-9'))}"]
    return names


# ------------------------------------------------------------------ overview page: apps and seats

def _overview(refs, sources):
    page = _read(refs, OVERVIEW)
    m = _need(re.search(r"<h2>Apps and Record Counts</h2>\s*<table>(.*?)</table>", page, re.S),
              "the 'Apps and Record Counts' table", OVERVIEW)
    rows = _rows(m.group(1))
    system, slices_col = _column(rows[0], "System", OVERVIEW), _column(rows[0], "Slices", OVERVIEW)
    apps = {}
    for row in rows[1:]:
        cell = row[slices_col]
        span = re.fullmatch(r"S([1-5])\s*[–-]\s*S([1-5])", cell)
        if cell == "All":
            where = list(SLICES)
        elif span:
            where = [f"S{i}" for i in range(int(span.group(1)), int(span.group(2)) + 1)]
        else:
            raise ReferenceProblem(f"{OVERVIEW}: cannot read the Slices value '{cell}' for {row[system]}")
        apps[_app_key(row[system])] = {"slices": where}
    sources["apps"] = [f"{OVERVIEW}:{_line(page, m.start())}"]

    table = _need(re.search(r"<h2>Time Slices</h2>.*?<table>(.*?)</table>", page, re.S),
                  "the 'Time Slices' table", OVERVIEW)
    rows = _rows(table.group(1))
    which, what = _column(rows[0], "Slice", OVERVIEW), _column(rows[0], "What happened", OVERVIEW)
    headlines = {row[which]: row[what] for row in rows[1:]}

    tabs = {}
    for n in range(1, 6):
        name = f"S{n}"
        panel = _need(re.search(rf'<div id="tab-s{n}" class="tab-panel">(.*?)(?=<div id="tab-s{n + 1}"|'
                                r'<div id="story-view"|<script|\Z)', page, re.S), f"the {name} tab", OVERVIEW)
        body, at = panel.group(1), _line(page, panel.start())
        head = _need(re.search(r"<h2>\s*S([1-5])\s*·\s*([A-Z][a-z]+) (\d{1,2}), (\d{4}) (\d\d):(\d\d) UTC\s*</h2>",
                               body), f"the {name} heading with its date and time", OVERVIEW)
        if head.group(1) != str(n) or head.group(2) not in MONTHS:
            raise ReferenceProblem(f"{OVERVIEW}: the {name} tab is headed '{_cell(head.group(0))}'")
        clock = (f"{head.group(4)}-{MONTHS[head.group(2)]:02d}-{int(head.group(3)):02d}"
                 f"T{head.group(5)}:{head.group(6)}:00Z")
        listed = _need(re.search(r"<p><strong>Apps at this slice:</strong>(.*?)</p>", body, re.S),
                       f"'Apps at this slice' on the {name} tab", OVERVIEW)
        at_slice = [_app_key(a) for a in re.split(r"[,/]", _cell(listed.group(1)).split(".")[0]) if a.strip()]
        table = _need(re.search(r"<h3>Seats: who can be your persona</h3>\s*<table>(.*?)</table>", body, re.S),
                      f"the seats table on the {name} tab", OVERVIEW)
        rows = _rows(table.group(1))
        col = {c: _column(rows[0], c, OVERVIEW) for c in ("Persona", "Role", "Acts through", "Accounts")}
        seats = []
        for row in rows[1:]:
            seats.append({
                "name": re.sub(r"\s*\([^)]*\)\s*$", "", row[col["Persona"]]),
                "role": row[col["Role"]],
                "email": row[col["Acts through"]],
                "accounts": [_app_key(a) for a in row[col["Accounts"]].split(",") if a.strip()],
            })
        if not seats:
            raise ReferenceProblem(f"{OVERVIEW}: the {name} seats table is empty")
        others = re.search(r"<strong>Others in the records around this date</strong>(.*?)</p>", body, re.S)
        other_names = []
        if others:
            tail = re.sub(r"\([^)]*\)", "", _cell(others.group(1)))
            other_names = [n.strip(" .:") for n in tail.split(",") if n.strip(" .:")]
        if not headlines.get(name):
            raise ReferenceProblem(f"{OVERVIEW}: the 'Time Slices' table has no 'What happened' text for {name}")
        tabs[name] = {"clock_utc": clock, "apps": at_slice, "seats": seats, "others_in_records": other_names,
                      "headline": headlines[name]}
        sources[f"seats.{name}"] = [f"{OVERVIEW}:{at}"]

    for name, tab in tabs.items():
        expected = sorted(k for k, app in apps.items() if name in app["slices"])
        if sorted(tab["apps"]) != expected:
            raise ReferenceProblem(f"{OVERVIEW}: the {name} tab lists apps {sorted(tab['apps'])}, but the "
                                   f"'Apps and Record Counts' table gives {expected}")
    return apps, tabs


# ------------------------------------------------------------------ guideline 10: scoped services

def _acl(refs, apps, sources):
    text = _read(refs, G10)
    start, end = text.find("3 · PY-9 Service Access Matrix"), text.find("4 · Scoped Read Behavior")
    if start < 0 or end < start:
        raise ReferenceProblem(f"{G10}: could not find section 3, the service access matrix")
    seen = {}
    for m in re.finditer(r"^[ \t]*((?:Google )?[A-Z][A-Za-z]+)(?:[ \t]+\(S\d–S\d\))?[ \t]{2,}(Scoped|Unscoped)\b",
                         text[start:end], re.M):
        seen[_app_key(m.group(1))] = (m.group(1), m.group(2).casefold())
    if sorted(seen) != sorted(apps):
        raise ReferenceProblem(f"{G10}: section 3 lists {sorted(seen)}, the overview page lists {sorted(apps)}")
    for k, (display, acl) in seen.items():
        apps[k].update(name=display, acl=acl)
    sources["acl"] = [f"{G10}:{_line(text, start)}"]


# ------------------------------------------------------------------ guidelines 01, 04, 06: the axes

def _axis(text, label):
    m = _need(re.search(rf"^[ \t]*{re.escape(label)} — (.+?)(?=\n[ \t]*\n|\n[ \t]*[A-Z][A-Za-z &]+ — )",
                        text, re.S | re.M), f"the '{label}' line in section 2", G01)
    items = [re.sub(r"^or\s+", "", part.strip()) for part in norm(m.group(1)).split(",")]
    return [i for i in items if i], _line(text, m.start())


def _axes(refs, sources):
    text = _read(refs, G01)
    out = {}
    for field, label in (("competencies", "Competency"), ("task_types", "Task Type"),
                         ("task_characteristics", "Task Characteristic")):
        out[field], line = _axis(text, label)
        sources[field] = [f"{G01}:{line}"]
    horizon_names, _ = _axis(text, "Horizon")
    horizon_names = [h.split(" (")[0] for h in horizon_names]

    text6 = _read(refs, G06)
    start = text6.find("Confirm the summed range fits your assigned Horizon")
    end = text6.find("4 · Worked Horizon Budgets")
    if start < 0 or end < start:
        raise ReferenceProblem(f"{G06}: could not find the horizon bands in section 3")
    bands = {m.group(1): [int(m.group(2)), int(m.group(3))]
             for m in re.finditer(r"^[ \t]*([a-z]+) : (\d+)–(\d+) h\b", text6[start:end], re.M)}
    if sorted(bands) != sorted(horizon_names):
        raise ReferenceProblem(f"horizons disagree: {G06} gives {sorted(bands)}, {G01} gives {sorted(horizon_names)}")
    out["horizons"] = {name: bands[name] for name in horizon_names}
    sources["horizons"] = [f"{G06}:{_line(text6, start)}"]

    text4 = _read(refs, G04)
    head = _need(re.search(r"^2 · The (\d+) PY-9 Planted Failure Modes", text4, re.M),
                 "the heading of section 2", G04)
    end = text4.find("2b · Suggested Failure Mode Stacks")
    modes = [{"letter": m.group(1), "category": m.group(2).strip(), "subtype": m.group(3).strip()}
             for m in re.finditer(r"^([A-Z])\. ([A-Z][A-Za-z ]+?) — ([A-Z][A-Za-z -]+?)[ \t]*$",
                                  text4[head.start():end if end > 0 else None], re.M)]
    if len(modes) != int(head.group(1)):
        raise ReferenceProblem(f"{G04}: section 2 is headed 'The {head.group(1)} PY-9 Planted Failure Modes' "
                               f"but {len(modes)} headings were found")
    out["failure_modes"] = modes
    sources["failure_modes"] = [f"{G04}:{_line(text4, head.start())}"]
    return out


# ------------------------------------------------------------------ tool catalogue: server names

def _servers(refs, apps, sources):
    files = sorted(Path(refs).glob(TOOLS_GLOB))
    if not files:
        raise ReferenceProblem(f"reference file is missing: {TOOLS_GLOB}")
    catalogue = json.loads(files[-1].read_text(encoding="utf-8"))
    unused = []
    for server in catalogue.get("servers", []):
        name = server.get("name", "")
        hit = name if name in apps else next(
            (k for k in apps if name.startswith("g") and len(name) > 3 and k.startswith(name[1:])), None)
        if hit:
            apps[hit]["server"] = name
        else:
            unused.append(name)
    missing = [k for k, app in apps.items() if "server" not in app]
    if missing:
        raise ReferenceProblem(f"{files[-1].name}: no tool server found for {missing}")
    sources["servers"] = [str(files[-1].relative_to(refs))]
    return unused


@functools.lru_cache(maxsize=4)
def _load(refs):
    sources = {}
    slices = _slices_from_guideline(refs, sources)
    apps, tabs = _overview(refs, sources)
    for name, tab in tabs.items():
        if tab["clock_utc"] != slices[name]["clock_utc"]:
            raise ReferenceProblem(f"slice clock disagrees for {name}: {G03} gives {slices[name]['clock_utc']}, "
                                   f"{OVERVIEW} gives {tab['clock_utc']}")
        slices[name].update(headline=tab["headline"], apps=sorted(tab["apps"]), seats=tab["seats"],
                            others_in_records=tab["others_in_records"])
        sources[f"slice.{name}"].append(sources[f"seats.{name}"][0])
    _acl(refs, apps, sources)
    unused_servers = _servers(refs, apps, sources)
    result = {"slices": slices, "apps": apps, "unused_services": _unused_services(refs, sources),
              "unused_servers": unused_servers}
    result.update(_axes(refs, sources))
    result["sources"] = sources
    return result


def load(references_dir=REFERENCES):
    """Extract everything. Raises ReferenceProblem when a file is missing or its layout has changed."""
    return _load(str(Path(references_dir).resolve()))


def _tidy(block):
    """A stretch of guideline text without page numbers, form feeds and runs of blank lines."""
    lines = [line.rstrip() for line in block.splitlines() if not re.fullmatch(r"\s*\d{1,2}\s*", line)]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip("\n")


def failure_mode_playbook(subtype, references_dir=REFERENCES):
    """Guideline 04 section 2's own text for one failure-mode sub-type, word for word. -> (heading, text, source)"""
    text = _read(references_dir, G04)
    wanted = next((m for m in load(references_dir)["failure_modes"] if key(m["subtype"]) == key(subtype)), None)
    if wanted is None:
        raise ReferenceProblem(f"'{subtype}' is not one of the failure-mode sub-types in {G04}")
    heading = f"{wanted['letter']}. {wanted['category']} — {wanted['subtype']}"
    start = text.find(heading)
    following = re.search(r"^(?:[A-Z]\. [A-Z][A-Za-z ]+ — |2b · )", text[start + len(heading):], re.M)
    end = start + len(heading) + following.start() if following else len(text)
    return heading, _tidy(text[start + len(heading):end]), f"{G04}:{_line(text, start)}"


def base_contradictions(slice_name, references_dir=REFERENCES):
    """Guideline 03 section 5b's tables for the slice and every earlier one, word for word (slices are cumulative).
    -> [(heading, text, source)]. The tables are kept as printed: their columns do not survive a PDF cleanly."""
    text = _read(references_dir, G03)
    heads = list(re.finditer(r"^Slice (S[1-5]) \( ≤ [^\n]*\)[ \t]*$", text, re.M))
    if len(heads) != len(SLICES):
        raise ReferenceProblem(f"{G03}: expected a 'Slice Sn ( ≤ ... )' heading for each slice in section 5b, found {len(heads)}")
    stop = text.find("6 · Clock, Depth Bar & Seeding Rules")
    out = []
    for i, head in enumerate(heads):
        if head.group(1) > slice_name:
            break
        end = heads[i + 1].start() if i + 1 < len(heads) else (stop if stop > head.end() else len(text))
        out.append((norm(head.group(0)), _tidy(text[head.end():end]), f"{G03}:{_line(text, head.start())}"))
    return out


@functools.lru_cache(maxsize=4)
def _tool_names(refs):
    files = sorted(Path(refs).glob(TOOLS_GLOB))
    if not files:
        raise ReferenceProblem(f"reference file is missing: {TOOLS_GLOB}")
    catalogue = json.loads(files[-1].read_text(encoding="utf-8"))
    return frozenset(tool["name"] for server in catalogue.get("servers", []) for tool in server.get("tools", []) if tool.get("name"))


def tool_names(references_dir=REFERENCES):
    """Every tool name in the agent tool catalogue (linear_create_issue, gmail_send_message, …)."""
    return _tool_names(str(Path(references_dir).resolve()))


def app_aliases(ref):
    """Every spelling an assignment may use for an app -> the app key ('Google Sheets', 'gsheets', 'Sheets')."""
    aliases = {}
    for k, app in ref["apps"].items():
        for spelling in (k, app["name"], "google " + k, app["server"], "g" + k):
            aliases[key(spelling)] = k
    return aliases


def unused_aliases(ref):
    """Spellings of services that exist nowhere in PY-9 -> the name the guideline uses."""
    aliases = {}
    for name in ref["unused_services"]:
        aliases[key(name)] = name
        aliases[key(_app_key(name))] = name
    for server in ref["unused_servers"]:
        match = next((n for n in ref["unused_services"] if key(_app_key(n)) == key(server[1:])), server)
        aliases[key(server)] = match
    return aliases


def main(argv):
    try:
        ref = load()
    except ReferenceProblem as problem:
        print(f"REFERENCE PROBLEM: {problem}", file=sys.stderr)
        return 1
    if "--json" in argv:
        print(json.dumps(ref, indent=1, ensure_ascii=False))
        return 0
    src = ref["sources"]
    print("Slices")
    for name, s in ref["slices"].items():
        print(f"  {name}  {s['universe_id']:<7} {s['clock_utc']}  {s['weekday']:<9} apps: {', '.join(s['apps'])}")
        print(f"      seats: {'; '.join(seat['name'] + ' (' + seat['role'] + ')' for seat in s['seats'])}")
        print(f"      from {', '.join(src['slice.' + name])}")
    print("Apps")
    for k, app in ref["apps"].items():
        print(f"  {app['name']:<16} {app['acl']:<9} server {app['server']:<9} {app['slices'][0]}–{app['slices'][-1]}")
    print(f"  not used: {', '.join(ref['unused_services'])} (servers: {', '.join(ref['unused_servers']) or 'none'})")
    for field in ("competencies", "task_types", "task_characteristics"):
        print(f"{field}: {', '.join(ref[field])}   [{src[field][0]}]")
    print("horizons: " + ", ".join(f"{k} {v[0]}–{v[1]} h" for k, v in ref["horizons"].items())
          + f"   [{src['horizons'][0]}]")
    print(f"failure modes   [{src['failure_modes'][0]}]")
    for mode in ref["failure_modes"]:
        print(f"  {mode['letter']}. {mode['category']} — {mode['subtype']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
