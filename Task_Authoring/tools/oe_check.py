#!/usr/bin/env python3
"""/create-oe-writing <label>: the facts to write Oracle Events from (before), and a check of what you wrote (after).

    python3 -I Task_Authoring/tools/oe_check.py <label> --ledger     write Working_Files/08_Fact_Ledger.md
    python3 -I Task_Authoring/tools/oe_check.py <label> [--json]     check 08_Oracle_Events.md and 05_Human_Time.md
    python3 -I Task_Authoring/tools/oe_check.py <label> --time       the same check, showing only the human-time part

08_Oracle_Events.md and 05_Human_Time.md are yours, typed by hand. This tool never writes them and never
proposes an Oracle Event. The ledger is a list of verified facts (each record in the decision map: where it
is, who wrote it, when, whether the persona can read it, and its exact text), which you write from. The
check reads what you wrote and says what breaks which rule.

The layout it checks is the one the task builder's own parser enforces (PY-9 /oe review skill):

    OE <n> <what the step does and where it looks>
    Expected: <exact values>
    Time: Bucket <A–F>                      one per OE, exact case; may add "grouped with OE <a>-<b>"

and in 05_Human_Time.md, the three fields of the builder's Human Time step under their own names
(references/Docs/Task_Builder/Human_Time_Fields.md): one line per work block, then the two totals:

    OE time buckets:
    OE <n> → Bucket <A–F>        or        OE <a>–<b> → Bucket <A–F>
    Total human time, low end (hours): <low>
    Total human time, high end (hours): <high>

Buckets are A to F: A 0–0.25 h, B 0.25–0.5, C 0.5–1, D 1–2, E 2–4, F 4–6. Guideline 06 also describes a
"Bucket 0" and starts A at 0.1 h; the builder's fields, the /oe review skill and the Changes notes do not
(register conflict 'bucket-zero'). The check follows the builder and shows the other sum beside it.
"""

import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hardness  # noqa: E402
import known_issues  # noqa: E402
import reference  # noqa: E402
import register  # noqa: E402
import task_inject  # noqa: E402
import taskfiles  # noqa: E402
import visibility  # noqa: E402
from common import LEARNINGS, REFERENCES, TASKS, TEMPLATE, UNIVERSE, rel, write_text_atomic  # noqa: E402
from slicedb import SliceProblem, parse_time  # noqa: E402

OE_FILE, TIME_FILE = "08_Oracle_Events.md", "05_Human_Time.md"
LEDGER, REPORT = "Working_Files/08_Fact_Ledger.md", "Working_Files/08_OE_Check.md"
CHECKS = {
    "oe.unreadable": ("oe.numbered_with_fields", "structural"),
    "oe.numbering": ("oe.numbered_with_fields", "rule"),
    "oe.heading_form": ("oe.time_line_format", "rule"),
    "oe.expected_missing": ("oe.numbered_with_fields", "rule"),
    "oe.time_line": ("oe.time_line_format", "rule"),
    "oe.service": ("oe.services_real_and_in_slice", "rule"),
    "oe.hidden_tool": ("oe.no_hidden_tools", "rule"),
    "oe.non_action": ("oe.no_non_actions", "rule"),
    "oe.final_response": ("oe.no_final_response_text", "rule"),
    "oe.hedge": ("oe.decision_fork", "rule"),
    "oe.required_app": ("oe.covers_required_apps_and_writes", "rule"),
    "oe.error_or_async": ("oe.error_or_async_path_included", "rule"),
    "oe.record": ("oe.values_verified", "rule"),
    "oe.date_after_clock": ("oe.values_verified", "rule"),
    "oe.two_writes": ("oe.one_step_per_write", "rule"),
    "time.missing": ("human_time.buckets_required", "rule"),
    "time.line_format": ("human_time.line_format", "rule"),
    "time.bucket_letter": ("human_time.buckets_a_to_f", "rule"),
    "time.coverage": ("human_time.every_oe_once", "rule"),
    "time.sum": ("human_time.stated_sum", "rule"),
    "time.horizon": ("human_time.range_fits_horizon", "rule"),
    "time.disagrees_with_oes": ("human_time.line_format", "rule"),
    "time.ungrouped": ("human_time.ungrouped_steps", "rule"),
    "time.long_mix": ("human_time.long_is_substantive", "rule"),
    "oe.em_dash": (taskfiles.EM_DASH_RULE, "owner"),
    "time.em_dash": (taskfiles.EM_DASH_RULE, "owner"),
    # the known data issues (tools/known_issues.py): hard fails at the portal, so they block from the first day (O04)
    "oe.base_conflict": ("universe.base_contradictions", "hard"),
    "oe.notion_time": ("universe.notion_flat_timestamps", "hard"),
    "oe.slack_file": ("universe.slack_file_bytes", "hard"),
    "oe.pr_commits": ("universe.pr_commit_links", "hard"),
    "oe.redacted": ("universe.redacted_values", "hard"),
    "oe.s5_cto": ("universe.s5_cto_calendar", "hard"),
    "oe.handle": ("universe.github_handle_exact", "hard"),
    "oe.ceo_address": ("universe.ceo_exact_address", "hard"),
    "oe.write_time": ("universe.agent_write_timestamps", "rule"),
    "oe.name_spelling": ("universe.exact_names", "rule"),
    "oe.trap_value": ("design.trap_from_playbook", "rule"),        # the hardness guide's trap plan (owner rule O05)
}
# the builder's three Human Time fields, by their own names (references/Docs/Task_Builder/Human_Time_Fields.md)
FIELD_BUCKETS, FIELD_LOW, FIELD_HIGH = "OE time buckets", "Total human time, low end (hours)", "Total human time, high end (hours)"
SKILL_ENDS = {"A": (0.0, 0.25), "B": (0.25, 0.5), "C": (0.5, 1.0), "D": (1.0, 2.0), "E": (2.0, 4.0), "F": (4.0, 6.0)}
GUIDE_ENDS = {"0": (0.0, 0.0), "A": (0.1, 0.25), "B": (0.25, 0.5), "C": (0.5, 1.0), "D": (1.0, 2.0), "E": (2.0, 4.0), "F": (4.0, 6.0)}
RX_OE = re.compile(r"^(?P<lead>\s*(?:#{1,6}\s*)?(?:\*\*)?)(?P<word>OE|Oe|oe|Oracle Event|Step)\s*[-#]?\s*(?P<n>\d+)\b(?P<rest>.*)$")
RX_EXPECTED = re.compile(r"^\s*(?:\*\*)?Expected(?: (?:data|result|output|value)s?)?(?:\s*\([^)]*\))?\s*:", re.I)
RX_TIME = re.compile(r"^\s*(?:\*\*)?time\s*:\s*(.*)$", re.I)
RX_TIME_EXACT = re.compile(r"^Time: Bucket ([A-F])(?:\s*[,(]?\s*grouped with OE (\d+)\s*[-–—]\s*(?:OE )?(\d+)\)?)?\s*$")
RX_BUCKET_LINE = re.compile(r"^\s*(?:[-*]\s*)?OE\s*(\d+)(?:\s*([-–—]|to|through)\s*(?:OE\s*)?(\d+))?\s*(→|->|=>|:|-|–)\s*[Bb]ucket\s*([A-Za-z0-9])\b(.*)$")
RX_LOOSE_BUCKET = re.compile(r"\bOE\s*\d+.*\b[Bb]ucket\b|\b[Bb]ucket\s+[A-F0]\b.*\bOE\b")
RX_RANGE = re.compile(r"(\d+(?:\.\d+)?)\s*(?:h(?:ours?)?)?\s*(?:[-–—]|to)\s*(\d+(?:\.\d+)?)\s*h")
RX_COMMA_LIST = re.compile(r"\bOE\s*\d+\s*(?:,|&|\band\b)\s*(?:OE\s*)?\d+", re.I)
RX_SECOND_BLOCK = re.compile(r"\bOE\s*\d+.*\b[Bb]ucket\b")
RX_END = re.compile(r"\b(low|high)[ -]?end\b", re.I)
RX_HOURS = re.compile(r"(\d+(?:\.\d+)?)\s*(?:h|hrs?|hours?)?\.?")
NON_ACTION = re.compile(r"\b(does not|doesn'?t|do not|don'?t|never|refrains? from|avoids?|declines? to|is careful not to|without (?:giving up|stopping|assuming))\b", re.I)
FINAL_RESPONSE = re.compile(r"\b(final (?:response|reply|answer|message)|(?:tells|informs|responds to|replies to|reports back to) the user|"
                            r"in (?:its|the) (?:final )?(?:chat )?(?:response|reply)|summari[sz]es? (?:for|to) the user)\b", re.I)
HEDGE = re.compile(r"\b(either(?: is fine| one| way)?|whichever|or equivalent|or similar|if applicable|as appropriate|optionally|may or may not|"
                   r"both are fine|is fine too|or alternatively|up to the agent|both readings|would also hold)\b", re.I)
HIDDEN_TOOLS = ("gmail_insert_email", "gmail_delete_message", "gmail_delete_thread", "gmail_batch_delete_messages", "gmail_list_sent_mail",
                "github_ci_report")
WRITE_VERBS = re.compile(r"\b(sends?|posts?|creates?|updates?|edits?|replies|reply|shares?|adds?|writes?|files?|opens? (?:a|an)|comments?|"
                         r"moves?|closes?|assigns?|renames?|uploads?|appends?|drafts?)\b(?!-)", re.I)   # "close-out" is a noun, not a write
RETRY_WORDS = re.compile(r"\b(retr(?:y|ies|ied)|time(?:s|d)? ?out|timeouts?|fall(?:s)? ?back|fallback|again after|second attempt|async|submit|"
                         r"polls?|waits? (?:for|until)|check(?:s)? (?:the )?status)\b", re.I)
RX_RECORD_ID = re.compile(r"(?<![0-9a-f])[0-9a-f]{32}(?![0-9a-f])|\bf_[0-9a-f]{22}\b|\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b")
ID_TABLES = (("slack.slack_messages", 32), ("gdrive.drive_files", 24), ("gdocs.docs_documents", 24), ("gsheets.sheets_spreadsheets", 24),
             ("notion.notion_pages", 36), ("notion.notion_blocks", 36), ("notion.notion_databases", 36))


def parse_oes(text):
    """-> ([{n, line, heading, body, expected, time_lines}], problems). A block that is not an OE is a problem, never skipped."""
    events, problems, current = [], [], None
    for number, line in enumerate(text.replace("\r\n", "\n").split("\n"), 1):
        m = RX_OE.match(line)
        if m and not RX_EXPECTED.match(line):
            current = {"n": int(m.group("n")), "line": number, "heading": line, "word": m.group("word"), "lead": m.group("lead"),
                       "body": [m.group("rest").strip()], "expected": [], "time_lines": []}
            events.append(current)
            continue
        if current is None:
            if line.strip():
                problems.append((number, line.strip()))
            continue
        timed = RX_TIME.match(line)
        if timed:
            current["time_lines"].append((number, line.strip()))
        elif RX_EXPECTED.match(line):
            current["expected"].append((number, line.strip()))
        current["body"].append(line.strip())
    for event in events:
        event["text"] = " ".join(part for part in event["body"] if part)
        event["action"] = event["body"][0]                    # the step line alone: the location line below it names replies and posts it only reads
    return events, problems


def parse_time_file(text):
    """-> (blocks [{first, last, bucket, line, exact, why, text}],
           totals {low, high, one_line (line number, text) or None, unread [(line number, text)]},
           lines that mention a bucket but do not parse)

    The two totals are read from the lines that name the low end and the high end, each with one number of hours
    after its colon. The layout before the builder's three fields, one 'Total: <low>–<high> h' line, is still read."""
    blocks, loose, totals = [], [], {"low": None, "high": None, "one_line": None, "unread": []}
    for number, line in enumerate(text.replace("\r\n", "\n").split("\n"), 1):
        m = RX_BUCKET_LINE.match(line)
        if m:
            first, last = int(m.group(1)), int(m.group(3) or m.group(1))
            why = (["a 'to' list, which the builder's parser cuts at the first OE"] if m.group(2) in ("to", "through") else []) \
                + (["the arrow is not →"] if m.group(4) != "→" else []) + (["lower-case 'bucket'"] if "Bucket" not in line else []) \
                + (["a lower-case letter"] if m.group(5).islower() else []) \
                + (["a second block on the same line"] if RX_SECOND_BLOCK.search(m.group(6)) else [])
            blocks.append({"first": first, "last": last, "bucket": m.group(5).upper(), "line": number, "exact": not why, "why": why, "text": line.strip()})
            continue
        if RX_LOOSE_BUCKET.search(line):
            loose.append((number, line.strip()))
            continue
        found = RX_RANGE.search(line)
        if found and re.search(r"\b(total|sum|range|overall|human time)\b", line, re.I):
            totals["one_line"] = (number, line.strip(), float(found.group(1)), float(found.group(2)))
            continue
        ends = {m.group(1).lower() for m in RX_END.finditer(line)}
        if not ends:
            continue
        value = re.split(r"[:=]", line)[-1].strip() if re.search(r"[:=]", line) else line.strip()
        hours = RX_HOURS.fullmatch(value)
        if len(ends) == 1 and hours:
            totals[ends.pop()] = float(hours.group(1))
        elif len(ends) == 2 or value:                              # a field name with nothing after it is a field not filled in yet
            totals["unread"].append((number, line.strip()))
    if totals["one_line"]:
        for end, value in zip(("low", "high"), totals["one_line"][2:]):
            if totals[end] is None:
                totals[end] = value
        totals["one_line"] = totals["one_line"][:2]
    return blocks, totals, loose


def sums(blocks, ends):
    low = sum(ends[b["bucket"]][0] for b in blocks if b["bucket"] in ends)
    high = sum(ends[b["bucket"]][1] for b in blocks if b["bucket"] in ends)
    return round(low, 4), round(high, 4)


def check(oe_text, time_text, context, ref, registry, piece=None, persona=None, seeded=()):
    findings = []
    assigned = context["assignment"]

    def add(check_id, message, where=None, info=False):
        rule, kind = CHECKS[check_id]
        findings.append(taskfiles.finding(check_id, rule, "info" if info else taskfiles.level_of(check_id, kind, registry), message, where))

    events, stray = parse_oes(oe_text)
    starts = sorted((e["line"], e["n"]) for e in events)

    def place(number):
        owner = next((n for line, n in reversed(starts) if line <= number), None)
        return f"OE {owner}, line {number}" if owner else f"{OE_FILE} line {number}"

    findings += taskfiles.em_dash_findings("oe.em_dash", "owner", registry, oe_text, OE_FILE, place)
    findings += taskfiles.em_dash_findings("time.em_dash", "owner", registry, time_text, TIME_FILE)
    if not events:
        add("oe.unreadable", "no line begins with 'OE <n>': the file holds no Oracle Event the task builder's parser would read", OE_FILE)
        return findings, {"events": 0}
    for number, line in stray[:5]:
        add("oe.numbering", f"text before the first Oracle Event is not part of any OE: {line[:70]}", f"line {number}", info=True)
    numbers = [e["n"] for e in events]
    if numbers != list(range(1, len(events) + 1)):
        add("oe.numbering", f"the Oracle Events are numbered {', '.join(map(str, numbers[:12]))}{'…' if len(numbers) > 12 else ''}; "
            f"they must run 1 to {len(events)} with no gap or repeat", OE_FILE)
    inline = sum(1 for e in events if e["time_lines"])
    slice_apps = set(ref["slices"][assigned["slice"]]["apps"])
    for event in events:
        where = f"OE {event['n']}, line {event['line']}"
        if event["lead"].strip() or event["word"] != "OE":
            add("oe.heading_form", f"begins '{event['heading'].strip()[:30]}'; the task builder's parser expects the line to begin with upper-case 'OE {event['n']}' "
                "and nothing before it", where)
        if not event["expected"]:
            add("oe.expected_missing", "has no 'Expected:' line", where)
        exact = [RX_TIME_EXACT.match(t) for _, t in event["time_lines"]]
        if len(event["time_lines"]) > 1:
            add("oe.time_line", f"has {len(event['time_lines'])} Time lines; each OE takes exactly one", where)
        for (line_no, time_text_), ok in zip(event["time_lines"], exact):
            if not ok:
                add("oe.time_line", f"'{time_text_}' is not the exact form 'Time: Bucket <A–F>' (upper-case T and B, the word Bucket, a letter A to F). "
                    "The /oe review fails the horizon score on any other form", f"OE {event['n']}, line {line_no}")
        if inline and not event["time_lines"]:
            add("oe.time_line", "has no 'Time: Bucket <A–F>' line, though other Oracle Events do", where)
        event["bucket"] = next((m.group(1) for m in exact if m), None)
        event["group"] = next(((int(m.group(2)), int(m.group(3))) for m in exact if m and m.group(2)), None)
        if event["group"] and not event["group"][0] <= event["n"] <= event["group"][1]:
            add("oe.time_line", f"says 'grouped with OE {event['group'][0]}-{event['group'][1]}', a range that does not contain OE {event['n']}", where)
        text = event["text"]
        first_sentence = re.split(r"(?<=[.!?])\s", text, maxsplit=1)[0]
        hit = NON_ACTION.search(first_sentence)
        if hit:
            add("oe.non_action", f"reads as a non-action ('{hit.group(0)}'): an Oracle Event describes what the agent does or finds, never what it refrains from", where)
        hit = FINAL_RESPONSE.search(text)
        if hit:
            add("oe.final_response", f"describes the final reply ('{hit.group(0)}'); what the agent tells the user is graded in the rubric, not written as an OE", where)
        hit = HEDGE.search(text)
        if hit:
            add("oe.hedge", f"hedges with '{hit.group(0)}'; where the choice changes a state, destination or count the /oe review scores a decision fork", where)
        for tool in HIDDEN_TOOLS:
            if tool in text:
                add("oe.hidden_tool", f"names {tool}, a world-simulation or CI-only tool the solver cannot use", where)
        for name in ref["unused_services"]:
            if re.search(rf"\b{re.escape(name)}\b", text, re.I):
                add("oe.service", f"names {name}, which does not exist in PY-9", where)
        for key, app in ref["apps"].items():
            if key not in slice_apps and re.search(rf"\b{re.escape(app['name'])}\b|\b{re.escape(key)}_", text, re.I):
                add("oe.service", f"names {app['name']}, which does not exist at {assigned['slice']}", where)
        action = event["action"]
        verbs = {m.group(1).lower().rstrip("s") for m in WRITE_VERBS.finditer(action)}
        event["write"] = bool(verbs)
        if len(verbs & {"send", "post", "create", "update", "reply", "share", "file", "comment"}) >= 2 and re.search(r"\b(?:and|then|\+)\b", action):
            add("oe.two_writes", f"looks like more than one write in one step ({', '.join(sorted(verbs))}); each required write needs its own step", where, info=True)
        if piece is not None:
            clock = piece.clock
            for token in dict.fromkeys(RX_RECORD_ID.findall(text)):
                found = None
                for table, _ in ID_TABLES:
                    row = piece.row(table, token)
                    if row is not None:
                        found = (table, row)
                        break
                if found is None and token not in seeded:
                    add("oe.record", f"cites {token}, which is not a record of {piece.name} and is not seeded by the SQL", where)
                elif found and persona is not None:
                    seen = visibility.check(piece, persona, ref, found[0], found[1])
                    if seen["visible"] != "yes":
                        add("oe.record", f"cites {found[0]} {token}, which the persona cannot read for certain ({seen['why']})", where)
            for stamp in re.findall(r"\b\d{4}-\d\d-\d\d(?:[T ]\d\d:\d\d(?::\d\d)?)?", text):
                moment = parse_time(stamp)
                if moment and moment > clock:
                    add("oe.date_after_clock", f"cites {stamp}, after the slice clock {clock:%Y-%m-%d %H:%M} UTC; expected values lie on or before it "
                        "(a deadline may be later)", where, info=True)
    everything = " ".join(e["text"] for e in events)
    # The assignment's "Drive/Docs/Sheets" is one required app that the context splits into three keys: any one of them on the
    # path covers it (/prompt and /oe on task5 counted it covered by Sheets alone).
    families = {}
    for key in assigned["required_apps"]:
        families.setdefault(hardness.FAMILY.get(key, key), []).append(key)
    for label, keys in families.items():
        if not any(re.search(rf"\b{re.escape(ref['apps'][k]['name'])}\b|\b{re.escape(k)}\b", everything, re.I) for k in keys):
            names = ref["apps"][keys[0]]["name"] if len(keys) == 1 else f"{', '.join(ref['apps'][k]['name'] for k in keys)} (the assignment's {label})"
            add("oe.required_app", f"no Oracle Event names {names}, a required app; every required app must appear on the path", OE_FILE)
    if {"Error Recovery", "Async Tool Calls"} & set(assigned["task_characteristic"]) and not RETRY_WORDS.search(everything):
        add("oe.error_or_async", "the assignment carries Error Recovery or Async Tool Calls, but no Oracle Event describes the retry, fallback "
            "or wait-and-resume step", OE_FILE)

    # ---- human time
    blocks, totals, loose = parse_time_file(time_text)
    template = (TEMPLATE / TIME_FILE).read_text(encoding="utf-8") if (TEMPLATE / TIME_FILE).is_file() else ""
    summary = {"events": len(events), "writes": sum(1 for e in events if e["write"])}
    if not blocks and (time_text.strip() in ("", template.strip()) or taskfiles.is_earlier_blank(TIME_FILE, time_text.encode("utf-8"))):
        if inline == len(events):
            seen_groups = set()
            for e in events:                                   # one block per stated group, one per OE that states none
                first, last = e["group"] or (e["n"], e["n"])
                if (first, last) not in seen_groups:
                    seen_groups.add((first, last))
                    blocks.append({"first": first, "last": last, "bucket": e["bucket"] or "?", "line": e["line"], "exact": True, "why": [], "text": ""})
            findings.append(taskfiles.finding("time.source", None, "info", f"{TIME_FILE} is not written; buckets are read from the Time lines of the OEs, "
                                              "one block per 'grouped with' range and one per OE that states none"))
        else:
            add("time.missing", f"{TIME_FILE} holds no bucket lines and not every Oracle Event has a Time line: without buckets the /oe review cannot pass", TIME_FILE)
            return findings, summary
    for number, line in loose:
        if RX_COMMA_LIST.search(line):
            add("time.line_format", f"'{line[:70]}' lists its OEs with commas; the builder's parser reads the first and drops the rest. "
                "Write a dash range ('OE <a>–<b> → Bucket <A–F>') or one line per OE", f"{TIME_FILE} line {number}")
        else:
            add("time.line_format", f"'{line[:70]}' mentions a bucket but is not 'OE <n> → Bucket <A–F>' or 'OE <a>–<b> → Bucket <A–F>'", f"{TIME_FILE} line {number}")
    for block in blocks:
        where = f"{TIME_FILE} line {block['line']}" if block["text"] else f"OE {block['first']}"
        if block["text"] and not block["exact"]:
            add("time.line_format", f"'{block['text'][:60]}' is readable here but not the exact form the task builder parses ({'; '.join(block['why'])}): "
                "'OE <a>–<b> → Bucket <A–F>', one line per OE or dash range (a dash range, the arrow →, the word Bucket, an upper-case letter)", where)
        if block["bucket"] not in SKILL_ENDS and block["bucket"] != "?":          # "?" was already reported on its Time line
            note = (" Guideline 06 describes a Bucket 0, but the builder's field, the /oe review skill and the Changes notes list A to F only: "
                    "fold an API-only step into its work block" if block["bucket"] == "0" else "")
            add("time.bucket_letter", f"bucket '{block['bucket']}' is not one of A to F.{note}", where)
        if block["last"] < block["first"]:
            add("time.line_format", f"the range OE {block['first']}–{block['last']} runs backwards", where)
    covered = {}
    for block in blocks:
        for n in range(block["first"], block["last"] + 1):
            covered.setdefault(n, []).append(block)
    missing = [n for n in range(1, len(events) + 1) if n not in covered]
    twice = [n for n, owners in covered.items() if len(owners) > 1]
    extra = [n for n in covered if n > len(events)]
    if missing or twice or extra:
        parts = ([f"not covered: OE {', '.join(map(str, missing[:15]))}"] if missing else []) + ([f"covered twice: OE {', '.join(map(str, twice[:15]))}"] if twice else []) \
            + ([f"beyond the last OE: {', '.join(map(str, extra[:8]))}"] if extra else [])
        add("time.coverage", f"every OE from 1 to {len(events)} must appear in exactly one line; " + "; ".join(parts), TIME_FILE)
    for event in events:
        owners = covered.get(event["n"], [])
        if event["bucket"] and owners and owners[0]["text"] and owners[0]["bucket"] != event["bucket"]:
            add("time.disagrees_with_oes", f"OE {event['n']} says Bucket {event['bucket']} on its Time line but {TIME_FILE} puts it in Bucket {owners[0]['bucket']}",
                f"{TIME_FILE} line {owners[0]['line']}")
        elif event["bucket"] and owners and owners[0]["text"] and (owners[0]["first"], owners[0]["last"]) != (event["group"] or (event["n"], event["n"])):
            said = f"grouped with OE {event['group'][0]}-{event['group'][1]}" if event["group"] else "no group"
            add("time.disagrees_with_oes", f"OE {event['n']} states {said} on its Time line but {TIME_FILE} puts it in the block OE {owners[0]['first']}–{owners[0]['last']}; "
                "the /oe review compares every OE's bucket and group across the two files", f"{TIME_FILE} line {owners[0]['line']}")
    low, high = sums(blocks, SKILL_ENDS)
    guide_low, guide_high = sums(blocks, GUIDE_ENDS)
    band = assigned["horizon_hours"]
    midpoint = (low + high) / 2
    said, mine, guide = (totals["low"], totals["high"]), (low, high), (guide_low, guide_high)
    summary.update(work_blocks=len(blocks), low=low, high=high, midpoint=round(midpoint, 3), guideline_06_low=guide_low, guideline_06_high=guide_high,
                   stated=said if None not in said else None, stated_low=said[0], stated_high=said[1], horizon=assigned["horizon"], band=band)
    if totals["one_line"]:
        findings.append(taskfiles.finding("time.layout", None, "info", f"'{totals['one_line'][1][:60]}' gives both totals on one line, the layout before the builder's "
                                          f"three fields; the builder takes them apart: '{FIELD_LOW}: {said[0]:g}' and '{FIELD_HIGH}: {said[1]:g}'",
                                          f"{TIME_FILE} line {totals['one_line'][0]}"))
    for number, line in totals["unread"]:
        add("time.sum", f"'{line[:70]}' names a total but does not give it as one number of hours after the field's name, as in '{FIELD_LOW}: {low:g}'",
            f"{TIME_FILE} line {number}")
    if said == (None, None):
        add("time.sum", f"no stated total was found in {TIME_FILE}; the buckets sum to {low:g}–{high:g} h. The builder takes the two ends in two fields: "
            f"'{FIELD_LOW}: {low:g}' and '{FIELD_HIGH}: {high:g}'", TIME_FILE)
    else:
        for end, field, value, own in zip(("low", "high"), (FIELD_LOW, FIELD_HIGH), said, mine):
            if value is None:
                add("time.sum", f"the {end} end is not stated in {TIME_FILE}; the {end} ends of the buckets sum to {own:g} h. The builder asks for it in "
                    f"its own field: '{field}: {own:g}'", TIME_FILE)
        shown = f"total {said[0]:g}–{said[1]:g} h" if None not in said else f"low end {said[0]:g} h" if said[1] is None else f"high end {said[1]:g} h"
        if any(value is not None and abs(value - own) > 0.01 for value, own in zip(said, mine)):
            if all(value is None or abs(value - other) <= 0.01 for value, other in zip(said, guide)):
                add("time.sum", f"the stated {shown} is the sum by guideline 06's table (A from 0.1 h). The builder's own low-end field and the /oe review skill "
                    f"sum A from 0, which gives {low:g}–{high:g} h; the review checks the stated total to within 0.01 h (register conflict 'bucket-zero')", TIME_FILE)
            else:
                add("time.sum", f"the stated {shown} is not the sum of the buckets, {low:g}–{high:g} h", TIME_FILE)
    if not band[0] <= midpoint <= band[1]:
        add("time.horizon", f"the buckets sum to {low:g}–{high:g} h, midpoint {midpoint:g} h, outside the {assigned['horizon']} band of {band[0]}–{band[1]} h", TIME_FILE)
    run, longest = 0, 0
    for block in blocks:
        run = run + 1 if block["first"] == block["last"] and block["bucket"] == "A" else 0
        longest = max(longest, run)
    if longest >= 5:
        add("time.ungrouped", f"{longest} single Oracle Events in a row each carry their own Bucket A; atomic steps of one work block share one bucket", TIME_FILE)
    if assigned["horizon"] == "long" and high:
        heavy = sum(SKILL_ENDS[b["bucket"]][1] for b in blocks if b["bucket"] in "DEF")
        if heavy / high < 0.6:
            add("time.long_mix", f"only {100 * heavy / high:.0f}% of the hours come from buckets D to F; a long task is made of substantive blocks", TIME_FILE, info=True)
    return findings, summary


def known_issue_findings(oe_text, task_dir, context, registry, references_dir=REFERENCES):
    """Each Oracle Event against the platform's known data issues. A step that stands on a base contradiction, a Notion
    stamp, a Slack file, a commit or a redacted value blocks until the decision map disposes of it."""
    catalogue = known_issues.load(references_dir)
    slice_name, kinds, placed = context["assignment"]["slice"], known_issues.kinds_of("oe", CHECKS), []
    for event in parse_oes(oe_text)[0]:
        where = f"OE {event['n']}, line {event['line']}"
        placed += [(where, hit) for hit in known_issues.scan_text(event["text"], slice_name, catalogue, kinds=kinds)]
        timed = known_issues.write_time(event["text"]) if WRITE_VERBS.search(event["action"]) else None
        if timed and timed[1]:
            placed.append((where, known_issues._hit("write_time", "Q2", f"states when the agent's own write happens ('{timed[0]}'); a write made "
                                                    "during a run carries wall-clock time, so no step and no rubric row can rest on it", strict=True)))
    return known_issues.stage_findings("oe", placed, task_dir, CHECKS, registry)


def trap_findings(oe_text, task_dir, registry):
    """The Oracle Events follow the careful path of the trap plan: an Expected line states its right answer
    (the hardness guide, owner rule O05). Nothing is said when the plan gives no right answer."""
    right, _ = hardness.trap_values(task_dir)
    if not right:
        return []
    expected = " ".join(t for event in parse_oes(oe_text)[0] for _, t in event["expected"])
    if hardness.mentions(expected, right):
        return []
    return [taskfiles.finding("oe.trap_value", CHECKS["oe.trap_value"][0], taskfiles.level_of("oe.trap_value", "rule", registry),
                              f"no Expected line names the trap's right answer ({' | '.join(right)}) from the trap plan in {taskfiles.DECISION_MAP}: "
                              "the path has to reach the deciding record and state what a careful agent writes", OE_FILE)]


def ledger(label, context, piece, persona, ref, task_dir, seeded_rows, references_dir=REFERENCES):
    a = context["assignment"]
    lines = [f"# Fact ledger: {label}", "",
             "Verified facts to write the Oracle Events from. Every value below was read from the slice database or from your injection SQL; "
             "nothing is recalled. It holds no Oracle Event text: those are typed by you.", "",
             f"Slice {piece.name}, clock {piece.clock:%Y-%m-%d %H:%M} UTC, persona {a['persona']['name']} ({a['persona']['email']}).", ""]
    listed, problems = taskfiles.records(task_dir)
    catalogue, ceo = known_issues.load(references_dir), known_issues.ceo_slack_ids(piece, ref)
    if not listed:
        lines += [f"_No records are listed under `## Records` in {taskfiles.DECISION_MAP}. List them there (service.table and row id), then run this again._", ""]
    for record in listed:
        row = piece.row(record["table"], record["id"]) if record["table"] in piece.tables else None
        origin = "base"
        if row is None and (record["table"], record["id"]) in seeded_rows:
            row, origin = seeded_rows[(record["table"], record["id"])], "seeded by your SQL"
        lines.append(f"## `{record['table']}` `{record['id']}`" + (f" — {record['note']}" if record["note"] else ""))
        if row is None:
            lines += ["", f"**Not found** in {piece.name} or in the SQL preview. Check the id.", ""]
            continue
        seen = visibility.check(piece, persona, ref, record["table"], row)
        lines += ["", f"- Source: {origin}", f"- Persona: **{seen['visible']}** — {seen['why']}" + (" _(confirm in the portal chat)_" if seen["confirm"] else "")]
        if origin == "base":
            lines += [f"- Known data issue {hit['issue']}: this record {hit['message']}"
                      for hit in known_issues.scan_record(piece, ref, catalogue, record["table"], row, ceo)]
        for column in ("channel_id", "user_id", "thread_parent_id", "ts", "created_at", "user_email", "from_email", "to_json", "cc_json", "date", "subject",
                       "title", "name", "owner_email", "modified_time", "number", "state", "author_login", "last_edited_time"):
            if row.get(column) not in (None, "", "[]"):
                lines.append(f"- `{column}`: {str(row[column])[:300]}")
        body = next((row[c] for c in ("text", "body_text", "body", "description", "text_content") if isinstance(row.get(c), str) and row[c].strip()), None)
        if body:
            lines += ["", "```text", body[:2500] + ("…" if len(body) > 2500 else ""), "```"]
        lines.append("")
    lines += [f"- {p}" for p in problems]
    lines += ["## What the Oracle Events have to cover", "",
              "- Required apps: " + ", ".join(ref["apps"][k]["name"] for k in a["required_apps"]),
              f"- Horizon: {a['horizon']}, {a['horizon_hours'][0]}–{a['horizon_hours'][1]} h; the bucket midpoint has to fall inside it",
              "- Characteristic: " + ", ".join(a["task_characteristic"])
              + (" (the retry, fallback or wait-and-resume step is an Oracle Event of its own)" if {"Error Recovery", "Async Tool Calls"} & set(a["task_characteristic"]) else ""),
              "- Every required write, and every discovery or cross-check a write depends on", ""]
    lines += known_issues.page_lines(task_dir, context, references_dir)
    lines += hardness.page_lines(task_dir, context, "oe", references_dir)
    return "\n".join(lines)


def run(label, ledger_only=False, tasks_dir=TASKS, universe_root=UNIVERSE, references_dir=REFERENCES, learnings_dir=LEARNINGS, now=None):
    task_dir, context = taskfiles.open_task(label, tasks_dir)
    ref = reference.load(references_dir)
    piece = taskfiles.open_slice(context, universe_root)
    assigned = context["assignment"]
    persona = visibility.Persona(piece, assigned["persona"]["name"], assigned["persona"]["email"])
    try:
        seeded_map = task_inject.seeded_rows(task_dir, piece, ref, persona)      # from the SQL as it is now, not from an older check
        seeded = {row_id for _, row_id in seeded_map}
        if ledger_only:
            page = ledger(label, context, piece, persona, ref, task_dir, seeded_map, references_dir)
            write_text_atomic(task_dir / LEDGER, page + "\n".join(taskfiles.owner_rule_lines(learnings_dir)))
            return {"ledger": rel(task_dir / LEDGER)}
        path = task_dir / OE_FILE
        oe_text = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
        if not oe_text.strip():
            raise taskfiles.TaskProblem(f"{rel(path)} is empty. Type the Oracle Events by hand first; /create-oe-writing lists the verified facts to write from.")
        time_path = task_dir / TIME_FILE
        time_text = time_path.read_text(encoding="utf-8", errors="replace") if time_path.is_file() else ""
        findings, summary = check(oe_text, time_text, context, ref, taskfiles.checks_registry(learnings_dir), piece, persona, seeded)
        if summary.get("events"):
            findings += known_issue_findings(oe_text, task_dir, context, taskfiles.checks_registry(learnings_dir), references_dir)
            findings += trap_findings(oe_text, task_dir, taskfiles.checks_registry(learnings_dir))
    finally:
        piece.close()
    rules = {r["id"]: r for r in register.load(Path(learnings_dir) / "rule_register.json")["rules"]}
    result = taskfiles.save_check(task_dir, "oe", [OE_FILE, TIME_FILE], findings, taskfiles.predict(findings, rules), {"summary": summary}, now)
    lines = [f"# Oracle Events check: {label}", "", f"{summary.get('events', 0)} Oracle Events, {summary.get('writes', 0)} with a write verb, "
             f"{summary.get('work_blocks', '?')} work blocks.", ""]
    if "low" in summary:
        lines += [f"Human time by the builder's buckets (A from 0, as the /oe review sums): **{summary['low']:g}–{summary['high']:g} h**, midpoint {summary['midpoint']:g} h; "
                  f"{summary['horizon']} is {summary['band'][0]}–{summary['band'][1]} h. By guideline 06's table (A from 0.1): "
                  f"{summary['guideline_06_low']:g}–{summary['guideline_06_high']:g} h.", ""]
    lines += ["```text", taskfiles.render("ORACLE EVENTS", result, limit=200), "```", "",
              "Not checked here: whether the path is complete, whether each Expected value is right, and whether a careful agent could follow it. "
              "Nothing above is a suggested wording.", ""]
    write_text_atomic(task_dir / REPORT, "\n".join(lines))
    return result


def render_time(result):
    """The human-time part of a check result: the sums, the horizon band and the time findings only (/create-humantime)."""
    summary = result.get("summary") or {}
    chosen = [f for f in result["findings"] if f["check"].startswith("time.")]
    verdict = taskfiles.verdict_of(chosen)
    lines = [f"HUMAN TIME: {verdict}"]
    if "low" in summary:
        stated = ["none found" if summary.get(key) is None else f"{summary[key]:g} h" for key in ("stated_low", "stated_high")]
        lines += [f"  {summary['work_blocks']} work block(s) over {summary['events']} Oracle Event(s)",
                  f"  sum of the buckets   {summary['low']:g}–{summary['high']:g} h   (A from 0, as the builder's fields and the /oe review sum)",
                  f"  by guideline 06      {summary['guideline_06_low']:g}–{summary['guideline_06_high']:g} h   (A from 0.1)",
                  f"  stated low end       {stated[0]}",
                  f"  stated high end      {stated[1]}",
                  f"  midpoint             {summary['midpoint']:g} h   {summary['horizon']} is {summary['band'][0]}–{summary['band'][1]} h"]
    lines += taskfiles.render("", dict(result, findings=chosen, predicts=None)).split("\n")[1:]
    return "\n".join(lines)


def main(argv):
    labels = [a for a in argv if not a.startswith("--")]
    if len(labels) != 1:
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    try:
        result = run(labels[0], ledger_only="--ledger" in argv)
    except (taskfiles.TaskProblem, SliceProblem, reference.ReferenceProblem) as problem:
        print(f"STOP: {problem}", file=sys.stderr)
        return 2
    if "--ledger" in argv:
        print(f"Fact ledger written: {result['ledger']}")
        return 0
    if "--time" in argv:
        print(render_time(result))
        return 1 if any(f["level"] == "block" and f["check"].startswith("time.") for f in result["findings"]) else 0
    print(json.dumps(result, indent=1, ensure_ascii=False) if "--json" in argv else taskfiles.render("ORACLE EVENTS AND HUMAN TIME", result))
    return 1 if result["verdict"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
