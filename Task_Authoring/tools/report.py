#!/usr/bin/env python3
"""Read an Eval Portal report as far as its layout allows. It never raises on a report's content.

    python3 -I Task_Authoring/tools/report.py <file> [--json]      show what the reader finds; stores nothing

The layouts it knows are those of 328 real reports from the earlier project on the same portal, and the report
fields the PY-9 review skills in claude/skills say they emit. No PY-9 report had been seen when this was written,
so every value says where it was read from, and what cannot be read is left empty and listed in `notes`.

  review     the title in the first 40 lines ("## PROMPT EVALUATION REPORT", "# /injection — …"), the file name
             ("<id>_1_prompt.md", "3_rubric_FAIL_r2.md"), fields only one review prints, a pass-screen line
  verdict    the last "### FINAL VERDICT: PASS | NON-FAIL | FAIL" heading; else a pass-screen line, a "Verdict:" line,
             the file name. Verdict words inside the text ("Persona: PASS (5)") are not headings and are ignored
  block      the "Name: value" lines under that heading: Score, Execution status, Gate decision, Gate reason,
             Difficulty, Completeness / Accuracy / Horizon score, Review policy, Eval version, the SHA-256 lines
  attempt    a 24-hex id at the start of the file name or after the word "attempt"
  findings   rows of an issues table (| # | Issue | Severity | Dimension |, | Row | Issue | Type | Severity |,
             | # | Step | Issue | Component | Effect |), "### F1 · Check C · FAIL: …" headings with their bullets,
             Fix List bullets ("- **R1** (Major, not atomic): …", cut before the suggested rewrite), score-table rows
             at 2 or below, and items under an issues heading. Advisory and unscored sections are kept apart.
             Rejected findings, the deep recheck and suggested rewrites are not findings.
  /hardness  its "F1." paragraphs are what the model got wrong, which is the point of the review, not defects of
             the task. They are returned as `observations`; the gate decision is the finding when it holds.

The stored report is the evidence; this output is an index to it.
"""

import html
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import norm  # noqa: E402

REVIEWS = ("injection", "prompt", "hardness", "oe", "rubric")
VERDICTS = ("PASS", "NON-FAIL", "FAIL")
MAX_TEXT = 4 * 1024 * 1024
MAGIC = ((b"\x89PNG\r\n\x1a\n", "png"), (b"\xff\xd8\xff", "jpeg"), (b"%PDF-", "pdf"), (b"PK\x03\x04", "zip"),
         (b"GIF8", "gif"), (b"RIFF", "riff"), (b"\x1f\x8b", "gzip"))
_R = "|".join(REVIEWS)
_V = r"NON[- ]?FAIL|PASS|FAIL"
FILE_KIND = {"0_injection": "injection", "1_prompt": "prompt", "1a_hardness": "hardness", "2_oe": "oe", "3_rubric": "rubric"}
RX_FILE_KIND = re.compile(r"(?i)(?:^|[_\s/])(0_injection|1_prompt|1a_hardness|2_oe|3_rubric)")
TITLES = (
    ("injection", re.compile(r"(?i)^#+\s*/injection\b|injection data-integrity review|INJECTION [A-Z ]*EVALUATION REPORT")),
    ("prompt", re.compile(r"(?i)^#+\s*/prompt\b|PROMPT EVALUATION REPORT|prompt quality review")),
    ("hardness", re.compile(r"(?i)^#+\s*/hardness\b|HARDNESS (?:EVALUATION )?REPORT|^#+\s*hardness (?:review|eval|report)")),
    ("oe", re.compile(r"(?i)^#+\s*/oe\b|\bOE EVALUATION REPORT|ORACLE EVENTS? (?:EVALUATION REPORT|REVIEW)")),
    ("rubric", re.compile(r"(?i)^#+\s*/rubric\b|RUBRIC EVALUATION REPORT|rubric quality (?:review|evaluat)")),
)
BLOCK_HINTS = (("gate decision", "hardness"), ("completeness score", "oe"), ("accuracy score", "oe"),
               ("reviewed json sha-256", "rubric"), ("reviewed oe sha-256", "oe"), ("reviewed prompt sha-256", "prompt"))
RX_PASS_SCREEN = re.compile(rf"\b({_V})\s*[·•|—–,-]\s*/({_R})\b(?:\s*[·•|—–-]\s*[^·•|\n]*?)?(?:\s*[·•|—–-]\s*(COMPLETE|PARTIAL|BLOCKED))?", re.I)
RX_VERSION = re.compile(rf"review[_ ]version\W{{1,4}}(({_R})[\w.-]*)", re.I)
RX_COMMAND = re.compile(rf"(?:^|[^\w/])/({_R})\b", re.I)
RX_FINAL_HEAD = re.compile(rf"(?m)^\s*#{{1,6}}\s*FINAL VERDICT[^:\n]*:\s*\**\s*({_V})\b")
RX_FINAL = re.compile(rf"(?m)^\W{{0,4}}FINAL\s+VERDICT\W{{0,6}}({_V})\b", re.I)
RX_VERDICT = re.compile(rf"^\W*(?:overall\s+|final\s+)?(?:verdict|result|outcome)\W{{1,6}}({_V})\b", re.I | re.M)
RX_STATE = re.compile(r"\b(COMPLETE|INCOMPLETE|PARTIAL|BLOCKED)\b")
RX_EVP = re.compile(r"\bEVP-[A-Z0-9]{4}-[A-Z0-9]{4}-[A-Z0-9]{4}\b")
RX_ATTEMPT24 = re.compile(r"(?i)\battempt\b[^\n]{0,12}?(?<![0-9a-f])([0-9a-f]{24})(?![0-9a-f])")
RX_ATTEMPT = re.compile(r"\battempt(?:[ _]id)?\b\W{0,4}([A-Za-z0-9][A-Za-z0-9_-]{5,})", re.I)
RX_HASH = re.compile(r"(?i)\b(reviewed (?:prompt|oes?|oracle events|json)|review context|prompt record|oe record|scoring record|"
                     r"eval release|report[ _]hash|sql)?\s*sha-?256\W{0,6}?([0-9a-f]{8,64})(?:(?:…|\.\.\.)([0-9a-f]{0,64}))?")
RX_REPORT_HASH = re.compile(r"(?i)\breport[ _]hash\W{0,6}([0-9a-f]{8,64})")
RX_FILE_HASH = re.compile(r"(?i)(01_Universe_Inject\.sql|04_Prompt\.txt|08_Oracle_Events\.md|09_Rubrics\.json)[^;|\n]{0,260}?"
                          r"sha-?256\W{0,6}?([0-9a-f]{8,64})")
RX_CLOCK = re.compile(r"(?m)^[\W|]*Clock\W{1,5}(\S[^|\n]*)")
RX_TIME = re.compile(r"\b(20\d\d-\d\d-\d\d)(?:[T ]\d\d:\d\d(?::\d\d)?)?")
# The review time is a label at the start of its line ("Reviewed at …", "Timestamp: …"), never a word inside a
# finding: a rubric title's "the created sheet" next to a record date is not when the review ran.
RX_WHEN = re.compile(r"^[\W|]*(reviewed|review time|review date|timestamp|generated|completed|created|finished|run at)\b", re.I)
RX_FIELD = re.compile(r"^\s*(?:[-*]\s+)?\**([A-Z][A-Za-z0-9 /@-]{1,40}?)\**\s*:\s*(\S.*?)\s*$")
RX_SEVERITY = re.compile(r"\b(major|moderate|minor|advisory|critical|blocker|blocking|non-fail|fail)\b", re.I)
RX_TAGGED = re.compile(r"^\W*\[?(major|moderate|minor|advisory|critical|blocker|non-fail|fail)\]?\s*[:—–-]\s+(\S.{7,})$", re.I)
RX_BULLET = re.compile(r"^(\s*)(?:[-*•]|\d+[.)])\s+(\S.*)$")
RX_SCORE = re.compile(r"\**(?:[1-5](?:\s*/\s*5)?|PASS(?: \(provisional\))?|FAIL|NON-FAIL|N/A)\**", re.I)
RX_NOTHING = re.compile(r"\W*(none\b.*|no (?:\w+ ){0,5}(?:issues?|defects?|findings?)\b.*|no changes needed\b.*|n/?a|nil|"
                        r"nothing(?: found)?)\W*", re.I)
RX_REF = re.compile(r"^\W*((?:R|OE ?|I|F|M|A|DR)\d+(?:\s*[–-]\s*(?:R|OE ?)?\d+)?)\b")
RX_F_HEAD = re.compile(r"^[A-Z]{1,2}-?\d+\s*(?:[·—–:(-]|\b)")
NEUTRAL = re.compile(r"(?i)^(?:\d+\.\s*)?(?:phase \d|structural validation|per-rubric quality|set-level quality|scoring\b|"
                     r"format & standardization|pre-verdict|checks? [a-c]\b|final verdict|final summary|lint\b|task:|persona:|"
                     r"assigned |total rubrics|current demonstrated)")
ISSUES = re.compile(r"(?i)\bissues? found\b|\ball findings\b|^(?:\d+\.\s*)?findings\b|\bfix list\b|\bproblems?\b|\bdefects?\b|"
                    r"\bwhat failed\b|\bviolations?\b|\bmissing outcomes\b")
ADVISORY = re.compile(r"(?i)\badvisor(?:y|ies)\b|not scored|no score impact|advice only|not failing|do not affect the verdict")
# PY-9 /injection (injection-static-v2) puts an advisory inside a Check section as a bold "A-1 ADVISORY (...)" lead
RX_ID_ADVISORY = re.compile(r"^\**\s*[A-Z]{1,2}-?\d+\s+ADVISORY\b")
RX_BASE_NOTE = re.compile(r"(?i)^\**\s*known base issues\b")
SKIP = re.compile(r"(?i)deep recheck|rejected findings|recommended (?:improvements|fixes)|worth a look|readability|notes for qm|"
                  r"requirement (?:ledger|map)|checklist|^(?:\d+\.\s*)?scope\b|\blimits\b|next action|stage dependencies|"
                  r"operation ledger|changes since|issue tally|unique ground truth comparison|score rationale|run provenance|"
                  r"input / authority|sources read|independent verification|correct work|prior findings|resolution\b|"
                  r"changed records|\banalysis\b|what changed")
ISSUE_KEYS = re.compile(r"issue|finding|error|violation|problem|defect", re.I)
TEXT_KEYS = ("description", "message", "text", "detail", "details", "issue", "finding", "reason", "summary", "title")


def _verdict(token):
    token = re.sub(r"[ -]", "", token.upper())
    return "NON-FAIL" if token == "NONFAIL" else token


def decode(data):
    """bytes -> (text or None, format, notes)"""
    notes = []
    if not data:
        return None, "empty", ["the file is empty"]
    for magic, kind in MAGIC:
        if data.startswith(magic):
            return None, f"binary:{kind}", [f"a {kind} file; it is stored but cannot be read as text"]
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        text = data.decode("utf-16", errors="replace")
    else:
        try:
            text = data.decode("utf-8-sig")
        except UnicodeDecodeError:
            if b"\x00" in data[:8192]:
                return None, "binary:unknown", ["not text; it is stored but cannot be read"]
            text = data.decode("latin-1")
            notes.append("not valid UTF-8; read as Latin-1")
    if "\x00" in text[:8192]:
        return None, "binary:unknown", ["not text; it is stored but cannot be read"]
    if len(text) > MAX_TEXT:
        text = text[:MAX_TEXT]
        notes.append(f"only the first {MAX_TEXT // (1024 * 1024)} MB were read")
    return text.replace("\r\n", "\n"), "text", notes


def _json_lines(value, path=""):
    if isinstance(value, dict):
        for name, item in value.items():
            yield from _json_lines(item, f"{path}.{name}" if path else str(name))
    elif isinstance(value, list):
        for i, item in enumerate(value):
            yield from _json_lines(item, f"{path}[{i}]")
    elif value is not None:
        yield f"{path.rsplit('.', 1)[-1]}: {value}"


def _json_findings(value, under=False, out=None):
    out = [] if out is None else out
    if isinstance(value, dict):
        for name, item in value.items():
            _json_findings(item, under or bool(ISSUE_KEYS.search(str(name))) and isinstance(item, list), out)
    elif isinstance(value, list):
        for item in value:
            if under and isinstance(item, str) and item.strip():
                out.append({"text": item.strip(), "severity": None})
            elif under and isinstance(item, dict):
                text = " — ".join(str(item[k]).strip() for k in TEXT_KEYS if isinstance(item.get(k), str) and item[k].strip())
                severity = next((str(item[k]) for k in ("severity", "level", "rating") if item.get(k)), None)
                if text:
                    out.append({"text": text, "severity": severity})
            else:
                _json_findings(item, under, out)
    return out


def _as_text(text):
    """-> (plain text for the line patterns, format, findings already found in structured data)"""
    stripped = text.lstrip()
    if stripped[:1] in "{[":
        try:
            data = json.loads(stripped)
        except ValueError:
            data = None
        if isinstance(data, (dict, list)):
            return "\n".join(_json_lines(data)), "json", _json_findings(data)
    if text.count("<") > 20 and re.search(r"<\s*(html|body|div|p|table|h[1-6])\b", text, re.I) and not re.search(r"(?m)^#{1,6}\s", text):
        body = re.sub(r"<(script|style)\b.*?</\1>", " ", text, flags=re.S | re.I)
        body = re.sub(r"<h([1-6])[^>]*>", lambda m: "\n" + "#" * int(m.group(1)) + " ", body, flags=re.I)
        body = re.sub(r"<li[^>]*>", "\n- ", body, flags=re.I)
        body = re.sub(r"</t[dh]>", " | ", body, flags=re.I)
        body = re.sub(r"<tr[^>]*>", "\n| ", body, flags=re.I)
        body = re.sub(r"<(br|/p|/div|/h[1-6]|/table|/ul|/ol)[^>]*>", "\n", body, flags=re.I)
        return html.unescape(re.sub(r"<[^>]+>", "", body)), "html", []
    return text, "markdown" if re.search(r"^#{1,6}\s|^\s*[-*]\s|\|.*\|", text, re.M) else "text", []


def _strip_fences(text):
    """The text with fenced code blocks blanked out (line count kept), so a quoted report is not read as this one."""
    out, inside = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            inside = not inside
            out.append("")
        else:
            out.append("" if inside else line)
    return "\n".join(out)


def _block(text):
    """The "Name: value" lines under the last FINAL VERDICT heading. -> ({lower-cased name: value}, heading match or None)"""
    heads = list(RX_FINAL_HEAD.finditer(text))
    if not heads:
        return {}, None
    fields = {}
    for line in text[heads[-1].end():].split("\n")[1:60]:
        if re.match(r"^\s*#{1,6}\s", line) or re.match(r"^\s*\*\*[A-Z]", line) and ":**" in line:
            break
        m = RX_FIELD.match(line)
        if m:
            fields.setdefault(m.group(1).strip().lower(), m.group(2).strip())
    return fields, heads[-1]


def _review(text, filename, block):
    seen = [m.group(1).lower() for m in RX_COMMAND.finditer(text)]
    counts = {r: seen.count(r) for r in REVIEWS if r in seen}
    for line in [ln for ln in text.split("\n") if ln.strip()][:40]:
        for kind, rx in TITLES:
            if rx.search(line):
                return kind, "title", counts
    m = RX_FILE_KIND.search(filename)
    if m:
        return FILE_KIND[m.group(1).lower()], "file name", counts
    for name, kind in BLOCK_HINTS:
        if name in block:
            return kind, f"the verdict block's '{name}' line", counts
    m = RX_PASS_SCREEN.search(text)
    if m:
        return m.group(2).lower(), "pass-screen line", counts
    m = RX_VERSION.search(text)
    if m:
        return m.group(2).lower(), "review_version line", counts
    tokens = [t.rstrip("s") if t.startswith("rubric") else t for t in re.split(r"[^a-z]+", filename.lower())]
    named = [r for r in REVIEWS if r in tokens]
    if len(named) == 1:
        return named[0], "file name", counts
    top = sorted(counts.items(), key=lambda item: -item[1])
    if top and (len(top) == 1 or top[0][1] > top[1][1]):
        return top[0][0], "most-mentioned command (weak)", counts
    return None, None, counts


def _verdict_of(text, filename, block, head):
    lines = text.split("\n")

    def state_near(pos):
        at = text.count("\n", 0, pos)
        m = RX_STATE.search("\n".join(lines[max(0, at - 1):at + 3]))
        return m.group(1) if m else None

    if head:
        state = RX_STATE.search(block.get("execution status", ""))
        return _verdict(head.group(1)), "FINAL VERDICT heading", state.group(1) if state else None
    found = list(RX_FINAL.finditer(text))
    if found:
        return _verdict(found[-1].group(1)), "FINAL VERDICT line", state_near(found[-1].start())
    m = RX_PASS_SCREEN.search(text)
    if m:
        return _verdict(m.group(1)), "pass-screen line", (m.group(3) or "").upper() or state_near(m.start())
    found = list(RX_VERDICT.finditer(text))
    if found:
        return _verdict(found[-1].group(1)), "verdict line", state_near(found[-1].start())
    m = re.search(r"(?:^|[_\W])(NON-?FAIL|PASS|FAIL)\d*(?=[_.\W]|$)", filename)
    if m:
        return _verdict(m.group(1)), "file name", None
    return None, None, None


def _heading(line):
    """-> (level, title) for a heading line, else None. Markdown headings keep their level; others are level 9."""
    m = re.match(r"^\s{0,3}(#{1,6})\s+(\S.*?)\s*#*\s*$", line)
    if m:
        return len(m.group(1)), m.group(2).strip("*_ ")
    stripped = line.strip()
    bold = re.fullmatch(r"(?:\*\*|__)([^*_]+?)(?:\*\*|__):?", stripped)
    if bold and len(stripped) <= 90:
        return 9, bold.group(1).strip(": ")
    if 3 < len(stripped) <= 70 and not RX_BULLET.match(line) and "|" not in stripped:
        if stripped.endswith(":") and stripped.count(" ") <= 7:
            return 9, stripped.rstrip(":")
        if stripped == stripped.upper() and re.search(r"[A-Z]{3}", stripped) and not re.search(r"[.!?]$", stripped):
            return 9, stripped
    return None


def _cells(line):
    stripped = line.strip()
    if stripped.count("|") < 2:
        return None
    return [re.sub(r"<br\s*/?>", " ", c).strip() for c in stripped.strip("|").split("|")]


def _severity(text, context=None):
    m = RX_TAGGED.match(text) or re.match(r"^\W*[\[(](major|moderate|minor|advisory|critical|blocker|non-fail|fail)\b", text, re.I)
    if m:
        return m.group(1).lower()
    m = RX_SEVERITY.search(text[:200])
    return m.group(1).lower() if m else context


def _column(header, *names):
    """Index of the first header cell that is, or starts with, one of the names; earlier names win."""
    plain = [title.strip("* ").casefold() for title in header]
    for name in names:
        for i, title in enumerate(plain):
            if title == name or title.startswith(name):
                return i
    return None


def _findings(text, review):
    """-> (findings, advisories, scores, observations, unscored section titles)"""
    findings, advisories, scores, observations, unscored, seen = [], [], [], [], [], {}

    def add(item, severity, where, line, advisory=False):
        item = norm(re.sub(r"\*\*|`", "", item))
        item = re.split(r"\s+(?:Fix|Smallest fix|Suggested fix|Suggested rewrite)\s*:", item, maxsplit=1)[0].strip()
        if len(item) < 8 or RX_NOTHING.fullmatch(item):
            return
        low = (severity or "").lower() or None
        ref = RX_REF.match(item)
        keys = [("text", item.casefold())] + ([("ref", re.sub(r"\s+", "", ref.group(1)).upper())] if ref else [])
        earlier = next((seen[k] for k in keys if k in seen), None)
        if earlier is not None:
            if earlier["severity"] is None and low:           # the same row again, this time with its severity
                earlier["severity"] = low
            return
        entry = {"text": item[:1500], "truncated": len(item) > 1500, "severity": low, "where": where, "line": line}
        for k in keys:
            seen[k] = entry
        (advisories if advisory or low in ("advisory", "—", "-") else findings).append(entry)

    stack, current, table = [], None, None      # stack of (level, mode, title, kind, severity the heading gives)

    def top(i, default=None):
        return stack[-1][i] if stack else default

    def flush():
        nonlocal current
        if current:
            body, at, severity, kind = current
            if kind == "observation":
                observations.append({"text": norm(re.sub(r"\*\*|`", "", body))[:1200], "line": at})
            else:
                add(body, severity or _severity(body, top(4)), f"under '{top(2, '')}'", at, advisory=(top(1) == "advisory"))
        current = None

    for number, line in enumerate(text.split("\n"), 1):
        if re.fullmatch(r"\s*[-*_]{3,}\s*", line):                # a horizontal rule ends whatever was open
            flush()
            table = None
            continue
        heading = _heading(line)
        if heading:
            flush()
            level, name = heading
            table = None
            while stack and stack[-1][0] >= level:
                stack.pop()
            inherited = top(1)
            kind = "section"
            if RX_F_HEAD.match(name) and review != "hardness" and (inherited in ("issues", "advisory") or re.search(r"\bFAIL\b", name)):
                new, kind = (inherited if inherited == "advisory" else "issues"), "finding"
                current = [name, number, _severity(name, "fail" if re.search(r"\bFAIL\b", name) else None), "finding"]
            elif SKIP.search(name):
                new = "skip"
                if re.search(r"(?i)worth a look|not scored|notes for qm|readability", name):
                    unscored.append(name)
            elif ADVISORY.search(name):
                new = "advisory"
            elif NEUTRAL.search(name):
                new = None
            elif ISSUES.search(name):
                new, kind = "issues", ("fixlist" if re.search(r"(?i)fix list", name) else "section")
            elif inherited in ("issues", "advisory", "skip"):
                new, kind = inherited, top(3)
                if inherited == "issues" and re.fullmatch(r"(?:R|M|OE ?)\d+\b.*", name):
                    kind = "finding"                      # a per-row sub-heading under All Findings
                    current = [name, number, None, "finding"]
            else:
                new = None
            given = RX_SEVERITY.fullmatch(name.strip(" :").split(" (")[0])
            stack.append((level, new, name, kind, given.group(1).lower() if given else top(4)))
            continue
        mode, kind = top(1), top(3)
        cells = _cells(line)
        if cells:
            if current and current[3] != "finding":
                flush()
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c) and any(cells):
                continue
            if table is None:
                table = {"header": cells, "issue": _column(cells, "issue", "finding", "problem", "defect"),
                         "severity": _column(cells, "severity"), "effect": _column(cells, "effect"), "type": _column(cells, "type"),
                         "ref": _column(cells, "row", "step", "#"), "dimension": _column(cells, "dimension", "component"),
                         "score": _column(cells, "score", "result"), "label": _column(cells, "sub-dimension", "check", "dimension"),
                         "note": _column(cells, "justification", "evidence", "resolution", "note", "comment", "reason")}
                continue
            if mode == "skip":
                continue
            if len(cells) < len(table["header"]):
                cells = cells + [""] * (len(table["header"]) - len(cells))

            def cell(name):
                return cells[table[name]].strip() if table[name] is not None and table[name] < len(cells) else ""

            if table["issue"] is not None and (table["severity"] is not None or table["effect"] is not None or mode in ("issues", "advisory")):
                flush()
                ref, body = cell("ref").strip("* "), cell("issue")
                lead = ref if ref and ref not in ("—", "-") and not re.fullmatch(r"\d+", ref) and ref not in body else ""
                extra = " · ".join(x for x in (cell("type"), cell("dimension")) if x and x not in ("—", "-"))
                rated = cell("severity") or cell("effect")
                found = RX_SEVERITY.search(rated)
                low = found.group(1).lower() if found else ("advisory" if rated.strip("* ") in ("—", "-") else None)
                add((f"{lead}: " if lead else "") + body + (f" [{extra}]" if extra else ""), low,
                    f"issues table under '{top(2, '')}'", number, advisory=(mode == "advisory"))
            elif table["score"] is not None:
                score = cell("score").strip("* ")
                if RX_SCORE.fullmatch(score or ""):
                    label = (cell("label") or next((c for c in cells if c and not RX_SCORE.fullmatch(c)), "")).strip("* ")
                    scores.append({"dimension": label, "score": score, "line": number})
                    if score.upper() == "FAIL" or (score[:1].isdigit() and int(score[0]) <= 2):
                        add(f"{label} scored {score}: {cell('note')}", "fail", "scoring table", number)
            elif mode in ("issues", "advisory") and kind == "section":
                flush()
                joined = " | ".join(c for c in cells if c)
                add(joined, _severity(joined, top(4)), f"under '{top(2, '')}'", number, advisory=(mode == "advisory"))
            continue
        table = None
        if not line.strip():
            if current and current[3] == "observation":
                flush()
            elif current and kind != "finding":
                flush()
            continue
        bullet = RX_BULLET.match(line)
        body = bullet.group(2) if bullet else line.strip()
        if review == "hardness" and re.match(r"^\*\*F\d+[.:]", body) and mode != "skip":
            flush()
            current = [body, number, None, "observation"]
            continue
        if current and current[3] == "observation":
            current[0] += " " + body
            continue
        if mode in ("issues", "advisory"):
            starts_item = bool(RX_REF.match(re.sub(r"^\*\*", "", body))) or bool(RX_TAGGED.match(body))
            if kind == "finding":                               # everything under a finding's own heading belongs to it
                if not re.match(r"^\**(?:Smallest fix|Fix|Suggested|Recommended)", body) and current and len(current[0]) < 1400:
                    current[0] += " " + body
            elif kind == "fixlist":
                if bullet and (starts_item or re.match(r"^\**All \d+", body)):
                    flush()
                    current = [body, number, None, "finding"]
                elif current and not bullet:
                    current[0] += " " + body
                elif not bullet:
                    pass                                        # the list's introduction
                elif bullet.group(1) and current:
                    current[0] += " " + body
            elif bullet and not bullet.group(1):
                flush()
                current = [body, number, None, "finding"]
            elif RX_BASE_NOTE.match(body):                     # "**Known base issues:** none ...": a note, not an item
                flush()
            elif starts_item or re.match(r"^\*\*[^*]+\*\*", body):
                flush()
                current = [body, number, None, "finding"]
            elif current:
                current[0] += " " + body
            continue
        if mode == "skip":
            continue
        if RX_ID_ADVISORY.match(body):                          # "**A-1 ADVISORY (...):**" inside a neutral Check section
            flush()
            add(body, "advisory", f"advisory paragraph under '{top(2, '')}'", number, advisory=True)
            continue
        tagged = RX_TAGGED.match(body)
        if tagged:
            add(tagged.group(0), tagged.group(1).lower(), "severity-tagged line", number)
    flush()
    return findings, advisories, scores, observations, unscored


def parse(data, filename=""):
    """-> dict. Safe on any bytes: unreadable content gives empty fields and a note, never an exception."""
    result = {"format": None, "readable": False,
              "review": {"value": None, "from": None, "commands_seen": {}},
              "verdict": {"value": None, "from": None, "run_state": None, "counts_as_pass": None},
              "details": {}, "scores": [], "findings": [], "advisories": [], "observations": [], "unscored_sections": [],
              "notes": []}
    try:
        text, fmt, notes = decode(data)
        result["format"], result["notes"] = fmt, notes
        structured = []
        if text is not None:
            text, fmt, structured = _as_text(text)
            result["format"], result["readable"] = fmt, True
        clean = _strip_fences(text or "")
        block, head = _block(clean)
        review, review_from, counts = _review(clean, filename, block)
        verdict, verdict_from, state = _verdict_of(clean, filename, block, head)
        result["review"] = {"value": review, "from": review_from, "commands_seen": counts}
        passes = None
        if verdict == "PASS":
            passes = True
        elif verdict == "FAIL":
            passes = False
        elif verdict == "NON-FAIL":
            if state == "COMPLETE":
                passes = True
            elif state:
                passes = False
            else:
                result["notes"].append("NON-FAIL passes only with a complete run; the run state was not found")
            if review == "oe":
                passes = None
                result["notes"].append("NON-FAIL on /oe: guideline 08 says /oe returns only PASS or FAIL, while the PY-9 /oe skill scores "
                                       "5, 3 or 2 (register conflict 'oe-nonfail'). Whether this counts as a pass is not settled")
        result["verdict"] = {"value": verdict, "from": verdict_from, "run_state": state, "counts_as_pass": passes}
        if text:
            details = {}
            if block:
                details["block"] = block
                for name in ("score", "gate decision", "gate reason", "difficulty", "completeness score", "accuracy score",
                             "horizon score", "review policy", "eval version", "trajectory cleanliness", "path feasibility",
                             "task solvability", "assessment version"):
                    if name in block:
                        details[name.replace(" ", "_")] = block[name]
            for name, rx in (("verification_code", RX_EVP), ("review_version", RX_VERSION), ("clock", RX_CLOCK)):
                m = rx.search(clean)
                if m:
                    details[name] = (m.group(1) if m.groups() else m.group(0)).strip(" `|")
            named = re.match(r"^([0-9a-f]{24})_", filename)
            inside = RX_ATTEMPT24.search(clean)
            loose = next((m.group(1) for m in RX_ATTEMPT.finditer(clean) if re.search(r"\d", m.group(1))), None)
            attempt = (inside.group(1) if inside else None) or (named.group(1) if named else None) or loose
            if attempt:
                details["attempt_id"] = attempt
            if inside and named and inside.group(1) != named.group(1):
                result["notes"].append(f"the file name carries attempt {named.group(1)} but the text says {inside.group(1)}")
            hashes = [{"label": (m.group(1) or "sha-256").lower(), "value": m.group(2).lower()} for m in RX_HASH.finditer(clean)]
            hashes += [{"label": "report hash", "value": m.group(1).lower()} for m in RX_REPORT_HASH.finditer(clean)]
            if hashes:
                details["hashes"] = hashes[:16]
            reviewed = {}
            for m in RX_FILE_HASH.finditer(clean):
                reviewed.setdefault(m.group(1), m.group(2).lower())
            for label, name in (("reviewed prompt", "04_Prompt.txt"), ("reviewed json", "09_Rubrics.json"), ("reviewed oe", "08_Oracle_Events.md"),
                                ("reviewed oes", "08_Oracle_Events.md"), ("reviewed oracle events", "08_Oracle_Events.md"), ("sql", "01_Universe_Inject.sql")):
                hit = next((h["value"] for h in hashes if h["label"] == label), None)
                if hit:
                    reviewed[name] = hit
            if reviewed:
                details["reviewed_hashes"] = reviewed
            for line in clean.split("\n"):
                m = RX_TIME.search(line)
                if m and RX_WHEN.search(line) and not RX_CLOCK.match(line):
                    details["timestamp"], details["date"] = m.group(0), m.group(1)
                    break
            result["details"] = details
            findings, advisories, scores, observations, unscored = _findings(clean, review)
            known = {f["text"].casefold() for f in findings}
            for item in structured:
                body = norm(item["text"])
                if len(body) >= 8 and body.casefold() not in known:
                    findings.append({"text": body[:1500], "truncated": len(body) > 1500,
                                     "severity": _severity(str(item["severity"] or ""), None) if item["severity"] else _severity(body),
                                     "where": "structured data", "line": None})
            if review == "hardness":
                observations = observations + [{"text": f["text"], "line": f["line"]} for f in findings]
                findings = []
                if verdict == "FAIL" and (block.get("gate decision") or block.get("gate reason")):
                    findings.append({"text": f"Gate decision: {block.get('gate decision', '?')} · Gate reason: {block.get('gate reason', '?')}"
                                             + (f" · Difficulty: {block['difficulty']}" if block.get("difficulty") else "")
                                             + (f" · Trajectory cleanliness: {block['trajectory cleanliness']}" if block.get("trajectory cleanliness") else ""),
                                     "truncated": False, "severity": "fail", "where": "verdict block", "line": None})
            for n, finding in enumerate(findings, 1):
                finding["n"] = n
            result.update(findings=findings, advisories=advisories, scores=scores, observations=observations,
                          unscored_sections=unscored)
        if review is None:
            result["notes"].append("the review type was not found; pass --review")
        if verdict is None:
            result["notes"].append("the verdict was not found; pass --verdict")
        if result["readable"] and not result["findings"] and verdict in ("FAIL", "NON-FAIL") and review != "hardness":
            result["notes"].append("no findings were recognised in a report that did not pass; read the stored file")
    except Exception as problem:  # the report is evidence: a reader bug must not stop it being filed
        result["notes"].append(f"the reader stopped on this content ({type(problem).__name__}: {problem}); "
                               "the file is still stored unchanged")
    return result


def main(argv):
    paths = [a for a in argv if not a.startswith("--")]
    if len(paths) != 1 or not Path(paths[0]).is_file():
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    result = parse(Path(paths[0]).read_bytes(), Path(paths[0]).name)
    if "--json" in argv:
        print(json.dumps(result, indent=1, ensure_ascii=False))
        return 0
    print(f"format {result['format']}   review {result['review']['value']} ({result['review']['from']})   "
          f"verdict {result['verdict']['value']} ({result['verdict']['from']})   run {result['verdict']['run_state']}")
    for name, value in result["details"].items():
        if name != "block":
            print(f"  {name}: {value}")
    for finding in result["findings"]:
        print(f"  {finding['n']:>2} [{finding['severity'] or '-'}] line {finding['line']}: {finding['text'][:150]}")
    print(f"  advisories {len(result['advisories'])}, observations {len(result['observations'])}, score rows {len(result['scores'])}")
    for note in result["notes"]:
        print("  NOTE " + note)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
