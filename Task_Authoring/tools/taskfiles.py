"""One task folder: its context, its decision-map records, and the results of the local checks.

Shared by every stage tool so they agree on where things are and on what a check result looks like.

A local check result (Working_Files/checks/<stage>.json, and one line per run in history.jsonl):
  stage      inject | prompt | oe | human_time | rubric | precheck | baseline
  files      {file name: sha256} of exactly what was read
  verdict    PASS (nothing found) | WARN (something to read) | FAIL (a blocking finding)
  predicts   the portal verdict this check expects for its review (PASS / NON-FAIL / FAIL), or null
  findings   [{check, rule, level, message, where}]   level: block | warn | info

Finding levels come from learnings/check_modes.json (see checks_registry below):
  structural checks say the file itself cannot work (SQL that names a column that does not exist). They block
             from the first day: they are facts about the file, not guesses about the portal.
  rule checks predict what a portal review will say. They start as warnings and block only after a backtest
             against stored portal reports (tools/backtest.py).
"""

import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import LEARNINGS, TASKS, UNIVERSE, now_utc, read_json, sha256_file, write_json_atomic  # noqa: E402
from slicedb import Slice  # noqa: E402

CONTEXT = "Working_Files/00_Task_Context.json"
DECISION_MAP = "Working_Files/01_Decision_Map.md"
DOSSIER = "Working_Files/01_Evidence_Dossier.md"
CHECKS = "Working_Files/checks"
MODES = "check_modes.json"
STAGES = ("inject", "prompt", "precheck", "oe", "human_time", "rubric", "baseline")
# the portal review each local stage prepares for (a prediction is a prediction of that review's verdict)
REVIEW_OF = {"inject": "injection", "prompt": "prompt", "precheck": "hardness", "oe": "oe", "human_time": "oe", "rubric": "rubric"}
RX_RECORD = re.compile(r"^\s*(?:[-*]\s+)?`?([a-z]+\.[a-z_]+)`?\s+`?(\S.*?)`?\s*(?:#\s*(.*))?$")


class TaskProblem(Exception):
    """The task folder is missing, or not ready for this stage."""


def open_task(label, tasks_dir=TASKS, need_ready=True):
    """-> (task folder, context). Refuses a task whose assignment is not ready, so no stage runs on a guess."""
    task_dir = Path(tasks_dir) / label
    path = task_dir / CONTEXT
    if not path.is_file():
        raise TaskProblem(f"there is no task '{label}' with a context. Start it with /create-goal {label}.")
    context = read_json(path)
    if need_ready and context.get("status") != "ready":
        raise TaskProblem(f"{label}: the assignment is '{context.get('status')}', not ready. Fix it with /create-goal {label}.")
    return task_dir, context


def open_slice(context, universe_root=UNIVERSE):
    """The task's own slice. Raises slicedb.SliceProblem when it is not downloaded: never another slice."""
    return Slice(context["assignment"]["slice"], universe_root)


ARTIFACTS = ("01_Universe_Inject.sql", "04_Prompt.txt", "05_Human_Time.md", "08_Oracle_Events.md", "09_Rubrics.json")


def artifact_hashes(task_dir, template_dir=None):
    """sha256 of each file a portal review reads, or None while it is empty or still the untouched template."""
    from common import TEMPLATE
    template_dir = Path(template_dir or TEMPLATE)
    out = {}
    for name in ARTIFACTS:
        path, blank = Path(task_dir) / name, template_dir / name
        if not path.is_file() or not path.stat().st_size or (blank.is_file() and blank.read_bytes() == path.read_bytes()):
            out[name] = None
        else:
            out[name] = sha256_file(path)
    return out


def records(task_dir):
    """The records a task relies on, from the '## Records' section of the decision map.

    One per line:  service.table  <row id>  # what it is      -> ([{"table","id","note","line"}], problems)
    """
    path = Path(task_dir) / DECISION_MAP
    found, problems, inside = [], [], False
    if not path.is_file():
        return found, [f"{DECISION_MAP} does not exist yet; /create-scenario creates it"]
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("#"):
            inside = line.strip().lower().lstrip("# ").startswith("records")
            continue
        if not inside or not line.strip() or line.lstrip().startswith(("<!--", ">", "One line per", "Example")):
            continue
        m = RX_RECORD.match(line)
        if m:
            found.append({"table": m.group(1), "id": m.group(2).strip(), "note": (m.group(3) or "").strip(), "line": number})
        else:
            problems.append(f"{DECISION_MAP} line {number} is not 'service.table  <row id>  # note': {line.strip()[:80]}")
    return found, problems


# --------------------------------------------------------------------------------- check results

def checks_registry(learnings_dir=LEARNINGS):
    path = Path(learnings_dir) / MODES
    return read_json(path) if path.is_file() else {"schema": 1, "checks": {}}


def level_of(check, kind, registry):
    """block or warn for one check, from the registry; `kind` is the tool's own declaration (structural | rule)."""
    entry = registry["checks"].get(check) or {}
    mode = entry.get("mode") or ("block" if kind == "structural" else "warn")
    return "block" if mode == "block" else "warn"


def finding(check, rule, level, message, where=None):
    return {"check": check, "rule": rule, "level": level, "message": message, "where": where}


def verdict_of(findings):
    levels = {f["level"] for f in findings}
    return "FAIL" if "block" in levels else "WARN" if "warn" in levels else "PASS"


def predict(findings, rules):
    """What the stage's portal review is likely to say, from the mechanical findings alone.

    FAIL when a finding breaks a rule the platform scores fail or major; NON-FAIL when the worst is a rule scored
    non-fail, moderate or minor; PASS when nothing was found. PASS here means only that these checks found
    nothing: the judgements a review makes (one ground truth, a fair rubric) are not predicted.
    `rules` maps rule id -> register rule."""
    worst = "PASS"
    for item in findings:
        if item["level"] not in ("block", "warn"):
            continue
        severity = (rules.get(item["rule"]) or {}).get("severity")
        if item["level"] == "block" or severity in ("fail", "major"):
            return "FAIL"
        worst = "NON-FAIL"
    return worst


def save_check(task_dir, stage, files, findings, predicts=None, extra=None, now=None):
    """Write the stage's result and add it to the history. `files` are names relative to the task folder."""
    task_dir = Path(task_dir)
    hashes = {}
    for name in files:
        path = task_dir / name
        hashes[name] = sha256_file(path) if path.is_file() else None
    result = {"schema": 1, "stage": stage, "at": now or now_utc(), "files": hashes, "verdict": verdict_of(findings),
              "predicts": predicts, "findings": findings}
    result.update(extra or {})
    folder = task_dir / CHECKS
    write_json_atomic(folder / f"{stage}.json", result)
    line = {"stage": stage, "at": result["at"], "files": hashes, "verdict": result["verdict"], "predicts": predicts,
            "rules": sorted({f["rule"] for f in findings if f["rule"] and f["level"] in ("block", "warn")}),
            "checks": sorted({f["check"] for f in findings if f["level"] in ("block", "warn")})}
    with open(folder / "history.jsonl", "a", encoding="utf-8") as handle:
        handle.write(json.dumps(line, ensure_ascii=False, sort_keys=True) + "\n")
    return result


def load_check(task_dir, stage):
    path = Path(task_dir) / CHECKS / f"{stage}.json"
    return read_json(path) if path.is_file() else None


def history(task_dir):
    path = Path(task_dir) / CHECKS / "history.jsonl"
    if not path.is_file():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


STAGE_OF = {"injection": "inject", "prompt": "prompt", "hardness": "precheck", "oe": "oe", "rubric": "rubric"}


def check_for_hash(task_dir, name, sha256, review=None):
    """The newest local check run that read exactly these bytes of `name`, or None.

    With `review`, only that review's own stage counts: other stages list the same files (the baseline records the
    prompt's hash too), and pairing a /prompt report with a baseline run would credit the wrong checks."""
    stage = STAGE_OF.get(review)
    for line in reversed(history(task_dir)):
        if sha256 and line["files"].get(name) == sha256 and (review is None or line["stage"] == stage):
            return line
    return None


def render(title, result, limit=60):
    review = REVIEW_OF.get(result["stage"], result["stage"])
    lines = [f"{title}: {result['verdict']}" + (f"   (expects /{review} {result['predicts']})" if result.get("predicts") else "")]
    order = {"block": 0, "warn": 1, "info": 2}
    shown = sorted(result["findings"], key=lambda f: order.get(f["level"], 3))
    for f in shown[:limit]:
        where = f" [{f['where']}]" if f.get("where") else ""
        rule = f" ({f['rule']})" if f.get("rule") else ""
        lines.append(f"  {f['level'].upper():<5}{where} {f['message']}{rule}")
    if len(shown) > limit:
        lines.append(f"  … {len(shown) - limit} more in Working_Files/checks/{result['stage']}.json")
    return "\n".join(lines)
