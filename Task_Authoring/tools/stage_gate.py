#!/usr/bin/env python3
"""/stage-gate <label> <stage>: a LOCAL pass block for one stage, and the chain that keeps it current.

    python3 -I Task_Authoring/tools/stage_gate.py <label> <stage> [--paste] [--json]
    python3 -I Task_Authoring/tools/stage_gate.py <label> --list [--json]

Stages are the five portal reviews: injection, prompt, hardness, oe, rubric. A gate run reads the
stage's own local check (Working_Files/checks/<stage>.json), copies its findings, then adds three
checks of its own: every earlier stage has a pasted block whose recorded hashes still match the bytes
on disk (gate.chain_current), Working_Files/self_review/<stage>.md holds a '## Self-review' heading
(gate.self_review), and this stage's pasted block is present and current (gate.local_block).

--paste writes one fenced block into Working_Files/self_review/<stage>.md, under that heading, and
only when the gate run is PASS. It replaces an earlier block for the same stage, so there is exactly
one block per stage, and it writes no other file. The block lists the sha256 of exactly the files the
local check read, so any later edit is visible; the block itself lives only in Working_Files/, so
pasting can never change an artifact hash.

A block says LOCAL on purpose: it is not a portal verdict, and it is never pasted into the portal
chat, the task builder or a submitted file. The hash gate in /task-status stays the source of truth.
The mode of each gate check comes from learnings/check_modes.json through taskfiles.level_of; only
tools/backtest.py promote makes one blocking.
Exit: 0 on PASS, 1 on WARN or FAIL, 2 when refused (no task, unknown stage).
"""

import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate  # noqa: E402
import taskfiles  # noqa: E402
from common import TASKS, now_utc, rel, sha256_file, write_text_atomic  # noqa: E402

# review name -> the local check stage that prepares it, in the order the chain runs
STAGE_OF = {review: stage for review, stage, _depends, _own in gate.REVIEWS}
STAGES = tuple(STAGE_OF)
TOOL = {"injection": "/create-injection", "prompt": "/create-prompt-writing check", "hardness": "/create-hardening",
        "oe": "/create-oe-writing check", "rubric": "/create-rubric-writing check"}
# gate check id -> (register rule, the tool's own declaration of what the check is)
CHECKS = {"gate.local_block": ("qc.stage_gate_local_block", "rule"),
          "gate.chain_current": ("qc.stage_gate_chain_current", "rule"),
          "gate.self_review": ("qc.stage_gate_self_review", "rule")}
FOLDER = "Working_Files/self_review"
HEADING = "## Self-review"
FENCE = "```"
LOCAL_LINE = "LOCAL, not a portal verdict. The hash gate in /task-status stays the source of truth."
RX_GATE_LINE = re.compile(r"^STAGE GATE (\S+): LOCAL PASS - (.*) - (\S+)$")
RX_FILES_LINE = re.compile(r"^files:(.*)$")
RX_ESCAPE = re.compile(r"%(20|25)")
RX_ENTRY = re.compile(r"^\s*[-*]\s+(record|expected|parent)\s+(.+?)\s*$", re.M)
RX_OE = re.compile(r"^OE\s+(\d+)\b")
USAGE = ("usage: python3 -I Task_Authoring/tools/stage_gate.py <label> <stage> [--paste] [--json]\n"
         "       python3 -I Task_Authoring/tools/stage_gate.py <label> --list [--json]\n"
         "stages: " + ", ".join(STAGES))


class StageGateProblem(Exception):
    """The stage is not one of the five reviews, or the task cannot be read."""


def stage_of(stage):
    """The local check stage of one review (inject for injection, precheck for hardness, ...)."""
    if stage not in STAGE_OF:
        raise StageGateProblem(f"'{stage}' is not a review stage; stages are: {', '.join(STAGES)}")
    return STAGE_OF[stage]


def _level(check_id, registry):
    rule, kind = CHECKS[check_id]
    return taskfiles.level_of(check_id, kind, registry)


def self_review_path(task_dir, stage):
    return Path(task_dir) / FOLDER / f"{stage}.md"


def disk_hash(task_dir, name):
    path = Path(task_dir) / name
    return sha256_file(path) if path.is_file() else None


# --------------------------------------------------------------------------- pasted blocks

def files_in(inner):
    """The name -> sha256 pairs of one block's `files:` line. An empty value means the file was absent."""
    out = {}
    for line in inner[1:]:
        match = RX_FILES_LINE.match(line)
        if match:
            for pair in match.group(1).split():
                name, _sep, value = pair.rpartition("=")
                if name:
                    out[_unescape(name)] = value or None
            break
    return out


def _escape(name):
    """A name in the space-separated `files:` line: a space would split the pair, so it is escaped."""
    return str(name).replace("%", "%25").replace(" ", "%20")


def _unescape(name):
    return RX_ESCAPE.sub(lambda hit: " " if hit.group(1) == "20" else "%", name)


def parse_blocks(text):
    """Every fenced block that opens with a STAGE GATE line, in file order.

    -> [{"stage", "label", "made_at", "files", "lines", "start", "end"}]; start and end are the
    line numbers of the opening and closing fences."""
    lines = str(text).replace("\r\n", "\n").split("\n")
    out, number = [], 0
    while number < len(lines):
        if lines[number].strip().startswith(FENCE):
            close = number + 1
            while close < len(lines) and not lines[close].strip().startswith(FENCE):
                close += 1
            inner = lines[number + 1:close]
            match = RX_GATE_LINE.match(inner[0]) if inner else None
            if match:
                out.append({"stage": match.group(1), "label": match.group(2), "made_at": match.group(3),
                            "files": files_in(inner), "lines": inner, "start": number, "end": min(close, len(lines) - 1)})
            number = close + 1
        else:
            number += 1
    return out


def latest_block(task_dir, stage):
    """This stage's last pasted block in its own self-review file, or None."""
    path = self_review_path(task_dir, stage)
    if not path.is_file():
        return None
    found = [block for block in parse_blocks(path.read_text(encoding="utf-8")) if block["stage"] == stage]
    return found[-1] if found else None


def block_state(task_dir, stage):
    """-> (current | stale | missing, the files whose bytes changed since the block was pasted)."""
    block = latest_block(task_dir, stage)
    if block is None:
        return "missing", []
    changed = [name for name, recorded in sorted(block["files"].items()) if recorded != disk_hash(task_dir, name)]
    return ("stale" if changed else "current"), changed


def block_text(label, stage, hashes, check, made_at=None):
    """The fenced LOCAL block: this stage, the label, the time, the hashes of exactly the files read.

    `hashes` is the check record's `files`; the numbers on the last line count that record's own
    findings. The pairs are space-separated, so a file name that holds a space is written with %20
    (and a % as %25). A PASS block is only built for a run whose findings are clear of block and warn."""
    findings = (check or {}).get("findings") or []
    blocking = sum(1 for f in findings if f.get("level") == "block")
    warnings = sum(1 for f in findings if f.get("level") == "warn")
    checks = len({f.get("check") for f in findings if f.get("check")})
    pairs = " ".join(f"{_escape(name)}={hashes[name] or ''}" for name in sorted(hashes))
    lines = [f"STAGE GATE {stage}: LOCAL PASS - {label} - {made_at or now_utc()}", LOCAL_LINE,
             "files:" + (f" {pairs}" if pairs else ""), f"blocking {blocking} · warnings {warnings} · checks {checks}"]
    return "\n".join([FENCE] + lines + [FENCE])


def splice(text, stage, block_lines):
    """Put one block for `stage` under the Self-review heading, dropping any earlier block for it."""
    lines = str(text).replace("\r\n", "\n").split("\n")
    drop = {block["start"]: block["end"] for block in parse_blocks("\n".join(lines)) if block["stage"] == stage}
    kept, number = [], 0
    while number < len(lines):
        end = drop.get(number)
        if end is not None:
            number = end + 1
            if number < len(lines) and not lines[number].strip():
                number += 1                                  # the blank line the block was followed by
            continue
        kept.append(lines[number])
        number += 1
    while kept and not kept[0].strip():
        kept.pop(0)
    heading = next((n for n, line in enumerate(kept) if line.strip() == HEADING), None)
    if heading is None:
        while kept and not kept[-1].strip():
            kept.pop()
        kept = (kept + [""] if kept else []) + [HEADING]
        heading = len(kept) - 1
    at = heading + 1
    while at < len(kept) and not kept[at].strip():
        at += 1
    kept[at:at] = block_lines + [""]
    while kept and not kept[-1].strip():
        kept.pop()
    return "\n".join(kept) + "\n"


# --------------------------------------------------------------------------- the gate's own checks

def stale_files(task_dir, check):
    """Files the check read whose bytes on disk are not the ones it recorded (a missing file counts)."""
    return [name for name, recorded in sorted((check.get("files") or {}).items())
            if recorded != disk_hash(task_dir, name)]


def chain_findings(task_dir, stage):
    """One finding per earlier review whose pasted block is missing or of older bytes."""
    stage_of(stage)
    registry = taskfiles.checks_registry()
    level = _level("gate.chain_current", registry)
    rule = CHECKS["gate.chain_current"][0]
    out = []
    for upstream in STAGES[:STAGES.index(stage)]:
        state, changed = block_state(task_dir, upstream)
        where = rel(self_review_path(task_dir, upstream))
        if state == "missing":
            out.append(taskfiles.finding("gate.chain_current", rule, level,
                                         f"no LOCAL block pasted for /{upstream}, which comes before /{stage}: pass that stage and paste its block first",
                                         where))
        elif state == "stale":
            out.append(taskfiles.finding("gate.chain_current", rule, level,
                                         f"/{upstream}'s pasted block is of older bytes: {', '.join(changed)} changed since it was pasted; "
                                         "run that stage again and paste its block", where))
    return out


def _required_objects(task_dir, stage):
    """The objects a Self-review must cover: decision-map records, OE 'Expected:' values, rubric parents.

    -> [(kind, key, shown)]. `key` is what an entry line must hold; `shown` is what a finding lists."""
    objects = []
    for record in taskfiles.records(task_dir)[0]:
        objects.append(("record", f"{record['table']} {record['id']}", f"{record['table']} {record['id']}"))
    oe_path = Path(task_dir) / "08_Oracle_Events.md"
    if oe_path.is_file():
        current = None
        for line in oe_path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n").split("\n"):
            m = RX_OE.match(line)
            if m:
                current = m.group(1)
            elif current and line.strip().startswith("Expected:"):
                objects.append(("expected", f"OE {current}", f"OE {current}"))
    rubric_path = Path(task_dir) / "09_Rubrics.json"
    if rubric_path.is_file():
        try:
            for row in json.loads(rubric_path.read_text(encoding="utf-8")):
                if isinstance(row, dict) and row.get("weight") == 0 and row.get("title"):
                    objects.append(("parent", row["title"], row["title"][:60]))
        except (ValueError, OSError):
            pass
    return objects


def self_review_findings(task_dir, stage):
    """Findings when the stage's self-review file, its heading, or a required counter-reading is missing.

    The minimum is object-derived (port plan, review M5): one entry per decision-map record, per
    Oracle Event 'Expected:' value and per rubric parent row, in the lines
    '- record <table> <id>', '- expected OE <n>' and '- parent <title>'. Ships as a WARN and is
    backtested like any rule before it may block."""
    stage_of(stage)
    level = _level("gate.self_review", taskfiles.checks_registry())
    rule = CHECKS["gate.self_review"][0]
    path = self_review_path(task_dir, stage)
    here = rel(path)
    if not path.is_file():
        return [taskfiles.finding("gate.self_review", rule, level,
                                  f"{here} does not exist: write the Self-review there, under a '{HEADING}' heading", here)]
    text = path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    if not any(line.strip() == HEADING for line in text.split("\n")):
        return [taskfiles.finding("gate.self_review", rule, level,
                                  f"{here} has no '{HEADING}' heading: add one and write the Self-review under it", here)]
    covered = [(m.group(1), m.group(2).strip().lower()) for m in RX_ENTRY.finditer(text)]

    def covers(payload, key):
        p, k = payload.lower(), key.lower()
        return p == k or p.startswith(k + ":") or p.startswith(k + " ")

    missing = [shown for kind, key, shown in _required_objects(task_dir, stage)
               if not any(k == kind and covers(p, key) for k, p in covered)]
    if missing:
        listed = "; ".join(missing[:6])
        return [taskfiles.finding("gate.self_review", rule, level,
                                  f"the Self-review covers {len(_required_objects(task_dir, stage)) - len(missing)} of "
                                  f"{len(_required_objects(task_dir, stage))} required objects; missing: {listed}. "
                                  "One '- record <table> <id>', '- expected OE <n>' or '- parent <title>' line per object", here)]
    return []


def local_block_findings(task_dir, stage):
    """A finding when this stage's pasted block is missing (an info line) or of older bytes."""
    stage_of(stage)
    state, changed = block_state(task_dir, stage)
    rule = CHECKS["gate.local_block"][0]
    here = rel(self_review_path(task_dir, stage))
    if state == "missing":
        return [taskfiles.finding("gate.local_block", rule, "info",
                                  f"no LOCAL block pasted for /{stage} yet: run stage_gate.py <label> {stage} --paste once this gate passes", here)]
    if state == "stale":
        return [taskfiles.finding("gate.local_block", rule, _level("gate.local_block", taskfiles.checks_registry()),
                                  f"the pasted block in {here} is of older bytes: {', '.join(changed)} changed since it was pasted; run --paste again", here)]
    return []


# --------------------------------------------------------------------------- a gate run

def gate_run(label, stage, tasks_dir=TASKS):
    """One stage's gate run. -> {"verdict", "findings", "pasted", "check"}.

    `pasted` is True when a current block exists, False when it is missing or stale, and None when
    the stage has no local check to certify. The check's own findings are copied verbatim."""
    stage_of(stage)
    task_dir, _context = taskfiles.open_task(label, tasks_dir, need_ready=False)
    return run_on(task_dir, label, stage)


def run_on(task_dir, label, stage):
    findings = []
    check = taskfiles.load_check(task_dir, stage_of(stage))
    if check is None:
        findings.append(taskfiles.finding("gate.no_check", None, "block",
                                          f"{label}: no local check record for /{stage} yet (Working_Files/checks/{stage_of(stage)}.json): "
                                          f"run {TOOL[stage]} first", None))
    else:
        changed = stale_files(task_dir, check)
        if changed:
            findings.append(taskfiles.finding("gate.stale_check", None, "block",
                                              f"the local check of /{stage} is of older bytes: {', '.join(changed)} changed since it ran; "
                                              f"run {TOOL[stage]} again", f"Working_Files/checks/{stage_of(stage)}.json"))
        findings.extend(dict(item) for item in check.get("findings") or [])
    findings.extend(chain_findings(task_dir, stage))
    findings.extend(self_review_findings(task_dir, stage))
    findings.extend(local_block_findings(task_dir, stage))
    state, _changed = block_state(task_dir, stage)
    return {"verdict": taskfiles.verdict_of(findings), "findings": findings,
            "pasted": None if check is None else state == "current", "check": check}


def paste(label, stage, tasks_dir=TASKS):
    """Write the stage's LOCAL block, only on PASS. -> (done, message). Never writes another file."""
    stage_of(stage)
    run = gate_run(label, stage, tasks_dir)
    if run["verdict"] != "PASS":
        named = [item["message"] for item in run["findings"] if item["level"] in ("block", "warn")]
        return False, (f"{stage}: the gate is {run['verdict']}, so nothing was pasted" + (f": {named[0]}" if named else ""))
    task_dir, _context = taskfiles.open_task(label, tasks_dir, need_ready=False)
    check = run["check"]
    text = block_text(label, stage, check.get("files") or {}, check)
    path = self_review_path(task_dir, stage)
    old = path.read_text(encoding="utf-8") if path.is_file() else ""
    new = splice(old, stage, text.split("\n"))
    if new != old:
        write_text_atomic(path, new)
    return True, f"{stage}: pasted the LOCAL block into {rel(path)}"


def list_stages(label, tasks_dir=TASKS):
    """Per stage: the state of its pasted block and whether its self-review file exists."""
    task_dir, _context = taskfiles.open_task(label, tasks_dir, need_ready=False)
    out = []
    for stage in STAGES:
        state, _changed = block_state(task_dir, stage)
        out.append({"stage": stage, "block": state, "self_review": self_review_path(task_dir, stage).is_file()})
    return out


# --------------------------------------------------------------------------- command line

def render_list(rows):
    return "\n".join(f"{row['stage']:<10} block {row['block']:<8} self_review {'yes' if row['self_review'] else 'no'}" for row in rows)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    args = [a for a in argv if not a.startswith("--")]
    if not args or len(args) > 2:
        print(USAGE, file=sys.stderr)
        return 2
    label = args[0]
    stage = args[1] if len(args) > 1 else None
    try:
        if "--list" in argv:
            rows = list_stages(label)
            print(json.dumps(rows, indent=1) if "--json" in argv else render_list(rows))
            return 0
        if stage is None:
            print(USAGE, file=sys.stderr)
            return 2
        run = gate_run(label, stage)
    except (taskfiles.TaskProblem, StageGateProblem) as problem:
        print(f"STOP: {problem}", file=sys.stderr)
        return 2
    pasted = paste(label, stage) if "--paste" in argv else None     # the printed verdict is the run's own
    if "--json" in argv:
        found = {"label": label, "stage": stage, **run}
        if pasted is not None:
            found["paste"] = {"done": pasted[0], "message": pasted[1]}
        print(json.dumps(found, indent=1, ensure_ascii=False))
    else:
        result = {"stage": stage_of(stage), "verdict": run["verdict"], "predicts": None, "findings": run["findings"]}
        print(taskfiles.render(f"STAGE GATE /{stage}", result))
        task_dir, _context = taskfiles.open_task(label, need_ready=False)
        state, _changed = block_state(task_dir, stage)
        print(f"  Self-review: {rel(self_review_path(task_dir, stage))} (LOCAL block {state})")
        if pasted is not None:
            print(pasted[1])
    return 0 if run["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
