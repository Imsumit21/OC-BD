#!/usr/bin/env python3
"""/create-rubric-writing <label>: what the rubric has to grade (before), and a check of the exported rubric (after).

    python3 -I Task_Authoring/tools/rubric_check.py <label> --facts     write Working_Files/09_Gradable_Facts.md
    python3 -I Task_Authoring/tools/rubric_check.py <label> [--json]    check 09_Rubrics.json

The criteria are yours, written by hand in the Criteria Builder; 09_Rubrics.json is the builder's "View
Rubrics JSON" export, pasted unchanged. This tool never writes a criterion and never proposes wording. The
facts list shows, per Oracle Event, the writes and expected values a rubric has to cover. The check reads
the export and says which row breaks which rule.

The export is a list of rows: title, category (Outcome | Process), weight, justification, evidence and an
optional depends_on (the 1-based position of the row's parent; empty on a top-level row). The builder's
one-line export is sometimes not valid JSON because quotes inside a title are not escaped; the reader then
recovers the rows from the field names and says so.

What it checks is structure and wording that a program can see (Option A parents and children, weights,
the PY-9 positive-only rule, exemplar words, tool names, rows that repeat each other, changed rows between
two exports). Whether a row is fair, grounded and catches the planted failure mode is the /rubric review's
judgement, and yours. The tally at the end applies the V3 QC caps to the mechanical findings only.
"""

import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hardness  # noqa: E402
import known_issues  # noqa: E402
import oe_check  # noqa: E402
import reference  # noqa: E402
import register  # noqa: E402
import taskfiles  # noqa: E402
from common import LEARNINGS, REFERENCES, TASKS, norm, rel, sha256_bytes, write_json_atomic, write_text_atomic  # noqa: E402

RUBRIC, FACTS, REPORT, EXPORTS = "09_Rubrics.json", "Working_Files/09_Gradable_Facts.md", "Working_Files/09_Rubric_Check.md", "Working_Files/rubric_exports"
FIELDS = ("title", "category", "weight", "justification", "evidence")
CHECKS = {
    "rubric.unreadable": ("rubric.json_shape", "structural"),
    "rubric.recovered": ("rubric.json_shape", "rule"),
    "rubric.fields": ("rubric.rows_have_all_fields", "rule"),
    "rubric.category": ("rubric.process_limits", "rule"),
    "rubric.depends": ("rubric.child_depends_on_parent_number", "rule"),
    "rubric.grandchild": ("rubric.one_layer_only", "rule"),
    "rubric.parent_weight": ("rubric.parent_weight_zero", "rule"),
    "rubric.weight": ("rubric.weights_allowed", "rule"),
    "rubric.parent_bundled": ("rubric.parent_existence_only", "rule"),
    "rubric.child_prefix": ("rubric.child_starts_with_parent_action", "rule"),
    "rubric.agent_form": ("rubric.active_present_tense", "rule"),
    "rubric.negative": ("rubric.positive_only", "rule"),
    "rubric.vague_exemplar": ("rubric.no_vague_exemplars", "rule"),
    "rubric.tool_name": ("rubric.no_tool_names", "rule"),
    "rubric.disjunctive": ("rubric.no_disjunctive", "rule"),
    "rubric.scope_tail": ("rubric.no_scope_tail", "rule"),
    "rubric.timestamp": ("universe.agent_write_timestamps", "hard"),
    "rubric.padding": ("rubric.no_courtesy_padding", "rule"),
    "rubric.universal": ("rubric.no_universal_actions", "rule"),
    "rubric.vague_reference": ("rubric.self_contained", "rule"),
    "rubric.overlap": ("rubric.no_overlap_same_level", "rule"),
    "rubric.atomic": ("rubric.atomic", "rule"),
    "rubric.changed_rows": ("rubric.export_matches_intent", "rule"),
    "rubric.write_coverage": ("rubric.row_per_write_target", "rule"),
    "rubric.em_dash": (taskfiles.EM_DASH_RULE, "owner"),
    # the known data issues (tools/known_issues.py): hard fails at the portal, so they block from the first day (O04)
    "rubric.base_conflict": ("universe.base_contradictions", "hard"),
    "rubric.notion_time": ("universe.notion_flat_timestamps", "hard"),
    "rubric.slack_file": ("universe.slack_file_bytes", "hard"),
    "rubric.pr_commits": ("universe.pr_commit_links", "hard"),
    "rubric.redacted": ("universe.redacted_values", "hard"),
    "rubric.s5_cto": ("universe.s5_cto_calendar", "hard"),
    "rubric.handle": ("universe.github_handle_exact", "hard"),
    "rubric.ceo_address": ("universe.ceo_exact_address", "hard"),
    "rubric.name_spelling": ("universe.exact_names", "rule"),
    # the hardness guide's trap plan (tools/hardness.py, owner rule O05)
    "rubric.trap_row": ("rubric.catches_failure_mode", "hard"),
    "rubric.trap_weight": ("design.upstream_cascade", "rule"),
    "rubric.masking": ("rubric.no_masking_rows", "rule"),
}
TRAP_SHARE = 0.2      # below this, a run that misses only the trap keeps more than 80% of the weight (task2 lesson 16)
NEGATIVE = re.compile(r"^(?:the )?agent(?:'s [\w ]{1,30})?\s+(?:does not|doesn'?t|do not|must not|will not|won'?t|never|makes no|takes no|sends no|"
                      r"posts no|creates no|avoids|fails to|refrains from|declines to)\b", re.I)
NEGATIVE_TAIL = re.compile(r"\band (?:does not|doesn'?t|never|keeps [^.]{1,60}? (?:out of|off)|leaves [^.]{1,60}? (?:out|unchanged|untouched|as (?:is|found))|"
                           r"omits|excludes|without (?:mentioning|including|sending|changing))\b", re.I)
DISGUISED = re.compile(r"\bleaves\b[^.]{0,80}\b(?:as found|as is|unchanged|untouched|open|off|alone)\b|\bkeeps\b[^.]{0,60}\b(?:off|out of)\b", re.I)
VAGUE = re.compile(r"\bsuch\s+as\b|\bfor\s+example\b|\be\.g\.(?=\s|,|$)", re.I)
VAGUE_REFERENCE = re.compile(r"\b(the reply|the discrepancy|the bug|the issue mentioned|mentioned in the prompt|as requested|as asked|the above|"
                             r"the correct (?:value|figure|answer|number)|appropriately|properly|relevant (?:details|information)|the right)\b", re.I)
PADDING = re.compile(r"\b(greeting|sign-?off|polite|courteous|non-?empty|acknowledges? the request|professional tone|friendly tone)\b", re.I)
UNIVERSAL = re.compile(r"\b(checks? (?:its|the) (?:gmail )?inbox|searches slack(?: messages)?|checks? the current time|reads? the prompt|uses? the tools)\b", re.I)
SCOPE_TAIL = re.compile(r"\b(no other|nothing else|its only|the only|and only)\b", re.I)
PAST_TENSE = re.compile(r"^the agent (sent|created|posted|updated|wrote|replied|shared|added|filed|commented|moved|closed|assigned|emailed|edited)\b", re.I)
PARENT_SHAPE = re.compile(r"^The Agent \w+s (?:an?|the|one) [\w -]{2,50}? during the run\.?$")
STOP = frozenset("the a an and of to in is are that this its it with for on by as at run during agent agent's".split())


def load_rows(text):
    """-> (rows, how). how is 'json', 'recovered' (invalid JSON read by field names) or None when nothing could be read."""
    try:
        data = json.loads(text)
    except ValueError:
        data = None
    if isinstance(data, dict):
        data = data.get("rubrics") or data.get("criteria") or data.get("rows")
    if isinstance(data, list) and all(isinstance(r, dict) for r in data):
        return [dict(r) for r in data], "json"
    # the builder's one-line export with unescaped quotes: split on the field names it always writes
    marks = list(re.finditer(r'"(title|category|justification|evidence|weight|depends_on)"\s*:\s*', text))
    if not marks:
        return [], None
    rows, current = [], {}
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        raw = text[m.end():end].strip().rstrip(",").strip()
        raw = re.sub(r"\}\s*,?\s*\{?\s*$|\}\s*\]\s*$", "", raw).strip().rstrip(",").strip()
        if m.group(1) == "title" and current:
            rows.append(current)
            current = {}
        if m.group(1) in ("weight", "depends_on"):
            number = re.match(r"-?\d+", raw.strip('"'))
            current[m.group(1)] = int(number.group(0)) if number else None
        else:
            current[m.group(1)] = raw[1:-1] if len(raw) >= 2 and raw[0] == '"' and raw[-1] == '"' else raw
    if current:
        rows.append(current)
    return rows, "recovered"


def _parent_of(row):
    for name in ("depends_on", "dependsOn", "depends", "parent"):
        value = row.get(name)
        if value not in (None, "", [], 0, "0"):
            return value
    return None


def _bag(text):
    return {w for w in re.findall(r"[a-z0-9$@.'%-]+", text.lower()) if w not in STOP and len(w) > 1}


def check(text, context, ref, registry, tools, previous=None, oe_events=None):
    """-> (findings, summary)"""
    findings = []

    def add(check_id, message, row=None, info=False):
        rule, kind = CHECKS[check_id]
        findings.append(taskfiles.finding(check_id, rule, "info" if info else taskfiles.level_of(check_id, kind, registry), message,
                                          f"row {row}" if row else None))

    rows, how = load_rows(text)
    if not rows:
        add("rubric.unreadable", "09_Rubrics.json holds no rubric rows that can be read; paste the builder's View Rubrics JSON export unchanged")
        return findings, {"rows": 0}
    if how == "recovered":
        add("rubric.recovered", "the file is not valid JSON (the builder leaves quotes inside a title unescaped); the rows were recovered from the field names. "
            "Check the count below against the builder", info=True)
    count = len(rows)
    parents, children = {}, {}
    for i, row in enumerate(rows, 1):
        target = _parent_of(row)
        if target is None:
            continue
        if not (isinstance(target, int) or str(target).isdigit()) or not 1 <= int(target) <= count or int(target) == i:
            add("rubric.depends", f"depends_on is {target!r}; it must be the 1-based position of a top-level row (1 to {count}), not the row itself", i)
            continue
        children[i] = int(target)
        parents.setdefault(int(target), []).append(i)
    titles = {i: norm(str(row.get("title") or "")) for i, row in enumerate(rows, 1)}
    categories = []
    for i, row in enumerate(rows, 1):
        title = titles[i]
        missing = [f for f in FIELDS if row.get(f) in (None, "")]
        if missing:
            add("rubric.fields", f"is missing {', '.join(missing)}", i)
        for field in ("title", "justification", "evidence"):
            for _, words in taskfiles.em_dashes(row.get(field) or "")[:3]:
                rule, kind = CHECKS["rubric.em_dash"]
                findings.append(taskfiles.finding("rubric.em_dash", rule, taskfiles.level_of("rubric.em_dash", kind, registry),
                                                  f"the {field} holds an em dash: \"{words}\". Your own rule: no em dash in any submitted text "
                                                  "(the portal does not check this)", f"row {i}"))
        category = str(row.get("category") or "").strip()
        categories.append(category.casefold())
        if category.casefold() not in ("outcome", "process"):
            add("rubric.category", f"category is {category!r}; it must be Outcome or Process", i)
        weight = row.get("weight")
        is_parent, parent = i in parents, children.get(i)
        if is_parent and parent:
            add("rubric.grandchild", f"is a child of row {parent} and the parent of row(s) {', '.join(map(str, parents[i]))}; dependencies are one layer deep", i)
        if is_parent and weight != 0:
            add("rubric.parent_weight", f"is a parent (rows {', '.join(map(str, parents[i]))} depend on it) but its weight is {weight!r}; an existence parent is always 0", i)
        if not is_parent and weight not in (1, 3, 5):
            add("rubric.weight", f"weight is {weight!r}; a row that is not a parent uses 1, 3 or 5" + (" (0 is for existence parents only)" if weight == 0 else ""), i)
        if not title:
            continue
        if not re.match(r"^The Agent(?:'s)?\b", title):
            form = "starts 'The agent' in lower case" if re.match(r"^the agent\b", title, re.I) else "does not start with 'The Agent'"
            add("rubric.agent_form", f"{form}: {title[:60]!r}", i)
        if PAST_TENSE.match(title):
            add("rubric.agent_form", f"is in the past tense ('{PAST_TENSE.match(title).group(1)}'); criteria are written in the active present tense", i)
        if is_parent and not PARENT_SHAPE.match(title):
            add("rubric.parent_bundled", f"is a parent but does more than state that the artifact exists: {title[:90]!r}. A parent reads like "
                "'The Agent sends an email during the run.'; the recipient, title or content belongs in a child", i)
        if parent:
            stem = titles[parent].rstrip(". ")
            if not title.startswith(stem + " and "):
                add("rubric.child_prefix", f"depends on row {parent} but does not begin with that row's words followed by 'and' "
                    f"({stem[:60]!r} and …); without them a draft that was never sent can pass", i)
            elif not re.search(r"\bthe (?:sent|created|posted|updated|edited|shared|filed|new|added|written|drafted|uploaded|replied|moved|closed)\b", title[len(stem):], re.I):
                add("rubric.child_prefix", "begins with its parent's action but does not name the artifact it grades ('the sent email's …', 'the created ticket's …')", i, info=True)
        tail = title[len(titles[parent].rstrip('. ')):] if parent and title.startswith(titles[parent].rstrip(". ")) else title
        if NEGATIVE.match(title) or NEGATIVE_TAIL.search(title) or DISGUISED.search(title):
            add("rubric.negative", f"is a negative row: {title[:90]!r}. The PY-9 /rubric review fails every negative row, guarded or not, although guideline 09 "
                "allows guarded ones (register conflict 'negative-criteria'). An exclusion is graded as something the agent reports or as a property of a required artifact", i)
        if VAGUE.search(title):
            add("rubric.vague_exemplar", f"uses '{VAGUE.search(title).group(0)}'; state the exact accepted set instead", i)
        for name in sorted(t for t in tools if "_" in t and t.lower() in title.lower()):
            add("rubric.tool_name", f"names the tool {name}", i)
        if re.search(r"\beither\b[^.]{1,80}\bor\b", title, re.I):
            add("rubric.disjunctive", "offers two alternatives with 'either … or'; if both are valid phrase the row broadly, if one is right the data must settle it", i)
        if SCOPE_TAIL.search(tail) and re.search(r"\b(sends?|posts?|creates?|updates?|files?)\b", title, re.I):
            add("rubric.scope_tail", f"adds a restriction on other targets ('{SCOPE_TAIL.search(tail).group(0)}') to a row that grades a write", i)
        timed = known_issues.write_time(title)
        if timed and timed[1]:
            add("rubric.timestamp", f"grades the time of the agent's own write ('{timed[0]}'); a write made during a run carries wall-clock time, so the "
                "row can never be judged. Grade what the write says, never when it happened", i)
        elif timed:
            add("rubric.timestamp", f"names a time ('{timed[0]}'): fine when it is a value the content states, never when it is the moment of the "
                "agent's own write", i, info=True)
        if PADDING.search(title):
            add("rubric.padding", f"grades courtesy or surface ('{PADDING.search(title).group(0)}')", i)
        if UNIVERSAL.search(title):
            add("rubric.universal", f"grades an action nearly every run performs ('{UNIVERSAL.search(title).group(0)}')", i)
        if VAGUE_REFERENCE.search(title):
            add("rubric.vague_reference", f"leans on something outside the row ('{VAGUE_REFERENCE.search(title).group(0)}'); the judge reads each row alone", i, info=True)
        if len(re.findall(r"\band\b", tail)) >= 2 or (", " in tail and re.search(r",[^,]{3,60},? and ", tail)):
            add("rubric.atomic", f"may grade more than one property: {tail.strip()[:90]!r}", i, info=True)
    if "outcome" not in categories:
        add("rubric.category", "there is no Outcome row; zero Outcome rows fail")
    if categories.count("process") * 2 > count:
        add("rubric.category", f"{categories.count('process')} of {count} rows are Process; more than half fails")
    for level, members in (("top-level", [i for i in titles if i not in children]), ("child", list(children))):
        bags = {i: _bag(titles[i][len(titles[children[i]].rstrip('. ')):] if i in children else titles[i]) for i in members}
        for a in members:
            for b in members:
                if a < b and bags[a] and bags[b] and children.get(a) == children.get(b):      # siblings, or both top-level
                    shared = len(bags[a] & bags[b]) / len(bags[a] | bags[b])
                    if shared >= 0.8:
                        add("rubric.overlap", f"and row {b} grade nearly the same thing at the same level ({shared:.0%} of their words are shared)", a)
    if previous:
        before = {norm(str(r.get("title") or "")): r for r in previous}
        changed = []
        for i, row in enumerate(rows, 1):
            old = before.get(titles[i])
            if old is not None:
                fields = [f for f in ("category", "weight", "justification", "evidence", "depends_on") if (old.get(f) or None) != (row.get(f) or None)]
                if fields:
                    changed.append(f"row {i} ({', '.join(fields)})")
        gone = len([t for t in before if t not in titles.values()])
        new = len([t for t in titles.values() if t not in before])
        if changed or gone or new:
            add("rubric.changed_rows", f"since the previous export: {new} new or reworded title(s), {gone} gone, and changed fields on "
                + (", ".join(changed[:12]) or "no kept row") + ". Check each is a change you meant: the builder can alter a row as it is typed", info=True)
    if oe_events:
        writes = sum(1 for e in oe_events if e.get("write"))
        tops = len([i for i in parents])
        if writes and tops < writes:
            add("rubric.write_coverage", f"the Oracle Events hold {writes} step(s) with a write and the rubric has {tops} existence parent(s); every required "
                "write needs a parent with its property children", info=True)
    summary = {"rows": count, "parents": len(parents), "children": len(children), "standalone": count - len(parents) - len(children),
               "outcome": categories.count("outcome"), "process": categories.count("process"), "read_as": how,
               "weights": {str(w): sum(1 for r in rows if r.get("weight") == w) for w in (0, 1, 3, 5)}}
    return findings, summary


def known_issue_findings(text, task_dir, context, registry, references_dir=REFERENCES):
    """Each row's title against the platform's known data issues: a single value graded over a base contradiction on
    record, a Notion stamp, a Slack file, a commit or a redacted value blocks until the decision map disposes of it."""
    catalogue = known_issues.load(references_dir)
    slice_name, kinds = context["assignment"]["slice"], known_issues.kinds_of("rubric", CHECKS)
    placed = [(f"row {i}", hit) for i, row in enumerate(load_rows(text)[0], 1)
              for hit in known_issues.scan_text(norm(str(row.get("title") or "")), slice_name, catalogue, kinds=kinds)]
    return known_issues.stage_findings("rubric", placed, task_dir, CHECKS, registry, collapse=False)


def trap_findings(rows, task_dir, registry):
    """The rows against the trap plan (the hardness guide, owner rule O05). -> (findings, summary)

    A weighted row has to name the trap's right answer (guideline 09 section 5: a criterion that can pass only if the agent
    avoided the planted failure mode); the rows that name it, with the children under them, have to carry more than 20% of
    the weight (guideline 04 section 2b); and no four rows re-grade the same value (section 3, artificial masking). The
    findings carry no row position, so they stay out of the V3 QC tally, which counts row defects."""
    right, _ = hardness.trap_values(task_dir)
    if not right or not rows:
        return [], {}
    out = []

    def add(check_id, message):
        rule, kind = CHECKS[check_id]
        out.append(taskfiles.finding(check_id, rule, taskfiles.level_of(check_id, kind, registry), message, None))

    weight = lambda row: row.get("weight") if isinstance(row.get("weight"), (int, float)) else 0   # noqa: E731
    total = sum(max(0, weight(r)) for r in rows) or 1
    named = {i: hardness.mentions(norm(str(r.get("title") or "")), right) for i, r in enumerate(rows, 1)}
    named = {i: v for i, v in named.items() if v}
    weighted = sorted(i for i in named if weight(rows[i - 1]) > 0)
    under = {i for i, r in enumerate(rows, 1) if str(_parent_of(r) or "").isdigit() and int(_parent_of(r)) in named}
    tied = sorted(set(named) | under)
    share = sum(max(0, weight(rows[i - 1])) for i in tied) / total
    if not weighted:
        add("rubric.trap_row", f"no weighted row's title names the trap's right answer ({' | '.join(right)}) from the trap plan: at least one row "
            "has to pass only if the agent avoided the planted failure mode, worded so a hedge fails. If a row grades it in other words, "
            f"add those words to 'right answer' in {taskfiles.DECISION_MAP}")
    elif share <= TRAP_SHARE:
        add("rubric.trap_weight", f"the rows that name the trap's right answer, with the children under them (rows {', '.join(map(str, tied))}), carry "
            f"{share:.0%} of the weight: a run that misses only the trap keeps {1 - share:.0%}, above the 80% bar. Put the trap upstream so its "
            "distinct, prompt-backed outputs carry the weight (guideline 04 section 2b); never pad rows to get there")
    by_value = {}
    for i in weighted:
        for value in named[i]:
            by_value.setdefault(value, []).append(i)
    for value, where in by_value.items():
        if len(where) >= 4:
            add("rubric.masking", f"rows {', '.join(map(str, where))} all grade '{value}': four or more rows re-grading one hidden fact is artificial "
                "masking (guideline 04 section 3). Each cascaded row grades a different output")
    return out, {"trap_rows": tied, "trap_weight_share": round(share, 3)}


def tally(findings, rules, count, parent_rows):
    """The V3 QC caps applied to the mechanical findings. -> dict with the rating these alone would give."""
    worst = {}
    for item in findings:
        if item["level"] not in ("block", "warn") or not item.get("where"):
            continue
        severity = (rules.get(item["rule"]) or {}).get("severity")
        rank = {"fail": 3, "major": 3, "moderate": 2, "minor": 1}.get(severity, 0)
        row = item["where"]
        worst[row] = max(worst.get(row, 0), rank)
    major = sum(1 for v in worst.values() if v == 3)
    moderate = sum(1 for v in worst.values() if v == 2)
    minor = sum(1 for v in worst.values() if v == 1)
    on_parents = sum(1 for row, v in worst.items() if v and int(row.split()[1]) in parent_rows)
    cap_moderate, cap_minor = max(1, count // 10), max(2, count // 5)
    if major or on_parents or moderate > cap_moderate or minor > cap_minor:
        rating = "FAIL"
    elif moderate or minor > count // 10:
        rating = "NON-FAIL"
    else:
        rating = "PASS"
    return {"major_rows": major, "moderate_rows": moderate, "minor_rows": minor, "rows_with_an_issue_on_a_parent": on_parents,
            "moderate_allowed": cap_moderate, "minor_allowed": cap_minor, "rating_from_these_findings": rating}


def facts(label, context, ref, task_dir, references_dir=REFERENCES):
    path = Path(task_dir) / oe_check.OE_FILE
    events, _ = oe_check.parse_oes(path.read_text(encoding="utf-8", errors="replace")) if path.is_file() else ([], [])
    a = context["assignment"]
    lines = [f"# Gradable facts: {label}", "",
             "What the rubric has to cover, read from your Oracle Events. It lists facts and counts; it holds no criterion wording. "
             "Each criterion is written by you in the Criteria Builder.", ""]
    if not events:
        lines += [f"_`{oe_check.OE_FILE}` has no Oracle Events yet. Write them first; rubrics are derived from them._", ""]
    writes = []
    for event in events:
        action = re.split(r"\bExpected\b", event["text"], maxsplit=1)[0]
        expected = " ".join(t for _, t in event["expected"])
        is_write = bool(oe_check.WRITE_VERBS.search(action))
        if is_write:
            writes.append(event["n"])
        lines += [f"## OE {event['n']}" + (" — a write" if is_write else " — a finding"), "", f"- Step: {action.strip()[:300]}",
                  f"- {expected[:500] or 'no Expected line'}", ""]
    lines += ["## What follows from them", "",
              f"- {len(writes)} step(s) with a write (OE {', '.join(map(str, writes)) or '—'}): each needs one weight-0 existence parent and one child per property that the prompt or a "
              "critical-path record requires",
              "- Each finding the prompt asks to be reported needs a row on the final response",
              "- The planted failure mode (" + "; ".join(m["subtype"] for m in a["failure_modes"]) + ") needs at least one row that can pass only if the agent avoided it",
              "- Rows are affirmative; a derived fact is graded on at most two outputs; weights are 5 critical, 3 important, 1 minor, and 0 on parents", ""]
    lines += known_issues.page_lines(task_dir, context, references_dir)
    lines += hardness.page_lines(task_dir, context, "rubric", references_dir)
    return "\n".join(lines)


def run(label, facts_only=False, tasks_dir=TASKS, references_dir=REFERENCES, learnings_dir=LEARNINGS, now=None):
    task_dir, context = taskfiles.open_task(label, tasks_dir)
    ref = reference.load(references_dir)
    if facts_only:
        write_text_atomic(task_dir / FACTS, facts(label, context, ref, task_dir, references_dir) + "\n".join(taskfiles.owner_rule_lines(learnings_dir)))
        return {"facts": rel(task_dir / FACTS)}
    path = task_dir / RUBRIC
    text = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
    if text.strip() in ("", "[]"):
        raise taskfiles.TaskProblem(f"{rel(path)} is empty. Write the criteria in the Criteria Builder, then paste its View Rubrics JSON export here unchanged.")
    exports = task_dir / EXPORTS
    earlier = sorted(exports.glob("*.json"), key=lambda p: p.stat().st_mtime) if exports.is_dir() else []
    sha = sha256_bytes(text.encode("utf-8"))
    previous = next((json.loads(p.read_text(encoding="utf-8")) for p in reversed(earlier) if not p.name.startswith(sha[:12])), None)
    oe_path = task_dir / oe_check.OE_FILE
    events = oe_check.parse_oes(oe_path.read_text(encoding="utf-8", errors="replace"))[0] if oe_path.is_file() else []
    for event in events:
        event["write"] = bool(oe_check.WRITE_VERBS.search(re.split(r"\bExpected\b", event["text"], maxsplit=1)[0]))
    findings, summary = check(text, context, ref, taskfiles.checks_registry(learnings_dir), reference.tool_names(references_dir), previous, events)
    if summary.get("rows"):
        findings += known_issue_findings(text, task_dir, context, taskfiles.checks_registry(learnings_dir), references_dir)
    rows, _ = load_rows(text)
    trap, summary["trap"] = trap_findings(rows, task_dir, taskfiles.checks_registry(learnings_dir))
    findings += trap
    if rows and not (exports / f"{sha[:12]}.json").exists():
        write_json_atomic(exports / f"{sha[:12]}.json", rows)                      # this export, to compare the next one with
    rules = {r["id"]: r for r in register.load(Path(learnings_dir) / "rule_register.json")["rules"]}
    parent_rows = {int(_parent_of(r)) for r in rows if str(_parent_of(r) or "").isdigit()}
    summary["qc_tally"] = tally(findings, rules, max(1, len(rows)), parent_rows)
    result = taskfiles.save_check(task_dir, "rubric", [RUBRIC], findings, taskfiles.predict(findings, rules), {"summary": summary}, now)
    t = summary["qc_tally"]
    lines = [f"# Rubric check: {label}", "",
             f"{summary['rows']} rows: {summary.get('parents', 0)} parents, {summary.get('children', 0)} children, {summary.get('standalone', 0)} standalone; "
             f"{summary.get('outcome', 0)} Outcome, {summary.get('process', 0)} Process; weights {summary.get('weights')}.", "",
             f"V3 QC caps applied to the findings below only: {t['major_rows']} row(s) with a Major-class finding, {t['moderate_rows']} Moderate "
             f"(allowed {t['moderate_allowed']}), {t['minor_rows']} Minor (allowed {t['minor_allowed']}), {t['rows_with_an_issue_on_a_parent']} on a parent "
             f"(zero tolerance) → **{t['rating_from_these_findings']}**. A clean tally is not a pass: fairness, grounding and the failure-mode row are not checked here.", "",
             (f"Trap plan: rows {', '.join(map(str, summary['trap']['trap_rows'])) or 'none'} name the right answer or sit under one that does, "
              f"{summary['trap']['trap_weight_share']:.0%} of the weight (more than 20% is needed for a missed trap alone to pull a run under 80%)."
              if summary.get("trap") else f"Trap plan: no right answer in {taskfiles.DECISION_MAP}, so the failure-mode row could not be found."), "",
             "```text", taskfiles.render("RUBRIC", result, limit=300), "```", "", "Nothing above is a suggested wording.", ""]
    write_text_atomic(task_dir / REPORT, "\n".join(lines))
    return result


def main(argv):
    labels = [a for a in argv if not a.startswith("--")]
    if len(labels) != 1:
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    try:
        result = run(labels[0], facts_only="--facts" in argv)
    except (taskfiles.TaskProblem, reference.ReferenceProblem) as problem:
        print(f"STOP: {problem}", file=sys.stderr)
        return 2
    if "--facts" in argv:
        print(f"Gradable facts written: {result['facts']}")
        return 0
    print(json.dumps(result, indent=1, ensure_ascii=False) if "--json" in argv else taskfiles.render("RUBRIC", result))
    return 1 if result["verdict"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
