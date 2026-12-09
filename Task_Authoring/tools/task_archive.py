#!/usr/bin/env python3
"""/task-archive <label>: close a task, move it to tasks/_completed/ and open its section in LEARNINGS.md.

    python3 -I Task_Authoring/tools/task_archive.py <label>                      a submitted task
    python3 -I Task_Authoring/tools/task_archive.py <label> --as skipped --because "<reason>"

A task is archived as submitted only when /task-status says everything passes on the current files.
Anything else needs `--as skipped` or `--as abandoned` with the reason, which is written into the section.

It adds one section to learnings/LEARNINGS.md in that file's format, with one lesson per portal round that
did not pass. The facts are filled in from the stored reports (the review, the round, the verdict, the report
file and its hash, the register rules its findings matched). What failed, the root cause, the fix that worked
and the general rule are left for you and Claude to write: a program cannot know them.
Nothing is deleted. The folder is moved whole, reports and run files included.
"""

import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate  # noqa: E402
import learnings  # noqa: E402
import taskfiles  # noqa: E402
from common import LEARNINGS, TASKS, now_utc, read_json, rel, write_text_atomic  # noqa: E402

MARKER = "<!-- task sections start below this line, newest first -->"


class Refused(Exception):
    """Nothing was moved or written."""


def section(label, context, index, outcome, because, date):
    assigned = context.get("assignment") or {}
    lines = [f"## {label} · {assigned.get('slice') or 'S?'} · attempt {assigned.get('attempt_id') or 'not recorded'} · {date}", ""]
    if outcome != "submitted":
        lines += [f"Archived as **{outcome}**: {because}", ""]
    failed = [r for r in index.get("reports", []) if r.get("counts_as_pass") is not True]
    rounds = {}
    for r in index.get("reports", []):
        rounds[r.get("review")] = rounds.get(r.get("review"), 0) + 1
    lines += ["Portal rounds: " + (", ".join(f"/{k} {v}" for k, v in rounds.items() if k) or "none filed") + ".", ""]
    if not failed:
        failed = [None]
    for n, record in enumerate(failed, 1):
        if record is None:
            lines += ["### 1. No round failed", "", "- **Review:** every filed review passed on its first round",
                      "- **What failed:** nothing", "- **Evidence:** the stored reports in `portal_reports/`"]
        else:
            matched = sorted({f["match"]["rule"] for f in record.get("findings", []) if f.get("match")})
            lines += [f"### {n}. ", "", f"- **Review:** /{record.get('review')} round {record.get('round')}, {record.get('verdict')}",
                      "- **What failed:** ",
                      f"- **Evidence:** `tasks/_completed/{label}_{date}/{record['file']}` (sha256 {record['sha256'][:12]}), "
                      f"{len(record.get('findings', []))} finding(s)" + (f"; matched rules: {', '.join(matched)}" if matched else "")]
        lines += ["- **Root cause:** ", "- **Fix that worked:** ", "- **General rule:** ", ""]
    return "\n".join(lines)


def archive(label, outcome="submitted", because="", tasks_dir=TASKS, learnings_dir=LEARNINGS, now=None):
    """-> (new folder, section text). Raises Refused before anything changes."""
    tasks_dir, learnings_dir = Path(tasks_dir), Path(learnings_dir)
    if outcome not in ("submitted", "skipped", "abandoned"):
        raise Refused("--as takes submitted, skipped or abandoned")
    try:
        found = gate.status(label, tasks_dir)
    except taskfiles.TaskProblem as problem:
        raise Refused(str(problem)) from None
    if outcome == "submitted" and not found["ready_to_submit"]:
        raise Refused(f"{label} is not ready to submit: {found['next']}. Finish it, or archive it with --as skipped --because \"<reason>\".")
    if outcome != "submitted" and not because.strip():
        raise Refused("say why: --because \"<reason>\"")
    date = (now or now_utc())[:10]
    task_dir = tasks_dir / label
    target = tasks_dir / "_completed" / f"{label}_{date}"
    if target.exists():
        raise Refused(f"{rel(target)} already exists")
    notes = learnings_dir / learnings.LEARNINGS_MD
    text = notes.read_text(encoding="utf-8") if notes.is_file() else ""
    if MARKER not in text:
        raise Refused(f"{rel(notes)} has lost its marker line ('{MARKER}'); put it back above the task sections")
    context = read_json(task_dir / taskfiles.CONTEXT)
    index = read_json(task_dir / gate.INDEX) if (task_dir / gate.INDEX).is_file() else {"reports": []}
    block = section(label, context, index, outcome, because.strip(), date)
    head, tail = text.split(MARKER, 1)
    tail = tail.replace("\nNo tasks recorded yet.\n", "\n")
    updated = head + MARKER + "\n\n" + block + tail.lstrip("\n")
    problems = learnings.check_learnings_md(updated)
    if problems:
        raise Refused("the new section would not pass the format check: " + "; ".join(problems[:3]))
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(task_dir), str(target))
    write_text_atomic(notes, updated)
    return target, block


def main(argv):
    labels = [a for i, a in enumerate(argv) if not a.startswith("--") and (i == 0 or argv[i - 1] not in ("--as", "--because"))]
    if len(labels) != 1:
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    outcome = argv[argv.index("--as") + 1] if "--as" in argv[:-1] else "submitted"
    because = argv[argv.index("--because") + 1] if "--because" in argv[:-1] else ""
    try:
        target, block = archive(labels[0], outcome, because)
    except Refused as refusal:
        print(f"REFUSED: {refusal}", file=sys.stderr)
        return 2
    print(f"Archived to {rel(target)}")
    print("Section added to Task_Authoring/learnings/LEARNINGS.md; fill in what failed, the root cause, the fix and the rule:\n")
    print(block)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
