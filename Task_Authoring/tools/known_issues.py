#!/usr/bin/env python3
"""The platform's known data issues: the nine data gaps and the 36 base contradictions, and what every stage checks.

    python3 -I Task_Authoring/tools/known_issues.py <label>                 what applies to this task, what its files
                                                                            touch, and how the decision map disposes of it
    python3 -I Task_Authoring/tools/known_issues.py <label> --locate B05    search the task's slice for one contradiction
    python3 -I Task_Authoring/tools/known_issues.py --list [S3]             the catalogue (for a slice: that slice and earlier)
    python3 -I Task_Authoring/tools/known_issues.py --validate              the typed-out file against guideline 03

The source is references/Docs/Known_Data_Issues/Known_Data_Issues.md, typed out from the platform's known-base-issues
file. It is read on every run: the gaps are Q1 to Q9 in its order, the contradictions B01 to B36 in the order of its
tables. Nothing here is a remembered list; the search terms for each contradiction are in topic_terms.json beside it,
and they are this workspace's, not the platform's.

A breach is a hard fail at the portal, so by owner rule O04 these checks block from the first day (kind "hard" in each
tool's CHECKS table). Two kinds of hit:

  strict      a fact about the data: `anthonyntran`, the wrong CEO address for the slice, a record dated after the slice
              clock, the S5 CTO's primary calendar. It blocks until it is gone.
  to dispose  a text or a record touches a contradiction or a gap (a rubric row on the cashback rate, a Notion record,
              a Slack message under the CEO's user id). It blocks until the decision map says what the task does about
              it, one line under '## Known data issues':

                  - B08: settled by gmail.gmail_messages corey.combs2@gmail.com/123 (the signed terms of 2022-05-12)
                  - B05: lists the contradiction
                  - B06: not touched, the task grades the card limit, never whether the card is live
                  - Q6: 4be1... is Betty's: she signs it and Corey answers her by name in the next message

A line never hides a hit: it turns the block into a note that still shows the line. A contradiction is settled only by
a record in the Records list. This tool writes nothing; each stage's own check carries these findings.
"""

import functools
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import reference  # noqa: E402
import taskfiles  # noqa: E402
from common import REFERENCES, TASKS, UNIVERSE, key, norm, rel  # noqa: E402
from slicedb import SliceProblem, parse_time  # noqa: E402

DOC = "Docs/Known_Data_Issues/Known_Data_Issues.md"
TERMS = "Docs/Known_Data_Issues/topic_terms.json"
G03 = reference.G03
SECTION = "known data issues"
OWNER_RULE = "O04"
SLICES = reference.SLICES

RX_GAP = re.compile(r"^(\d)\. \*\*(.+?)\*\*\s*(.*)$")
RX_SLICE_HEAD = re.compile(r"^### Slice (S[1-5]) \(≤ `(\d{4}-\d\d-\d\d)` · (\d+) (?:conflicts|new / (\d+) cumulative)\)\s*$")
RX_ROW = re.compile(r"^\| `(\d{4}-\d\d-\d\d)` \| (.+?) \| (.+?) \|\s*$")
RX_SPAN = re.compile(r"`([^`]+)`")
RX_ID = re.compile(r"\b(B\d\d|Q[1-9])\b")
RX_DISPOSITION = re.compile(r"^\s*[-*]\s*(`?(?:B\d\d|Q[1-9])`?(?:\s*(?:,|and|&)\s*`?(?:B\d\d|Q[1-9])`?)*)\s*[:.)]\s*(.*)$")
RX_PENDING = re.compile(r"\b(todo|tbd|pending|fill (?:this|me) in|to be decided)\b|^\W*$", re.I)

# What a text has to say for a gap to be in play. Each is a reading aid, not a verdict: a hit asks for a line.
RX_NOTION = re.compile(r"\bNotion\b", re.I)
RX_STAMP_WORDS = re.compile(r"\b(last[- ]edited|last[- ]updated|last[- ]modified|edited (?:on|at)|updated (?:on|at)|created (?:on|at)|"
                            r"created_(?:at|time)|updated_at|last_edited_time|time ?stamps?|edit (?:date|time|history)|creation (?:date|time)|"
                            r"most recent(?:ly)?|more recent(?:ly)?|newest|newer|latest|older|oldest)\b", re.I)
RX_SLACK = re.compile(r"\bSlack\b|\bDMs?\b|\bchannels?\b|(?<!\w)#[a-z][\w-]+", re.I)
RX_FILE_WORDS = re.compile(r"\b(attach(?:ed|ment|ments)|screenshots?|uploaded (?:file|image|pdf|doc\w*)|file body|file contents?|"
                           r"(?:pdf|png|jpe?g|csv|xlsx|image) (?:in|on|from|posted|shared|sent)|snippet)\b", re.I)
RX_GITHUB = re.compile(r"\b(?:[Pp]ull [Rr]equests?|PRs?|[Gg]it[Hh]ub|[Rr]epo(?:sitory)?|[Bb]ranch(?:es)?|[Mm]erged?)\b")
RX_COMMIT_WORDS = re.compile(r"\bcommits?\b(?! (?:to|that|itself)\b)|\bcommit (?:sha|hash|message|history|diff)s?\b|\bdiffs?\b|\bchanged files\b|"
                             r"\blines (?:added|changed|deleted|removed)\b|\bsha\b", re.I)
RX_MARKER = re.compile(r"<REDACTED_[A-Z0-9_]+>")
RX_RAW = (
    ("a social security number", re.compile(r"(?<![\d-])\d{3}-\d{2}-\d{4}(?![\d-])")),
    ("a card number", re.compile(r"(?<![\d/.-])(?:\d{4}[ -]){3}\d{4}(?![\d.-])")),
    ("a raw number after a sensitive label", re.compile(
        r"\b(?:card (?:number|no\.?)|account (?:number|no\.?)|routing (?:number|no\.?)|SSN|social security(?: number)?|EIN|tax ?ID|ITIN|"
        r"passport(?: number)?|driver'?s licen[sc]e)\b[^.\n]{0,24}?(?<![\d*xX])\d[\d -]{5,}\d\b", re.I)),
    ("an access secret", re.compile(r"\b(?:sk|pk|rk)_(?:live|test)_[A-Za-z0-9]{8,}|\bAKIA[0-9A-Z]{12,}|\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}|"
                                    r"\bxox[abp]-[A-Za-z0-9-]{10,}|\bghp_[A-Za-z0-9]{20,}")),
)
# the time of the agent's own write: a delay, a time attribute of the written thing, or a clock time on the agent's own verb
RX_WRITE_DELAY = re.compile(r"\bwithin \d+ (?:seconds?|minutes?|hours?)\b", re.I)
RX_WRITE_ATTRIBUTE = re.compile(r"\b(?:sent|created|posted|updated|filed|new|drafted|written) (?:e-?mail|message|reply|dm|ticket|issue|doc|document|page|"
                                r"event|comment|post|file|sheet|row)(?:'s)? (?:time ?stamp|sent time|created time|creation time|created_at|updated_at)\b", re.I)
RX_WRITE_CLOCK = re.compile(r"^The Agent \w+s\b(?:(?!\b(?:states?|says?|reports?|gives?|includes?|mentions?|contains?|quotes?|cites?|reads?)\b)[^.])*?\b(?:at|by|before|after) \d{1,2}:\d\d\b", re.I)
RX_TIME_WORDS = re.compile(r"\b(time ?stamp(?:ed|s)?|(?:sent|posted|created|updated|filed|submitted) at|created_at|updated_at|at \d{1,2}:\d\d)\b", re.I)
RX_EVENT_WORDS = re.compile(r"\b(event|meeting|invite|calendar|starts?|ends?|due|deadline|schedul\w*|slot|call)\b", re.I)
RX_CALENDAR = re.compile(r"\bcalendar\b", re.I)
RECORD_TIMES = ("created_at", "date", "modified_time", "created_time", "last_edited_time", "start_ts", "created", "authored_date")
RECORD_BODIES = ("text", "body_text", "body", "description", "text_content", "content_text", "message", "title", "subject", "name", "summary")
SCOPED_MAIL_SCHEMAS = ("gmail", "gdrive", "gdocs", "gsheets", "gcal")


def plain(text):
    """A cell of the typed-out file as running text: no code marks, no bold."""
    return norm(str(text).replace("`", "").replace("**", "").replace("*", ""))


# ------------------------------------------------------------------------------------ the catalogue

@functools.lru_cache(maxsize=4)
def _load(refs):
    path = Path(refs) / DOC
    if not path.is_file():
        raise reference.ReferenceProblem(f"reference file is missing: {DOC}")
    lines = path.read_text(encoding="utf-8").splitlines()
    gaps, conflicts, heads, inside, current = [], [], {}, None, None
    for number, line in enumerate(lines, 1):
        if line.startswith("## "):
            inside = "gaps" if line.startswith("## 5. ") else "conflicts" if line.startswith("## 5b. ") else None
            continue
        head = RX_SLICE_HEAD.match(line)
        if head and inside == "conflicts":
            current = head.group(1)
            heads[current] = {"cut": head.group(2), "new": int(head.group(3)), "cumulative": int(head.group(4) or head.group(3)), "line": number}
            continue
        gap = RX_GAP.match(line) if inside == "gaps" else None
        if gap:
            gaps.append({"id": f"Q{gap.group(1)}", "n": int(gap.group(1)), "title": plain(gap.group(2)).rstrip(".:"),
                         "text": plain(gap.group(2) + " " + gap.group(3)), "raw": line, "source": f"{DOC}:{number}"})
            continue
        row = RX_ROW.match(line) if inside == "conflicts" and current else None
        if row:
            spans = RX_SPAN.findall(row.group(3))
            conflicts.append({"id": f"B{len(conflicts) + 1:02d}", "slice": current, "date": row.group(1), "topic": plain(row.group(2)),
                              "text": plain(row.group(3)), "source": f"{DOC}:{number}",
                              "quotes": [s.strip('"') for s in spans if s.startswith('"') and len(s.split()) >= 2],
                              "figures": [s.strip('"') for s in spans if not (s.startswith('"') and len(s.split()) >= 2)]})
    if [g["n"] for g in gaps] != list(range(1, 10)):
        raise reference.ReferenceProblem(f"{DOC}: section 5 should list the data gaps 1 to 9, found {[g['n'] for g in gaps]}")
    if tuple(heads) != SLICES:
        raise reference.ReferenceProblem(f"{DOC}: section 5b needs one '### Slice Sn (≤ `date` · …)' table per slice, found {sorted(heads)}")
    running = 0
    for name in SLICES:
        rows = sum(1 for c in conflicts if c["slice"] == name)
        running += rows
        if rows != heads[name]["new"] or running != heads[name]["cumulative"]:
            raise reference.ReferenceProblem(f"{DOC}: the {name} table has {rows} row(s), {running} so far; its heading says "
                                             f"{heads[name]['new']} new and {heads[name]['cumulative']} cumulative")
    terms_path = Path(refs) / TERMS
    if not terms_path.is_file():
        raise reference.ReferenceProblem(f"reference file is missing: {TERMS}")
    listed = json.loads(terms_path.read_text(encoding="utf-8")).get("conflicts") or {}
    if sorted(listed) != [c["id"] for c in conflicts]:
        raise reference.ReferenceProblem(f"{TERMS}: needs one entry per contradiction, B01 to B{len(conflicts):02d}; found {sorted(listed)[:4]}…")
    for conflict in conflicts:
        entry = listed[conflict["id"]]
        if key(entry.get("topic")) != key(conflict["topic"]):
            raise reference.ReferenceProblem(f"{TERMS}: {conflict['id']} is filed under '{entry.get('topic')}', but row {conflict['id']} of "
                                             f"{DOC} is '{conflict['topic']}'. The tables changed: file each entry under its row again")
        try:
            conflict["terms"] = [[re.compile(rx, re.I) for rx in alternative] for alternative in entry["terms"]]
        except (re.error, KeyError, TypeError) as problem:
            raise reference.ReferenceProblem(f"{TERMS}: {conflict['id']} has terms that do not compile: {problem}") from None
        conflict["search"] = entry.get("search") or conflict["topic"]
    by_n = {g["n"]: g["raw"] for g in gaps}
    acting = re.search(r"S1–S4 act through `([^`]+)`; S5 acts through `([^`]+)`", by_n[7])
    cto = re.search(r"\(`([^`@]+@[^`]+)`\)", by_n[8])
    handle = re.search(r"GitHub handle is `([^`]+)` \(not `([^`]+)`\)", by_n[9])
    names = re.search(r"\(e\.g\., ([^)]+)\)", by_n[9])
    switch = re.search(r"switch after `(\d{4}-\d\d-\d\d)`", by_n[7])
    if not (acting and cto and handle and names and switch):
        raise reference.ReferenceProblem(f"{DOC}: could not read the CEO's two addresses (gap 7), the CTO's address (gap 8) or the GitHub "
                                         "handle and the customer names (gap 9). The wording changed; fix the extractor in tools/known_issues.py")
    facts = {"ceo_early": acting.group(1).lower(), "ceo_s5": acting.group(2).lower(), "ceo_switch": switch.group(1),
             "cto_s5": cto.group(1).lower(), "handle": handle.group(1), "wrong_handle": handle.group(2),
             "real_names": [n.strip() for n in names.group(1).split(",") if n.strip()]}
    return {"gaps": gaps, "conflicts": conflicts, "heads": heads, "facts": facts, "source": DOC}


def load(references_dir=REFERENCES):
    """-> {"gaps": [Q1..Q9], "conflicts": [B01..B36], "heads": per-slice counts, "facts": values read out of the gaps}.
    Raises reference.ReferenceProblem when the typed-out file or its search terms no longer fit together."""
    return _load(str(Path(references_dir).resolve()))


def conflicts_at(catalogue, slice_name):
    """The contradictions a task on `slice_name` lives with: its own slice's and every earlier one's."""
    return [c for c in catalogue["conflicts"] if c["slice"] <= slice_name]


def gap_applies(gap, slice_name):
    """Gap 6 (merged Slack) is S1 to S4 only; gap 8 (the CTO) is S5 only."""
    return not ((gap["n"] == 6 and slice_name == "S5") or (gap["n"] == 8 and slice_name != "S5"))


def validate(references_dir=REFERENCES):
    """The typed-out file against guideline 03 sections 5 and 5b. -> problems; empty when they agree."""
    catalogue, problems = load(references_dir), []
    text = reference._read(references_dir, G03)
    start, stop = text.find("5 · Known PY-9 Data Gaps"), text.find("6 · Clock, Depth Bar & Seeding Rules")
    if start < 0 or stop < start:
        return [f"{G03}: sections 5 and 5b were not found"]
    flat = key(text[start:stop])
    for gap in catalogue["gaps"]:
        if key(gap["title"]) not in flat:
            problems.append(f"{gap['id']}: '{gap['title']}' is not in {G03} section 5")
    heads = {m.group(1): m for m in re.finditer(r"^Slice (S[1-5]) \( ≤ (\d{4}-\d\d-\d\d) · (\d+) (?:conflicts|new / (\d+) cumulative)\)", text, re.M)}
    order = sorted(heads)
    for i, name in enumerate(order):
        m, mine = heads[name], catalogue["heads"].get(name)
        stated = (m.group(2), int(m.group(3)), int(m.group(4) or m.group(3)))
        if not mine or (mine["cut"], mine["new"], mine["cumulative"]) != stated:
            problems.append(f"{name}: {G03} says {stated}, {DOC} says {mine and (mine['cut'], mine['new'], mine['cumulative'])}")
        end = heads[order[i + 1]].start() if i + 1 < len(order) else stop
        words = {key(w) for w in re.findall(r"\S+", text[m.end():end])} | {key(w) for w in re.split(r"[\s/–-]+", text[m.end():end])}
        for conflict in (c for c in catalogue["conflicts"] if c["slice"] == name):
            wanted = [key(w) for w in re.split(r"[\s/–-]+", f"{conflict['topic']} {conflict['text']}") if len(key(w)) > 2]
            missing = [w for w in wanted if w not in words]
            if len(missing) > max(1, len(wanted) // 8):
                problems.append(f"{conflict['id']} ({conflict['topic']}): {len(missing)} of {len(wanted)} words are not in the {name} table of {G03}: "
                                + ", ".join(missing[:8]))
    if sorted(heads) != list(SLICES):
        problems.append(f"{G03}: section 5b has tables for {sorted(heads)}")
    return problems


# ------------------------------------------------------------------------------------ what a text touches

def touches(conflict, text):
    """The words through which `text` touches a contradiction's topic, or None. One alternative has to match whole."""
    for phrase in conflict["quotes"]:
        if phrase.lower() in norm(text).lower():
            return f'"{phrase}"'
    for alternative in conflict["terms"]:
        found = [rx.search(text) for rx in alternative]
        if all(found):
            return " + ".join(dict.fromkeys(m.group(0).strip() for m in found))
    return None


def carries(conflict, body):
    """Whether a base record's own text is one side of an audited contradiction: it holds one of the file's quoted
    phrases, or the topic's words together with one of its figures in the same paragraph. -> the evidence or None."""
    flat = norm(body).lower()
    for phrase in conflict["quotes"]:
        if phrase.lower() in flat:
            return f'"{phrase}"'
    for paragraph in re.split(r"\n\s*\n|\n", body or ""):
        how = None
        for alternative in conflict["terms"]:
            found = [rx.search(paragraph) for rx in alternative]
            if all(found):
                how = found[0].group(0)
                break
        if not how:
            continue
        for figure in conflict["figures"]:
            if not re.search(r"\d", figure):
                continue
            if re.search(rf"(?<![\w$.]){re.escape(figure.lstrip('<>~'))}(?![\w%]|\.\d)", paragraph, re.I):
                return f"'{how}' with {figure}"
    return None


def _hit(kind, issue, message, quote="", strict=False, note=False):
    return {"kind": kind, "issue": issue, "message": message, "quote": norm(quote)[:90], "strict": strict, "note": note}


def _around(text, match, pad=36):
    return norm(text[max(0, match.start() - pad):match.end() + pad])


def name_spellings(text, names):
    """Customer and vendor names written with the right letters but not the way the records write them. -> [(written, exact)]"""
    found, words = [], re.findall(r"[A-Za-z0-9][A-Za-z0-9'’&.-]*", text)
    for name in names:
        want, size = key(name), len(name.split())
        for width in {size, 1, 2}:
            for i in range(len(words) - width + 1):
                written = " ".join(words[i:i + width]).rstrip(".,;:")
                bare = re.sub(r"['’]s$", "", written) if not name.lower().endswith("'s") else written
                if key(bare) != want:
                    continue
                if bare.replace("’", "'").casefold() != name.casefold() and (written, name) not in found:
                    found.append((written, name))
    return found


def write_time(text):
    """A rubric row or an Oracle Event step that grades when the agent's own write happened. -> (words, sure) or None.

    sure      a delay ('within 5 minutes'), a time attribute of the written thing ('the sent email's timestamp'), or a
              clock time on the agent's own verb ('The Agent posts the note at 09:15') with no meeting words beside it
    not sure  any other time word: usually a time the content states ('the reply posted at 00:36'), which is gradable"""
    for rx in (RX_WRITE_DELAY, RX_WRITE_ATTRIBUTE):
        hit = rx.search(text)
        if hit:
            return hit.group(0), True
    hit = RX_WRITE_CLOCK.search(text)
    if hit and not RX_EVENT_WORDS.search(text):
        return re.search(r"(?:at|by|before|after) \d{1,2}:\d\d", hit.group(0), re.I).group(0), True
    hit = RX_TIME_WORDS.search(text)
    return (hit.group(0), False) if hit else None


def scan_text(text, slice_name, catalogue, kinds=None, table=None):
    """Every known issue one piece of the task's own writing touches. -> [hit]

    `kinds` limits the detectors (a prompt is not held to the gaps that only a rubric or an Oracle Event can breach);
    `table` is the SQL table a seeded value sits in, which decides where the CEO's address matters."""
    hits, facts = [], catalogue["facts"]

    def on(kind):
        return kinds is None or kind in kinds

    if not text or not str(text).strip():
        return hits
    text = str(text)
    if on("base_conflict"):
        for conflict in conflicts_at(catalogue, slice_name):
            how = touches(conflict, text)
            if how:
                hits.append(_hit("base_conflict", conflict["id"],
                                 f"touches the known base contradiction {conflict['id']} ({conflict['slice']}, {conflict['date']}, "
                                 f"{conflict['topic']}: {conflict['text']}) through {how}", how))
    if on("handle"):
        m = re.search(rf"(?<![\w.]){re.escape(facts['wrong_handle'])}(?![\w])", text, re.I)
        if m:
            hits.append(_hit("handle", "Q9", f"uses '{m.group(0)}'; Anthony N. Tran's GitHub handle is '{facts['handle']}', and every pull "
                                             "request and commit of his is under it (a user row of the other name exists and has no work)",
                             _around(text, m), strict=True))
    if on("ceo_address"):
        scoped = table is None or table.split(".", 1)[0] in SCOPED_MAIL_SCHEMAS
        if slice_name != "S5" and scoped and facts["ceo_s5"] in text.lower():
            hits.append(_hit("ceo_address", "Q7", f"uses {facts['ceo_s5']}; at {slice_name} Corey acts through {facts['ceo_early']} "
                                                  f"(the switch is after {facts['ceo_switch']}), and no {slice_name} mail carries the later address",
                             facts["ceo_s5"], strict=True))
        elif slice_name == "S5" and scoped and facts["ceo_early"] in text.lower():
            hits.append(_hit("ceo_address", "Q7", f"uses {facts['ceo_early']}; at S5 Corey acts through {facts['ceo_s5']}, though some S5 mail "
                                                  "was still sent from the older address: copy the exact address from the record", facts["ceo_early"], note=True))
    if on("notion_time") and RX_NOTION.search(text):
        m = RX_STAMP_WORDS.search(text)
        if m:
            hits.append(_hit("notion_time", "Q1", f"leans on a Notion record's time or order ('{m.group(0)}'); Notion created and edited "
                                                  "stamps are flat and prove no order. Anchor the timeline in Gmail, Slack, Linear or GitHub", _around(text, m)))
    if on("slack_file") and RX_SLACK.search(text):
        m = RX_FILE_WORDS.search(text)
        if m:
            hits.append(_hit("slack_file", "Q3", f"points at a Slack attachment ('{m.group(0)}'); Slack serves a file's metadata, never its "
                                                 "bytes, so no deciding fact may sit only inside one", _around(text, m)))
    if on("pr_commits") and RX_GITHUB.search(text):
        m = RX_COMMIT_WORDS.search(text)
        if m:
            hits.append(_hit("pr_commits", "Q4", f"builds on a commit or a diff ('{m.group(0)}'); only about one pull request in ten serves its "
                                                 "commits. Verify this one links to commits before anything is graded on them", _around(text, m)))
    if on("redacted"):
        m = RX_MARKER.search(text)
        if m:
            hits.append(_hit("redacted", "Q5", f"holds the redaction marker {m.group(0)}; the value behind a marker is not in the universe, so "
                                               "nothing may expect it", _around(text, m)))
        for what, rx in RX_RAW:
            m = rx.search(text)
            if m:
                hits.append(_hit("redacted", "Q5", f"holds what looks like {what} ('{m.group(0)[:24]}'); the universe shows such values only as "
                                                   "<REDACTED_…> markers, so a raw one cannot be found or graded", _around(text, m)))
                break
    if on("s5_cto") and slice_name == "S5" and RX_CALENDAR.search(text):
        m = re.search(rf"\bMichelle\b|\bHansen\b|\bCTO\b|{re.escape(facts['cto_s5'])}", text, re.I)
        if m:
            hits.append(_hit("s5_cto", "Q8", f"reads a calendar beside '{m.group(0)}'; the S5 CTO's primary calendar returns 404, so nothing may "
                                             "depend on reading it (an event she is invited to on someone else's calendar is another matter)", _around(text, m)))
    if on("name_spelling"):
        for written, exact in name_spellings(text, facts["real_names"])[:4]:
            hits.append(_hit("name_spelling", None, f"writes '{written}'; the records write the name '{exact}'. Customer and vendor names are "
                                                    "real: use the exact spelling", written, strict=True))
    return hits


# ------------------------------------------------------------------------------------ what a record touches

def ceo_slack_ids(piece, ref):
    """The Slack user ids of the CEO seat at this slice (gap 6: in S1 to S4 they carry other people's messages too)."""
    seat = next((s for s in ref["slices"][piece.name]["seats"] if re.search(r"\bCEO\b", s["role"])), None)
    if seat is None:
        return []
    rows = piece.rows("slack.slack_users", "real_name = ? OR lower(email) = ?", (seat["name"], seat["email"].lower()))
    return sorted({r["id"] for r in rows})


def record_time(row):
    return next((row[c] for c in RECORD_TIMES if row.get(c)), None)


def record_body(row):
    return "\n".join(str(row[c]) for c in RECORD_BODIES if isinstance(row.get(c), str) and row[c].strip())


def scan_record(piece, ref, catalogue, table, row, ceo_ids=()):
    """Every known issue one base record brings into a task that relies on it. -> [hit]"""
    hits, facts, name = [], catalogue["facts"], table.split(".", 1)[1]
    when = record_time(row)
    moment = parse_time(when)
    if moment is not None and moment > piece.clock and not name.startswith("gcal_"):
        hits.append(_hit("record_after_clock", "Q9", f"is dated {when}, after the slice clock {piece.clock:%Y-%m-%d %H:%M} UTC; nothing is built "
                                                     "on a record dated after the slice cut", strict=True))
    if table.startswith("notion."):
        hits.append(_hit("notion_time", "Q1", "is a Notion record: its created and edited stamps are flat and prove no order. Say what in "
                                              "Gmail, Slack, Linear or GitHub dates it, or that no order rests on it"))
    if name in ("slack_files", "slack_file_shares"):
        hits.append(_hit("slack_file", "Q3", "is a Slack file: only its metadata is served, never its bytes. Say where the deciding fact also "
                                             "stands as text, or which stored answer shows that the file loads"))
    if name == "slack_messages":
        files = row.get("files_json")
        if files not in (None, "", "[]", "null") and len(norm(row.get("text") or "")) < 40:
            hits.append(_hit("slack_file", "Q3", "is a Slack message whose content is its attached file (the text is "
                                                 f"{len(norm(row.get('text') or ''))} characters): the file's bytes are not served"))
        if piece.name != "S5" and row.get("user_id") in ceo_ids:
            hits.append(_hit("merged_slack", "Q6", f"is posted under the CEO's Slack user id ({row.get('user_id')}), which in S1 to S4 also "
                                                   "carries messages the CTO and the engineers wrote. Say who wrote this one and what in its context shows it"))
    if name == "github_pull_requests":
        stored = (piece.table("github.github_pull_request_commits") or {}).get("sqlite")
        linked = piece.scalar(f'SELECT count(*) FROM "{stored}" WHERE pr_id = ?', (row.get("id"),)) if stored else None
        hits.append(_hit("pr_commits", "Q4", f"is a pull request with {linked if linked is not None else 'an unknown number of'} linked commit(s) in the "
                                             "local export, which is not what the agent's tools are known to serve: build on its title, body, state "
                                             "and reviews; a commit or a diff needs its own check first", note=True))
    if name in ("github_commits", "github_pull_request_commits"):
        hits.append(_hit("pr_commits", "Q4", "is a commit: only about one pull request in ten serves its commits. Say which Explorer or portal-chat "
                                             "check shows the agent can read this one"))
    body = record_body(row)
    markers = sorted(set(RX_MARKER.findall(body)))
    if markers:
        hits.append(_hit("redacted", "Q5", f"holds {', '.join(markers[:5])}: the value behind a marker is not in the universe. No Expected value "
                                           "and no rubric row may state it", note=True))
    for conflict in conflicts_at(catalogue, piece.name):
        how = carries(conflict, body)
        if how:
            hits.append(_hit("base_conflict", conflict["id"],
                             f"carries one side of the known base contradiction {conflict['id']} ({conflict['slice']}, {conflict['date']}, "
                             f"{conflict['topic']}: {conflict['text']}) through {how}", how))
    if piece.name == "S5":
        owner = (row.get("user_email") or row.get("owner_email") or "").lower()
        if name.startswith("gmail_") and owner == facts["cto_s5"]:
            hits.append(_hit("s5_cto", "Q8", "sits in the S5 CTO's mailbox, which is near-empty (about 15 messages): her work is in Slack, GitHub "
                                             "and Linear", note=True))
        if name == "gcal_events":
            calendar = piece.row("gcal.gcal_calendars", row.get("calendar_id"), "calendar_id") if row.get("calendar_id") else None
            if calendar and (calendar.get("owner_email") or "").lower() == facts["cto_s5"] and calendar.get("primary"):
                hits.append(_hit("s5_cto", "Q8", "is an event on the S5 CTO's primary calendar, which returns 404 to the agent: nothing may depend "
                                                 "on reading it", strict=True))
    return hits


# ------------------------------------------------------------------------------------ the decision map's lines

def dispositions(task_dir):
    """The lines under '## Known data issues' in the decision map. -> ({id: {"text", "line", "kind"}}, problems)"""
    path = Path(task_dir) / taskfiles.DECISION_MAP
    found, problems, inside = {}, [], False
    if not path.is_file():
        return found, problems
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("#"):
            inside = line.startswith("## ") and line[3:].strip().lower().startswith(SECTION)
            continue
        m = RX_DISPOSITION.match(line) if inside else None
        if not m:
            continue
        text, low = m.group(2).strip(), m.group(2).strip().lower()
        kind = ("settled" if low.startswith("settled") else "not touched" if low.startswith("not touched")
                else "lists" if re.search(r"\blist(?:s|ed|ing)?\b[^.]*\b(?:contradiction|conflict|both|discrepanc\w*)", low) else "other")
        for issue in RX_ID.findall(m.group(1)):
            if issue in found:
                problems.append(f"{taskfiles.DECISION_MAP} line {number}: {issue} is disposed of twice (also on line {found[issue]['line']})")
            found[issue] = {"text": text, "line": number, "kind": kind}
    return found, problems


def accepted(issue, entry, record_ids=()):
    """Whether a decision-map line disposes of an issue. -> (yes or no, why not)"""
    if entry is None:
        return False, "no line"
    text = entry["text"]
    if RX_PENDING.search(text):
        return False, "the line is still open"
    if not issue.startswith("B"):
        return (True, "") if len(text.split()) >= 4 else (False, "the line does not say how the task stays clear of it")
    if entry["kind"] == "settled":
        cited = [r for r in record_ids if any(form in text for form in _id_forms(r))]
        return (True, "") if cited else (False, "'settled by' names no record from the Records list: a base contradiction is settled only by a "
                                                "superseding authoritative record the task relies on")
    if entry["kind"] == "lists":
        return True, ""
    if entry["kind"] == "not touched":
        return (True, "") if len(text.split()) >= 6 else (False, "'not touched' gives no reason")
    return False, "the line has to begin 'settled by <record>', 'lists the contradiction' or 'not touched, <why>'"


def _id_forms(record_id):
    """The ways a Records id may be written in a line: whole, a Gmail id without its mailbox, or the start of a long hex id."""
    forms = {record_id}
    tail = record_id.rsplit("/", 1)[-1]
    if "/" in record_id and len(tail) >= 8:
        forms.add(tail)
    elif len(record_id) >= 20:
        forms.add(record_id[:12])
    return {f for f in forms if f}


def kinds_of(stage, checks):
    """The detectors a stage runs: the ones its CHECKS table declares as '<stage>.<kind>'."""
    return tuple(c.split(".", 1)[1] for c in checks if c.startswith(stage + "."))


def how_to_dispose(issue):
    if issue.startswith("B"):
        return (f"Add a line under '## Known data issues' in {taskfiles.DECISION_MAP}: '- {issue}: settled by <record id>' (a superseding "
                f"authoritative record from the Records list), '- {issue}: lists the contradiction' or '- {issue}: not touched, <why>'")
    return f"Add a line under '## Known data issues' in {taskfiles.DECISION_MAP}: '- {issue}: <how the task stays clear of it>'"


def stage_findings(stage, placed_hits, task_dir, checks, registry, collapse=True):
    """Findings for one stage from (where, hit) pairs. A hit whose check the stage does not declare is left out.

    strict hits take the check's own level (block, for the kind "hard"). A hit to dispose of blocks until the decision
    map has an accepted line for its issue, and is then a note that quotes the line."""
    lines, _problems = dispositions(task_dir) if task_dir else ({}, [])
    record_ids = [r["id"] for r in taskfiles.records(task_dir)[0]] if task_dir else []
    grouped = {}
    for where, hit in placed_hits:
        check = f"{stage}.{hit['kind']}"
        if check not in checks:
            continue
        slot = (check, hit["issue"], hit["strict"], hit["note"]) if collapse else (check, hit["issue"], where, hit["message"])
        grouped.setdefault(slot, []).append((where, hit))
    findings = []
    for (check, issue, *_), members in grouped.items():
        rule, kind = checks[check]
        where, hit = members[0]
        places = list(dict.fromkeys(w for w, _ in members if w))
        message = hit["message"] + (f" (also {', '.join(places[1:6])}{'…' if len(places) > 6 else ''})" if len(places) > 1 else "")
        level = taskfiles.level_of(check, kind, registry)
        if hit["note"]:
            level = "info"
        elif not hit["strict"] and issue:
            ok, why = accepted(issue, lines.get(issue), record_ids)
            if ok:
                level = "info"
                message += f". The decision map disposes of {issue}: '{lines[issue]['text'][:160]}'"
            else:
                message += f". {'The line for ' + issue + ' does not count: ' + why + '. ' if issue in lines else ''}{how_to_dispose(issue)}"
        findings.append(taskfiles.finding(check, rule, level, message, where))
    return findings


# ------------------------------------------------------------------------------------ pages and the report

def design_units(task_dir, context):
    """The pieces of the design a known issue can show in: the storyline, the five lines, the horizon sketch, the record notes."""
    units = []
    title = ((context["assignment"].get("storyline") or {}).get("title") or "").strip()
    if title:
        units.append(("the assigned storyline", title))
    path = Path(task_dir) / taskfiles.DECISION_MAP
    if not path.is_file():
        return units
    numbered, sketch, section = [], [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:].strip().lower()
        elif line.startswith("# "):
            section = None
        elif section is None and line.strip() and not line.startswith(("Five lines", "it is not one of")):
            numbered.append(re.sub(r"^\d\.\s+\*\*[^*]+\*\*\s*\([^)]*\)[^:]*:\s*", "", line))
        elif section and section.startswith("horizon sketch") and re.match(r"^\s*[-*]\s*(?:Bucket\s+)?[0A-F]\b", line):
            sketch.append(line)
    if any(l.strip() for l in numbered):
        units.append(("decision-map lines 1 to 5", "\n".join(numbered)))
    if sketch:
        units.append(("the horizon sketch", "\n".join(sketch)))
    notes = [r["note"] for r in taskfiles.records(task_dir)[0] if r["note"]]
    if notes:
        units.append(("the Records notes", "\n".join(notes)))
    return units


def page_lines(task_dir, context, references_dir=REFERENCES):
    """A '## Known data issues' section for a page the user (or a draft) writes from: what is in play and how it is disposed of."""
    catalogue = load(references_dir)
    slice_name = context["assignment"]["slice"]
    lines_, _ = dispositions(task_dir)
    out = ["## Known data issues", "",
           f"From the platform's known-base-issues file (`references/{DOC}`). A breach is a hard fail, and the checks block on one "
           f"(owner rule {OWNER_RULE}). `python3 -I Task_Authoring/tools/known_issues.py <label>` lists all of it.", ""]
    touched = {}
    for where, text in design_units(task_dir, context):
        for hit in scan_text(text, slice_name, catalogue, kinds=("base_conflict",)):
            touched.setdefault(hit["issue"], where)
    by_id = {c["id"]: c for c in catalogue["conflicts"]}
    if touched:
        out += ["Base contradictions the design touches:", ""]
        for issue, where in touched.items():
            c, entry = by_id[issue], lines_.get(issue)
            out.append(f"- **{issue}** ({c['slice']}, {c['date']}) {c['topic']}: {c['text']} _Seen in {where}._ "
                       + (f"Decision map: \"{entry['text']}\"" if entry else "**No line in the decision map yet.**"))
        out.append("")
    else:
        out += [f"The design touches none of the {len(conflicts_at(catalogue, slice_name))} base contradictions on record up to {slice_name}.", ""]
    out += ["What follows from them here:", ""]
    out += ["- No single value is asked for, expected or graded where the base records contradict each other, unless a superseding "
            "authoritative record in the Records list settles it or the task grades listing the contradiction"]
    rules = {
        1: "Notion created and edited stamps prove no order: a timeline is anchored in Gmail, Slack, Linear or GitHub",
        2: "the time of the agent's own write is wall-clock time: no Oracle Event and no rubric row states or grades it",
        3: "a Slack file serves only its metadata: every deciding fact also stands as message text",
        4: "about one pull request in ten serves its commits: nothing rests on a commit or a diff without a check that this one loads",
        5: "card, bank, tax, government and medical numbers and secrets are `<REDACTED_…>` markers: no value behind one is expected",
        6: "the CEO's Slack user id also carries the CTO's and engineers' messages: attribute a message only from its context",
        7: (f"Corey acts through `{catalogue['facts']['ceo_early']}`" if slice_name != "S5" else f"Corey acts through `{catalogue['facts']['ceo_s5']}`")
           + "; copy every address exactly from the record",
        8: "the CTO's mailboxes are near-empty and her primary calendar returns 404: nothing depends on reading either",
        9: f"Anthony N. Tran's GitHub handle is `{catalogue['facts']['handle']}`; customer and vendor names are written exactly as the "
           "records write them; an empty mailbox returns nothing, not an error; nothing is dated after the slice clock",
    }
    for gap in catalogue["gaps"]:
        if gap_applies(gap, slice_name):
            entry = lines_.get(gap["id"])
            out.append(f"- **{gap['id']}** {rules[gap['n']]}" + (f" _(decision map: \"{entry['text']}\")_" if entry else ""))
    out.append("")
    return out


def _stage_kinds(module_name, stage):
    def kinds():
        return kinds_of(stage, __import__(module_name).CHECKS)
    return kinds


# the detectors each stage's own check runs, read from its CHECKS table when asked (the stage tools import this module)
STAGE_KINDS = {"prompt": _stage_kinds("prompt_check", "prompt"), "oe": _stage_kinds("oe_check", "oe"),
               "rubric": _stage_kinds("rubric_check", "rubric"), "inject": _stage_kinds("task_inject", "inject")}


def written_units(task_dir, context, universe_root=UNIVERSE, references_dir=REFERENCES):
    """The task's own writing, cut the way each stage's check cuts it. -> [(stage, where, text, sql table or None)]"""
    import oe_check
    import rubric_check
    import task_inject
    task_dir, units = Path(task_dir), []

    def read(name):
        path = task_dir / name
        return path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""

    if read("04_Prompt.txt").strip():
        units.append(("prompt", "the prompt", read("04_Prompt.txt"), None))
    for event in oe_check.parse_oes(read(oe_check.OE_FILE))[0]:
        units.append(("oe", f"OE {event['n']}", event["text"], None))
    for i, row in enumerate(rubric_check.load_rows(read(rubric_check.RUBRIC))[0], 1):
        units.append(("rubric", f"rubric row {i}", str(row.get("title") or ""), None))
    try:
        piece = taskfiles.open_slice(context, universe_root)
    except SliceProblem:
        return units
    try:
        for (table, row_id), row in task_inject.seeded_rows(task_dir, piece, reference.load(references_dir)).items():
            for column, value in row.items():
                if isinstance(value, str) and value.strip() and column not in ("id", "permalink", "url"):
                    units.append(("inject", f"SQL {table} {str(row_id)[:32]}.{column}", value, table))
    finally:
        piece.close()
    return units


def report(label, tasks_dir=TASKS, universe_root=UNIVERSE, references_dir=REFERENCES):
    """Everything in play for one task, across the files that exist. -> text. Writes nothing."""
    task_dir, context = taskfiles.open_task(label, tasks_dir)
    catalogue, ref = load(references_dir), reference.load(references_dir)
    a = context["assignment"]
    slice_name = a["slice"]
    lines_, problems = dispositions(task_dir)
    listed, _ = taskfiles.records(task_dir)
    record_ids = [r["id"] for r in listed]
    out = [f"KNOWN DATA ISSUES: {label}   slice {slice_name}, {len(conflicts_at(catalogue, slice_name))} base contradiction(s) on record, "
           f"{sum(1 for g in catalogue['gaps'] if gap_applies(g, slice_name))} data gap(s) in force"]
    placed = [(where, hit) for where, text in design_units(task_dir, context) for hit in scan_text(text, slice_name, catalogue)]
    try:
        piece = taskfiles.open_slice(context, universe_root)
    except SliceProblem as problem:
        piece = None
        out.append(f"  (records not read: {problem})")
    if piece is not None:
        ceo = ceo_slack_ids(piece, ref)
        for record in listed:
            row = piece.row(record["table"], record["id"]) if record["table"] in piece.tables else None
            if row is not None:
                placed += [(f"{record['table']} {record['id'][:44]}", hit) for hit in scan_record(piece, ref, catalogue, record["table"], row, ceo)]
        piece.close()
    placed += [(where, hit) for stage, where, text, table in written_units(task_dir, context, universe_root, references_dir)
               for hit in scan_text(text, slice_name, catalogue, kinds=STAGE_KINDS[stage](), table=table)]
    seen, open_ = {}, 0
    for where, hit in placed:
        seen.setdefault((hit["issue"] or hit["kind"], hit["kind"], hit["strict"], hit["note"]), []).append((where, hit))
    for (issue, _kind, strict, note), members in sorted(seen.items(), key=lambda item: (str(item[0][0]), item[0][1])):
        hit = members[0][1]
        soft = hit["kind"] == "name_spelling"
        ok, why = (True, "") if note or soft else (False, "a fact about the data") if strict else accepted(issue, lines_.get(issue), record_ids)
        state = "NOTE " if note else "WARN " if soft else "OK   " if ok else "BLOCK"
        open_ += state == "BLOCK"
        places = list(dict.fromkeys(w for w, _ in members))
        shown = ", ".join(places[:4]) + (f" and {len(places) - 4} more" if len(places) > 4 else "")
        out.append(f"  {state} {issue:<14} in {shown}: {hit['message'][:230]}")
        if not note and not strict:
            out.append(f"        decision map: {lines_[issue]['text'][:150] if issue in lines_ else '(no line)'}" + ("" if ok else f"   <- {why}"))
    unused = [i for i in lines_ if not any(k[0] == i for k in seen)]
    for issue in unused:
        out.append(f"  LINE  {issue:<14} is disposed of in the decision map but nothing in the task touches it now: {lines_[issue]['text'][:100]}")
    out += [f"  PROBLEM {p}" for p in problems]
    out.append(f"  {open_} to settle before the next portal round." if open_ else "  Nothing open. A line in the decision map is a claim: each one is yours to verify in the slice.")
    return "\n".join(out), open_


def locate(label, issue, tasks_dir=TASKS, universe_root=UNIVERSE, references_dir=REFERENCES, limit=10):
    """Search the task's own slice for one contradiction, each hit marked by whether the persona can read it. -> text"""
    import task_explore
    import visibility
    task_dir, context = taskfiles.open_task(label, tasks_dir)
    catalogue, ref = load(references_dir), reference.load(references_dir)
    conflict = next((c for c in catalogue["conflicts"] if c["id"] == issue.upper()), None)
    if conflict is None:
        raise taskfiles.TaskProblem(f"'{issue}' is not a contradiction id; they run B01 to B{len(catalogue['conflicts']):02d}")
    if conflict["slice"] > context["assignment"]["slice"]:
        raise taskfiles.TaskProblem(f"{conflict['id']} belongs to {conflict['slice']}, after this task's slice {context['assignment']['slice']}: "
                                    "never pull a row from a later slice")
    piece = taskfiles.open_slice(context, universe_root)
    a = context["assignment"]
    persona = visibility.Persona(piece, a["persona"]["name"], a["persona"]["email"])
    clock = piece.clock.strftime("%Y-%m-%dT%H:%M:%SZ")
    out = [f"{conflict['id']} ({conflict['slice']}, {conflict['date']}) {conflict['topic']}: {conflict['text']}", ""]
    queries = [f'"{q}"' for q in conflict["quotes"]] + [conflict["search"]]
    for query in queries:
        found, counts = task_explore.search(piece, persona, ref, query, None, clock, None, limit, True)
        out += [f"### {query}: {counts['yes']} visible, {counts['unsure']} unsure, {counts['no']} not visible to {a['persona']['name']}", ""]
        out += found or ["_no hits_"]
        out.append("")
    out.append("Both sides of a contradiction have to be on or before the slice clock and readable by the persona before a task builds on it. "
               "The local search ignores persona access: confirm each record with visibility.py.")
    piece.close()
    return "\n".join(out)


def catalogue_text(slice_name=None, references_dir=REFERENCES):
    catalogue = load(references_dir)
    out = ["Data gaps"]
    for gap in catalogue["gaps"]:
        if slice_name is None or gap_applies(gap, slice_name):
            out.append(f"  {gap['id']}  {gap['text']}")
    chosen = conflicts_at(catalogue, slice_name) if slice_name else catalogue["conflicts"]
    out.append(f"Base contradictions ({len(chosen)}" + (f" on record up to {slice_name}" if slice_name else "") + ")")
    for c in chosen:
        out.append(f"  {c['id']}  {c['slice']}  {c['date']}  {c['topic']}: {c['text']}")
    return "\n".join(out)


def main(argv):
    flags = [a for a in argv if a.startswith("--")]
    args = [a for a in argv if not a.startswith("--")]
    try:
        if "--validate" in flags:
            problems = validate()
            for problem in problems:
                print("PROBLEM " + problem)
            catalogue = load()
            print(f"{len(catalogue['gaps'])} data gaps, {len(catalogue['conflicts'])} base contradictions, {len(problems)} problems against guideline 03")
            return 1 if problems else 0
        if "--list" in flags:
            name = args[0].upper() if args else None
            if name and name not in SLICES:
                print(f"'{args[0]}' is not a slice; expected S1 to S5", file=sys.stderr)
                return 2
            print(catalogue_text(name))
            return 0
        if "--locate" in flags:
            if len(args) != 2:
                print(__doc__.strip().split("\n\n")[0], file=sys.stderr)
                return 2
            label, issue = (args[0], args[1]) if RX_ID.fullmatch(args[1].upper()) else (args[1], args[0])
            print(locate(label, issue))
            return 0
        if len(args) != 1:
            print(__doc__.strip().split("\n\n")[0], file=sys.stderr)
            return 2
        text, open_ = report(args[0])
        print(text)
        return 1 if open_ else 0
    except (taskfiles.TaskProblem, SliceProblem, reference.ReferenceProblem) as problem:
        print(f"STOP: {problem}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
