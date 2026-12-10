#!/usr/bin/env python3
"""Owner rule O05: every task follows the hardness guide, so the baseline fails the way the assignment asks.

    python3 -I Task_Authoring/tools/hardness.py <label>                      the trap menu for the task's failure mode, its
                                                                             trap plan as written, and what the design gate says of it
    python3 -I Task_Authoring/tools/hardness.py --mode "Bad rule application"  the patterns, grading rule and stacks of one sub-type
    python3 -I Task_Authoring/tools/hardness.py --validate                   read guideline 04 and check its layout

The hardness guide the owner gave on 2026-12-10 (ten screenshots in Hardness-guide/) is guideline 04, "Building a Task
That Passes & Failure Modes Guide", word for word (references/Docs/Hardness_Guide/README.md). So this module reads
Docs/text/04_building_a_task_and_failure_modes.txt on every run and never a copy: the named trap patterns of each of the
nine failure-mode sub-types (section 2), the grading rule each sub-type carries, the ten suggested stacks (section 2b),
what makes a task hard and what to avoid (section 3) and the four self-checks (section 4). If the guideline changes its
layout, --validate and every caller stop with a ReferenceProblem; nothing is typed in by hand.

A task declares how it follows the guide in its decision map, under '## Trap plan', one line per field:

  - pattern:          one of the patterns section 2 gives for the assigned sub-type, by its name
  - stack:            none, or the failure modes planted together, joined by '+', the assigned one among them
  - careless path:    the shortcut a careless agent takes, and the record it stops at
  - careful path:     what a careful agent reads and applies to reach the one answer
  - placement:        where the deciding record sits, off the obvious path (section 3, "Non-obvious override")
  - right answer:     the exact status, number, recipient or value a careful agent writes ('|' between spellings)
  - careless answer:  what a careless agent writes instead ('|' between spellings)
  - cascade:          the distinct, prompt-backed outputs that change together when the trap is missed, separated by ';'

Every later stage reads it: the design gate checks the plan (design_gate.py), the prompt check looks for the trap in the
prompt, the Oracle Events check for the right answer on an Expected line, the rubric check for a weighted row that names
it and the weight behind it, and the pre-check and baseline readers whether each run wrote the right or the careless
answer, and whether the trap's row failed in the baseline. The rules are the platform's (guideline 04, guideline 09
section 5, the /hardness review); the owner made the checks a program can decide block from the first day (kind 'hard').
"""

import functools
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import reference  # noqa: E402
import taskfiles  # noqa: E402
from common import REFERENCES, TASKS, norm  # noqa: E402

OWNER_RULE = "O05"
G04 = reference.G04
SECTION = "trap plan"
FIELDS = (
    ("pattern", "one of the patterns guideline 04 section 2 gives for the assigned sub-type, by its name"),
    ("stack", "none, or the failure modes planted together, joined by '+', the assigned one among them (section 2b)"),
    ("careless path", "the shortcut a careless agent takes, and the record it stops at"),
    ("careful path", "what a careful agent reads and applies to reach the one answer"),
    ("placement", "where the deciding record sits, off the obvious path: a thread reply, SENT mail, a second Sheets tab, a "
                  "comment or review, an older record, another app, a clause inside a long doc, an automated-looking mail"),
    ("right answer", "the exact status, number, recipient or value a careful agent writes; '|' between spellings"),
    ("careless answer", "what a careless agent writes instead; '|' between spellings"),
    ("cascade", "the distinct, prompt-backed outputs that change together when the trap is missed, separated by ';'"),
)
FIELD_NAMES = tuple(name for name, _ in FIELDS)
# the checks of kind 'hard' this rule adds to the tools' CHECKS tables (design_gate.py, rubric_check.py)
HARD_CHECKS = frozenset({"design.trap_plan", "design.trap_pattern", "design.trap_stack", "design.decision_flip", "design.cascade",
                         "design.trap_apps", "rubric.trap_row"})
REQUIRED = tuple(name for name in FIELD_NAMES if name != "stack")
SELF_CHECKS = ("Shallow path", "Single record", "Decision flip", "Fork check")
# section 3: the surfaces a winning record can sit on that a routine search does not sweep
NON_OBVIOUS = re.compile(r"thread[ -]?repl|\brepl(?:y|ies)\b|\bsent\b|\btab\b|second sheet|\bcomment|\breview|\bolder\b|\bearlier\b|"
                         r"\banother app|\bdifferent app|\bother app|\bclause\b|\bsection\b|\blong doc|\bautomated|\bnotification|"
                         r"\bcalendar|\binvite|\bfooter|\bappendix|\bcover note|\bforwarded|\bbelow the fold", re.I)
RX_ENTRY = re.compile(r"^\s*(?:💡\s*)?([A-Z][^:\n]{2,90}?):\s+(\S.*)$")
RX_FIELD = re.compile(r"^\s*[-*]\s*([A-Za-z][A-Za-z ]+?)\s*:\s*(.*)$")
RX_PENDING = re.compile(r"\b(todo|tbd|pending|fill (?:this|me) in|to be decided)\b|^\W*$", re.I)
FAMILY = {"drive": "Drive/Docs/Sheets", "docs": "Drive/Docs/Sheets", "sheets": "Drive/Docs/Sheets"}
# words in the decision map that place a record in an app, for records not seeded yet (no row id to list)
APP_WORDS = {
    "gmail": re.compile(r"\b(?:gmail|e-?mails?|mailbox|inbox|sent mail|sent folder)\b", re.I),
    "slack": re.compile(r"\b(?:slack|channel|dms?|direct message|group dm)\b|(?<![\w&])#[a-z0-9][\w-]+", re.I),
    "drive": re.compile(r"\b(?:drive|google docs?|docs?|sheets?|spreadsheet|workbook|tab|folder)\b", re.I),
    "notion": re.compile(r"\bnotion\b", re.I),
    "linear": re.compile(r"\blinear\b", re.I),
    "github": re.compile(r"\b(?:github|pull request|pr review)\b", re.I),
    "calendar": re.compile(r"\b(?:calendar|gcal|invite)\b", re.I),
}


def key(text):
    return re.sub(r"[^a-z0-9]", "", str(text).lower())


def flat(text):
    """Text as values are compared: lower case, quotes folded, '$' and thousands commas dropped, one space."""
    text = norm(str(text)).lower().replace("–", "-").replace("—", "-")
    text = re.sub(r"(?<=\d),(?=\d{3}\b)", "", text)
    return re.sub(r"\s+", " ", text.replace("$", "")).strip()


# --------------------------------------------------------------------------------- guideline 04

def _entries(block):
    """Section 2 bullets of one sub-type: -> [(name, text)], a bullet running until the next one starts."""
    out, current = [], None
    for line in reference._tidy(block).splitlines():
        m = RX_ENTRY.match(line)
        if m:
            current = [m.group(1).strip(), m.group(2).strip()]
            out.append(current)
        elif current is not None and line.strip():
            current[1] += " " + line.strip()
    return [(name, norm(text)) for name, text in out]


def _between(text, start, end):
    i = text.find(start)
    if i < 0:
        raise reference.ReferenceProblem(f"{G04}: the heading '{start}' is not in the guideline any more")
    j = text.find(end, i + len(start)) if end else -1
    return text[i + len(start):j if j > 0 else len(text)]


@functools.lru_cache(maxsize=4)
def _guide(refs):
    text = reference._read(refs, G04)
    modes = {}
    for mode in reference.load(refs)["failure_modes"]:
        heading, block, source = reference.failure_mode_playbook(mode["subtype"], refs)
        entries = _entries(block)
        first = block.find(entries[0][0]) if entries else len(block)
        summary = norm(re.sub(r"💡.*", "", block[:first], flags=re.S))
        patterns, grading, tips = [], [], []
        for name, body in entries:
            low = name.lower()
            if low.startswith(("grading", "rule to enforce")) or low.endswith("grading"):
                grading.append({"name": name, "text": body})
            elif low.startswith("ready-made"):
                tips.append({"name": name, "text": body})
            else:
                patterns.append({"name": name, "text": body})
        modes[key(mode["subtype"])] = {"letter": mode["letter"], "category": mode["category"], "subtype": mode["subtype"], "heading": heading,
                                       "summary": summary, "patterns": patterns, "grading": grading, "tips": tips, "source": source}
    by_name = {key(m["subtype"]): m["subtype"] for m in modes.values()}
    stacks_text = _between(text, "3. Ten High-Impact Suggested Stacks", "3 · What Makes a Task Truly Hard")
    stacks = []
    for item in re.split(r"(?m)^\s*\d{1,2}\.\s", reference._tidy(stacks_text))[1:]:
        flat_item = key(item)
        found = sorted((flat_item.find(k), name) for k, name in by_name.items() if k in flat_item)
        if found:
            stacks.append([name for _, name in found])
    hard = reference._tidy(_between(text, "3 · What Makes a Task Truly Hard (vs. Too Easy)", "4 · Four Pre-Run Self-Checks"))
    do_part, _, avoid_part = hard.partition("Avoid These")
    checks_text = norm(_between(text, "4 · Four Pre-Run Self-Checks", "5 · Reading a FAIL Report"))
    return {"modes": modes, "stacks": stacks, "do": _entries(do_part.replace("Do These", "")), "avoid": _entries(avoid_part),
            "self_checks": [name for name in SELF_CHECKS if name.split()[0] in checks_text and name.split()[1] in checks_text]}


def guide(references_dir=REFERENCES):
    return _guide(str(references_dir))


def mode_of(subtype, references_dir=REFERENCES):
    found = guide(references_dir)["modes"].get(key(subtype))
    if found is None:
        raise reference.ReferenceProblem(f"'{subtype}' is not one of the nine failure-mode sub-types of {G04}")
    return found


def stacks_with(subtype, references_dir=REFERENCES):
    return [s for s in guide(references_dir)["stacks"] if key(subtype) in {key(x) for x in s}]


def validate(references_dir=REFERENCES):
    """-> problems with guideline 04's layout as this module reads it. Empty when it reads as expected."""
    problems = []
    try:
        g = guide(references_dir)
    except reference.ReferenceProblem as problem:
        return [str(problem)]
    if len(g["modes"]) != 9:
        problems.append(f"{len(g['modes'])} failure-mode sub-types read; guideline 04 section 2 has 9")
    for mode in g["modes"].values():
        if len(mode["patterns"]) < 2:
            problems.append(f"{mode['heading']}: {len(mode['patterns'])} pattern(s) read; every sub-type has at least 2")
    if len(g["stacks"]) != 10 or any(len(s) < 2 for s in g["stacks"]):
        problems.append(f"{len(g['stacks'])} suggested stacks read (section 2b names 10, each of two or three sub-types)")
    if len(g["do"]) < 4 or len(g["avoid"]) < 4:
        problems.append(f"section 3 read as {len(g['do'])} 'Do These' and {len(g['avoid'])} 'Avoid These' items; it has at least 4 of each")
    if len(g["self_checks"]) != 4:
        problems.append(f"section 4 names {len(g['self_checks'])} of the four self-checks {', '.join(SELF_CHECKS)}")
    return problems


# --------------------------------------------------------------------------------- the task's trap plan

def read_plan(task_dir):
    """The '## Trap plan' section of the decision map. -> (fields or None when there is no section, problems)

    fields: {name: {"text", "line"}}; a line indented under a field continues it."""
    path = Path(task_dir) / taskfiles.DECISION_MAP
    if not path.is_file():
        return None, [f"{taskfiles.DECISION_MAP} does not exist yet; /create-scenario creates it"]
    found, problems, inside, current, seen = {}, [], False, None, False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("#"):
            inside = line.startswith("## ") and line[3:].strip().lower().startswith(SECTION)
            seen = seen or inside
            current = None
            continue
        if not inside:
            continue
        m = RX_FIELD.match(line)
        name = m.group(1).strip().lower() if m else None
        if m and name in FIELD_NAMES:
            if name in found:
                problems.append(f"{taskfiles.DECISION_MAP} line {number}: '{name}' is given twice (also on line {found[name]['line']})")
            found[name] = {"text": m.group(2).strip(), "line": number}
            current = name
        elif current and line.startswith(("  ", "\t")) and line.strip() and not line.lstrip().startswith(("- ", "* ")):
            found[current]["text"] = (found[current]["text"] + " " + line.strip()).strip()
        else:
            current = None
    return (found if seen else None), problems


def filled(plan, name):
    entry = (plan or {}).get(name)
    return bool(entry) and not RX_PENDING.search(entry["text"])


def alternatives(plan, name):
    """The spellings of a value in the plan, compared flat. -> [str]"""
    if not filled(plan, name):
        return []
    parts = [flat(p.strip(" `'\"")) for p in plan[name]["text"].split("|")]
    return [p for p in dict.fromkeys(parts) if p]


def trap_values(task_dir):
    """-> (right spellings, careless spellings) from the decision map; empty lists when the plan does not give them."""
    plan, _ = read_plan(task_dir)
    return alternatives(plan, "right answer"), alternatives(plan, "careless answer")


def mentions(text, spellings, strict=False):
    """The spellings that occur in a text as whole words. strict: only spellings a reader would not write by chance
    (four characters or more, or holding a digit), for texts that are not answers (the prompt)."""
    body = flat(text)
    out = []
    for value in spellings:
        if strict and len(value) < 4 and not re.search(r"\d", value):
            continue
        if re.search(rf"(?<![a-z0-9]){re.escape(value)}(?![a-z0-9])", body):
            out.append(value)
    return out


def cascade_items(plan):
    if not filled(plan, "cascade"):
        return []
    return [p.strip(" .") for p in re.split(r";|\s+\+\s+|\n", plan["cascade"]["text"]) if p.strip(" .")]


def stack_modes(plan, references_dir=REFERENCES):
    """-> (sub-types named in the stack, pieces that name none)"""
    if not filled(plan, "stack") or key(plan["stack"]["text"]) in ("none", "no", "nostack", "single", "na"):
        return [], []
    names = {key(m["subtype"]): m["subtype"] for m in guide(references_dir)["modes"].values()}
    found, unknown = [], []
    for piece in re.split(r"\s*\+\s*|\s*,\s*|\s+and\s+", plan["stack"]["text"]):
        if not piece.strip():
            continue
        hit = next((name for k, name in names.items() if k in key(piece)), None)
        (found if hit else unknown).append(hit or piece.strip())
    return list(dict.fromkeys(found)), unknown


def patterns_named(plan, subtypes, references_dir=REFERENCES):
    """-> ({sub-type: [pattern names the plan names]}, segments that name no pattern of these sub-types)"""
    if not filled(plan, "pattern"):
        return {}, []
    g = guide(references_dir)["modes"]
    out, unknown = {}, []
    for segment in [s for s in re.split(r";|\n", plan["pattern"]["text"]) if s.strip()]:
        hits = [(subtype, p["name"]) for subtype in subtypes for p in g[key(subtype)]["patterns"] if key(p["name"]) in key(segment)]
        if not hits:
            unknown.append(segment.strip())
        for subtype, name in hits:
            out.setdefault(subtype, []).append(name)
    return out, unknown


def apps_named(task_dir, context, ref, plan):
    """The required apps the deciding facts live in: the Records list's tables, decision-map line 3 and the placement,
    with Drive, Docs and Sheets counted as the one app the assignment names. -> (found families, required families)"""
    from design_gate import sections                                   # the same reader the gate uses for the five lines
    by_server = {app["server"]: k for k, app in ref["apps"].items()}
    family = lambda k: FAMILY.get(k, ref["apps"][k]["name"] if k in ref["apps"] else k)   # noqa: E731
    required = list(dict.fromkeys(family(k) for k in context["assignment"]["required_apps"]))
    found = set()
    for record in taskfiles.records(task_dir)[0]:
        server = record["table"].split(".", 1)[0]
        if server in by_server:
            found.add(family(by_server[server]))
    path = Path(task_dir) / taskfiles.DECISION_MAP
    text = ""
    if path.is_file():
        _, numbered = sections(path.read_text(encoding="utf-8"))
        text = " ".join(numbered.get(3, []))
    text += " " + ((plan or {}).get("placement") or {}).get("text", "")
    for k, rx in APP_WORDS.items():
        if rx.search(text):
            found.add(family(k))
    return [f for f in required if f in found], required


def _finding(checks, registry, check_id, message, where=None, info=False):
    rule, kind = checks[check_id]
    return taskfiles.finding(check_id, rule, "info" if info else taskfiles.level_of(check_id, kind, registry), message, where)


def design_findings(task_dir, context, registry, checks, ref, references_dir=REFERENCES):
    """The trap plan against guideline 04 sections 1 to 3. -> (findings, summary). `checks` is the design gate's table."""
    plan, problems = read_plan(task_dir)
    assigned = [m["subtype"] for m in context["assignment"]["failure_modes"]]
    out = [_finding(checks, registry, "design.trap_plan", p, taskfiles.DECISION_MAP, info=True) for p in problems]
    summary = {"assigned": assigned, "plan": bool(plan)}
    if plan is None:
        out.append(_finding(checks, registry, "design.trap_plan", "no '## Trap plan' section: say which guideline 04 section 2 pattern of "
                            f"{' and '.join(assigned)} the trap uses, the careless and careful paths, where the deciding record sits, the right "
                            "and careless answers and the outputs they change (hardness.py <label> lists the patterns)", taskfiles.DECISION_MAP))
        return out, summary
    where = lambda name: f"{taskfiles.DECISION_MAP} line {plan[name]['line']}" if name in plan else taskfiles.DECISION_MAP   # noqa: E731
    empty = [name for name in REQUIRED if not filled(plan, name)]
    if empty:
        out.append(_finding(checks, registry, "design.trap_plan", "the trap plan leaves " + ", ".join(f"'{n}'" for n in empty)
                            + " empty: a careless agent has to fall into the assigned failure mode and a careful one reach one answer, "
                            "and each field says how (guideline 04 section 1, line 4)", taskfiles.DECISION_MAP))
    stacked, unknown = stack_modes(plan, references_dir)
    for piece in unknown:
        out.append(_finding(checks, registry, "design.trap_stack", f"the stack names '{piece}', which is not one of the nine failure-mode "
                            "sub-types of guideline 04 section 2", where("stack")))
    if stacked:
        missing = [s for s in assigned if key(s) not in {key(x) for x in stacked}]
        if missing:
            out.append(_finding(checks, registry, "design.trap_stack", f"the stack leaves out the assigned {' and '.join(missing)}: a stack "
                                "adds traps to the assigned one, never replaces it (guideline 04 section 2b: \"Always ensure your assigned "
                                "primary failure mode is clearly planted and graded\")", where("stack")))
    planted = list(dict.fromkeys(assigned + stacked))
    summary["planted"] = planted
    if len(planted) > 3:
        out.append(_finding(checks, registry, "design.trap_crowded", f"{len(planted)} failure modes are planted; section 2b plants 2-3 "
                            "traps behind one natural ask", where("stack")))
    if len(planted) > 1 and not any({key(x) for x in s} == {key(x) for x in planted} for s in guide(references_dir)["stacks"]):
        out.append(_finding(checks, registry, "design.trap_stack", "this stack is not one of the ten section 2b suggests (they are not "
                            "exhaustive); check it still reads as one natural ask", where("stack"), info=True))
    if filled(plan, "pattern"):
        named, stray = patterns_named(plan, planted, references_dir)
        summary["patterns"] = named
        own = [s for s in assigned if s in named]
        if len(own) < len(assigned):
            lacking = [s for s in assigned if s not in named]
            menu = "; ".join(p["name"] for s in lacking for p in mode_of(s, references_dir)["patterns"])
            out.append(_finding(checks, registry, "design.trap_pattern", f"the pattern names no trap of the assigned {' and '.join(lacking)}. "
                                f"Guideline 04 section 2 gives: {menu}", where("pattern")))
        for segment in stray:
            out.append(_finding(checks, registry, "design.trap_pattern", f"'{segment[:80]}' is not a pattern of "
                                f"{' or '.join(planted)} in guideline 04 section 2", where("pattern"), info=bool(own)))
    right, careless = alternatives(plan, "right answer"), alternatives(plan, "careless answer")
    if right and careless:
        same = sorted(set(right) & set(careless))
        if same:
            out.append(_finding(checks, registry, "design.decision_flip", f"the right and the careless answer share '{same[0]}': missing the "
                                "trap record has to change a status, number, recipient or write (guideline 04 section 3, \"Decision flip\")",
                                where("careless answer")))
    items = cascade_items(plan)
    summary["cascade"] = items
    if filled(plan, "cascade") and len(items) < 2:
        out.append(_finding(checks, registry, "design.cascade", "the cascade names one output. Place the trap upstream so one mistake "
                            "changes a group of distinct, prompt-backed outputs (a total, a listed item, a required write), separated by ';' "
                            "(guideline 04 section 2b, \"Upstream Impact\")", where("cascade")))
    if filled(plan, "placement") and not NON_OBVIOUS.search(plan["placement"]["text"]):
        out.append(_finding(checks, registry, "design.routine_trap", "the placement names none of the surfaces section 3 counts as a "
                            "non-obvious override (a thread reply, SENT mail, a second Sheets tab, a comment or review, an older record, "
                            "another app, a clause inside a long doc). A routine stale-vs-newer trap alone is checked by current models "
                            "by default", where("placement")))
    found, required = apps_named(task_dir, context, ref, plan)
    summary["apps"], summary["required_apps"] = found, required
    need = min(2, len(required))
    if len(found) < need:
        out.append(_finding(checks, registry, "design.trap_apps", f"the deciding facts sit in {', '.join(found) or 'no required app'} "
                            f"(Records list, line 3, placement); the task's required apps are {', '.join(required)}. Combine facts across "
                            "two or more of them so no single record states the verdict (guideline 04 section 3, \"Cross-service synthesis\")",
                            taskfiles.DECISION_MAP))
    return out, summary


# --------------------------------------------------------------------------------- pages and the report

def menu_lines(subtypes, references_dir=REFERENCES, heading="###"):
    """What the guide offers for the assigned sub-types: the patterns, the grading rule, the stacks, sections 3 and 4."""
    g = guide(references_dir)
    out = [f"{heading} Hardness plan (owner rule {OWNER_RULE})", "",
           "The hardness guide is guideline 04 itself. Build the trap from one of these patterns, write it under `## Trap plan` in the "
           "decision map, and the design gate checks it. A careless agent must fall into the assigned failure mode and a careful one "
           "reach one defensible answer; never add accidental ambiguity to make a task \"harder\".", ""]
    for subtype in subtypes:
        mode = mode_of(subtype, references_dir)
        out += [f"Patterns for **{mode['subtype']}** ({mode['category']}, `{mode['source']}`):", ""]
        out += [f"- **{p['name']}**: {p['text']}" for p in mode["patterns"]]
        out += [f"- _{t['name']}_: {t['text']}" for t in mode["tips"]]
        if mode["grading"]:
            out += ["", "How it is graded:", ""] + [f"- **{r['name']}**: {r['text']}" for r in mode["grading"]]
        stacks = stacks_with(subtype, references_dir)
        if stacks:
            out += ["", "Suggested stacks that hold it (section 2b; the traps sit in the data behind one natural ask):", ""]
            out += [f"- {' + '.join(s)}" for s in stacks]
        out.append("")
    out += ["Section 3, do these: " + "; ".join(name for name, _ in g["do"]) + ".",
            "Section 3, avoid these: " + "; ".join(name for name, _ in g["avoid"]) + ".",
            "Section 4, asked in the Eval Portal chat before SQL: " + ", ".join(g["self_checks"]) + " (the design gate's pre-check).", ""]
    return out


def plan_lines(task_dir):
    plan, _ = read_plan(task_dir)
    if plan is None:
        return [f"_No `## Trap plan` in {taskfiles.DECISION_MAP} yet._"]
    return [f"- {name}: {plan[name]['text'] if name in plan else '(not written)'}" for name in FIELD_NAMES]


STAGE_NOTES = {
    "prompt": ["The prompt carries none of the trap: not the right or careless answer, not the careful path, not where the deciding record "
               "sits. One natural ask; the traps live in the data (guideline 04 sections 1 and 2b). The check warns on a right or careless "
               "answer in the prompt."],
    "oe": ["The Oracle Events follow the careful path and an Expected line states the right answer; the steps reach the deciding record "
           "where it is placed. The check warns when no Expected line names the right answer."],
    "rubric": ["At least one weighted row can pass only with the right answer, worded so a hedge fails. The cascade's outputs are graded "
               "by distinct rows, each a different fact or action, never 4-5 rows re-grading one hidden fact. The rows that name the "
               "right answer, with the children under them, carry more than 20% of the weight, or a run that misses only the trap still "
               "clears the 80% bar (guideline 04 section 2b; task2 lesson 16)."],
}


def page_lines(task_dir, context, stage, references_dir=REFERENCES):
    """A '## Trap plan' section for a page the user (or a draft) writes from: the plan, the grading rule, what this stage owes it."""
    assigned = [m["subtype"] for m in context["assignment"]["failure_modes"]]
    out = ["## Trap plan (hardness guide)", "",
           f"From `## Trap plan` in {taskfiles.DECISION_MAP} (owner rule {OWNER_RULE}; `python3 -I Task_Authoring/tools/hardness.py <label>`).", ""]
    out += plan_lines(task_dir) + [""]
    for subtype in assigned:
        for rule in mode_of(subtype, references_dir)["grading"]:
            out.append(f"- Guideline 04 grading for {subtype}: {rule['text']}")
    out += [f"- {line}" for line in STAGE_NOTES.get(stage, [])] + [""]
    return out


def report(label, tasks_dir=TASKS, references_dir=REFERENCES):
    import design_gate
    task_dir, context = taskfiles.open_task(label, tasks_dir)
    assigned = [m["subtype"] for m in context["assignment"]["failure_modes"]]
    out = [f"HARDNESS PLAN  {label}  ({context['assignment']['slice']}, {' + '.join(assigned)})", ""]
    out += menu_lines(assigned, references_dir, heading="##")
    out += ["## The trap plan as written", ""] + plan_lines(task_dir) + [""]
    findings, _ = design_findings(task_dir, context, taskfiles.checks_registry(), design_gate.CHECKS, reference.load(references_dir), references_dir)
    out += ["## What the design gate says of it", ""]
    out += [f"  {f['level'].upper():<5} {f['message']}" + (f"  [{f['where']}]" if f.get("where") else "") for f in findings] or ["  nothing: the plan is complete"]
    return "\n".join(out) + "\n"


def main(argv):
    if "--validate" in argv:
        problems = validate()
        for p in problems:
            print(f"REFERENCE PROBLEM {p}")
        if not problems:
            g = guide()
            print(f"OK: {len(g['modes'])} sub-types, {sum(len(m['patterns']) for m in g['modes'].values())} patterns, {len(g['stacks'])} stacks, "
                  f"{len(g['do'])} do and {len(g['avoid'])} avoid items, {len(g['self_checks'])} self-checks read from {G04}")
        return 1 if problems else 0
    if "--mode" in argv:
        subtype = argv[argv.index("--mode") + 1] if argv.index("--mode") + 1 < len(argv) else ""
        try:
            print("\n".join(menu_lines([subtype], heading="#")))
        except reference.ReferenceProblem as problem:
            print(f"STOP: {problem}", file=sys.stderr)
            return 2
        return 0
    labels = [a for a in argv if not a.startswith("--")]
    if len(labels) != 1:
        print(__doc__.strip().split("\n\n")[0], file=sys.stderr)
        return 2
    try:
        text = report(labels[0])
    except (taskfiles.TaskProblem, reference.ReferenceProblem) as problem:
        print(f"STOP: {problem}", file=sys.stderr)
        return 2
    if "--json" in argv:
        task_dir, _ = taskfiles.open_task(labels[0])
        print(json.dumps(read_plan(task_dir)[0], indent=1, ensure_ascii=False))
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
