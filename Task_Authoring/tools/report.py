#!/usr/bin/env python3
"""Read an Eval Portal report as far as its format allows. It never raises on a report's content.

    python3 -I Task_Authoring/tools/report.py <file> [--json]      show what the reader finds; stores nothing

THIS READER IS A GUESS. No real PY-9 report existed when it was written. It looks for the things
the guidelines say a report or pass screen shows, and for common report shapes:

  review     a pass-screen line "PASS · /prompt · COMPLETE" (guideline 11 section 5), "review_version: prompt-…",
             a title such as "/prompt" or "Prompt Evaluation Report", the file name, the most-mentioned command
  verdict    "FINAL VERDICT: FAIL" (guideline 04 section 5), the pass-screen line, "Verdict: …", the file name
  details    EVP-XXXX-XXXX-XXXX code, attempt id, report hash, review version, Clock line, first timestamp
  scores     rows of a pipe table that carry a 1–5 score or PASS / FAIL
  findings   items under a heading such as "Issues Found"; table rows scored 1–2 or FAIL; lines that start with a
             severity word ("Major: …")

Every value says where it was read from. What cannot be read is left empty and listed in `notes`.
The stored report is the evidence; this output is an index to it. Fit the patterns to the first real
report and keep that report's quirks in learnings/.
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
RX_PASS_SCREEN = re.compile(rf"\b({_V})\s*[·•|—–-]\s*/({_R})\b(?:\s*[·•|—–-]\s*([A-Za-z]+))?", re.I)
RX_VERSION = re.compile(rf"review[_ ]version\W{{1,4}}(({_R})[\w.-]*)", re.I)
RX_TITLE = re.compile(rf"(?:^|[^\w/])/({_R})\b|\b(injection|prompt|hardness|oracle events?|oe|rubrics?)\s+"
                      r"(?:evaluation|review|report|quality|audit)\b", re.I)
RX_COMMAND = re.compile(rf"(?:^|[^\w/])/({_R})\b", re.I)
RX_FINAL = re.compile(rf"FINAL\s+VERDICT\W{{0,6}}({_V})\b", re.I)
RX_VERDICT = re.compile(rf"^\W*(?:overall\s+|final\s+)?(?:verdict|result|outcome)\W{{1,6}}({_V})\b", re.I | re.M)
RX_STATE = re.compile(r"\b(COMPLETE|INCOMPLETE|PARTIAL|BLOCKED)\b")
RX_EVP = re.compile(r"\bEVP-[A-Z0-9]{4}-[A-Z0-9]{4}-[A-Z0-9]{4}\b")
RX_ATTEMPT = re.compile(r"\battempt(?:[ _]id)?\b\W{0,4}([A-Za-z0-9][A-Za-z0-9_-]{5,})", re.I)
RX_HASH = re.compile(r"\b(report[ _]hash|sha-?256)\b\W{0,6}([0-9a-f]{8,64})\b", re.I)
RX_CLOCK = re.compile(r"^\W*Clock\W{1,3}(\S.*)$", re.M)
RX_TIME = re.compile(r"\b(20\d\d-\d\d-\d\d)[T ]\d\d:\d\d(?::\d\d)?")
RX_WHEN = re.compile(r"\b(reviewed|timestamp|generated|completed|created|finished|run at|date)\b", re.I)
RX_ISSUE_HEAD = re.compile(r"\b(issues?|findings?|problems?|violations?|errors?|defects?|failures?|what failed|"
                           r"required (?:fixes|changes)|blocking|must fix)\b", re.I)
RX_SEVERITY = re.compile(r"\b(major|moderate|minor|advisory|critical|blocker|blocking|non-fail|fail)\b", re.I)
RX_TAGGED = re.compile(r"^\W*\[?(major|moderate|minor|advisory|critical|blocker|non-fail|fail)\]?\s*[:—–-]\s+(\S.{7,})$",
                       re.I)
RX_BULLET = re.compile(r"^(\s*)(?:[-*•]|\d+[.)])\s+(\S.*)$")
RX_SCORE = re.compile(r"(?:[1-5](?:\s*/\s*5)?|PASS|FAIL|NON-FAIL)", re.I)
RX_NOTHING = re.compile(r"\W*(none|no issues?(?: found)?|n/?a|nil|nothing(?: found)?)\W*", re.I)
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
    return text, "text", notes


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
    if text.count("<") > 20 and re.search(r"<\s*(html|body|div|p|table|h[1-6])\b", text, re.I):
        body = re.sub(r"<(script|style)\b.*?</\1>", " ", text, flags=re.S | re.I)
        body = re.sub(r"<h([1-6])[^>]*>", lambda m: "\n" + "#" * int(m.group(1)) + " ", body, flags=re.I)
        body = re.sub(r"<li[^>]*>", "\n- ", body, flags=re.I)
        body = re.sub(r"</t[dh]>", " | ", body, flags=re.I)
        body = re.sub(r"<tr[^>]*>", "\n| ", body, flags=re.I)
        body = re.sub(r"<(br|/p|/div|/h[1-6]|/table|/ul|/ol)[^>]*>", "\n", body, flags=re.I)
        return html.unescape(re.sub(r"<[^>]+>", "", body)), "html", []
    return text, "markdown" if re.search(r"^#{1,6}\s|^\s*[-*]\s|\|.*\|", text, re.M) else "text", []


def _review(text, filename):
    seen = [m.group(1).lower() for m in RX_COMMAND.finditer(text)]
    counts = {r: seen.count(r) for r in REVIEWS if r in seen}
    m = RX_PASS_SCREEN.search(text)
    if m:
        return m.group(2).lower(), "pass-screen line", counts
    m = RX_VERSION.search(text)
    if m:
        return m.group(2).lower(), "review_version line", counts
    head = "\n".join([line for line in text.splitlines() if line.strip()][:40])
    m = RX_TITLE.search(head)
    if m:
        word = (m.group(1) or m.group(2)).lower()
        word = "oe" if word.startswith("oracle") else word.rstrip("s") if word.startswith("rubric") else word
        return word, "title", counts
    tokens = [t.rstrip("s") if t.startswith("rubric") else t for t in re.split(r"[^a-z]+", filename.lower())]
    named = [r for r in REVIEWS if r in tokens]
    if len(named) == 1:
        return named[0], "file name", counts
    top = sorted(counts.items(), key=lambda item: -item[1])
    if top and (len(top) == 1 or top[0][1] > top[1][1]):
        return top[0][0], "most-mentioned command (weak)", counts
    return None, None, counts


def _verdict_of(text, filename):
    lines = text.splitlines()

    def state_near(pos):
        at = text.count("\n", 0, pos)
        m = RX_STATE.search("\n".join(lines[max(0, at - 1):at + 3]))
        return m.group(1) if m else None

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
    bold = re.fullmatch(r"(?:\*\*|__)(.+?)(?:\*\*|__):?", stripped)
    if bold:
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
    return [c.strip() for c in stripped.strip("|").split("|")]


def _severity(text, context=None):
    m = RX_TAGGED.match(text) or re.match(r"^\W*[\[(](major|moderate|minor|advisory|critical|blocker|non-fail|fail)[\])]", text, re.I)
    if m:
        return m.group(1).lower()
    m = RX_SEVERITY.search(text[:160])
    return m.group(1).lower() if m else context


def _findings(text):
    """-> (findings, scores). Each finding: text, severity, where, line."""
    findings, scores, seen = [], [], set()

    def add(item, severity, where, line):
        item = norm(item)
        if len(item) < 8 or RX_NOTHING.fullmatch(item) or item.casefold() in seen:
            return
        seen.add(item.casefold())
        findings.append({"text": item[:1500], "truncated": len(item) > 1500, "severity": severity,
                         "where": where, "line": line})

    in_issues, issue_level, context, section = False, 0, None, None
    current, table_header = None, None

    def flush():
        nonlocal current
        if current:
            add(current[0], _severity(current[0], context), f"under '{section}'", current[1])
        current = None

    for number, line in enumerate(text.splitlines(), 1):
        heading = _heading(line)
        if heading:
            flush()
            level, title = heading
            table_header = None
            if RX_ISSUE_HEAD.search(title):
                in_issues, issue_level, section = True, level, title
                found = RX_SEVERITY.search(title)
                context = found.group(1).lower() if found else None
            elif in_issues and level > issue_level:
                found = RX_SEVERITY.search(title)
                context = found.group(1).lower() if found else context
                section = title
            else:
                in_issues, context = False, None
            continue
        cells = _cells(line)
        if cells:
            flush()
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c) and any(cells):
                continue
            if table_header is None:
                table_header = cells
                if not any(RX_SCORE.fullmatch(c) for c in cells):
                    continue
            score = next((c for c in cells if RX_SCORE.fullmatch(c)), None)
            joined = " | ".join(c for c in cells if c)
            if score:
                label = next((c for c in cells if c and not RX_SCORE.fullmatch(c)), "")
                scores.append({"dimension": label, "score": score, "line": number})
                low = score.upper() == "FAIL" or (score[0].isdigit() and int(score[0]) <= 2)
                if low:
                    add(joined, "fail", "scoring table", number)
            elif in_issues:
                add(joined, _severity(joined, context), f"under '{section}'", number)
            continue
        table_header = None
        if not line.strip():
            flush()
            continue
        bullet = RX_BULLET.match(line)
        if in_issues:
            if bullet:
                flush()
                current = [bullet.group(2), number]
            elif current:
                current[0] += " " + line.strip()
            else:
                current = [line.strip(), number]
            continue
        tagged = RX_TAGGED.match(bullet.group(2) if bullet else line)
        if tagged:
            add(tagged.group(0), tagged.group(1).lower(), "severity-tagged line", number)
    flush()
    return findings, scores


def parse(data, filename=""):
    """-> dict. Safe on any bytes: unreadable content gives empty fields and a note, never an exception."""
    result = {"format": None, "readable": False,
              "review": {"value": None, "from": None, "commands_seen": {}},
              "verdict": {"value": None, "from": None, "run_state": None, "counts_as_pass": None},
              "details": {}, "scores": [], "findings": [], "notes": []}
    try:
        text, fmt, notes = decode(data)
        result["format"], result["notes"] = fmt, notes
        review, review_from, counts = _review(text or "", filename)
        if text is None:
            verdict, verdict_from, state = _verdict_of("", filename)
            structured = []
        else:
            text, fmt, structured = _as_text(text)
            result["format"], result["readable"] = fmt, True
            review, review_from, counts = _review(text, filename)
            verdict, verdict_from, state = _verdict_of(text, filename)
        result["review"] = {"value": review, "from": review_from, "commands_seen": counts}
        passes = None
        if verdict == "PASS":
            passes = True
        elif verdict == "FAIL":
            passes = False
        elif verdict == "NON-FAIL":
            if review == "oe":
                result["notes"].append("NON-FAIL was read from an /oe report, which returns only PASS or FAIL "
                                       "(guideline 08 section 6): the reader has probably misread it")
            elif state == "COMPLETE":
                passes = True
            elif state:
                passes = False
            else:
                result["notes"].append("NON-FAIL passes only with a complete run; the run state was not found")
        result["verdict"] = {"value": verdict, "from": verdict_from, "run_state": state, "counts_as_pass": passes}
        if text:
            details = {}
            for name, rx in (("verification_code", RX_EVP), ("review_version", RX_VERSION), ("clock", RX_CLOCK)):
                m = rx.search(text)
                if m:
                    details[name] = (m.group(1) if m.groups() else m.group(0)).strip()
            attempt = next((m.group(1) for m in RX_ATTEMPT.finditer(text) if re.search(r"\d", m.group(1))), None)
            if attempt:
                details["attempt_id"] = attempt
            hashes = [{"label": m.group(1).lower(), "value": m.group(2).lower()} for m in RX_HASH.finditer(text)]
            if hashes:
                details["hashes"] = hashes[:12]
            # the report's own time: a timestamp on a line that says so, never the slice's Clock line
            for line in text.splitlines():
                m = RX_TIME.search(line)
                if m and RX_WHEN.search(line) and not RX_CLOCK.match(line):
                    details["timestamp"], details["date"] = m.group(0), m.group(1)
                    break
            result["details"] = details
            findings, result["scores"] = _findings(text)
            known = {f["text"].casefold() for f in findings}
            for item in structured:
                body = norm(item["text"])
                if len(body) >= 8 and body.casefold() not in known:
                    findings.append({"text": body[:1500], "truncated": len(body) > 1500,
                                     "severity": _severity(str(item["severity"] or ""), None) if item["severity"] else _severity(body),
                                     "where": "structured data", "line": None})
            for n, finding in enumerate(findings, 1):
                finding["n"] = n
            result["findings"] = findings
        if review is None:
            result["notes"].append("the review type was not found; pass --review")
        if verdict is None:
            result["notes"].append("the verdict was not found; pass --verdict")
        if result["readable"] and not result["findings"] and verdict in ("FAIL", "NON-FAIL"):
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
          f"verdict {result['verdict']['value']} ({result['verdict']['from']})")
    for name, value in result["details"].items():
        print(f"  {name}: {value}")
    for finding in result["findings"]:
        print(f"  {finding['n']:>2} [{finding['severity'] or '-'}] line {finding['line']}: {finding['text'][:140]}")
    for note in result["notes"]:
        print("  NOTE " + note)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
