#!/usr/bin/env python3
"""First-pass controls: the stage gate's own checks, reported as warnings until backtested.

    python3 -I Task_Authoring/tools/first_pass_controls.py <stage> <label> [--json]
    python3 -I Task_Authoring/tools/first_pass_controls.py modes

The first pass is what runs before the portal: it keeps a mistake out of a portal round. Its checks
for this phase are exactly the three the stage gate adds (gate.local_block, gate.chain_current,
gate.self_review), and they are called through stage_gate's own helpers, never reimplemented here.

Every mode comes from learnings/check_modes.json through taskfiles.level_of: this tool holds policy
constants only and never its own modes. A check that is in warn mode says so in its message, and
tools/backtest.py promote stays the only path to block. A helper that fails is reported as a warning
finding and never takes the stage down: a broken first-pass tool must not stop the gate.
Exit: 0 on PASS, 1 on WARN or FAIL, 2 when refused (no task, unknown stage).
"""

import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import stage_gate  # noqa: E402
import taskfiles  # noqa: E402
from common import LEARNINGS, REFERENCES, TASKS, read_json  # noqa: E402

POLICY = REFERENCES / "first_pass_policy.json"
DEFAULTS = {"schema": "first-pass-policy-v1", "constants": {"promote_min_confirmations": 2}}
SUFFIX = "[first-pass check in warn mode: reported, not blocking]"
# gate check id -> the stage_gate helper that produces it, looked up by name so a test can break one
HELPERS = {"gate.local_block": "local_block_findings",
           "gate.chain_current": "chain_findings",
           "gate.self_review": "self_review_findings"}
USAGE = ("usage: python3 -I Task_Authoring/tools/first_pass_controls.py <stage> <label> [--json]\n"
         "       python3 -I Task_Authoring/tools/first_pass_controls.py modes")


def policy(path=None):
    """The policy constants. A missing file, or a missing constant, falls back to the defaults."""
    path = Path(path or POLICY)
    data = {}
    if path.is_file():
        try:
            data = read_json(path)
        except (OSError, ValueError):
            data = {}
    constants = dict(DEFAULTS["constants"])
    constants.update(data.get("constants") or {})
    return {"schema": data.get("schema") or DEFAULTS["schema"], "constants": constants}


def modes(learnings_dir=LEARNINGS):
    """The current mode of each first-pass check, from learnings/check_modes.json alone."""
    registry = taskfiles.checks_registry(learnings_dir)
    return {check: taskfiles.level_of(check, stage_gate.CHECKS[check][1], registry) for check in stage_gate.CHECKS}


def check_stage(stage, label, tasks_dir=TASKS, learnings_dir=LEARNINGS):
    """Run the stage's first-pass checks. -> {"stage", "label", "verdict", "findings"}."""
    stage_gate.stage_of(stage)
    task_dir, _context = taskfiles.open_task(label, tasks_dir, need_ready=False)
    registry = taskfiles.checks_registry(learnings_dir)
    findings = []
    for check, helper in HELPERS.items():
        rule, kind = stage_gate.CHECKS[check]
        try:
            produced = getattr(stage_gate, helper)(task_dir, stage) or []
        except Exception as problem:                       # a broken helper is a warning, never a stop
            findings.append(taskfiles.finding(check, rule, "warn", f"{problem}: {SUFFIX}"))
            continue
        level = taskfiles.level_of(check, kind, registry)
        for item in produced:
            message = item.get("message") or ""
            if level == "warn":
                message = f"{message} {SUFFIX}"
            findings.append(taskfiles.finding(item.get("check") or check, item.get("rule") or rule, level, message, item.get("where")))
    return {"stage": stage, "label": label, "verdict": taskfiles.verdict_of(findings), "findings": findings}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    args = [a for a in argv if not a.startswith("--")]
    if args == ["modes"]:
        found = modes()
        print(json.dumps(found, indent=1) if "--json" in argv else "\n".join(f"{check}  {mode}" for check, mode in found.items()))
        return 0
    if len(args) != 2:
        print(USAGE, file=sys.stderr)
        return 2
    stage, label = args
    try:
        found = check_stage(stage, label)
    except (taskfiles.TaskProblem, stage_gate.StageGateProblem) as problem:
        print(f"STOP: {problem}", file=sys.stderr)
        return 2
    if "--json" in argv:
        print(json.dumps(found, indent=1, ensure_ascii=False))
    else:
        result = {"stage": stage_gate.stage_of(stage), "verdict": found["verdict"], "predicts": None, "findings": found["findings"]}
        print(taskfiles.render(f"FIRST PASS /{stage}", result))
        print("  Modes: learnings/check_modes.json; tools/backtest.py promote is the only path to block.")
    return 0 if found["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
