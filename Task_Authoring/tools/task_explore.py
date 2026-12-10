#!/usr/bin/env python3
"""/create-scenario <label>: the first research pass for a task, in its own slice and through its persona's eyes.

    python3 -I Task_Authoring/tools/task_explore.py <label> [--query "words"]... [--after YYYY-MM-DD]
                                                    [--before YYYY-MM-DD] [--limit 12] [--all]

It writes two files in the task's Working_Files/:
  01_Evidence_Dossier.md   rewritten on every run. What the assignment demands (the guideline's own words for the
                           assigned failure mode and characteristic), what the persona can read at the slice, search
                           hits for the storyline and for each --query, the known data issues at the slice (the
                           platform's nine data gaps and every base contradiction on record up to it, with the ones
                           the storyline or a query touches marked and searched for), and a check of every record
                           listed in the decision map.
  01_Decision_Map.md       created once, as the five empty lines of guideline 04 section 1, the trap plan the
                           hardness guide asks for (owner rule O05, tools/hardness.py), the design gate's sections
                           and a Records list.
                           It is yours and Claude's to fill in; this tool never changes it afterwards.

Every search is cut at the slice clock, and every hit is marked: visible, visible? (confirm in the portal
chat), unsure, or not visible to the persona. Hits the persona cannot read are counted, and listed with --all.
A --query is full-text: all its words must match; put "a phrase" in quotes; OR between alternatives.

This is retrieval, not design. It proposes no scenario and writes no prompt, Oracle Event or rubric text.
"""

import argparse
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import known_issues  # noqa: E402
import hardness  # noqa: E402
import reference  # noqa: E402
import register  # noqa: E402
import taskfiles  # noqa: E402
import visibility  # noqa: E402
from common import LEARNINGS, REFERENCES, TASKS, UNIVERSE, now_utc, rel, write_text_atomic  # noqa: E402
from slicedb import SliceProblem, parse_time  # noqa: E402

# the register rules that say how each assigned characteristic has to show up in the task
CHARACTERISTIC_RULES = {
    "Ambiguity": ["design.ambiguity_in_where"],
    "Multi-Source": ["design.multi_source"],
    "Dynamic Environment": ["design.dynamic_environment"],
    "ACL": ["design.acl_fallback_exists", "oe.acl_path_recorded", "design.acl_and_errors_do_not_mix"],
    "Error Recovery": ["prompt.no_error_or_async_mention", "oe.error_or_async_path_included", "baseline.error_or_async_fired"],
    "Async Tool Calls": ["design.async_configured", "prompt.async_no_exact_ids", "oe.error_or_async_path_included"],
}
ALWAYS = ["design.decision_map", "design.trap_from_playbook", "design.one_defensible_outcome", "design.decision_flip",
          "design.upstream_cascade", "design.no_single_record_verdict", "design.shallow_path_fails", "design.cross_service",
          "hardness.not_a_routine_trap", "rubric.catches_failure_mode"]
STOP = frozenset("""a an and are as at be between by for from how in into is it its of on or over that the their then to
versus vs was were what when which who why with within without after before during through until while via per
jan feb mar apr may jun jul aug sep sept oct nov dec january february march april june july august september october
november december one two three four five six seven eight nine ten test tests""".split())
MARK = {"yes": "visible", "unsure": "unsure", "no": "NOT visible"}


def storyline_terms(title):
    """Content words of a storyline title, for a first OR-search: no dates, numbers or filler."""
    words = re.findall(r"[A-Za-z][A-Za-z']{2,}", title or "")
    out = []
    for word in words:
        plain = word.strip("'").lower()
        if plain and plain not in STOP and plain not in out:
            out.append(plain)
    return out[:10]


def hit_row(piece, hit):
    """The table and row behind a search hit. -> (service.table, row or None)"""
    pg_table = next((name for name, t in piece.tables.items() if t["sqlite"] == hit["kind"]), None)
    if pg_table is None:
        return None, None
    if hit["kind"] == "sheets_sheets":                      # its ref is [spreadsheet id, sheet id]
        book = re.findall(r'"([^"]+)"', hit["ref"])
        return "gsheets.sheets_spreadsheets", piece.row("gsheets.sheets_spreadsheets", book[0]) if book else None
    return pg_table, piece.row(pg_table, hit["ref"])


def search(piece, persona, ref, query, services, before, after, limit, show_all):
    """-> (lines for the dossier, counts by visibility)"""
    counts, lines = {"yes": 0, "unsure": 0, "no": 0}, []
    for hit in piece.search(query, services, before, limit=max(limit * 6, 60)):
        if after and hit["at"] and hit["at"] < after:
            continue
        pg_table, row = hit_row(piece, hit)
        found = (visibility.check(piece, persona, ref, pg_table, row) if row is not None
                 else visibility.answer("unsure", "row not found", "the search entry has no row behind it"))
        counts[found["visible"]] += 1
        shown = sum(1 for _ in lines)
        if (found["visible"] == "no" and not show_all) or shown >= limit:
            continue
        mark = MARK[found["visible"]] + ("?" if found["confirm"] else "")
        text = " ".join((hit["title"] + " " + hit["snippet"]).split())[:170]
        lines.append(f"- **{mark}** · `{pg_table or hit['kind']}` `{hit['ref']}` · {(hit['at'] or '')[:16]} · "
                     f"{hit['scope'][:48]} · {hit['who'][:60]}\n  {text}\n  _{found['basis']}_")
    return lines, counts


def check_records(piece, persona, ref, task_dir):
    listed, problems = taskfiles.records(task_dir)
    lines = []
    for record in listed:
        if record["table"] not in piece.tables:
            lines.append(f"- line {record['line']}: `{record['table']}` is not a table of this universe")
            continue
        row = piece.row(record["table"], record["id"])
        if row is None:
            lines.append(f"- line {record['line']}: `{record['table']}` `{record['id']}` — **not in {piece.name}** "
                         "(seeded by your SQL? then /create-injection checks it)")
            continue
        found = visibility.check(piece, persona, ref, record["table"], row)
        when = next((row[c] for c in ("created_at", "date", "modified_time", "created_time", "last_edited_time", "start_ts")
                     if row.get(c)), None)
        late = parse_time(when) is not None and parse_time(when) > piece.clock
        lines.append(f"- line {record['line']}: `{record['table']}` `{record['id']}` — **{MARK[found['visible']]}"
                     f"{'?' if found['confirm'] else ''}** ({found['why']}); dated {when or 'unknown'}"
                     + (" — **AFTER THE SLICE CLOCK**" if late else "") + (f" — {record['note']}" if record["note"] else ""))
    return lines + [f"- {p}" for p in problems]


def known_issue_lines(piece, persona, ref, assigned, planned, cut, limit, references_dir=REFERENCES):
    """Section 5 of the dossier: the platform's known data issues as they stand at this slice."""
    catalogue = known_issues.load(references_dir)
    here = known_issues.conflicts_at(catalogue, piece.name)
    asked = [("the storyline title", (assigned.get("storyline") or {}).get("title") or "")] + [(f"--query {q}", q) for t, q in planned if t == q]
    touched = {}
    for where, text in asked:
        for conflict in here:
            if conflict["id"] not in touched and known_issues.touches(conflict, text):
                touched[conflict["id"]] = where
    out = ["", "## 5. Known data issues at this slice", "",
           f"From the platform's known-base-issues file (`references/{known_issues.DOC}`), which repeats guideline 03 sections 5 and 5b. "
           "A breach is a hard fail at the portal, and the checks block on one (owner rule O04). Every gap or contradiction the task "
           f"touches gets a line under `## Known data issues` in `{taskfiles.DECISION_MAP}` before any SQL; "
           "`python3 -I Task_Authoring/tools/known_issues.py <label>` shows what is touched and what is still open.", "",
           "### Data gaps in force", ""]
    out += [f"- **{gap['id']}** {gap['text']}" for gap in catalogue["gaps"] if known_issues.gap_applies(gap, piece.name)]
    out += ["", f"### Contradictions already in the base data ({len(here)} on record up to {piece.name})", "",
            "Slices are cumulative, so an earlier slice's contradictions are in this one too; a later slice's are never used. "
            "Use one as ready-made Conflict Resolution material, or make sure the task does not stand on one by accident: no single "
            "value is asked for, expected or graded over one unless a superseding authoritative record settles it or the task grades "
            "listing the contradiction.", "",
            "| Id | Slice | Date | Topic | Conflicting records in the base universe | Here |", "|---|---|---|---|---|---|"]
    for conflict in here:
        mark = f"**touched by {touched[conflict['id']]}**" if conflict["id"] in touched else ""
        out.append(f"| {conflict['id']} | {conflict['slice']} | {conflict['date']} | {conflict['topic']} | {conflict['text']} | {mark} |")
    for conflict in (c for c in here if c["id"] in touched):
        out += ["", f"### Where {conflict['id']} sits ({conflict['topic']})", "",
                "Both sides have to be on or before the slice clock and readable by the persona before a task builds on them."]
        for query in [f'"{q}"' for q in conflict["quotes"]] + [conflict["search"]]:
            lines, counts = search(piece, persona, ref, query, None, cut, None, min(limit, 6), False)
            out += ["", f"`{query}` · {counts['yes']} visible, {counts['unsure']} unsure, {counts['no']} not visible to the persona", ""]
            out += lines or ["_no hits_"]
    return out + [""]


def decision_map_text(label, context):
    a = context["assignment"]
    modes = "; ".join(f"{m['category']} — {m['subtype']}" for m in a["failure_modes"])
    band = f"{a['horizon_hours'][0]}-{a['horizon_hours'][1]} h" if a.get("horizon_hours") else "see the assignment"
    subtypes = " and ".join(m["subtype"] for m in a["failure_modes"])
    patterns = "; ".join(p["name"] for m in a["failure_modes"] for p in hardness.mode_of(m["subtype"])["patterns"])
    return f"""# Decision map: {label}

Five lines, drafted before any SQL or prompt (guideline 04 section 1). Claude may help draft this file;
it is not one of the hand-written files. Keep each line to what the records settle.

1. **Question and action** (what {a['persona']['name']} has to decide, and what gets written where):

2. **Deciding facts** (two to four exact facts that settle the answer):

3. **Where each lives** (service, record, author, date; all on or before {a['clock_utc']}, all visible to the persona):

4. **Planted failure mode** ({modes}): the shortcut a careless model takes, and which graded status, number or
   write changes if it does:

5. **Why only one answer** (what in the records settles every borderline item and every fork):

## Trap plan

How this task follows the hardness guide, which is guideline 04 (owner rule O05). One line per field; a line indented
under a field continues it. `hardness.py <label>` lists the patterns of {subtypes}, and the design gate checks this.
Patterns: {patterns}.

- pattern:
- stack: none
- careless path:
- careful path:
- placement:
- right answer:
- careless answer:
- cascade:

## Horizon sketch

One line per work block a person does by hand, with its bucket (guideline 06): `- C  what the block is`.
A 5-15 min, B 15-30 min, C 30 min-1 h, D 1-2 h, E 2-4 h, F 4-6 h. The midpoint has to land inside the assigned
horizon, {a['horizon']} ({band}); `design_gate.py` adds it up. Short? Add real work to the design, not more steps.

## Window sweep

What you searched in {a['persona']['name']}'s own area for the task window, and what it turned up (hires, offers,
decisions, reversals: anything there that the design does not settle is a fork): `- <search>: <what it found>`.

## Design pre-check

Guideline 04 section 4's four self-checks and the horizon, asked in the Eval Portal chat on this design before any
SQL (`design_gate.py <label> --questions` prints them). Store each answer in `portal_reports/chat/` and name the file.

- shallow path:
- single record:
- decision flip:
- fork check:
- horizon:

## Known data issues

The platform's known-base-issues file lists nine data gaps (Q1 to Q9) and the base contradictions on record up to this
slice (B01 on); the dossier's section 5 prints them and `known_issues.py <label>` says which of them this task touches.
A breach is a hard fail, so every one the task touches gets a line here before any SQL, in one of these forms:
`- B08: settled by <a record id from ## Records>`, `- B05: lists the contradiction`, `- B06: not touched, <why>`,
`- Q6: <who wrote the message, and what in its context shows it>`. A line is a claim: verify it in the slice first.

## Records

One line per record the task relies on, base or seeded:  `service.table  <row id>  # what it is`
/create-scenario and /create-injection check each one for existence, date and persona visibility.

"""


def build(label, queries, tasks_dir=TASKS, universe_root=UNIVERSE, references_dir=REFERENCES, learnings_dir=LEARNINGS,
          limit=12, after=None, before=None, show_all=False, now=None):
    """-> (dossier text, summary dict). Raises TaskProblem / SliceProblem / ReferenceProblem; then nothing is written."""
    task_dir, context = taskfiles.open_task(label, tasks_dir)
    piece = taskfiles.open_slice(context, universe_root)
    ref = reference.load(references_dir)
    a = context["assignment"]
    persona = visibility.Persona(piece, a["persona"]["name"], a["persona"]["email"])
    rules = {r["id"]: r for r in register.load(Path(learnings_dir) / "rule_register.json")["rules"]}
    clock = piece.clock.strftime("%Y-%m-%dT%H:%M:%SZ")
    cut = min(clock, before + "T23:59:59Z") if before else clock
    servers = [ref["apps"][k]["server"] for k in a["required_apps"]]
    elsewhere = [ref["apps"][k]["server"] for k in ref["slices"][piece.name]["apps"] if k not in a["required_apps"]]

    out = [f"# Evidence dossier: {label}", "",
           f"Written by `/create-scenario` on {now or now_utc()}. It is rewritten on every run; keep your own notes elsewhere.",
           f"Slice **{piece.name}**, clock **{a['clock_utc']}** ({ref['slices'][piece.name]['weekday']}). Only this slice's data was read.",
           "", "## 1. The assignment", "",
           f"- Persona: {a['persona']['name']}, {a['persona']['role']}, `{a['persona']['email']}`",
           f"- Storyline: {(a['storyline'] or {}).get('id')} — {(a['storyline'] or {}).get('title')}",
           f"- Competency: {', '.join(a['competency'])} · Task type: {', '.join(a['task_type'])}",
           f"- Horizon: {a['horizon']} ({a['horizon_hours'][0]}–{a['horizon_hours'][1]} h by hand)",
           f"- Characteristic: {', '.join(a['task_characteristic'])}",
           "- Planted failure mode: " + "; ".join(f"{m['category']} — {m['subtype']}" for m in a["failure_modes"]),
           "- Required apps: " + ", ".join(f"{ref['apps'][k]['name']} ({ref['apps'][k]['acl']})" for k in a["required_apps"]),
           "", "## 2. What the assignment demands", ""]
    for mode in a["failure_modes"]:
        heading, text, source = reference.failure_mode_playbook(mode["subtype"], references_dir)
        out += [f"### {heading}", "", f"Guideline 04 section 2, word for word (`{source}`):", "", "```text", text, "```", ""]
    out += hardness.menu_lines([m["subtype"] for m in a["failure_modes"]], references_dir)
    wanted = [r for c in a["task_characteristic"] for r in CHARACTERISTIC_RULES.get(c, [])] + ALWAYS
    out += ["Rules from the register that shape the design:", ""]
    for rule_id in dict.fromkeys(wanted):
        rule = rules.get(rule_id)
        if rule:
            out.append(f"- `{rule_id}` — {rule['statement']} _({rule['source']['doc'].rsplit('/', 1)[-1]}, {rule['source']['section']})_")
    found = visibility.reach(piece, persona, ref)
    out += ["", "## 3. What the persona can read", "", "```text", visibility.render_reach(found), "```", ""]
    out += ["Required apps the persona has little or nothing in are a design constraint, not a detail: "
            "the agent and the verifier see only this.", ""]

    summary = {"queries": [], "warnings": found["warnings"]}
    terms = storyline_terms((a["storyline"] or {}).get("title"))
    planned = ([("storyline title (any of its words)", " OR ".join(terms))] if terms else []) + [(q, q) for q in queries]
    out += ["## 4. Search hits", "",
            f"Cut at the slice clock{' and at ' + before if before else ''}{', from ' + after if after else ''}. "
            "Required apps first, then the other services of the slice."]
    for title, query in planned:
        for group, services in (("required apps", servers), ("other services", elsewhere)):
            lines, counts = search(piece, persona, ref, query, services, cut, after, limit, show_all) if services else ([], {})
            if not services:
                continue
            total = sum(counts.values())
            out += ["", f"### {title} — {group}", "", f"`{query}` · {total} of the best hits read: {counts['yes']} visible, "
                    f"{counts['unsure']} unsure, {counts['no']} not visible to the persona"
                    + ("" if show_all or not counts["no"] else " (hidden here; --all lists them)"), ""]
            out += lines or ["_no hits_"]
            summary["queries"].append({"query": query, "where": group, **counts})
    out += known_issue_lines(piece, persona, ref, a, planned, cut, limit, references_dir)
    out += ["## 6. Records in the decision map", ""]
    created = not (task_dir / taskfiles.DECISION_MAP).is_file()
    if created:
        write_text_atomic(task_dir / taskfiles.DECISION_MAP, decision_map_text(label, context))
    out += check_records(piece, persona, ref, task_dir) or ["_none listed yet: add them under `## Records` in "
                                                             f"`{taskfiles.DECISION_MAP}` and run this again_"]
    text = "\n".join(out) + "\n"
    write_text_atomic(task_dir / taskfiles.DOSSIER, text)
    summary.update(dossier=rel(task_dir / taskfiles.DOSSIER), decision_map=rel(task_dir / taskfiles.DECISION_MAP),
                   decision_map_created=created, records=len(taskfiles.records(task_dir)[0]))
    piece.close()
    return text, summary


def main(argv=None):
    parser = argparse.ArgumentParser(description="First research pass for a task, in its own slice.")
    parser.add_argument("label")
    parser.add_argument("--query", action="append", default=[], help="a full-text search to add (repeat)")
    parser.add_argument("--after", help="only records on or after this date (YYYY-MM-DD)")
    parser.add_argument("--before", help="only records on or before this date (YYYY-MM-DD)")
    parser.add_argument("--limit", type=int, default=12)
    parser.add_argument("--all", action="store_true", help="also list hits the persona cannot read")
    parser.add_argument("--tasks-dir", default=str(TASKS), help=argparse.SUPPRESS)
    parser.add_argument("--universe-root", default=str(UNIVERSE), help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    try:
        _, summary = build(args.label, args.query, args.tasks_dir, args.universe_root, limit=args.limit,
                           after=args.after, before=args.before, show_all=args.all)
    except (taskfiles.TaskProblem, SliceProblem, reference.ReferenceProblem) as problem:
        print(f"STOP: {problem}", file=sys.stderr)
        return 2
    print(f"Dossier written: {summary['dossier']}")
    print(f"Decision map: {summary['decision_map']}" + (" (created, empty)" if summary["decision_map_created"] else
                                                         f" ({summary['records']} record(s) listed)"))
    for q in summary["queries"]:
        print(f"  {q['where']:<14} {q['yes']:>3} visible {q['unsure']:>3} unsure {q['no']:>3} not visible   {q['query'][:70]}")
    for warning in summary["warnings"]:
        print("  WARN " + warning)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
