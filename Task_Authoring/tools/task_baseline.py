#!/usr/bin/env python3
"""/create-allfail and /create-difficulty <label>: the four baseline runs and the verifier's results, as the difficulty check will count them.

    python3 -I Task_Authoring/tools/task_baseline.py <label> [--json]

Needs  07_Baseline_Trajectories/   the four downloaded run files (two Fable 5.2, two GPT 6.2 Astra)
       10_Verifier_Results.md      the verifier screen, pasted as text (one block per run)
       09_Rubrics.json             the rubric the verifier graded

It writes Working_Files/10_Baseline_Analysis.md, Working_Files/11_AllFail_Sheet.md and checks/baseline.json:

  runs        the same reading as /create-hardening: finished or not, model, calls, taints, which decision-map
              records each run opened
  statistics  per run, the weighted share of the rubric passed, with a child counted as failed whenever its
              parent failed (parents weigh 0); the average over the finished runs (the bar is 80% or less);
              pass@1, the share of runs that passed every row (the bar is 26% or less: at most 1 of 4)
  all-fails   every row that failed in all finished runs, with each run's verifier justification, its weight,
              and whether an entry for it exists in 11_AllFail_Audit.md

The verifier paste is matched to rubric rows by title, after undoing what copying does to a title (HTML
entities, escaped brackets, auto-linked addresses, bold marks, curly quotes). Rows it cannot match are listed,
never guessed. A run in the paste is matched to a run file by order only when nothing better is known: check
that "Run #1" is the first file.

No PY-9 verifier screen had been seen when this was written; the two layouts read here are the earlier
project's. If the paste does not parse, the tool says so and computes nothing.
"""

import html
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hardness  # noqa: E402
import reference  # noqa: E402
import register  # noqa: E402
import rubric_check  # noqa: E402
import task_precheck  # noqa: E402
import taskfiles  # noqa: E402
from common import AVERAGE_CAP, PASS_CAP, LEARNINGS, REFERENCES, TASKS, TEMPLATE, UNIVERSE, norm, rel, write_text_atomic  # noqa: E402
from slicedb import SliceProblem  # noqa: E402

FOLDER, VERIFIER, AUDIT = "07_Baseline_Trajectories", "10_Verifier_Results.md", "11_AllFail_Audit.md"
ANALYSIS, SHEET = "Working_Files/10_Baseline_Analysis.md", "Working_Files/11_AllFail_Sheet.md"
CHECKS = {
    "baseline.verifier_unreadable": ("baseline.average_reward", "structural"),
    "baseline.rows_unmatched": ("baseline.match_runs_by_content", "rule"),
    "baseline.run_count": ("baseline.four_completed_rollouts", "rule"),
    "baseline.average": ("baseline.average_reward", "rule"),
    "baseline.pass_at_1": ("baseline.pass_at_1", "rule"),
    "baseline.all_fail_not_audited": ("baseline.all_fail_audited", "rule"),
    "baseline.all_fail_block": ("baseline.no_unreachable_block", "rule"),
    "baseline.always_pass_weight": ("baseline.estimate_on_forced_rubric", "rule"),
    "baseline.em_dash": (taskfiles.EM_DASH_RULE, "owner"),
    "baseline.trap_row_caught": ("baseline.failure_mode_failed", "rule"),   # the hardness guide's trap plan (owner rule O05)
}
RX_RUN = re.compile(r"^\s*Run\s*#?\s*(\d+)\s*$", re.I)
RX_ROW = re.compile(r"^(.*?)\t\s*(Pass|Fail)(?:ed)?\s*(?:\t(.*))?$", re.I)
RX_RAW_ROW = re.compile(r"^\s*(\d+)\t\s*(Pass|Fail)(?:ed)?\s*(?:\t(.*))?$", re.I)
RX_HEADER = re.compile(r"^\s*Rubric\tWeight\tDecision\tJustification\s*$", re.I)
RX_UUID = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$|^[0-9a-f]{32}$")


def clean_title(text):
    text = html.unescape(str(text))
    text = re.sub(r"\[([^\]]+)\]\((?:https?://|mailto:)[^)]*\)", r"\1", text)
    text = text.replace("\\[", "[").replace("\\]", "]").replace("\\_", "_").replace("\\*", "*").replace("**", "").replace("`", "")
    text = norm(text)
    half = len(text) // 2                                      # the PY-9 screen can copy a short title twice, end to end
    for cut, rest in ((half, half), (half, half + 1)):         # (task3, 2026-12-12: "...during the run.The Agent adds...")
        if half and text[:cut] == text[rest:] and text[cut:rest].strip() == "":
            text = text[:cut]
            break
    return text.casefold().rstrip(". ")


def parse_verifier(text):
    """-> [[{"title", "passed", "why"}], ...], one list per run, in the order pasted."""
    runs_, current, last_text = [], None, None

    def into(title):
        """The run a graded row belongs to. A paste with no run marker before its first row opens a run there, and a
        title already graded in the current run starts the next one: the PY-9 screen copied four runs back to back
        with one table header, before the fourth only (task5, 2026-12-15)."""
        nonlocal current
        if current is None or any(clean_title(r["title"]) == clean_title(title) for r in current):
            current = []
            runs_.append(current)
        return current

    for line in text.replace("\r\n", "\n").split("\n"):
        if RX_RUN.match(line):
            current = []
            runs_.append(current)
            last_text = None
            continue
        if line.strip().lower() == "rubrics grading results" or RX_HEADER.match(line):
            if current is None or current:                     # the PY-9 paste: each run opens with the table header, with or without the heading above it
                current = []
                runs_.append(current)
            last_text = None
            continue
        raw = RX_RAW_ROW.match(line)
        if raw and last_text:                                  # the raw paste: title line, id line, then "weight<TAB>Pass<TAB>why"
            into(last_text).append({"title": last_text, "passed": raw.group(2).lower() == "pass", "why": (raw.group(3) or "").strip()})
            last_text = None
            continue
        row = RX_ROW.match(line)
        if row and current is not None and row.group(1).strip() and row.group(1).strip().lower() not in ("rubric", "rubric\tweight"):
            into(row.group(1).strip()).append({"title": row.group(1).strip(), "passed": row.group(2).lower() == "pass", "why": (row.group(3) or "").strip()})
            continue
        plain = line.strip()
        if plain and current and "\t" not in plain and not RX_UUID.match(plain) and not re.match(r"^\d+/\d+", plain) \
                and plain.lower() not in ("outcome", "process") and last_text is None and current[-1]["why"] and len(plain) > 0 and not plain[0].isupper():
            current[-1]["why"] += " " + plain                  # a justification that wrapped onto the next line
        elif plain and "\t" not in plain and not RX_UUID.match(plain) and not re.match(r"^\d+/\d+", plain) and plain.lower() not in ("outcome", "process"):
            last_text = plain
    return [r for r in runs_ if r]


def statistics(rows, verifier_runs):
    """-> dict. `rows` are the rubric rows in file order; a child fails whenever its parent failed."""
    titles = {clean_title(r.get("title") or ""): i for i, r in enumerate(rows, 1)}
    short = {t[:70]: i for t, i in titles.items()}
    weights = {i: (r.get("weight") if isinstance(r.get("weight"), (int, float)) else 0) for i, r in enumerate(rows, 1)}
    parents = {i: int(rubric_check._parent_of(r)) for i, r in enumerate(rows, 1) if str(rubric_check._parent_of(r) or "").isdigit()}
    total = sum(weights.values()) or 1
    out, unmatched = [], []
    for number, graded in enumerate(verifier_runs, 1):
        raw, why = {}, {}
        for item in graded:
            key = clean_title(item["title"])
            index = titles.get(key) or short.get(key[:70])
            if index is None:
                unmatched.append((number, item["title"][:90]))
                continue
            raw[index], why[index] = item["passed"], item["why"]
        final = {i: bool(raw.get(i)) and (parents.get(i) is None or bool(raw.get(parents[i]))) for i in weights}
        ungraded = [i for i in weights if i not in raw]
        out.append({"run": number, "graded": len(raw), "ungraded": ungraded, "passed": sum(1 for v in final.values() if v), "rows": len(final),
                    "reward": sum(weights[i] for i, ok in final.items() if ok) / total, "full_pass": all(final.values()) and not ungraded,
                    "failed": sorted(i for i, ok in final.items() if not ok), "cascaded": sorted(i for i in final if raw.get(i) and not final[i]),
                    "results": final, "why": why})
    count = len(out)
    all_fail = sorted(i for i in weights if count and all(not r["results"][i] for r in out))
    all_pass = sorted(i for i in weights if count and all(r["results"][i] for r in out))
    return {"runs": out, "unmatched": unmatched, "average": sum(r["reward"] for r in out) / count if count else None,
            "pass_at_1": sum(1 for r in out if r["full_pass"]) / count if count else None, "full_passes": sum(1 for r in out if r["full_pass"]),
            "all_fail": all_fail, "all_fail_weight": sum(weights[i] for i in all_fail) / total,
            "always_pass_weight": sum(weights[i] for i in all_pass) / total, "weights": weights, "parents": parents}


def run(label, tasks_dir=TASKS, universe_root=UNIVERSE, references_dir=REFERENCES, learnings_dir=LEARNINGS, now=None):
    task_dir, context = taskfiles.open_task(label, tasks_dir)
    ref = reference.load(references_dir)
    registry = taskfiles.checks_registry(learnings_dir)
    findings = []

    def add(check_id, message, where=None, info=False):
        rule, kind = CHECKS[check_id]
        findings.append(taskfiles.finding(check_id, rule, "info" if info else taskfiles.level_of(check_id, kind, registry), message, where))

    files = task_precheck.run_files(task_dir / FOLDER)
    verifier_path = task_dir / VERIFIER
    pasted = verifier_path.read_text(encoding="utf-8", errors="replace") if verifier_path.is_file() else ""
    template = (TEMPLATE / VERIFIER).read_text(encoding="utf-8") if (TEMPLATE / VERIFIER).is_file() else ""
    if not files and pasted.strip() in ("", template.strip()):
        raise taskfiles.TaskProblem(f"nothing to read yet: {rel(task_dir / FOLDER)} holds no run file and {VERIFIER} is not pasted.")
    piece = taskfiles.open_slice(context, universe_root)
    try:
        analysed, wanted = task_precheck.analyse(files, task_dir, piece, context, ref)
    finally:
        piece.close()
    findings += [dict(f, check=f["check"].replace("precheck.", "baseline.run_")) for f in
                 task_precheck.findings_for(analysed, wanted, context, ref, registry, {"fable": 2, "astra": 2})]
    rows, _ = rubric_check.load_rows((task_dir / rubric_check.RUBRIC).read_text(encoding="utf-8", errors="replace")) if (task_dir / rubric_check.RUBRIC).is_file() else ([], None)
    stats = None
    if not rows:
        add("baseline.verifier_unreadable", f"{rubric_check.RUBRIC} holds no rows; the statistics need the rubric the verifier graded")
    elif pasted.strip() in ("", template.strip()):
        findings.append(taskfiles.finding("baseline.no_verifier", None, "info", f"{VERIFIER} is not pasted yet; only the run files were read"))
    else:
        graded = parse_verifier(pasted)
        if not graded:
            add("baseline.verifier_unreadable", f"no run block with Pass / Fail rows could be read from {VERIFIER}. Paste the verifier screen as text: a "
                "'Run #n' line, then one row per criterion with tabs between title, decision and justification")
        else:
            stats = statistics(rows, graded)
            if stats["unmatched"]:
                listed = "; ".join(f"run {n}: {t[:50]}" for n, t in stats["unmatched"][:5])
                add("baseline.rows_unmatched", f"{len(stats['unmatched'])} verifier row(s) match no rubric title, so they were left out: {listed}. "
                    "The paste may be of an older rubric")
            for r in stats["runs"]:
                if r["ungraded"]:
                    add("baseline.rows_unmatched", f"run {r['run']}: {len(r['ungraded'])} rubric row(s) have no verifier decision (rows {', '.join(map(str, r['ungraded'][:10]))})")
            if len(stats["runs"]) != 4:
                add("baseline.run_count", f"the verifier paste holds {len(stats['runs'])} run(s); the difficulty check counts 4")
            if stats["average"] > AVERAGE_CAP + 1e-9:
                add("baseline.average", f"average weighted reward is {stats['average']:.1%}, above the 80% bar: the task is not hard enough. Deepen the trap in the "
                    "data; do not delete valid rows or add unfair ones")
            if stats["pass_at_1"] > PASS_CAP + 1e-9:
                add("baseline.pass_at_1", f"{stats['full_passes']} of {len(stats['runs'])} runs passed every row (pass@1 {stats['pass_at_1']:.0%}); at most 1 of 4 may")
            audit_path = task_dir / AUDIT
            audit = audit_path.read_text(encoding="utf-8", errors="replace") if audit_path.is_file() else ""
            if audit.strip() == ((TEMPLATE / AUDIT).read_text(encoding="utf-8").strip() if (TEMPLATE / AUDIT).is_file() else ""):
                audit = ""
            findings += taskfiles.em_dash_findings("baseline.em_dash", "owner", registry, audit, AUDIT)
            missing = [i for i in stats["all_fail"] if not re.search(rf"(?:#|\bR|\brow |\bcriterion |\brubric )\s*{i}\b", audit, re.I)
                       and clean_title(rows[i - 1].get("title") or "")[:40] not in clean_title(audit)]
            if missing:
                add("baseline.all_fail_not_audited", f"{len(missing)} row(s) failed every run and have no entry in {AUDIT}: rows {', '.join(map(str, missing[:20]))}. "
                    "/create-allfail drafts a block (the criterion title and why it is valid) or a 'Not justified:' line for each")
            if stats["all_fail_weight"] > 0.2:
                add("baseline.all_fail_block", f"rows that failed every run carry {stats['all_fail_weight']:.0%} of the weight. If one record no run reached decides them, "
                    "that is one cause, not many: see which decision-map record every run missed", info=True)
            right, _ = hardness.trap_values(task_dir)
            aimed = [i for i, r in enumerate(rows, 1) if (r.get("weight") or 0) > 0 and hardness.mentions(norm(str(r.get("title") or "")), right)]
            stats["trap_rows"] = {i: sum(1 for r in stats["runs"] if not r["results"][i]) for i in aimed}
            if aimed and not any(stats["trap_rows"].values()):
                add("baseline.trap_row_caught", f"the row(s) aimed at the planted failure mode (rows {', '.join(map(str, aimed))}, naming the trap plan's right "
                    "answer) passed in every run: the trap caught no failure in the baseline. QC asks that the failure-mode row actually failed")
            elif aimed:
                add("baseline.trap_row_caught", "the trap's row(s) failed in " + ", ".join(f"row {i}: {n} of {len(stats['runs'])} runs" for i, n in stats["trap_rows"].items()),
                    info=True)
            if stats["always_pass_weight"] > 0.6:
                add("baseline.always_pass_weight", f"rows every run passed carry {stats['always_pass_weight']:.0%} of the weight; the average cannot fall far below that", info=True)
    rules = {r["id"]: r for r in register.load(Path(learnings_dir) / "rule_register.json")["rules"]}
    extra = {"runs": analysed}
    if stats:
        extra["statistics"] = {k: stats[k] for k in ("average", "pass_at_1", "full_passes", "all_fail", "all_fail_weight", "always_pass_weight")}
        extra["statistics"]["per_run"] = [{k: r[k] for k in ("run", "reward", "passed", "rows", "full_pass", "failed", "cascaded")} for r in stats["runs"]]
    result = taskfiles.save_check(task_dir, "baseline", [rubric_check.RUBRIC, VERIFIER, AUDIT, "04_Prompt.txt", "01_Universe_Inject.sql"], findings, None, extra, now)
    lines = task_precheck.render(label, analysed, wanted, result, title="Baseline").split("\n")
    if stats:
        table = ["## Statistics", "", "| Run | Rows passed | Weighted reward | Every row passed | Failed only because the parent failed |", "|---|---|---|---|---|"]
        table += [f"| {r['run']} | {r['passed']}/{r['rows']} | {r['reward']:.1%} | {'yes' if r['full_pass'] else 'no'} | {', '.join(map(str, r['cascaded'])) or '—'} |" for r in stats["runs"]]
        table += ["", f"Average weighted reward **{stats['average']:.1%}** (bar: 80% or less). Pass@1 **{stats['pass_at_1']:.0%}** "
                  f"({stats['full_passes']} of {len(stats['runs'])}; bar: at most 1 of 4). Rows failing every run: {len(stats['all_fail'])}, "
                  f"{stats['all_fail_weight']:.0%} of the weight. Rows passing every run: {stats['always_pass_weight']:.0%} of the weight.", ""]
        lines = lines[:4] + table + lines[4:]
        sheet = [f"# All-fail sheet: {label}", "",
                 f"The {len(stats['all_fail'])} row(s) that failed in every finished run, with what the verifier said each time. For each, guideline 09 section 8 asks: "
                 "is the row self-contained, atomic, affirmative and grounded in what the persona can see; does it accept valid phrasing and valid alternatives; "
                 "is it truly required by the prompt; and, where errors or async waits were configured, did they fire and does the fallback exist. "
                 f"A row that fails one of these is fixed, not justified. /create-allfail drafts the justifications for the valid rows "
                 f"into `{AUDIT}` and names each invalid row not justified.", ""]
        for i in stats["all_fail"]:
            row = rows[i - 1]
            parent = stats["parents"].get(i)
            sheet += [f"## Row {i} · weight {row.get('weight')}" + (f" · child of row {parent}" if parent else ""), "", f"> {norm(str(row.get('title')))}", ""]
            for r in stats["runs"]:
                reason = r["why"].get(i) or ("failed because its parent failed" if i in r["cascaded"] else "no justification in the paste")
                sheet.append(f"- Run {r['run']}: {norm(reason)[:500]}")
            sheet.append("")
        write_text_atomic(task_dir / SHEET, "\n".join(sheet))
    write_text_atomic(task_dir / ANALYSIS, "\n".join(lines))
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
        print(json.dumps(result, indent=1, ensure_ascii=False, default=str))
    else:
        print(taskfiles.render("BASELINE", result))
        s = result.get("statistics")
        if s:
            print(f"  average weighted reward {s['average']:.1%} (bar 80%)   pass@1 {s['pass_at_1']:.0%} (bar 26%)   all-fail rows {len(s['all_fail'])}")
        print(f"Analysis: Task_Authoring/tasks/{labels[0]}/{ANALYSIS}")
    return 1 if result["verdict"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
