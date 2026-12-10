#!/usr/bin/env python3
"""/create-prompt-writing <label>: what the prompt must do (before you write it) and what is wrong with it (after).

    python3 -I Task_Authoring/tools/prompt_check.py <label> --brief     write Working_Files/04_Prompt_Brief.md
    python3 -I Task_Authoring/tools/prompt_check.py <label> [--json]    check 04_Prompt.txt

04_Prompt.txt is yours, written by hand. This tool never writes it, never proposes wording and never
"fixes" a sentence. The check quotes the words it objects to, says which rule they break and why, and
leaves the rewording to you. The brief lists what the assignment demands and what must not appear; it holds
no prompt text.

What a program can decide is small, and the check says so: tool names, evaluation words, Markdown,
relative dates, a weekday that contradicts its date, internal ids, the PY-9 "AI-text" signals, and words
that give away a spec sheet, a method or an answer key. Whether the ask has one answer is the /prompt
review's judgement, and yours.

Every finding is a warning until tools/backtest.py has shown the check agrees with stored portal reports.
"""

import json
import re
import sys
from datetime import date
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hardness  # noqa: E402
import known_issues  # noqa: E402
import reference  # noqa: E402
import register  # noqa: E402
import taskfiles  # noqa: E402
from common import LEARNINGS, REFERENCES, TASKS, TEMPLATE, rel, write_text_atomic  # noqa: E402
from slicedb import parse_time  # noqa: E402

PROMPT, BRIEF, REPORT = "04_Prompt.txt", "Working_Files/04_Prompt_Brief.md", "Working_Files/04_Prompt_Check.md"
CHECKS = {
    "prompt.tool_name": ("prompt.no_tool_names", "rule"),
    "prompt.server_word": ("prompt.no_server_or_tool_wording", "rule"),
    "prompt.meta_term": ("prompt.no_meta_terms", "rule"),
    "prompt.markdown": ("prompt.no_markdown", "rule"),
    "prompt.relative_date": ("prompt.absolute_dates", "rule"),
    "prompt.weekday": ("prompt.facts_true", "rule"),
    "prompt.date_after_clock": ("prompt.past_events_before_clock", "rule"),
    "prompt.internal_id": ("prompt.no_internal_ids", "rule"),
    "prompt.error_or_async": ("prompt.no_error_or_async_mention", "rule"),
    "prompt.cluster": ("prompt.no_llm_syntax_cluster", "rule"),
    "prompt.spec_sheet": ("prompt.no_spec_sheet_triggers", "rule"),
    "prompt.method": ("prompt.no_method_chain", "rule"),
    "prompt.answer_key": ("prompt.no_answer_key_clause", "rule"),
    "prompt.retired_service": ("universe.retired_services", "rule"),
    "prompt.app_not_at_slice": ("assignment.apps_exist_at_slice", "rule"),
    "prompt.trap_overlap": ("qc.prompt_trap_overlap", "rule"),
    "prompt.trap_answer": ("prompt.no_trap_hint", "rule"),          # the hardness guide's trap plan (owner rule O05)
    "prompt.em_dash": (taskfiles.EM_DASH_RULE, "owner"),
    # the known data issues (tools/known_issues.py): hard fails at the portal, so they block from the first day (O04)
    "prompt.base_conflict": ("prompt.no_unsettled_base_conflict", "hard"),
    "prompt.handle": ("universe.github_handle_exact", "hard"),
    "prompt.ceo_address": ("universe.ceo_exact_address", "hard"),
    "prompt.name_spelling": ("universe.exact_names", "rule"),
}
MONTHS = "January February March April May June July August September October November December".split()
WEEKDAYS = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()
_MONTH = "(?:" + "|".join(m if m == "May" else f"{m}|{m[:3]}\\.?" for m in MONTHS) + "|Sept\\.?)"
_DAY = "(?:" + "|".join(f"{d}|{d[:3]}\\.?" for d in WEEKDAYS) + "|Tues\\.?|Thurs\\.?)"
RX_DATE = re.compile(rf"\b(?:({_DAY}),?\s+)?(?:({_MONTH})\s+(\d{{1,2}})(?:st|nd|rd|th)?(?:,?\s+(\d{{4}}))?|(\d{{1,2}})(?:st|nd|rd|th)?\s+({_MONTH})(?:,?\s+(\d{{4}}))?)"
                     rf"(?:,?\s+({_DAY}))?")
RX_ISO = re.compile(r"\b(\d{4})-(\d\d)-(\d\d)\b")
RX_RELATIVE = re.compile(
    r"\b(today|tonight|tomorrow|yesterday|lately|recently|this (?:morning|afternoon|evening)|"
    r"(?:this|last|next|previous|past|coming) (?:week|month|quarter|year|weekend|sprint)|"
    r"(?:a|an|\d+|one|two|three|four|five|six|a few|a couple of) (?:day|week|month|year)s? (?:ago|from now)|"
    r"(?:last|past|next) (?:\d+|few|couple of) (?:day|week|month)s|end of (?:the|this|next) (?:week|month|quarter)|"
    r"(?:last|next|this|by|on|before|until) (?:monday|tuesday|wednesday|thursday|friday|saturday|sunday)|"
    r"the other day|earlier this week|as of now|right now|currently)\b", re.I)
RX_META = re.compile(r"\b(rubrics?|grading criteri(?:on|a)|eval(?:uation)? criteri(?:on|a)|failure modes?|oracle events?|pass@1|eval portal|"
                     r"time slices?|universe inject\w*|the verifier|verifier|planted|ground truth|golden (?:answer|run)|test case|"
                     r"benchmark|task builder|trajectory)\b", re.I)
RX_SERVER = re.compile(r"\bMCP\b|\b(?:gmail|slack|drive|docs|sheets|calendar|contacts|github|linear|notion)\s+(?:tool|server|connector|api)s?\b", re.I)
RX_ID = re.compile(r"\b(?:[0-9a-f]{24,}|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}|doc_[0-9a-f]{6,}|f_[0-9a-f]{16,}|"
                   r"thread_[0-9a-f]{6,}|[CUDG][A-Z0-9]{8,11}|\d{10}\.\d{6})\b")
RX_ERROR = re.compile(r"\b(time(?:s|d)? ?out|timeouts?|retr(?:y|ies|ying)|outages?|rate.?limit\w*|async\w*|error injection|flaky|"
                      r"if (?:it|the \w+) (?:fails|errors|is down))\b", re.I)
RX_SPEC = re.compile(r"\b(one row per|every column|each column|broken out by|break(?:ing)? (?:it|them|this) (?:down|out) by|including whether|"
                     r"for each (?:\w+ ){1,3}include|with the following columns|in the following format|must include the following)\b", re.I)
RX_METHOD = re.compile(r"\bfirst\b[^.?!]{3,120}\bthen\b[^.?!]{3,160}\b(?:finally|lastly|after that)\b|\bstep (?:1|one)\b|"
                       r"\bif\b[^.?!]{3,80}\bbut not\b[^.?!]{3,80}\bthen\b|\bif my (?:date|channel|number|memory) is (?:off|wrong)\b", re.I)
RX_ANSWER_KEY = re.compile(r"\bif (?:two|both|the|any)[^.?!]{0,60}(?:differ|disagree|conflict|don'?t match|do not match)[^.?!]{0,60}|"
                           r"\blist both\b|\bwhichever (?:is|one is) (?:newer|newest|latest|more recent)\b|"
                           r"\b(?:use|trust|go with) the (?:latest|newest|most recent) (?:one|version|message|number)\b|"
                           r"\bnot (?:the|what'?s in the) (?:summary|headline)\b|\bdon'?t (?:just )?trust the\b", re.I)
RX_FORMAL = re.compile(r"\b(please ensure|kindly|proceed to|in order to|it is imperative|ensure that|as per|utili[sz]e|leverage|"
                       r"comprehensive|thoroughly|meticulous\w*|furthermore|moreover|additionally)\b", re.I)
RX_PASSIVE = re.compile(r"\b(?:is|are|was|were|be|been|being)\s+(?:\w+ly\s+)?\w+(?:ed|en)\b", re.I)


def _sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.?!])\s+|\n{2,}", text) if s.strip()]


def _signals(text):
    """The four PY-9 AI-text signals, each with the sentences that show it."""
    found = {"and-chain": [], "stacked possessives": [], "run-on of 45 words or more": [], "clustered passives": []}
    passives = 0
    for sentence in _sentences(text):
        words = sentence.split()
        if len(re.findall(r"\band\b", sentence, re.I)) >= 3:
            found["and-chain"].append(sentence)
        if len(re.findall(r"\w+'s\s+\w+'s\b", sentence)) >= 1 or len(re.findall(r"\b[A-Za-z]+'s\b", sentence)) >= 3:
            found["stacked possessives"].append(sentence)
        if len(words) >= 45:
            found["run-on of 45 words or more"].append(sentence)
        hits = len(RX_PASSIVE.findall(sentence))
        passives += hits
        if hits >= 2:
            found["clustered passives"].append(sentence)
    if passives >= 4 and not found["clustered passives"]:
        found["clustered passives"].append(f"{passives} passive constructions across the prompt")
    return {name: hits for name, hits in found.items() if hits}


def _dates(text, default_year):
    """Absolute dates in the text. -> [(matched text, date, weekday word or None)]"""
    out = []
    for m in RX_DATE.finditer(text):
        month_word, day, year = (m.group(2), m.group(3), m.group(4)) if m.group(2) else (m.group(6), m.group(5), m.group(7))
        key = month_word.rstrip(".")[:3].title()
        month = next((i + 1 for i, name in enumerate(MONTHS) if name[:3] == key), None)
        try:
            when = date(int(year or default_year), month, int(day))
        except (TypeError, ValueError):
            continue
        out.append((m.group(0), when, m.group(1) or m.group(8), bool(year)))
    for m in RX_ISO.finditer(text):
        try:
            out.append((m.group(0), date(int(m.group(1)), int(m.group(2)), int(m.group(3))), None, True))
        except ValueError:
            pass
    return out


def check(text, context, ref, registry, tools):
    """-> findings. `text` is the prompt as written."""
    findings = []
    assigned = context["assignment"]
    clock = parse_time(assigned["clock_utc"])

    def add(check_id, message, quote=None, info=False):
        rule, kind = CHECKS[check_id]
        level = "info" if info else taskfiles.level_of(check_id, kind, registry)
        findings.append(taskfiles.finding(check_id, rule, level, message, f'"{quote[:90]}"' if quote else None))

    lowered = text.lower()
    for name in sorted(t for t in tools if "_" in t and re.search(rf"(?<![\w]){re.escape(t.lower())}(?![\w])", lowered)):
        add("prompt.tool_name", f"names the tool {name}; a tool name in the prompt fails /prompt", name)
    for m in RX_SERVER.finditer(text):
        add("prompt.server_word", "calls an app a tool, server or API (or says MCP); name the app the way a colleague would", m.group(0))
    for m in RX_META.finditer(text):
        around = text[max(0, m.start() - 14):m.end() + 4].lower()
        if "eligibility criteri" in around or "acceptance criteri" in around:
            continue
        add("prompt.meta_term", f"uses the task-creation or evaluation word '{m.group(0)}'", m.group(0))
    for number, line in enumerate(text.splitlines(), 1):
        if re.match(r"^\s{0,3}#{1,6}\s", line) or re.match(r"^\s*(?:[-*•]\s+|\d+[.)]\s+)\S", line) or re.search(r"\*\*[^*\n]+\*\*|^\s*---+\s*$|`[^`\n]+`", line):
            add("prompt.markdown", f"line {number} uses Markdown or a list (a header, a bullet, a numbered step, bold, a rule or code marks)", line.strip())
    for m in RX_RELATIVE.finditer(text):
        weekday = re.search(rf"({'|'.join(WEEKDAYS)})$", m.group(0), re.I)
        if weekday and RX_DATE.match(text[m.start() + weekday.start():m.end() + 24]):
            continue                                          # "on Thursday, April 15, 2021" is a full date
        add("prompt.relative_date", f"'{m.group(0)}' is a relative time; write the date in full. The slice clock is "
            f"{clock:%A %d %B %Y, %H:%M} UTC", text[max(0, m.start() - 25):m.end() + 25].strip())
    bare = [m.group(0) for m in re.finditer(rf"\b({'|'.join(WEEKDAYS)})\b", text)
            if not RX_DATE.search(text[max(0, m.start() - 4):m.end() + 22]) and not RX_RELATIVE.search(text[max(0, m.start() - 9):m.end()])]
    for word in dict.fromkeys(bare):
        add("prompt.relative_date", f"'{word}' stands without a date; a bare weekday is a relative time", word)
    for matched, when, weekday, has_year in _dates(text, clock.year):
        if weekday and WEEKDAYS[when.weekday()][:3].lower() != weekday.rstrip(".")[:3].lower():
            add("prompt.weekday", f"'{matched}': {when:%d %B %Y} is a {WEEKDAYS[when.weekday()]}"
                + ("" if has_year else f" (reading the year as {when.year}, the slice clock's year)"), matched)
        if when > clock.date():
            add("prompt.date_after_clock", f"'{matched}' is after the slice clock ({clock:%d %B %Y}). Fine for a deadline; a past event "
                "dated after the clock fails", matched, info=True)
    for m in RX_ID.finditer(text):
        add("prompt.internal_id", "holds an internal id a colleague would not type; name the thing instead", m.group(0))
    if {"Error Recovery", "Async Tool Calls"} & set(assigned["task_characteristic"]):
        for m in RX_ERROR.finditer(text):
            add("prompt.error_or_async", f"'{m.group(0)}' may announce the injected error or the async wait, which the prompt must never do",
                text[max(0, m.start() - 25):m.end() + 25].strip())
    signals = _signals(text)
    if len(signals) >= 2:
        add("prompt.cluster", f"shows {len(signals)} of the four AI-text signals the PY-9 /prompt review counts ({', '.join(signals)}); "
            "two or more together fail as contrived", next(iter(signals.values()))[0])
    for name, hits in signals.items():
        add("prompt.cluster", f"signal: {name} ({len(hits)} sentence(s)); one signal alone is not a failure", hits[0], info=True)
    formal = sorted({m.group(0).lower() for m in RX_FORMAL.finditer(text)})
    if formal:
        add("prompt.cluster", f"formal or polished wording: {', '.join(formal)}; the naturalness screen reads these as written by a model",
            formal[0], info=True)
    spec = [m.group(0) for m in RX_SPEC.finditer(text)]
    if spec:
        add("prompt.spec_sheet", f"{len(spec)} spec-sheet phrase(s): {', '.join(dict.fromkeys(spec))}. Two were enough to fail in the earlier project; "
            "the details belong in records", spec[0], info=len(spec) < 2)
    for m in RX_METHOD.finditer(text):
        add("prompt.method", "lays out a method, a step list or a hedge about the requester's own facts", m.group(0))
    for m in RX_ANSWER_KEY.finditer(text):
        add("prompt.answer_key", "reads like an answer-key clause: it tells the agent how to resolve the very thing the task tests", m.group(0))
    for name in ref["unused_services"]:
        if re.search(rf"\b{re.escape(name)}\b", text, re.I):
            add("prompt.retired_service", f"mentions {name}, which does not exist in PY-9", name)
    for key, app in ref["apps"].items():
        if assigned["slice"] not in app["slices"] and re.search(rf"\b(?:{re.escape(app['name'])}|{re.escape(key)})\b", text, re.I):
            if key == "calendar" and not re.search(r"\b(?:google )?calendar\b", text, re.I):
                continue
            add("prompt.app_not_at_slice", f"mentions {app['name']}, which does not exist at {assigned['slice']}", app["name"])
    findings += taskfiles.em_dash_findings("prompt.em_dash", "owner", registry, text, PROMPT)
    words = len(text.split())
    if words and words < 20:
        findings.append(taskfiles.finding("prompt.length", None, "info", f"{words} words: very short for a task with investigation and action"))
    if words > 350:
        findings.append(taskfiles.finding("prompt.length", None, "info", f"{words} words: long prompts tend to carry rules that belong in records"))
    missing = [app["name"] for key, app in ref["apps"].items() if key in assigned["required_apps"]
               and not re.search(rf"\b(?:{re.escape(key)}|{re.escape(app['name'])}|e-?mail|inbox|thread|channel|dm|sheet|spreadsheet|doc|folder|repo|pr|page)\b", text, re.I)]
    if missing and words:
        findings.append(taskfiles.finding("prompt.required_apps", "prompt.spans_required_apps", "info",
                                          f"nothing in the prompt points towards {', '.join(missing)} even loosely; check the work still needs it"))
    return findings


def decision_lines(text):
    """The five numbered lines of the decision map, each with whatever is written under it, up to the next heading.

    The template puts the answer on the lines below each numbered line, so the numbered lines alone are only the questions."""
    kept, inside = [], False
    for line in text.splitlines():
        if re.match(r"^\d\. ", line):
            inside = True
        elif line.startswith("#"):
            inside = False
        if inside:
            kept.append(line.rstrip())
    while kept and not kept[-1]:
        kept.pop()
    return kept


def _decision_groups(lines):
    """decision_lines() split into (number, [lines]) groups."""
    groups, current = [], None
    for line in lines:
        m = re.match(r"^(\d)\.\s*(.*)$", line)
        if m:
            current = (int(m.group(1)), [m.group(2)])
            groups.append(current)
        elif current is not None:
            current[1].append(line)
    return groups


def _content_words(text):
    return re.findall(r"[a-z0-9]{4,}", text.lower())


def trap_overlap_findings(text, task_dir, registry):
    """The prompt must not repeat the trap's wording (L94): shared runs of three or more content
    words between the prompt and decision-map lines 4 or 5, or the trap plan's careless path, careful path
    and placement (the hardness guide, owner rule O05), leak the answer."""
    path = Path(task_dir) / taskfiles.DECISION_MAP
    if not path.is_file():
        return []
    groups = {f"line {n}": _content_words(" ".join(lines)) for n, lines in _decision_groups(decision_lines(path.read_text(encoding="utf-8")))}
    plan, _ = hardness.read_plan(task_dir)
    for name in ("careless path", "careful path", "placement"):
        if hardness.filled(plan, name):
            groups[f"the trap plan's '{name}'"] = _content_words(plan[name]["text"])
    prompt = _content_words(text)
    findings = []
    for label in ["line 4", "line 5"] + [g for g in groups if g.startswith("the trap plan")]:
        trap = groups.get(label) or []
        if len(trap) < 3:
            continue
        for start in range(len(prompt) - 2):
            if prompt[start:start + 3] == trap[:3] or prompt[start:start + 3] in (trap[i:i + 3] for i in range(len(trap) - 2)):
                run = " ".join(prompt[start:start + 3])
                findings.append(taskfiles.finding("prompt.trap_overlap", CHECKS["prompt.trap_overlap"][0],
                                                  taskfiles.level_of("prompt.trap_overlap", "rule", registry),
                                                  f"repeats the decision-map trap wording '{run}'; {label} of {taskfiles.DECISION_MAP} "
                                                  "must stay in the map, never in the prompt", PROMPT))
                break
    return findings


def trap_answer_findings(text, task_dir, registry):
    """The prompt must not carry the trap's right or careless answer (guideline 04 section 1: the complexity and the
    planted failure mode live in the records; Changes V3: a hidden trap only works when the prompt does not point at it)."""
    right, careless = hardness.trap_values(task_dir)
    found = [("right", v) for v in hardness.mentions(text, right, strict=True)] + [("careless", v) for v in hardness.mentions(text, careless, strict=True)]
    return [taskfiles.finding("prompt.trap_answer", CHECKS["prompt.trap_answer"][0], taskfiles.level_of("prompt.trap_answer", "rule", registry),
                              f"names the trap's {which} answer '{value}' from the trap plan in {taskfiles.DECISION_MAP}: the prompt asks, "
                              "the records decide; a prompt that states the answer or the shortcut gives the trap away", PROMPT)
            for which, value in found]


def known_issue_findings(text, task_dir, context, registry, references_dir=REFERENCES):
    """The prompt against the platform's known data issues: an ask that stands on a base contradiction on record at the
    slice blocks until the decision map says what the task does about it (## Known data issues)."""
    catalogue = known_issues.load(references_dir)
    hits = known_issues.scan_text(text, context["assignment"]["slice"], catalogue, kinds=known_issues.kinds_of("prompt", CHECKS))
    return known_issues.stage_findings("prompt", [(PROMPT, hit) for hit in hits], task_dir, CHECKS, registry)


def brief(label, context, ref, rules, task_dir, references_dir=REFERENCES):
    a = context["assignment"]
    clock = parse_time(a["clock_utc"])
    lines = [f"# Prompt brief: {label}", "",
             "What the prompt has to carry and what it must not contain. It holds no prompt wording: `04_Prompt.txt` is written by you, "
             "from scratch, in your own words.", "",
             "## The assignment it must fit", "",
             f"- Voice: {a['persona']['name']}, {a['persona']['role']}, typing informally to an assistant",
             f"- Today, for the persona: **{clock:%A %d %B %Y}** (slice {a['slice']}, {clock:%H:%M} UTC). Every date is written in full; "
             "nothing presented as past may be later than this",
             f"- Competency {', '.join(a['competency'])} · task type {', '.join(a['task_type'])} · horizon {a['horizon']}",
             f"- Characteristic: {', '.join(a['task_characteristic'])}",
             "- Required apps the work must span: " + ", ".join(ref["apps"][k]["name"] for k in a["required_apps"]),
             "- The planted failure mode (" + "; ".join(m["subtype"] for m in a["failure_modes"]) + ") lives in the records and is never hinted at", ""]
    decision_map = Path(task_dir) / taskfiles.DECISION_MAP
    if decision_map.is_file():
        lines += ["## From the decision map", "", "The ask has to settle line 1 and send the agent towards the records in lines 2 and 3, "
                  "without stating line 4 or line 5:", "", "```text"]
        lines += decision_lines(decision_map.read_text(encoding="utf-8")) + ["```", ""]
    else:
        lines += ["## From the decision map", "", f"_No decision map yet ({taskfiles.DECISION_MAP}); /create-scenario creates it._", ""]
    lines += ["## Rules the /prompt review applies", "",
              "From the rule register. *yes* and *partly* are what `/create-prompt-writing check` checks after you write; *no* needs your own reading.", ""]
    for rule in sorted((r for r in rules.values() if r["stage"] == "prompt"), key=lambda r: ("yes", "partly", "no").index(r["program_checkable"])):
        origin = {"py9-guideline": "", "py9-review-skill": " _(PY-9 review skill)_", "owner": " _(your own rule)_"}.get(
            rule["origin"], " _(earlier project; unconfirmed in PY-9)_")
        lines.append(f"- [{rule['program_checkable']}] `{rule['id']}` — {rule['statement']}{origin}")
    owner = [r for r in rules.values() if r.get("origin") == "owner"]
    if owner:
        lines += ["", "## Your own rules", "", "Set by you, not by a PY-9 document (`references/Docs/Owner_Rules/OWNER_RULES.md`). The check blocks on them.", ""]
        lines += [f"- `{r['id']}`: {r['statement']}" for r in owner]
    lines += [""] + known_issues.page_lines(task_dir, context, references_dir)
    lines += hardness.page_lines(task_dir, context, "prompt", references_dir)
    lines += ["## Before /prompt", "",
              "Run `/create-prompt-writing check` once the prompt is written. Then, in the Eval Portal chat, ask the four self-check questions of guideline 04 "
              "section 4 (shallow path, single record, decision flip, fork check).", ""]
    return "\n".join(lines)


def render_report(label, text, result):
    lines = [f"# Prompt check: {label}", "", f"`{PROMPT}` · {len(text.split())} words · sha256 {(result['files'].get(PROMPT) or '')[:12]}", "",
             f"Mechanical checks: **{result['verdict']}**" + (f" · expects /prompt **{result['predicts']}** from these alone" if result["predicts"] else ""), "",
             "These checks cannot see whether the ask has one answer, whether it sounds like the persona, or whether it gives the trap away. "
             "Nothing here is a suggested wording.", ""]
    for level, title in (("block", "Blocking"), ("warn", "Warnings"), ("info", "Notes")):
        chosen = [f for f in result["findings"] if f["level"] == level]
        if chosen:
            lines += [f"## {title}", ""]
            lines += [f"- {f['message']}" + (f" — {f['where']}" if f.get("where") else "") + (f" · `{f['rule']}`" if f.get("rule") else "") for f in chosen]
            lines.append("")
    return "\n".join(lines)


def run(label, brief_only=False, tasks_dir=TASKS, references_dir=REFERENCES, learnings_dir=LEARNINGS, now=None):
    task_dir, context = taskfiles.open_task(label, tasks_dir)
    ref = reference.load(references_dir)
    rules = {r["id"]: r for r in register.load(Path(learnings_dir) / "rule_register.json")["rules"]}
    if brief_only:
        write_text_atomic(task_dir / BRIEF, brief(label, context, ref, rules, task_dir, references_dir))
        return {"brief": rel(task_dir / BRIEF)}
    path = task_dir / PROMPT
    text = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
    template = TEMPLATE / PROMPT
    if not text.strip() or (template.is_file() and text == template.read_text(encoding="utf-8")):
        raise taskfiles.TaskProblem(f"{rel(path)} is empty. Write the prompt by hand first; /create-prompt-writing lists what it has to carry.")
    findings = check(text, context, ref, taskfiles.checks_registry(learnings_dir), reference.tool_names(references_dir))
    findings += trap_overlap_findings(text, task_dir, taskfiles.checks_registry(learnings_dir))
    findings += trap_answer_findings(text, task_dir, taskfiles.checks_registry(learnings_dir))
    findings += known_issue_findings(text, task_dir, context, taskfiles.checks_registry(learnings_dir), references_dir)
    result = taskfiles.save_check(task_dir, "prompt", [PROMPT], findings, taskfiles.predict(findings, rules), {"words": len(text.split())}, now)
    write_text_atomic(task_dir / REPORT, render_report(label, text, result))
    return result


def main(argv):
    labels = [a for a in argv if not a.startswith("--")]
    if len(labels) != 1:
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    try:
        result = run(labels[0], brief_only="--brief" in argv)
    except (taskfiles.TaskProblem, reference.ReferenceProblem) as problem:
        print(f"STOP: {problem}", file=sys.stderr)
        return 2
    if "--brief" in argv:
        print(f"Brief written: {result['brief']}")
        return 0
    print(json.dumps(result, indent=1, ensure_ascii=False) if "--json" in argv else taskfiles.render("PROMPT", result))
    return 1 if result["verdict"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
