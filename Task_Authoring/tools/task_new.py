#!/usr/bin/env python3
"""/create-goal <label>: start a task folder from the template, read its assignment, write the task context.

    python3 -I Task_Authoring/tools/task_new.py <label> [--assignment FILE] [--json]

First run     copies references/Task_Template to tasks/<label>.
Every run     reads tasks/<label>/00_Assignment.md, checks it (tools/assignment.py) and writes
              tasks/<label>/Working_Files/00_Task_Context.json. Running it again after pasting or
              correcting the assignment is the normal way to use it.
--assignment  puts FILE into 00_Assignment.md byte for byte. Allowed only while 00_Assignment.md is
              still the untouched template; a filled-in assignment is never replaced.

It writes two files and no others: the context, and 00_Assignment.md under --assignment. The prompt,
the Oracle Events, the rubrics and the human-time buckets are yours; this tool never opens them.

Status   ready          every check passed (warnings may remain; read them)
         invalid        the assignment has an error; fix 00_Assignment.md or ask in the War Room
         blocked        the assignment is fine but its slice is not downloaded yet
         no_assignment  00_Assignment.md has no values yet
Exit     0 ready · 1 any other status · 2 refused (bad label, missing template, unreadable references)
"""

import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import assignment  # noqa: E402
import reference  # noqa: E402
from common import (HUMAN_WRITTEN, REFERENCES, TASKS, TEMPLATE, UNIVERSE, now_utc, read_json, rel,  # noqa: E402
                    sha256_file, write_json_atomic)

LABEL = re.compile(r"[a-z0-9][a-z0-9_-]{1,63}")
ASSIGNMENT_FILE = "00_Assignment.md"
CONTEXT_FILE = "Working_Files/00_Task_Context.json"


class Refused(Exception):
    """The request cannot be carried out safely; nothing was changed."""


def task_dir_for(label, tasks_dir=TASKS):
    if not LABEL.fullmatch(label or ""):
        raise Refused(f"'{label}' is not a usable label. Use lower-case letters, digits, '_' and '-', starting with a "
                      "letter or digit, 2 to 64 characters: for example task1_6b173b2b0052492dde2d3424.")
    return Path(tasks_dir) / label


def create(label, tasks_dir=TASKS, template_dir=TEMPLATE):
    """Copy the template to tasks/<label>. -> (task folder, True when it was created now)."""
    task_dir, template_dir = task_dir_for(label, tasks_dir), Path(template_dir)
    if task_dir.is_symlink() or (task_dir.exists() and not task_dir.is_dir()):
        raise Refused(f"{rel(task_dir)} exists and is not a plain folder.")
    if task_dir.is_dir():
        return task_dir, False
    if not (template_dir / ASSIGNMENT_FILE).is_file():
        raise Refused(f"the task template is missing or incomplete: {rel(template_dir)}")
    Path(tasks_dir).mkdir(parents=True, exist_ok=True)
    staging = Path(tasks_dir) / f".{label}.creating-{os.getpid()}"
    try:
        shutil.copytree(template_dir, staging, ignore=shutil.ignore_patterns(".DS_Store", "__pycache__", "._*"))
        os.rename(staging, task_dir)        # appears complete or not at all
    finally:
        if staging.exists():
            shutil.rmtree(staging)
    return task_dir, True


def place_assignment(task_dir, source, template_dir=TEMPLATE):
    """Copy the pasted assignment in, unchanged, if 00_Assignment.md is still the blank template."""
    source, target = Path(source), Path(task_dir) / ASSIGNMENT_FILE
    if not source.is_file():
        raise Refused(f"--assignment: no such file: {source}")
    data = source.read_bytes()
    if target.is_file() and target.read_bytes() == data:
        return False
    if target.is_file() and target.read_bytes() != (Path(template_dir) / ASSIGNMENT_FILE).read_bytes():
        raise Refused(f"{rel(target)} is already filled in and differs from {source.name}. It is not replaced: edit "
                      "the file yourself if the assignment really changed.")
    target.write_bytes(data)
    return True


def build_context(label, task_dir, references_dir=REFERENCES, universe_root=UNIVERSE, template_dir=TEMPLATE,
                  now=None):
    task_dir = Path(task_dir)
    source = task_dir / ASSIGNMENT_FILE
    if not source.is_file():
        raise Refused(f"{rel(source)} is missing; the task folder is not a complete copy of the template.")
    result = assignment.read(source, references_dir, universe_root, template_dir)
    context_path = task_dir / CONTEXT_FILE
    if context_path.is_file():
        try:
            before = read_json(context_path).get("assignment", {}).get("attempt_id")
        except (OSError, ValueError, AttributeError):
            before = None
        after = result["assignment"]["attempt_id"]
        if before and after and before != after:
            result["findings"].append({
                "level": "warn", "check": "assignment.attempt_id", "rule": None, "field": "attempt_id",
                "message": f"the platform attempt id changed from '{before}' to '{after}'. Reports already filed "
                           "under this task belong to the earlier attempt."})
    return {
        "schema": 1,
        "written_by": "Task_Authoring/tools/task_new.py",
        "written_at": now or now_utc(),
        "label": label,
        "task_dir": rel(task_dir),
        "status": result["status"],
        "assignment_file": {"path": ASSIGNMENT_FILE, "sha256": sha256_file(source)},
        "assignment": result["assignment"],
        "reference": result["reference"],
        "slice_data": result["slice_data"],
        "findings": result["findings"],
        "raw": result["raw"],
        "unparsed": result["unparsed"],
        "context_lines": result["context_lines"],
        "human_written": list(HUMAN_WRITTEN),
    }


def run(label, assignment_file=None, tasks_dir=TASKS, template_dir=TEMPLATE, references_dir=REFERENCES,
        universe_root=UNIVERSE, now=None):
    """-> (context, notes). Raises Refused or reference.ReferenceProblem; then nothing was written."""
    reference.load(references_dir)                       # fail before creating anything
    task_dir, created = create(label, tasks_dir, template_dir)
    notes = [f"Created {rel(task_dir)} from the template." if created
             else f"{rel(task_dir)} already exists; nothing was copied over it."]
    if assignment_file and place_assignment(task_dir, assignment_file, template_dir):
        notes.append(f"Copied {Path(assignment_file).name} into {ASSIGNMENT_FILE}, unchanged.")
    context = build_context(label, task_dir, references_dir, universe_root, template_dir, now)
    write_json_atomic(task_dir / CONTEXT_FILE, context)
    notes.append(f"Context written: {rel(task_dir / CONTEXT_FILE)}")
    return context, notes


def render(context, notes):
    lines = list(notes)
    lines.append(assignment.render(context))
    status = context["status"]
    path = f"{context['task_dir']}/{ASSIGNMENT_FILE}"
    if status == "no_assignment":
        lines.append(f"Next: paste the assignment into {path}, then run /create-goal {context['label']} again.")
    elif status == "invalid":
        lines.append(f"Next: correct {path} (paste it again exactly as the task builder shows it), or raise the "
                     f"mismatch in the War Room. Then run /create-goal {context['label']} again.")
    elif status == "blocked":
        lines.append("Next: download the slice (universe_export/README.md), then run this again.")
    else:
        lines.append("Next: research the storyline in the slice database (/create-scenario).")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Start a task folder and read its assignment.")
    parser.add_argument("label")
    parser.add_argument("--assignment", metavar="FILE", help="a file holding the pasted assignment")
    parser.add_argument("--json", action="store_true", help="print the context as JSON")
    parser.add_argument("--tasks-dir", default=str(TASKS), help=argparse.SUPPRESS)
    parser.add_argument("--template-dir", default=str(TEMPLATE), help=argparse.SUPPRESS)
    parser.add_argument("--references-dir", default=str(REFERENCES), help=argparse.SUPPRESS)
    parser.add_argument("--universe-root", default=str(UNIVERSE), help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    try:
        context, notes = run(args.label, args.assignment, args.tasks_dir, args.template_dir, args.references_dir,
                             args.universe_root)
    except Refused as refusal:
        print(f"REFUSED: {refusal}", file=sys.stderr)
        return 2
    except reference.ReferenceProblem as problem:
        print(f"REFERENCE PROBLEM: {problem}", file=sys.stderr)
        return 2
    print(json.dumps(context, indent=1, ensure_ascii=False) if args.json else render(context, notes))
    return 0 if context["status"] == "ready" else 1


if __name__ == "__main__":
    raise SystemExit(main())
