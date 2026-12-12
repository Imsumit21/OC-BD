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
  hard checks are rule checks for the platform's known data issues (tools/known_issues.py, owner rule O04) and
             for the hardness guide's trap plan (tools/hardness.py, owner rule O05). The owner declared those hard
             fails, so they block from the first day. They stay a prediction about the portal and stay in the
             backtest, so a false alarm shows and `backtest.py demote` can turn one off.
"""

import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import LEARNINGS, TASKS, UNIVERSE, now_utc, read_json, sha256_bytes, sha256_file, write_json_atomic  # noqa: E402
from slicedb import Slice  # noqa: E402

CONTEXT = "Working_Files/00_Task_Context.json"
DECISION_MAP = "Working_Files/01_Decision_Map.md"
DOSSIER = "Working_Files/01_Evidence_Dossier.md"
CHECKS = "Working_Files/checks"
MODES = "check_modes.json"
STAGES = ("inject", "prompt", "precheck", "oe", "human_time", "rubric", "baseline")
# the portal review each local stage prepares for (a prediction is a prediction of that review's verdict)
REVIEW_OF = {"inject": "injection", "prompt": "prompt", "precheck": "hardness", "oe": "oe", "human_time": "oe", "rubric": "rubric"}
# The note starts at a '#' that follows white space: a GitHub id carries its own ('repo#30#rev_1').
RX_RECORD = re.compile(r"^\s*(?:[-*]\s+)?`?([a-z]+\.[a-z_]+)`?\s+`?(\S.*?)`?(?:\s+#\s*(.*))?\s*$")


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
# A blank template that was replaced. A task folder made before the change still holds the old blank, and that
# file is as unwritten as it was: a portal report filed over it recorded no hash for it.
EARLIER_BLANKS = {
    # until 2026-12-11: a heading and two lines of instructions, before the builder's three Human Time fields
    "05_Human_Time.md": ("b94507dabb6d6dc62f671ce8282035fcc0a0568c14e666f23f2a072a58c10956",),
}


def is_earlier_blank(name, data):
    """True for the bytes of a blank template this file had before its template changed."""
    return sha256_bytes(data) in EARLIER_BLANKS.get(name, ())


def artifact_hashes(task_dir, template_dir=None):
    """sha256 of each file a portal review reads, or None while it is empty or still an untouched template."""
    from common import TEMPLATE
    template_dir = Path(template_dir or TEMPLATE)
    out = {}
    for name in ARTIFACTS:
        path, blank = Path(task_dir) / name, template_dir / name
        data = path.read_bytes() if path.is_file() else b""
        if not data or (blank.is_file() and blank.read_bytes() == data) or is_earlier_blank(name, data):
            out[name] = None
        else:
            out[name] = sha256_bytes(data)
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
        if not inside or not line.strip() or line.lstrip().startswith(("<!--", ">", "One line per", "Example", "/create-scenario and /create-injection")):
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
    """block or warn for one check, from the registry; `kind` is the tool's own declaration.

    structural  the file cannot work as written: blocks
    rule        a rule a portal review enforces: a warning until tools/backtest.py promotes it
    owner       a rule the task owner set (references/Docs/Owner_Rules): blocks, because the owner asked for it,
                and says nothing about what the portal will do
    hard        a rule a portal review enforces that the owner declared a hard fail (owner rule O04: the known
                data issues; owner rule O05: the hardness guide's trap plan): blocks from the first day, and is
                still a prediction about the portal"""
    entry = registry["checks"].get(check) or {}
    mode = entry.get("mode") or ("block" if kind in ("structural", "owner", "hard") else "warn")
    return "block" if mode == "block" else "warn"


EM_DASH = re.compile("[\u2014\u2015]|&mdash;|\\\\u2014", re.I)       # the em dash, the horizontal bar, and both spelled out
EM_DASH_RULE = "qc.no_em_dash"


def owner_rule_lines(learnings_dir=LEARNINGS):
    """The owner's own rules, as lines for a page the user reads before writing. Empty when there are none."""
    path = Path(learnings_dir) / "rule_register.json"
    rules = [r for r in read_json(path)["rules"] if r.get("origin") == "owner"] if path.is_file() else []
    if not rules:
        return []
    return ["## Your own rules", "", "Set by you, not by a PY-9 document (`references/Docs/Owner_Rules/OWNER_RULES.md`). The checks block on them.", ""] \
        + [f"- `{r['id']}`: {r['statement']}" for r in rules] + [""]


def em_dashes(text):
    """Where a text holds an em dash. -> [(line number, the words around it)]. The en dash is not one."""
    found = []
    for number, line in enumerate(str(text).replace("\r\n", "\n").split("\n"), 1):
        for hit in EM_DASH.finditer(line):
            found.append((number, line[max(0, hit.start() - 32):hit.end() + 32].strip()))
    return found


def em_dash_findings(check, kind, registry, text, name, where=None, limit=12):
    """Findings for every em dash in one submitted text. `where` turns a line number into the place to show."""
    hits = em_dashes(text)
    level = level_of(check, kind, registry)
    out = [finding(check, EM_DASH_RULE, level, f"{name} holds an em dash: \"{words}\". Your own rule: no em dash in any submitted text "
                   "(the portal does not check this)", where(number) if where else f"{name} line {number}") for number, words in hits[:limit]]
    if len(hits) > limit:
        out.append(finding(check, EM_DASH_RULE, level, f"{name} holds {len(hits) - limit} more em dash(es) after these", name))
    return out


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
        if (rules.get(item["rule"]) or {}).get("origin") == "owner":
            continue                                      # the owner's own rule; the portal does not judge it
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
