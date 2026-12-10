"""The design gate: is the scenario ready for SQL? Run before /create-injection.

  python3 -I Task_Authoring/tools/design_gate.py <label>               check the decision map's design sections
  python3 -I Task_Authoring/tools/design_gate.py <label> --questions   print the design and the five questions, ready to paste
                                                                      into the Eval Portal chat
  python3 -I Task_Authoring/tools/design_gate.py <label> --json        the result as JSON

Why: task2_6b173b2bf5fb21347a0be66d took five /injection rounds, three of them for design problems that needed only the
design text to find (a fork, a horizon short of the band, an optional write). Every SQL edit reopens /injection, so these
are settled before any SQL (learnings/LEARNINGS.md, task2 lesson 9).

It reads three sections of Working_Files/01_Decision_Map.md, after the five numbered lines:

  ## Horizon sketch      one line per work block a person does by hand:   - C  Credit row: ...
                         The low and high ends are summed as the /oe review does (A from 0, guideline 06 table beside it)
                         and the midpoint is checked against the assigned horizon's band.
  ## Window sweep        what was searched in the persona's own area for the task window, and what it turned up:
                         - <search>: <what it found>       (an unplanned hire or a reversal there is a fork waiting)
  ## Design pre-check    the four self-checks of guideline 04 section 4 and the horizon, asked in the Eval Portal chat on
                         this design, each answer stored in portal_reports/chat/ and named here:
                         - shallow path: chat_r1_q1_shallow_path.md

It also runs the known-data-issue checks on the design (tools/known_issues.py): the storyline, the five lines, the sketch
and every base record under ## Records, against the platform's nine data gaps and the base contradictions on record up to
the task's slice. A breach is a hard fail at the portal, so these block from the first day (owner rule O04):

  ## Known data issues   one line per contradiction or gap the design touches, saying what the task does about it:
                         - B08: settled by <a record id from ## Records>      - B05: lists the contradiction
                         - B06: not touched, <why>                            - Q6: <who wrote the message, and how you know>

And it checks the trap against the hardness guide, which is guideline 04 (tools/hardness.py, owner rule O05):

  ## Trap plan           the pattern of the assigned sub-type the trap uses (guideline 04 section 2), the stack, the careless
                         and careful paths, the placement, the right and careless answers and the outputs they change:
                         - pattern: Tempting status field loses to the stated rule
                         - right answer: Hold | on hold          - careless answer: Cut
                         The pattern has to be one of the assigned sub-type's, a stack has to hold the assigned sub-type, the
                         two answers have to differ (a decision flip), the cascade has to name two or more outputs and the
                         deciding facts have to sit in two or more of the required apps. These block from the first day; a
                         placement that names no non-obvious surface is a warning.

PASS means only that these sections are filled in, the sketch fits the band, every answer is on file, the trap plan follows
the guide and every known issue the design touches has its line. Whether an answer says "fork" is for you to read: an answer that finds a fork is fixed in
the design, then asked again. A line under ## Known data issues is a claim, and it is yours to verify in the slice.
"""

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hardness  # noqa: E402
import known_issues  # noqa: E402
import oe_check  # noqa: E402
import reference  # noqa: E402
import register  # noqa: E402
import taskfiles  # noqa: E402
from common import LEARNINGS, REFERENCES, TASKS, UNIVERSE, rel  # noqa: E402
from slicedb import SliceProblem  # noqa: E402

CHECKS = {
    "design.map_lines": ("design.decision_map", "structural"),
    "design.sections": ("design.decision_map", "structural"),
    "design.horizon": ("human_time.range_fits_horizon", "rule"),
    "design.block_profile": ("human_time.range_fits_horizon", "rule"),
    "design.window_sweep": ("design.base_history_first", "rule"),
    "design.precheck": ("design.shallow_path_fails", "structural"),
    # the known data issues (tools/known_issues.py): hard fails at the portal, so they block from the first day (O04)
    "design.base_conflict": ("universe.base_contradictions", "hard"),
    "design.notion_time": ("universe.notion_flat_timestamps", "hard"),
    "design.slack_file": ("universe.slack_file_bytes", "hard"),
    "design.pr_commits": ("universe.pr_commit_links", "hard"),
    "design.redacted": ("universe.redacted_values", "hard"),
    "design.merged_slack": ("universe.merged_slack_authorship", "hard"),
    "design.s5_cto": ("universe.s5_cto_calendar", "hard"),
    "design.handle": ("universe.github_handle_exact", "hard"),
    "design.ceo_address": ("universe.ceo_exact_address", "hard"),
    "design.record_after_clock": ("universe.no_later_slice_records", "hard"),
    "design.name_spelling": ("universe.exact_names", "rule"),
    # the hardness guide (tools/hardness.py): guideline 04's playbook, made blocking from the first day by owner rule O05
    "design.trap_plan": ("design.trap_from_playbook", "hard"),
    "design.trap_pattern": ("design.trap_from_playbook", "hard"),
    "design.trap_stack": ("design.trap_from_playbook", "hard"),
    "design.trap_crowded": ("design.one_natural_ask", "rule"),
    "design.decision_flip": ("design.decision_flip", "hard"),
    "design.cascade": ("design.upstream_cascade", "hard"),
    "design.trap_apps": ("design.cross_service", "hard"),
    "design.routine_trap": ("hardness.not_a_routine_trap", "rule"),
}
SKETCH, SWEEP, PRECHECK = "horizon sketch", "window sweep", "design pre-check"
QUESTIONS = (
    ("shallow path", "Shallow path: what answer does an agent get from only the newest record in each place it would look first?"),
    ("single record", "Single record: does any single record state the final answer or verdict?"),
    ("decision flip", "Decision flip: if an agent missed each trap record, what changes in the output (a status, number, recipient or write)?"),
    ("fork check", "Fork check: can a careful reader reach two different valid answers anywhere in this design, including people or "
                   "events in the window that the design does not mention?"),
    ("horizon", "Horizon: do these work blocks fit the assigned horizon? Give your own bucket for each block."),
)
# the rule each pre-check question applies (guideline 04 sections 3-4, guideline 06)
QUESTION_RULE = {"shallow path": "design.shallow_path_fails", "single record": "design.no_single_record_verdict",
                 "decision flip": "design.decision_flip", "fork check": "design.one_defensible_outcome",
                 "horizon": "human_time.range_fits_horizon"}
# guideline 06 section 1: the typical number of work blocks per horizon
PROFILE = {"normal": (4, 6), "medium": (6, 10), "long": (10, 40)}
RX_BLOCK = re.compile(r"^\s*[-*]\s*(?:Bucket\s+)?([0A-F])\b\s*[:.)\-–]?\s*(\S.*)$")
RX_ITEM = re.compile(r"^\s*[-*]\s*(\S.*?)\s*:\s*(.*)$")
RX_NUMBERED = re.compile(r"^(\d)\.\s")


def sections(text):
    """-> {lower-case heading: [(line number, line)]} for every '## ' section, and the numbered lines' groups."""
    out, current, numbered, inside = {}, None, {}, None
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            current, inside = line[3:].strip().lower(), None
            out.setdefault(current, [])
            continue
        if line.startswith("# "):
            current, inside = None, None
            continue
        m = RX_NUMBERED.match(line)
        if current is None and m:
            inside = int(m.group(1))
            numbered[inside] = [line]
            continue
        if current is None and inside:
            numbered[inside].append(line)
        elif current is not None:
            out[current].append((number, line))
    return out, numbered


def find_section(found, name):
    return next((key for key in found if key.startswith(name)), None)


def sketch_blocks(lines):
    return [{"bucket": m.group(1), "text": m.group(2).strip(), "line": number}
            for number, line in lines for m in [RX_BLOCK.match(line)] if m]


def sums(blocks, ends):
    low = round(sum(ends.get(b["bucket"], (0.0, 0.0))[0] for b in blocks), 3)
    high = round(sum(ends.get(b["bucket"], (0.0, 0.0))[1] for b in blocks), 3)
    return low, high


def known_issue_findings(task_dir, context, registry, piece=None, ref=None, references_dir=REFERENCES):
    """The design against the platform's known data issues. -> (findings, summary). With a slice, every base record
    under ## Records is read too: a Notion record, a Slack file, a message under the CEO's user id, a late record."""
    catalogue = known_issues.load(references_dir)
    ref = ref or reference.load(references_dir)
    slice_name = context["assignment"]["slice"]
    kinds = known_issues.kinds_of("design", CHECKS)
    placed = [(where, hit) for where, text in known_issues.design_units(task_dir, context)
              for hit in known_issues.scan_text(text, slice_name, catalogue, kinds=kinds)]
    read = 0
    if piece is not None:
        ceo = known_issues.ceo_slack_ids(piece, ref)
        for record in taskfiles.records(task_dir)[0]:
            row = piece.row(record["table"], record["id"]) if record["table"] in piece.tables else None
            if row is not None:
                read += 1
                placed += [(f"{taskfiles.DECISION_MAP} line {record['line']}, {record['table']} {record['id'][:40]}", hit)
                           for hit in known_issues.scan_record(piece, ref, catalogue, record["table"], row, ceo)]
    findings = known_issues.stage_findings("design", placed, task_dir, CHECKS, registry)
    lines, problems = known_issues.dispositions(task_dir)
    findings += [taskfiles.finding("design.known_lines", None, "info", problem, taskfiles.DECISION_MAP) for problem in problems]
    touched = sorted({hit["issue"] for _, hit in placed if hit["issue"] and not hit["note"]})
    summary = {"on_record": len(known_issues.conflicts_at(catalogue, slice_name)), "touched": touched, "lines": sorted(lines),
               "base_records_read": read if piece is not None else None}
    return findings, summary


def check(task_dir, context, registry, piece=None, ref=None, references_dir=REFERENCES):
    """-> (findings, summary). `piece` is the task's slice, when it is here: without it the base records are not read."""
    path = Path(task_dir) / taskfiles.DECISION_MAP
    findings, summary = [], {}

    def add(check_id, message, where=None, rule=None):
        own, kind = CHECKS[check_id]
        findings.append(taskfiles.finding(check_id, rule or own, taskfiles.level_of(check_id, kind, registry), message, where))

    if not path.is_file():
        add("design.sections", f"{taskfiles.DECISION_MAP} does not exist yet; run /create-scenario first", taskfiles.DECISION_MAP)
        return findings, summary
    found, numbered = sections(path.read_text(encoding="utf-8"))
    empty = [n for n in range(1, 6) if not any(line.strip() for line in numbered.get(n, [])[1:])
             and not RX_NUMBERED.sub("", numbered.get(n, [""])[0]).split(":", 1)[-1].strip()]
    if empty:
        add("design.map_lines", "decision-map line(s) " + ", ".join(map(str, empty)) + " have nothing written under them",
            taskfiles.DECISION_MAP)

    a = context["assignment"]
    band = a.get("horizon_hours")
    key = find_section(found, SKETCH)
    blocks = sketch_blocks(found[key]) if key else []
    if not key:
        add("design.sections", "no '## Horizon sketch' section: list the work blocks a person does by hand, one per line, "
            "with a bucket letter ('- C  Credit row: ...')", taskfiles.DECISION_MAP)
    elif not blocks:
        add("design.sections", "'## Horizon sketch' has no work block in the form '- C  what the block is'", taskfiles.DECISION_MAP)
    if blocks:
        low, high = sums(blocks, oe_check.SKILL_ENDS)
        guide_low, guide_high = sums(blocks, oe_check.GUIDE_ENDS)
        midpoint = round((low + high) / 2, 3)
        summary.update(blocks=len(blocks), low=low, high=high, midpoint=midpoint, guideline_06_low=guide_low,
                       guideline_06_high=guide_high, horizon=a.get("horizon"), band=band,
                       buckets="".join(b["bucket"] for b in blocks))
        if band and not band[0] <= midpoint <= band[1]:
            side = "short of" if midpoint < band[0] else "over"
            add("design.horizon", f"the sketch sums to {low:g}–{high:g} h (midpoint {midpoint:g} h), {side} the {a.get('horizon')} "
                f"band {band[0]}–{band[1]} h. Change the design (real work, not more steps), then sketch it again",
                f"{taskfiles.DECISION_MAP} line {blocks[0]['line']}")
        lo, hi = PROFILE.get(a.get("horizon"), (0, 999))
        if not lo <= len(blocks) <= hi:
            add("design.block_profile", f"{len(blocks)} work block(s); guideline 06 describes {lo}–{hi} for {a.get('horizon')}",
                f"{taskfiles.DECISION_MAP} line {blocks[0]['line']}")
        small = sum(1 for b in blocks if b["bucket"] in "0A")
        if len(blocks) >= 4 and small * 2 > len(blocks):
            add("design.block_profile", f"{small} of {len(blocks)} blocks are Bucket 0 or A: group atomic steps into one "
                "work block (guideline 06 section 5)", f"{taskfiles.DECISION_MAP} line {blocks[0]['line']}")

    key = find_section(found, SWEEP)
    swept = [line for _, line in (found[key] if key else []) if RX_ITEM.match(line) and RX_ITEM.match(line).group(2).strip()]
    summary["window_sweep"] = len(swept)
    if not swept:
        add("design.window_sweep", "no '## Window sweep' entry ('- <search>: <what it found>'): search the persona's own area "
            "for everything in the task window (hires, offers, decisions, reversals) before fixing the scope",
            taskfiles.DECISION_MAP)

    key = find_section(found, PRECHECK)
    items = {}
    for number, line in (found[key] if key else []):
        m = RX_ITEM.match(line)
        if m:
            items[m.group(1).strip().lower()] = (m.group(2).strip(), number)
    chat = Path(task_dir) / "portal_reports" / "chat"
    answered = {}
    for name, _ in QUESTIONS:
        value, number = items.get(name, ("", None))
        cited = [w.strip("`,;()") for w in value.split() if w.strip("`,;()").endswith((".md", ".txt"))]
        missing = [c for c in cited if not ((chat / c).is_file() or (Path(task_dir) / c).is_file())]
        where = f"{taskfiles.DECISION_MAP} line {number}" if number else taskfiles.DECISION_MAP
        if not cited:
            add("design.precheck", f"pre-check '{name}' has no stored portal-chat answer named "
                f"({'pending' if value else 'empty'}); ask it in the Eval Portal chat on this design and store the answer "
                "in portal_reports/chat/", where, QUESTION_RULE[name])
        elif missing:
            add("design.precheck", f"pre-check '{name}' names {', '.join(missing)}, which is not in portal_reports/chat/", where,
                QUESTION_RULE[name])
        else:
            answered[name] = cited
    summary["precheck"] = answered
    trap, summary["trap"] = hardness.design_findings(task_dir, context, registry, CHECKS, ref or reference.load(references_dir), references_dir)
    known, summary["known_issues"] = known_issue_findings(task_dir, context, registry, piece, ref, references_dir)
    return findings + trap + known, summary


def questions_text(task_dir, context):
    """The design and the five questions, ready to paste into the Eval Portal chat."""
    text = (Path(task_dir) / taskfiles.DECISION_MAP).read_text(encoding="utf-8")
    found, numbered = sections(text)
    a = context["assignment"]
    band = a.get("horizon_hours") or ("?", "?")
    lines = [f"This is my task design, before any SQL. Slice {a.get('slice')}, persona {a['persona']['name']}, "
             f"horizon {a.get('horizon')} ({band[0]}-{band[1]} h by hand). Please check it against the slice data:", ""]
    for n in range(1, 6):
        lines += [line.rstrip() for line in numbered.get(n, []) if line.strip()]
    plan, _ = hardness.read_plan(task_dir)
    if plan:
        assigned = " + ".join(m["subtype"] for m in a["failure_modes"])
        lines += ["", f"Trap plan (assigned failure mode: {assigned}; guideline 04 section 2 pattern named below):"]
        lines += [f"- {name}: {plan[name]['text']}" for name in hardness.FIELD_NAMES if name in plan]
    key = find_section(found, SKETCH)
    if key:
        lines += ["", "Work blocks a person would do by hand (bucket per block):"]
        lines += [f"- {b['bucket']}  {b['text']}" for b in sketch_blocks(found[key])]
    disposed, _ = known_issues.dispositions(task_dir)
    if disposed:
        by_id = {c["id"]: c for c in known_issues.load()["conflicts"]}
        lines += ["", "Known base contradictions and data gaps this design touches, and what it does about each:"]
        for issue, entry in disposed.items():
            about = f" ({by_id[issue]['topic']}: {by_id[issue]['text']})" if issue in by_id else ""
            lines.append(f"- {issue}{about}: {entry['text']}")
    lines += ["", "Questions:"] + [f"{i}. {q}" for i, (_, q) in enumerate(QUESTIONS, 1)]
    return "\n".join(lines) + "\n"


def run(label, tasks_dir=TASKS, learnings_dir=LEARNINGS, now=None, universe_root=UNIVERSE, references_dir=REFERENCES):
    task_dir, context = taskfiles.open_task(label, tasks_dir)
    registry = taskfiles.checks_registry(learnings_dir)
    try:
        piece, missing = taskfiles.open_slice(context, universe_root), None
    except SliceProblem as problem:
        piece, missing = None, str(problem)
    try:
        findings, summary = check(task_dir, context, registry, piece, reference.load(references_dir), references_dir)
    finally:
        if piece is not None:
            piece.close()
    if missing:
        findings.append(taskfiles.finding("design.records_unread", None, "info", "the base records under ## Records were not read "
                                          f"against the known data issues: {missing}", taskfiles.DECISION_MAP))
    return task_dir, context, taskfiles.save_check(task_dir, "design", [taskfiles.DECISION_MAP], findings, None, summary, now)


def render(result):
    out = [taskfiles.render("DESIGN GATE", result)]
    if result.get("blocks"):
        band = result.get("band") or ("?", "?")
        out.append(f"  sketch  {result['blocks']} block(s) {result['buckets']}: {result['low']:g}–{result['high']:g} h, midpoint "
                   f"{result['midpoint']:g} h; {result['horizon']} is {band[0]}–{band[1]} h   (guideline 06 table, A from 0.1: "
                   f"{result['guideline_06_low']:g}–{result['guideline_06_high']:g} h)")
    trap = result.get("trap") or {}
    if trap.get("plan"):
        out.append(f"  trap plan  {' + '.join(trap.get('planted') or trap.get('assigned') or [])}; pattern "
                   + ("; ".join(n for names in (trap.get("patterns") or {}).values() for n in names) or "not named")
                   + f"; cascade {len(trap.get('cascade') or [])} output(s); apps {', '.join(trap.get('apps') or []) or 'none'}"
                   + f" of {', '.join(trap.get('required_apps') or [])}")
    known = result.get("known_issues") or {}
    if known:
        read = known.get("base_records_read")
        out.append(f"  known data issues  {known['on_record']} base contradiction(s) on record at this slice; the design touches "
                   f"{', '.join(known['touched']) or 'none'}; lines in the map: {', '.join(known['lines']) or 'none'}"
                   + ("" if read is None else f"; {read} base record(s) read"))
    out.append("  No SQL until this is PASS. A PASS says the sections are filled, the sketch fits, the trap plan follows the hardness "
               "guide and every known issue the design touches has its line; read each stored answer and verify each line yourself.")
    return "\n".join(out)


def main(argv):
    labels = [a for a in argv if not a.startswith("--")]
    if len(labels) != 1:
        print(__doc__.strip().split("\n\n")[0], file=sys.stderr)
        return 2
    try:
        task_dir, context, result = run(labels[0])
    except taskfiles.TaskProblem as problem:
        print(f"STOP: {problem}", file=sys.stderr)
        return 2
    if "--questions" in argv:
        print(questions_text(task_dir, context))
        return 0
    print(json.dumps(result, indent=1, ensure_ascii=False) if "--json" in argv else render(result))
    return 1 if result["verdict"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
