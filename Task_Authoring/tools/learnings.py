#!/usr/bin/env python3
"""The learnings files: predictions.jsonl, candidate_rules.jsonl and the section format of LEARNINGS.md.

    python3 -I Task_Authoring/tools/learnings.py check              check all three files against their formats
    python3 -I Task_Authoring/tools/learnings.py section <label>    print an empty LEARNINGS.md section for a task

predictions.jsonl    one line per stored portal report: what the local checks predicted and what the portal returned,
                     keyed by the hash of the task file that was reviewed. Written by task_report.py.
candidate_rules.jsonl  one line per report finding that matched no register rule. Written by task_report.py.
LEARNINGS.md         one section per task, written when a report or a QC result teaches something.
"""

import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import LEARNINGS, TASKS, read_json, write_text_atomic  # noqa: E402

PREDICTIONS = "predictions.jsonl"
CANDIDATES = "candidate_rules.jsonl"
LEARNINGS_MD = "LEARNINGS.md"
REVIEWS = ("injection", "prompt", "hardness", "oe", "rubric")
VERDICTS = ("PASS", "NON-FAIL", "FAIL")
# the task file each review judges; its hash at filing time keys the prediction line
REVIEWED_FILE = {"injection": "01_Universe_Inject.sql", "prompt": "04_Prompt.txt",
                 "hardness": "06_PreCheck_Trajectories", "oe": "08_Oracle_Events.md", "rubric": "09_Rubrics.json"}
SECTION = re.compile(r"## (?P<label>[a-z0-9][a-z0-9_-]+) · (?P<slice>S[1-5]) · attempt (?P<attempt>\S.*?) · "
                     r"(?P<date>\d{4}-\d\d-\d\d)")
LESSON_FIELDS = ("Review", "What failed", "Evidence", "Root cause", "Fix that worked", "General rule")
FORMAT_HEADING = "## How to write a section"      # the one '##' heading in LEARNINGS.md that is not a task
SECTION_FORMAT = """\
## <task label> · S<n> · attempt <attempt id> · <YYYY-MM-DD>

### <n>. <the lesson in a few words>
- **Review:** /<review> round <n>, <PASS | NON-FAIL | FAIL> (or: QC score <n>)
- **What failed:** <what the report or reviewer flagged, in one or two sentences>
- **Evidence:** `tasks/<label>/portal_reports/<file>` (sha256 <first 12 characters>), finding <n>: "<its words>"
- **Root cause:** <why it happened: in the data, the prompt, the Oracle Events, the rubrics, or the process>
- **Fix that worked:** <what changed, and the report that shows the pass afterwards>
- **General rule:** `<rule id>` in rule_register.json (existing | new)
"""


def read_jsonl(path):
    path = Path(path)
    if not path.is_file():
        return []
    rows = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.strip():
            try:
                rows.append(json.loads(line))
            except ValueError as problem:
                raise ValueError(f"{path.name} line {number} is not valid JSON: {problem}") from None
    return rows


def write_jsonl(path, rows):
    write_text_atomic(path, "".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows))


def replace_rows(path, new_rows, same):
    """Drop the rows for which same(row) is true, then append new_rows. Other rows keep their order."""
    rows = [row for row in read_jsonl(path) if not same(row)]
    write_jsonl(path, rows + list(new_rows))


def prediction(task, slice_name, attempt_id, review, reviewed_file, reviewed_sha256, portal, local=None, at=None):
    """One predictions.jsonl line. `local` stays None until a local check for that review exists (Phase 3)."""
    agree = None
    if local and local.get("verdict") and portal.get("verdict"):
        agree = local["verdict"] == portal["verdict"]
    return {"schema": 1, "at": at, "task": task, "slice": slice_name, "attempt_id": attempt_id, "review": review,
            "reviewed_file": reviewed_file, "reviewed_sha256": reviewed_sha256, "local": local, "portal": portal,
            "agree": agree}


def check_prediction(row):
    problems = []
    for field in ("schema", "at", "task", "review", "reviewed_file", "reviewed_sha256", "local", "portal", "agree"):
        if field not in row:
            problems.append(f"missing '{field}'")
    if row.get("review") not in REVIEWS + (None,):
        problems.append(f"review is {row.get('review')!r}")
    portal = row.get("portal")
    if not isinstance(portal, dict) or not portal.get("report") or not re.fullmatch(r"[0-9a-f]{64}", str(portal.get("report_sha256", ""))):
        problems.append("portal needs 'report' and a 64-character 'report_sha256'")
    elif portal.get("verdict") not in VERDICTS + (None,):
        problems.append(f"portal.verdict is {portal.get('verdict')!r}")
    local = row.get("local")
    if local is not None and (not isinstance(local, dict) or local.get("verdict") not in VERDICTS + (None,)):
        problems.append("local must be null or an object with a verdict")
    sha = row.get("reviewed_sha256")
    if sha is not None and not re.fullmatch(r"[0-9a-f]{64}", str(sha)):
        problems.append("reviewed_sha256 must be null or 64 hex characters")
    return problems


def check_learnings_md(text):
    """Every '## ' section and its '### ' lessons follow SECTION_FORMAT. Fenced blocks are not read."""
    problems, body = [], re.sub(r"```.*?```", "", text, flags=re.S)
    parts = re.split(r"^(?=## )", body, flags=re.M)
    for part in parts[1:]:
        heading = part.splitlines()[0]
        if heading.strip() == FORMAT_HEADING:
            continue
        if not SECTION.fullmatch(heading.strip()):
            problems.append(f"section heading does not follow the format: {heading!r}")
            continue
        lessons = re.split(r"^(?=### )", part, flags=re.M)[1:]
        if not lessons:
            problems.append(f"{heading!r} has no '### ' lesson")
        for lesson in lessons:
            title = lesson.splitlines()[0]
            found = re.findall(r"^- \*\*(.+?):\*\*", lesson, flags=re.M)
            if found != list(LESSON_FIELDS):
                problems.append(f"{heading!r} / {title!r}: fields are {found}, expected {list(LESSON_FIELDS)}")
    return problems


def unfilled(text):
    """Lessons whose title or a field is still empty (as /task-archive leaves them). -> ['<section> / lesson <n>: <fields>']"""
    out, body = [], re.sub(r"```.*?```", "", text, flags=re.S)
    for part in re.split(r"^(?=## )", body, flags=re.M)[1:]:
        heading = part.splitlines()[0].strip()
        if heading == FORMAT_HEADING:
            continue
        for lesson in re.split(r"^(?=### )", part, flags=re.M)[1:]:
            title = lesson.splitlines()[0]
            empty = [name for name, value in re.findall(r"^- \*\*(.+?):\*\*(.*)$", lesson, flags=re.M) if not value.strip()]
            if not re.sub(r"^###\s*\d*\.?", "", title).strip():
                empty.insert(0, "title")
            if empty:
                out.append(f"{heading[3:]} / lesson {title[4:].strip() or '?'}: {', '.join(empty)}")
    return out


def section_skeleton(label, slice_name, attempt_id, date):
    lines = [f"## {label} · {slice_name} · attempt {attempt_id} · {date}", "", "### 1. "]
    lines += [f"- **{field}:** " for field in LESSON_FIELDS]
    return "\n".join(lines) + "\n"


def check_all(learnings_dir=LEARNINGS):
    learnings_dir, problems = Path(learnings_dir), []
    try:
        for i, row in enumerate(read_jsonl(learnings_dir / PREDICTIONS), 1):
            problems += [f"{PREDICTIONS} line {i}: {p}" for p in check_prediction(row)]
        for i, row in enumerate(read_jsonl(learnings_dir / CANDIDATES), 1):
            for field in ("status", "task", "report", "report_sha256", "finding", "excerpt"):
                if field not in row:
                    problems.append(f"{CANDIDATES} line {i}: missing '{field}'")
    except ValueError as problem:
        problems.append(str(problem))
    notes = learnings_dir / LEARNINGS_MD
    if notes.is_file():
        problems += [f"{LEARNINGS_MD}: {p}" for p in check_learnings_md(notes.read_text(encoding="utf-8"))]
    else:
        problems.append(f"{LEARNINGS_MD} is missing")
    return problems


def main(argv):
    if argv[:1] == ["check"]:
        problems = check_all()
        for problem in problems:
            print("PROBLEM " + problem)
        notes = LEARNINGS / LEARNINGS_MD
        for open_lesson in unfilled(notes.read_text(encoding="utf-8")) if notes.is_file() else []:
            print("TO WRITE " + open_lesson)
        print(f"{len(read_jsonl(LEARNINGS / PREDICTIONS))} prediction lines, "
              f"{len(read_jsonl(LEARNINGS / CANDIDATES))} candidate rules, {len(problems)} problems")
        return 1 if problems else 0
    if argv[:1] == ["section"] and len(argv) == 2:
        context = TASKS / argv[1] / "Working_Files" / "00_Task_Context.json"
        assigned = read_json(context)["assignment"] if context.is_file() else {}
        from common import now_utc
        print(section_skeleton(argv[1], assigned.get("slice") or "S?", assigned.get("attempt_id") or "?", now_utc()[:10]))
        return 0
    print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
