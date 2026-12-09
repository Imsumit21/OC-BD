#!/usr/bin/env python3
"""/task-status <label>: where a task stands, and which passes an edit has made stale.

    python3 -I Task_Authoring/tools/gate.py <label> [--json]

For each of the five portal reviews it shows: whether the file it reads is written, what the local check of
that file said and whether that check is of the file as it is now, and the latest filed portal report with
whether its pass still stands.

A portal pass stands only while every file that review depends on is unchanged since the report was filed
(guideline 11 section 6, the re-run cascade):

    /injection   01_Universe_Inject.sql
    /prompt      the SQL and 04_Prompt.txt
    /hardness    the SQL and the prompt (new pre-check runs after either changes)
    /oe          the SQL, the prompt, 08_Oracle_Events.md and 05_Human_Time.md
    /rubric      the SQL, the prompt and 09_Rubrics.json
    baseline     the SQL and the prompt (new runs after either changes) and the rubric (the verifier again)

So an edit to the SQL reopens all five, an edit to the prompt reopens four, an edit to the Oracle Events
or the human time reopens /oe, and an edit to the rubric reopens /rubric. This is the guideline's own
table: after an Oracle Events edit /rubric is run again only if the rubric changed too. The gate reads file
hashes recorded by /task-report at filing time; it trusts nothing typed into a status file.

A task whose SQL holds no statement between BEGIN and COMMIT is a no-injection task (the template says so, and
the official /injection skill skips the review for one): /injection is then shown as "no injection" and does not
hold the task back. A pass counts as proven only with its screen saved in pass_screens/ under a name that
contains the review (prompt_pass.png, oe_pass.png, …).
Exit: 0 when every review passes on the current files and the baseline numbers are inside the bar; 1 otherwise.
"""

import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import injectsql  # noqa: E402
import taskfiles  # noqa: E402
from common import AVERAGE_CAP, PASS_CAP, TASKS, WORKSPACE, read_json, sha256_bytes, sha256_file  # noqa: E402

SQL, PROMPT, TIME, OE, RUBRIC = taskfiles.ARTIFACTS
REVIEWS = (
    ("injection", "inject", [SQL], SQL),
    ("prompt", "prompt", [SQL, PROMPT], PROMPT),
    ("hardness", "precheck", [SQL, PROMPT], None),
    ("oe", "oe", [SQL, PROMPT, OE, TIME], OE),
    ("rubric", "rubric", [SQL, PROMPT, RUBRIC], RUBRIC),
)
INDEX = "Working_Files/portal_reports.json"
EVIDENCE = "Working_Files/stage_evidence"


def _evidence_states(task_dir, on_disk):
    """The attestation state per review, read as plain JSON (Rule H: a second channel, WARN only).

    None when the folder is absent, so the status output stays byte-identical to the no-evidence
    world. A record is current only when its per-file sha256 values equal the bytes on disk for
    exactly the files this review's cascade lists. Lookup is by content, never by newest record;
    the record's id is recomputed from its body, so a forged body cannot pass."""
    folder = Path(task_dir) / EVIDENCE
    index_path = folder / "index.json"
    if not index_path.is_file():
        return None
    try:
        index = read_json(index_path)
    except (OSError, ValueError):
        return {review: {"state": "corrupt", "records": 0, "evidence_id": None} for review, *_ in REVIEWS}
    out = {}
    for review, _stage, depends, _own in REVIEWS:
        entries = [e for e in index.get("entries", []) if e.get("stage") == review]
        disk = {name: on_disk.get(name) for name in depends}
        mine, corrupt = [], False
        for entry in entries:
            record = folder / f"{entry.get('evidence_id')}.json"
            if not record.is_file():
                corrupt = True
                continue
            try:
                body = read_json(record)
                eid = sha256_bytes(json.dumps(body, sort_keys=True, ensure_ascii=False).encode("utf-8"))
            except (OSError, ValueError):
                corrupt = True
                continue
            if eid != record.name[:64]:
                corrupt = True
            else:
                mine.append((eid, body))
        current = next((eid for eid, body in mine if body.get("files") == disk), None)
        state = "corrupt" if corrupt else "current" if current else "stale" if mine else "none"
        out[review] = {"state": state, "records": len(mine), "evidence_id": current}
    return out


def has_injection(task_dir):
    """True when the SQL file holds at least one statement besides BEGIN and COMMIT."""
    path = Path(task_dir) / SQL
    if not path.is_file():
        return False
    return any(s["kind"] not in ("begin", "commit") for s in injectsql.parse(path.read_text(encoding="utf-8", errors="replace")))


def status(label, tasks_dir=TASKS):
    task_dir, context = taskfiles.open_task(label, tasks_dir, need_ready=False)
    now = taskfiles.artifact_hashes(task_dir)                      # None while a file is empty or still the template
    on_disk = {name: sha256_file(task_dir / name) if (task_dir / name).is_file() else None for name in taskfiles.ARTIFACTS}
    index = read_json(task_dir / INDEX) if (task_dir / INDEX).is_file() else {"reports": []}
    screens = [p.name for p in (task_dir / "pass_screens").iterdir() if p.is_file() and p.name != "README.md"] if (task_dir / "pass_screens").is_dir() else []
    stages, next_step = [], None
    for review, stage, depends, own in REVIEWS:
        local = taskfiles.load_check(task_dir, stage)
        local_current = bool(local) and all(local["files"].get(name) == on_disk.get(name) for name in depends if name in local["files"])
        reports = [r for r in index["reports"] if r.get("review") == review]
        last = reports[-1] if reports else None
        changed = [name for name in depends if last and (last.get("inputs") or {}).get(name) != now.get(name)] if last else []
        if last is None and review == "injection" and not has_injection(task_dir):
            state = "no injection"
        elif last is None:
            state = "not reviewed"
        elif last.get("counts_as_pass") is True:
            state = "passed" if not changed else "passed on an older version"
        elif last.get("counts_as_pass") is False:
            state = "failed" if not changed else "failed; edited since"
        else:
            state = "verdict unclear"
        entry = {"review": review, "file": own, "written": None if own is None else now.get(own) is not None,
                 "local": {"verdict": local["verdict"], "predicts": local.get("predicts"), "current": local_current, "at": local["at"]} if local else None,
                 "portal": {"verdict": last["verdict"], "round": last["round"], "file": last["file"], "filed_at": last["filed_at"]} if last else None,
                 "rounds": len(reports), "state": state, "changed_since": changed,
                 "pass_screen": next((s for s in screens if re.search(rf"(?<![a-z]){review}(?![a-z])", s.lower())), None)}
        stages.append(entry)
        if next_step is None and state not in ("passed", "no injection"):
            what = {"not reviewed": f"run /{review} in the Eval Portal, then /task-report the report",
                    "passed on an older version": f"{', '.join(changed)} changed after /{review} passed: run /{review} again",
                    "failed": f"/{review} failed: fix what its report names, then run it again",
                    "failed; edited since": f"run /{review} again on the edited files",
                    "verdict unclear": f"open the stored /{review} report and set its verdict with /task-report --verdict"}[state]
            if entry["local"] is None or not local_current:
                tool = {"inject": "/create-injection", "prompt": "/create-prompt-writing check", "precheck": "/create-hardening", "oe": "/create-oe-writing check",
                        "rubric": "/create-rubric-writing check"}[stage]
                what = f"run {tool} first (no local check of the current files), then " + what
            next_step = what
    baseline = taskfiles.load_check(task_dir, "baseline")
    numbers = (baseline or {}).get("statistics")
    baseline_ok = bool(numbers) and numbers["average"] <= AVERAGE_CAP + 1e-9 and numbers["pass_at_1"] <= PASS_CAP + 1e-9 \
        and all(baseline["files"].get(name) == on_disk.get(name) for name in (SQL, PROMPT, RUBRIC))
    # Rule H: evidence is read after every field above is final; it may only add fields and WARN lines.
    evidence = _evidence_states(task_dir, on_disk)
    if evidence is not None:
        for entry in stages:
            entry["evidence"] = evidence[entry["review"]]
    all_passed = all(s["state"] in ("passed", "no injection") for s in stages)
    listed = taskfiles.records(task_dir)[0]
    if not index["reports"] and not listed and not has_injection(task_dir) and now.get(PROMPT) is None:
        next_step = (f"run /create-scenario, choose the scenario with the user, and list the records it relies on under '## Records' in {taskfiles.DECISION_MAP}; "
                     "then /create-injection if the storyline needs seeded data, or /create-prompt-writing if it does not")
    if next_step is None and not baseline_ok:
        next_step = ("run the verifier, paste its results and run /create-allfail, then /create-difficulty" if not numbers else
                     "the baseline numbers are outside the bar or belong to an older SQL, prompt or rubric: see /create-difficulty")
    missing_screens = [s["review"] for s in stages if s["state"] == "passed" and not s["pass_screen"]]
    if next_step is None and missing_screens:
        next_step = (f"save the pass screen of {', '.join('/' + r for r in missing_screens)} into pass_screens/ with the review's name in the file name "
                     f"({missing_screens[0]}_pass.png), and upload it in the task builder")
    return {"label": label, "assignment": context.get("status"), "slice": (context.get("assignment") or {}).get("slice"),
            "attempt_id": (context.get("assignment") or {}).get("attempt_id"), "stages": stages,
            "baseline": {"average": numbers["average"], "pass_at_1": numbers["pass_at_1"], "all_fail": len(numbers["all_fail"]), "inside_the_bar": baseline_ok} if numbers else None,
            "ready_to_submit": all_passed and baseline_ok and not missing_screens,
            "official_reviews_installed": (WORKSPACE / "Evals" / "WORKFLOW.md").is_file(),
            "next": next_step or "everything passes on the current files: submit"}


def render(found):
    lines = [f"TASK {found['label']} · slice {found['slice']} · attempt {found['attempt_id'] or 'not set'} · assignment {found['assignment']}",
             f"  {'review':<11} {'file':<8} {'local check':<26} {'portal':<34} state"]
    for s in found["stages"]:
        local = f"{s['local']['verdict']}{'' if s['local']['current'] else ' (of an older file)'}" if s["local"] else "none"
        portal = f"{s['portal']['verdict']} round {s['portal']['round']} of {s['rounds']}" if s["portal"] else "none filed"
        state = "no injection: the SQL holds no statement; say so in the portal, /injection is skipped" if s["state"] == "no injection" else s["state"]
        lines.append(f"  /{s['review']:<10} {'—' if s['written'] is None else 'yes' if s['written'] else 'empty':<8} {local:<26} {portal:<34} {state}"
                     + ("" if s["pass_screen"] or s["state"] != "passed" else "  (no pass screen saved)"))
        if s.get("evidence") and s["evidence"]["state"] != "current":
            lines.append(f"      WARN evidence (Working_Files/stage_evidence): {s['evidence']['state']}, {s['evidence']['records']} record(s)")
    if found["baseline"]:
        b = found["baseline"]
        lines.append(f"  baseline: average {b['average']:.1%} (bar 80%), pass@1 {b['pass_at_1']:.0%} (bar 26%), {b['all_fail']} all-fail row(s): "
                     + ("inside the bar" if b["inside_the_bar"] else "NOT inside the bar, or of an older SQL, prompt or rubric"))
    else:
        lines.append("  baseline: not analysed")
    if not found["official_reviews_installed"]:
        lines.append("  official review skills: Evals/ is not here, so /injection … /rubric run only in the Eval Portal")
    lines.append(f"  NEXT: {found['next']}")
    return "\n".join(lines)


def main(argv):
    labels = [a for a in argv if not a.startswith("--")]
    if len(labels) != 1:
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    try:
        found = status(labels[0])
    except taskfiles.TaskProblem as problem:
        print(f"STOP: {problem}", file=sys.stderr)
        return 2
    print(json.dumps(found, indent=1, ensure_ascii=False) if "--json" in argv else render(found))
    return 0 if found["ready_to_submit"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
