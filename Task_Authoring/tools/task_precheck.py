#!/usr/bin/env python3
"""/create-hardening <label>: read the two pre-check runs before /hardness and before paying for the baseline.

    python3 -I Task_Authoring/tools/task_precheck.py <label> [--json]

Put the two downloaded trajectory files (one Fable 5.2, one GPT 6.2 Astra) in 06_PreCheck_Trajectories/.
It writes Working_Files/06_PreCheck_Analysis.md and Working_Files/checks/precheck.json:

  per run    whether the file is a finished run, which model it names, how many calls it made to each service,
             what it wrote, what it said at the end, and anything that taints it (a server error, a call with no
             result, a fallback model, a false-looking access denial)
  per record for every record in the decision map: the first call of each run whose result contained it, or
             that the run never saw it. A run is tied to a record by the record's id or a stretch of its text
  the task   required apps no run touched; an assigned Error Recovery whose error never fired

  the trap   per run, whether its writes and final reply carry the trap plan's right answer, its careless answer,
             both or neither (the hardness guide, owner rule O05, tools/hardness.py): 'fell' when only the careless
             answer is there, 'avoided' when only the right one is. A warning when every run avoided the trap

It does not score difficulty. Whether a model "fell into the trap" is read from this evidence by you and by
the /hardness review: a run that never opened the deciding record missed it by search; a run that opened it
and still wrote the wrong thing fell for it; a run that opened it and wrote the right thing did not.
That a run never read a record does not prove the record is hidden: look at what the run searched for.
'both' and 'neither' need reading: a third wrong value, or a hedge that names both, is not a pass.
"""

import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hardness  # noqa: E402
import reference  # noqa: E402
import runs  # noqa: E402
import task_inject  # noqa: E402
import taskfiles  # noqa: E402
from common import LEARNINGS, REFERENCES, TASKS, UNIVERSE, norm, rel, write_text_atomic  # noqa: E402
from slicedb import SliceProblem  # noqa: E402

FOLDER, ANALYSIS = "06_PreCheck_Trajectories", "Working_Files/06_PreCheck_Analysis.md"
CHECKS = {
    "precheck.run_unusable": ("hardness.clean_trajectories", "structural"),
    "precheck.runs": ("hardness.both_models_required", "rule"),
    "precheck.model": ("hardness.precheck_models", "rule"),
    "precheck.tainted": ("hardness.clean_trajectories", "rule"),
    "precheck.app_untouched": ("design.cross_service", "rule"),
    "precheck.error_never_fired": ("baseline.error_or_async_fired", "rule"),
    "precheck.every_record_opened": ("hardness.record_off_swept_paths", "rule"),
    "precheck.trap_held": ("hardness.models_fall_into_trap", "rule"),   # the hardness guide's trap plan (owner rule O05)
}
TRAP_VERDICT = {(True, False): "avoided", (False, True): "fell", (True, True): "both", (False, False): "neither"}
BODY = ("text", "body_text", "body", "description", "text_content", "subject", "title", "name")


def run_files(folder):
    folder = Path(folder)
    return sorted(p for p in folder.rglob("*.json") if p.is_file()) if folder.is_dir() else []


def needles(task_dir, piece, ref):
    """What to look for in a run's tool results, per decision-map record: its id and a stretch of its text."""
    seeded = task_inject.seeded_rows(task_dir, piece, ref)
    out, listed = {}, taskfiles.records(task_dir)[0]
    for record in listed:
        row = (piece.row(record["table"], record["id"]) if record["table"] in piece.tables else None) or seeded.get((record["table"], record["id"])) or {}
        wanted = [record["id"]]
        body = next((row[c] for c in BODY if isinstance(row.get(c), str) and len(norm(row[c])) >= 30), None)
        if body:
            flat = norm(body)
            wanted.append(flat[:70] if len(flat) < 140 else flat[20:90])
        out[f"{record['table']} {record['id']}"] = {"needles": wanted, "note": record["note"]}
    return out


def analyse(files, task_dir, piece, context, ref):
    """-> [per-run dict]. Shared with the baseline reader (/create-allfail, /create-difficulty)."""
    wanted = needles(task_dir, piece, ref)
    required = [ref["apps"][k]["server"] for k in context["assignment"]["required_apps"]]
    right, careless = hardness.trap_values(task_dir)
    out = []
    for path in files:
        run = runs.load(path)
        brief = runs.summary(run)
        seen = runs.first_seen(run, {name: spec["needles"] for name, spec in wanted.items()}) if run["calls"] else {name: None for name in wanted}
        out.append({
            "file": path.name, "state": run["state"], "reason": run["reason"], "format": run["format"], "model": run["model"], "family": run["family"],
            "calls": brief["calls"], "by_service": brief["by_service"], "failed_calls": brief["failed_calls"],
            "server_errors": [f"call {c['n']} {c['tool']}: {norm(c['result_text'] or '')[:110]}" for c in run["calls"] if c.get("server_error")],
            "denials": [f"call {c['n']} {c['tool']}: {norm(c['result_text'] or '')[:110]}" for c in run["calls"] if c.get("denied")],
            "flags": run["flags"], "turns": run["turns"],
            "required_untouched": [s for s in required if not brief["by_service"].get(s)],
            "writes": [{"n": c["n"], "tool": c["tool"], "input": json.dumps(c["input"], ensure_ascii=False)[:400]} for c in run["writes"]],
            "final": norm(run["final"] or "")[:1500], "seen": seen, "trap": trap_reading(run, right, careless),
            "searches": [f"call {c['n']} {c['tool']}: {json.dumps(c['input'], ensure_ascii=False)[:140]}" for c in run["calls"]
                         if re.search(r"search|list|history|query", c["tool"])][:40],
        })
    return out, wanted


def trap_reading(run, right, careless):
    """Whether a run's writes and final reply carry the right or the careless answer. None when the plan gives neither."""
    if not right or not careless:
        return None
    said = " ".join(json.dumps(c["input"], ensure_ascii=False) for c in run["writes"]) + " " + (run["final"] or "")
    hit_right, hit_careless = hardness.mentions(said, right), hardness.mentions(said, careless)
    return {"verdict": TRAP_VERDICT[(bool(hit_right), bool(hit_careless))], "right": hit_right, "careless": hit_careless}


def findings_for(analysed, wanted, context, ref, registry, expect=None):
    """expect: {"fable": 1, "astra": 1} for the pre-check, {"fable": 2, "astra": 2} for the baseline."""
    out = []
    assigned = context["assignment"]

    def add(check_id, message, where=None, info=False):
        rule, kind = CHECKS[check_id]
        out.append(taskfiles.finding(check_id, rule, "info" if info else taskfiles.level_of(check_id, kind, registry), message, where))

    usable = [a for a in analysed if a["state"] == "completed"]
    for a in analysed:
        if a["state"] != "completed":
            add("precheck.run_unusable", f"is not a finished run ({a['state']}): {a['reason']}", a["file"])
    counts = {"fable": 0, "astra": 0, "other": 0}
    for a in usable:
        counts[a["family"]] += 1
    expect = expect or {"fable": 1, "astra": 1}
    need = sum(expect.values())
    if len(usable) != need:
        add("precheck.runs", f"{len(usable)} finished run file(s) found; {need} are needed ({expect['fable']} Fable 5.2 and {expect['astra']} GPT 6.2 Astra, all at max effort)")
    for a in usable:
        if a["family"] == "other":
            add("precheck.model", f"names the model {a['model']!r}, which is not recognisably Fable 5.2 or GPT 6.2 Astra; confirm which run this is", a["file"], info=True)
    if not counts["other"] and len(usable) == need and (counts["fable"], counts["astra"]) != (expect["fable"], expect["astra"]):
        add("precheck.model", f"the runs are {counts['fable']} Fable and {counts['astra']} Astra; {expect['fable']} and {expect['astra']} are required")
    injected = "Error Recovery" in assigned["task_characteristic"]
    for a in usable:
        if a["server_errors"] and not injected:
            add("precheck.tainted", f"{len(a['server_errors'])} call(s) hit a server error although the task has no Error Recovery: {a['server_errors'][0]}. "
                "A run decided by the environment is not evidence of difficulty; reset and run it again", a["file"])
        for flag in a["flags"]:
            if re.search(r"fallback|no result|more than one model|resumed in the same thread", flag):
                add("precheck.tainted", flag, a["file"])
        if a["denials"]:
            add("precheck.tainted", f"{len(a['denials'])} call(s) were refused access: {a['denials'][0]}. Check with /create-scenario whether the persona can read that "
                "record; a tool must never deny a record the persona has", a["file"], info=True)
        if injected and not a["server_errors"]:
            add("precheck.error_never_fired", "Error Recovery is assigned but no call in this run met a transient error", a["file"])
    if usable:
        never = set.intersection(*[set(a["required_untouched"]) for a in usable])
        # "Drive/Docs/Sheets" is one required app: a call to any of its services covers the others
        family = {ref["apps"][k]["server"] for k in assigned["required_apps"] if k in hardness.FAMILY}
        if family and family <= never:
            names = ", ".join(ref["apps"][k]["name"] for k in assigned["required_apps"] if k in hardness.FAMILY)
            add("precheck.app_untouched", f"no run made a single call to {names} (the assignment's Drive/Docs/Sheets), a required app: "
                "the task may not need it")
        never -= family
        for server in sorted(never):
            name = next(app["name"] for app in ref["apps"].values() if app["server"] == server)
            add("precheck.app_untouched", f"no run made a single call to {name}, a required app: the task may not need it")
        readings = [a.get("trap") for a in usable]
        subtype = " + ".join(m["subtype"] for m in assigned["failure_modes"])
        if all(readings) and all(r["verdict"] == "avoided" for r in readings):
            add("precheck.trap_held", f"every run wrote the trap plan's right answer and none its careless one: no model fell into the planted {subtype}. "
                "/hardness reads that as Easy. Deepen the trap in the data (guideline 04 sections 2 and 3: a non-obvious placement, a decision "
                "flip, facts across apps), never in the prompt")
        if wanted and all(all(a["seen"].get(name) for name in wanted) for a in usable):
            add("precheck.every_record_opened", f"every run opened all {len(wanted)} record(s) of the decision map. Nothing was hard to find, so the difficulty "
                "has to come from what the runs did with them: compare their writes with the decision map", info=True)
    return out


def render(label, analysed, wanted, result, title="Pre-check"):
    lines = [f"# {title} analysis: {label}", "",
             "Read from the run files. It reports what each run did; it does not score difficulty.", ""]
    for a in analysed:
        lines += [f"## {a['file']}", "", f"- State: **{a['state']}**" + (f" — {a['reason']}" if a["reason"] else ""),
                  f"- Model: {a['model']} ({a['family']}) · {a['calls']} tool calls, {a['failed_calls']} failed · turns {a['turns']}",
                  "- Calls by service: " + (", ".join(f"{k} {v}" for k, v in sorted(a["by_service"].items(), key=lambda x: -x[1])) or "none")]
        lines += [f"- Flag: {flag}" for flag in a["flags"]]
        if a["writes"]:
            lines += ["", "Writes:", ""] + [f"- call {w['n']} `{w['tool']}` {w['input'][:260]}" for w in a["writes"]]
        if a["final"]:
            lines += ["", "Final reply:", "", "```text", a["final"], "```"]
        lines.append("")
    if wanted:
        lines += ["## Did each run open the decision map's records?", "", "| Record | " + " | ".join(a["file"][:28] for a in analysed) + " |",
                  "|---|" + "---|" * len(analysed)]
        for name, spec in wanted.items():
            cells = [("call " + str(a["seen"][name])) if a["seen"].get(name) else "never" for a in analysed]
            lines.append(f"| `{name[:70]}`{' — ' + spec['note'] if spec['note'] else ''} | " + " | ".join(cells) + " |")
        lines += ["", "'never' means no tool result of that run contained the record's id or its text. Read the run's searches below before "
                  "concluding the record is hidden.", ""]
    else:
        lines += [f"_No records are listed under `## Records` in {taskfiles.DECISION_MAP}, so nothing could be traced._", ""]
    if any(a.get("trap") for a in analysed):
        lines += ["## Did the planted failure fire?", "", "From the trap plan's right and careless answers, read in each run's writes and final reply "
                  "(owner rule O05).", "", "| Run | Reading | Right answer written | Careless answer written |", "|---|---|---|---|"]
        for a in analysed:
            t = a.get("trap") or {}
            lines.append(f"| {a['file'][:40]} | **{t.get('verdict', '—')}** | {', '.join(t.get('right') or []) or '—'} | {', '.join(t.get('careless') or []) or '—'} |")
        lines += ["", "'fell' is what the task is built for; 'avoided' in every run means the trap did not hold. 'both' and 'neither' need reading.", ""]
    else:
        lines += ["## Did the planted failure fire?", "", f"_Not read: the trap plan in {taskfiles.DECISION_MAP} gives no right and careless answer._", ""]
    for a in analysed:
        if a["searches"]:
            lines += [f"## Searches of {a['file']}", ""] + [f"- {s}" for s in a["searches"]] + [""]
    lines += ["## Findings", "", "```text", taskfiles.render(title.upper(), result, limit=100), "```", ""]
    return "\n".join(lines)


def run(label, tasks_dir=TASKS, universe_root=UNIVERSE, references_dir=REFERENCES, learnings_dir=LEARNINGS, now=None):
    task_dir, context = taskfiles.open_task(label, tasks_dir)
    files = run_files(task_dir / FOLDER)
    if not files:
        raise taskfiles.TaskProblem(f"{rel(task_dir / FOLDER)} holds no run file. Download both pre-check trajectories into it first.")
    ref = reference.load(references_dir)
    piece = taskfiles.open_slice(context, universe_root)
    try:
        analysed, wanted = analyse(files, task_dir, piece, context, ref)
    finally:
        piece.close()
    findings = findings_for(analysed, wanted, context, ref, taskfiles.checks_registry(learnings_dir))
    predicts = "FAIL" if any(f["level"] == "block" for f in findings) else None
    result = taskfiles.save_check(task_dir, "precheck", [taskfiles.DECISION_MAP, "04_Prompt.txt", task_inject.SQL_FILE] + [f"{FOLDER}/{p.relative_to(task_dir / FOLDER)}" for p in files],
                                  findings, predicts, {"runs": analysed}, now)
    write_text_atomic(task_dir / ANALYSIS, render(label, analysed, wanted, result))
    return result


def main(argv):
    labels = [a for a in argv if not a.startswith("--")]
    if len(labels) != 1:
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    try:
        result = run(labels[0])
    except (taskfiles.TaskProblem, SliceProblem, reference.ReferenceProblem) as problem:
        print(f"STOP: {problem}", file=sys.stderr)
        return 2
    if "--json" in argv:
        print(json.dumps(result, indent=1, ensure_ascii=False))
    else:
        print(taskfiles.render("PRE-CHECK RUNS", result))
        for a in result["runs"]:
            opened = sum(1 for v in a["seen"].values() if v)
            trap = (a.get("trap") or {}).get("verdict", "not read")
            print(f"  {a['file'][:40]:<40} {a['state']:<10} {str(a['model'])[:22]:<22} {a['calls']:>4} calls {len(a['writes']):>3} writes  "
                  f"opened {opened}/{len(a['seen'])} decision-map records  trap: {trap}")
        print(f"Analysis: Task_Authoring/tasks/{labels[0]}/{ANALYSIS}")
    return 1 if result["verdict"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
