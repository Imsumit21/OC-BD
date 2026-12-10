#!/usr/bin/env python3
"""How well the local checks agree with the portal, and the only way a check becomes blocking.

    python3 -I Task_Authoring/tools/backtest.py report                      agreement per review and per check
    python3 -I Task_Authoring/tools/backtest.py promote <check id>          make a rule check blocking, if the record supports it
    python3 -I Task_Authoring/tools/backtest.py demote <check id> --because "<reason>"
    python3 -I Task_Authoring/tools/backtest.py link                        write each rule's `mechanised` field from the tools

The evidence is learnings/predictions.jsonl: one line per stored portal report, with the local check that
read exactly the bytes the portal reviewed (when there was one) beside what the portal said.

For one check, over those lines:
  confirmed     the check fired and the portal's findings matched the check's rule
  false alarm   the check fired and the portal passed the file without that rule
  missed        the portal's findings matched the rule and the check, run on the same bytes, did not fire

A rule check starts as a warning. `promote` makes it blocking only when it has been confirmed at least
twice and has never raised a false alarm. A check can be demoted at any time, with the reason kept.
Structural checks (the file cannot work as written) block from the start and are not part of this.
Neither are the owner's own rules (references/Docs/Owner_Rules): they block because the owner asked for them,
whatever the portal says, and only `demote` turns one off.
A hard check (the known data issues, owner rule O04; the hardness guide's trap plan, owner rule O05) blocks from the
start too, but it is still a claim about the portal: it is counted below like a rule check, so a false alarm shows
here, and `demote` turns it into a warning.
The modes are kept in learnings/check_modes.json.
"""

import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import learnings  # noqa: E402
import register  # noqa: E402
import taskfiles  # noqa: E402
from common import LEARNINGS, now_utc, write_json_atomic  # noqa: E402

CONFIRMED_NEEDED = 2


def catalog():
    """Every local check of every tool. -> {check id: {"rule", "kind", "tool"}}"""
    import assignment, design_gate, oe_check, prompt_check, rubric_check, stage_gate, task_baseline, task_inject, task_precheck
    found = {check: {"rule": rule, "kind": "structural", "tool": "assignment.py"} for check, rule in assignment.CHECKS.items()}
    for module in (task_inject, prompt_check, oe_check, rubric_check, task_precheck, task_baseline, stage_gate, design_gate):
        for check, (rule, kind) in module.CHECKS.items():
            found[check] = {"rule": rule, "kind": kind, "tool": module.__name__ + ".py"}
    return found


def measure(learnings_dir=LEARNINGS):
    """-> {"reviews": {review: {...}}, "checks": {check: {...}}, "lines": n, "paired": n}"""
    rows = learnings.read_jsonl(Path(learnings_dir) / learnings.PREDICTIONS)
    checks = catalog()
    by_rule = {}
    for check, spec in checks.items():
        by_rule.setdefault(spec["rule"], []).append(check)
    reviews, tally = {}, {c: {"confirmed": 0, "false_alarm": 0, "missed": 0, "fired": 0} for c in checks}
    paired = 0
    for row in rows:
        local, portal = row.get("local"), row.get("portal") or {}
        if not local:
            continue
        paired += 1
        review = reviews.setdefault(row.get("review") or "unknown", {"paired": 0, "agree": 0, "local_fail_portal_pass": 0, "local_pass_portal_fail": 0})
        review["paired"] += 1
        if local.get("verdict") and portal.get("verdict"):
            review["agree"] += local["verdict"] == portal["verdict"]
            review["local_fail_portal_pass"] += local["verdict"] == "FAIL" and portal["verdict"] == "PASS"
            review["local_pass_portal_fail"] += local["verdict"] == "PASS" and portal["verdict"] == "FAIL"
        fired = set(local.get("checks") or [])
        matched = set(portal.get("rules") or [])
        for check in fired & set(checks):
            tally[check]["fired"] += 1
            if checks[check]["kind"] == "owner":
                continue                                  # the owner's own rule: the portal neither confirms nor refutes it
            if checks[check]["rule"] in matched:
                tally[check]["confirmed"] += 1
            elif portal.get("counts_as_pass") is True:
                tally[check]["false_alarm"] += 1
        for rule in matched:
            for check in by_rule.get(rule, []):
                if check not in fired and checks[check]["tool"].startswith(_tool_of(row.get("review"))):
                    tally[check]["missed"] += 1
    return {"reviews": reviews, "checks": tally, "lines": len(rows), "paired": paired}


def _tool_of(review):
    return {"injection": "task_inject", "prompt": "prompt_check", "hardness": "task_precheck", "oe": "oe_check", "rubric": "rubric_check"}.get(review, "~")


def promote(check, learnings_dir=LEARNINGS, now=None):
    """-> (done, message)"""
    checks = catalog()
    if check not in checks:
        return False, f"there is no check '{check}'"
    if checks[check]["kind"] == "structural":
        return False, f"{check} is structural: it blocks already"
    if checks[check]["kind"] == "owner":
        return False, f"{check} is the owner's own rule: it blocks already, and the portal does not judge it"
    if checks[check]["kind"] == "hard" and taskfiles.level_of(check, "hard", taskfiles.checks_registry(learnings_dir)) == "block":
        import hardness
        if check in hardness.HARD_CHECKS:
            return False, f"{check} is a hardness-guide check: it blocks already (owner rule O05)"
        return False, f"{check} is a known-data-issue check: it blocks already (owner rule O04)"
    record = measure(learnings_dir)["checks"][check]
    if record["false_alarm"]:
        return False, (f"{check} has raised {record['false_alarm']} false alarm(s): the portal passed a file it flagged. It stays a warning; "
                       "narrow the check first")
    if record["confirmed"] < CONFIRMED_NEEDED:
        return False, (f"{check} has been confirmed by the portal {record['confirmed']} time(s); {CONFIRMED_NEEDED} are needed before it may block")
    registry = taskfiles.checks_registry(learnings_dir)
    registry["checks"][check] = {"mode": "block", "since": now or now_utc(), "evidence": record}
    write_json_atomic(Path(learnings_dir) / taskfiles.MODES, registry)
    return True, f"{check} now blocks ({record['confirmed']} confirmations, no false alarm)"


def demote(check, because, learnings_dir=LEARNINGS, now=None):
    if check not in catalog():
        return False, f"there is no check '{check}'"
    if not (because or "").strip():
        return False, "say why: --because \"<reason>\""
    registry = taskfiles.checks_registry(learnings_dir)
    registry["checks"][check] = {"mode": "warn", "since": now or now_utc(), "because": because.strip()}
    write_json_atomic(Path(learnings_dir) / taskfiles.MODES, registry)
    return True, f"{check} is a warning from now on: {because.strip()}"


def link(learnings_dir=LEARNINGS):
    """Write each register rule's `mechanised` field: the first check that implements it, or null."""
    path = Path(learnings_dir) / "rule_register.json"
    rules = register.load(path)
    first = {}
    for check, spec in catalog().items():
        first.setdefault(spec["rule"], check)
    changed = 0
    for rule in rules["rules"]:
        wanted = first.get(rule["id"])
        if rule.get("mechanised") != wanted:
            rule["mechanised"], changed = wanted, changed + 1
    unknown = sorted(set(first) - {r["id"] for r in rules["rules"]})
    if changed and not unknown:
        register.save(rules, path)
    return changed, unknown


def main(argv):
    if not argv or argv[0] not in ("report", "promote", "demote", "link"):
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    if argv[0] == "link":
        changed, unknown = link()
        for rule in unknown:
            print(f"PROBLEM a check names a rule that is not in the register: {rule}")
        print(f"{changed} rule(s) updated")
        return 1 if unknown else 0
    if argv[0] == "promote":
        done, message = promote(argv[1]) if len(argv) > 1 else (False, "name the check")
        print(message)
        return 0 if done else 1
    if argv[0] == "demote":
        because = argv[argv.index("--because") + 1] if "--because" in argv[:-1] else ""
        done, message = demote(argv[1] if len(argv) > 1 else "", because)
        print(message)
        return 0 if done else 1
    found = measure()
    checks, registry = catalog(), taskfiles.checks_registry()
    if "--json" in argv:
        print(json.dumps(found, indent=1))
        return 0
    print(f"{found['lines']} stored portal report(s), {found['paired']} with a local check of the same bytes")
    for review, r in found["reviews"].items():
        print(f"  /{review:<10} paired {r['paired']:>3}  same verdict {r['agree']:>3}  local FAIL but portal PASS {r['local_fail_portal_pass']:>3}  "
              f"local PASS but portal FAIL {r['local_pass_portal_fail']:>3}")
    blocking = sum(1 for c, s in checks.items() if taskfiles.level_of(c, s["kind"], registry) == "block")
    print(f"{len(checks)} checks: {blocking} blocking, {len(checks) - blocking} warnings")
    for check, t in sorted(found["checks"].items()):
        if t["fired"] or t["missed"]:
            mode = taskfiles.level_of(check, checks[check]["kind"], registry)
            print(f"  {check:<34} {mode:<5} fired {t['fired']:>3}  confirmed {t['confirmed']:>3}  false alarm {t['false_alarm']:>3}  missed {t['missed']:>3}")
    if not found["paired"]:
        print("  No pair yet: a pair appears when a local check was run on a file before its portal report was filed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
