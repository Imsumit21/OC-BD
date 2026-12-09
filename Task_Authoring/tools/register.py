#!/usr/bin/env python3
"""The rule register: learnings/rule_register.json.

    python3 -I Task_Authoring/tools/register.py validate          every citation checked against its document
    python3 -I Task_Authoring/tools/register.py stats             counts by stage, severity and checkability
    python3 -I Task_Authoring/tools/register.py show <rule id>    one rule in full
    python3 -I Task_Authoring/tools/register.py match "<text>" [--review prompt]
                                                                  which rules a finding's wording is nearest to

A rule's source is a document under references/, a section heading that appears in it, and a short
quote that appears in it word for word. `validate` proves all three for every rule, so a citation
cannot drift from the document. Whitespace is collapsed before comparing, because the guideline text
keeps the PDF's line breaks.

Matching a portal finding to a rule is lexical: shared uncommon words, plus the rule's `keywords`
(the platform's own names for a defect, such as "Bundled Parent"). It is a first sorting pass, not a
judgement. MATCH_AT was set on made-up findings and must be re-fitted to the first real reports.
"""

import functools
import html
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import LEARNINGS, REFERENCES, norm, read_json, write_json_atomic  # noqa: E402

REGISTER = LEARNINGS / "rule_register.json"
STAGES = ("assignment", "universe", "design", "injection", "prompt", "hardness", "oe", "human_time", "rubric",
          "baseline", "portal", "qc")
SEVERITIES = ("fail", "non-fail", "major", "moderate", "minor", "advisory", "unstated")
CHECKABLE = ("yes", "partly", "no")
WORDINGS = ("verbatim", "reconstructed")
# which stages a portal review mostly judges; a rule outside them can still match, at a discount
REVIEW_STAGES = {
    "injection": ("injection", "universe"),
    "prompt": ("prompt", "assignment", "design", "universe"),
    "hardness": ("hardness", "design"),
    "oe": ("oe", "human_time", "universe"),
    "rubric": ("rubric", "universe"),
}
MATCH_AT = 0.42          # provisional: fitted to made-up findings only
OFF_STAGE = 0.75
REQUIRED = ("id", "stage", "statement", "source", "wording", "severity", "program_checkable", "check_note",
            "mechanised", "first_seen", "last_seen", "hits", "examples")
# "no" and "not" are kept: "Not Atomic" and "not self-contained" are the platform's own names for defects
STOP = frozenset("""a an and are as at be been but by can do does for from has have if in into is it its may more most
must of on only or other so such than that the their them then there these they this to under until up was
were what when where which while who will with without you your""".split())


def load(path=REGISTER):
    return read_json(path)


def save(register, path=REGISTER):
    write_json_atomic(path, register)


# -------------------------------------------------------------------------------------- citations

@functools.lru_cache(maxsize=64)
def _doc_text(references_dir, doc):
    path = Path(references_dir) / doc
    if not path.is_file() and doc.startswith("claude/"):
        path = Path(references_dir).parent.parent / doc         # the PY-9 review skills, beside Task_Authoring/
    if not path.is_file():
        return None
    text = path.read_text(encoding="utf-8", errors="replace")
    if doc.endswith((".html", ".htm")):
        text = re.sub(r"<(script|style)\b.*?</\1>", " ", text, flags=re.S | re.I)
        text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    elif doc.endswith(".md"):
        text = text.replace("*", "").replace("`", "")
    return norm(text)


def doc_text(doc, references_dir=REFERENCES):
    return _doc_text(str(Path(references_dir).resolve()), doc)


def _cite_problems(where, source, references_dir, need_quote=True):
    problems = []
    if not isinstance(source, dict) or not source.get("doc") or not source.get("section"):
        return [f"{where}: source needs 'doc' and 'section'"]
    text = doc_text(source["doc"], references_dir)
    if text is None:
        return [f"{where}: document not found: {source['doc']}"]
    if norm(source["section"]) not in text:
        problems.append(f"{where}: section heading not found in {source['doc']}: {source['section']!r}")
    quote = source.get("quote")
    if need_quote and not quote:
        problems.append(f"{where}: source has no quote")
    elif quote and norm(quote) not in text:
        problems.append(f"{where}: quote not found in {source['doc']}: {quote!r}")
    return problems


def validate(register, references_dir=REFERENCES, known_checks=None):
    """-> list of problems; empty when the register is sound."""
    problems, seen = [], set()
    rules = register.get("rules")
    if not isinstance(rules, list):
        return ["register has no 'rules' list"]
    for i, rule in enumerate(rules):
        where = f"rule {rule.get('id', f'#{i}')}"
        for field in REQUIRED:
            if field not in rule:
                problems.append(f"{where}: missing field '{field}'")
        rid = rule.get("id", "")
        if not re.fullmatch(r"[a-z_]+\.[a-z0-9_]+", rid):
            problems.append(f"{where}: id must look like stage.name")
        if rid in seen:
            problems.append(f"{where}: duplicate id")
        seen.add(rid)
        for field, allowed in (("stage", STAGES), ("severity", SEVERITIES), ("program_checkable", CHECKABLE),
                               ("wording", WORDINGS)):
            if rule.get(field) not in allowed:
                problems.append(f"{where}: {field} is {rule.get(field)!r}, expected one of {', '.join(allowed)}")
        if not str(rule.get("statement", "")).strip() or not str(rule.get("check_note", "")).strip():
            problems.append(f"{where}: statement and check_note must not be empty")
        source = rule.get("source", {})
        if isinstance(source, dict) and source.get("report"):
            if not source.get("excerpt"):
                problems.append(f"{where}: a rule taken from a report needs the excerpt it came from")
        else:
            problems += _cite_problems(where, source, references_dir)
        for extra in rule.get("also", []):
            problems += _cite_problems(where + " (also)", extra, references_dir, need_quote=False)
        if rule.get("mechanised") is not None and known_checks is not None and rule["mechanised"] not in known_checks:
            problems.append(f"{where}: mechanised names a check that does not exist: {rule['mechanised']}")
        if rule.get("hits") != len({e.get("sha256") for e in rule.get("examples", [])}):
            problems.append(f"{where}: hits does not equal the number of distinct reports in examples")
    for conflict in register.get("conflicts", []):
        where = f"conflict {conflict.get('id', '?')}"
        if len(conflict.get("sides", [])) < 2:
            problems.append(f"{where}: needs at least two sides")
        for side in conflict.get("sides", []):
            if side.get("doc", "").startswith(("Docs/", "universe/", "claude/skills/")):
                problems += _cite_problems(where, side, references_dir, need_quote=bool(side.get("quote")))
            elif not side.get("says"):
                problems.append(f"{where}: a side outside references/ must say what it states")
        for rid in conflict.get("rules", []):
            if rid not in seen:
                problems.append(f"{where}: names an unknown rule: {rid}")
    return problems


# --------------------------------------------------------------------------------------- matching

def _stem(word):
    for suffix, put in (("ies", "y"), ("sses", "ss"), ("ing", ""), ("ed", ""), ("es", ""), ("s", "")):
        if word.endswith(suffix) and len(word) - len(suffix) >= 4:
            return word[:len(word) - len(suffix)] + put
    return word


def words(text):
    """Lower-cased, stemmed words in order, without the commonest English words."""
    return [_stem(w) for w in re.findall(r"[a-z][a-z0-9_@]+|\d{2,}", norm(text).casefold()) if w not in STOP]


class Matcher:
    def __init__(self, register):
        self.rules = register["rules"]
        self.bags, self.phrases, df, labels = {}, {}, Counter(), set()
        for rule in self.rules:
            source = rule.get("source", {})
            text = " ".join([rule["statement"], source.get("quote") or source.get("excerpt") or "",
                             " ".join(rule.get("keywords", [])), rule["id"].split(".", 1)[1].replace("_", " ")])
            bag = set(words(text))
            self.bags[rule["id"]] = bag
            self.phrases[rule["id"]] = [" ".join(words(k)) for k in rule.get("keywords", []) if words(k)]
            labels |= {" ".join(words(k)) for k in rule.get("keywords", []) if "_" in k or (k.isupper() and len(k) >= 3)}
            df.update(bag)
        # a one-word keyword counts only when the word is rare in the register ("Trello" yes, "weight" no), or when
        # it is one of the platform's labels: an acronym or a snake_case name ("UGT", "non_atomic")
        for rule_id, phrases in self.phrases.items():
            self.phrases[rule_id] = [p for p in phrases if " " in p or df[p] <= 3 or p in labels]
        self.count = max(1, len(self.rules))
        self.idf = {w: math.log(1 + self.count / n) for w, n in df.items()}
        self.rare = math.log(1 + self.count)

    def _weight(self, bag):
        return sum(self.idf.get(w, self.rare) for w in bag)

    def match(self, text, review=None, top=3):
        """-> the nearest rules, best first: [{"rule", "score", "shared", "keywords"}]"""
        sequence = words(text)
        bag, flat = set(sequence), " " + " ".join(sequence) + " "
        if not bag:
            return []
        scored = []
        for rule in self.rules:
            rule_bag = self.bags[rule["id"]]
            shared = bag & rule_bag
            hits = [p for p in self.phrases[rule["id"]] if f" {p} " in flat]
            if not shared and not hits:
                continue
            overlap = self._weight(shared)
            cosine = overlap / math.sqrt(self._weight(bag) * self._weight(rule_bag))
            covered = overlap / self._weight(rule_bag)
            # one of the platform's own labels in the finding is enough on its own to reach MATCH_AT
            score = min(1.0, max(cosine, 0.8 * covered) + (0.45 + 0.1 * (len(hits) - 1) if hits else 0.0))
            if review in REVIEW_STAGES and rule["stage"] not in REVIEW_STAGES[review]:
                score *= OFF_STAGE
            scored.append({"rule": rule["id"], "score": round(score, 3),
                           "shared": sorted(shared, key=lambda w: -self.idf.get(w, 0))[:8], "keywords": hits})
        scored.sort(key=lambda s: (-s["score"], s["rule"]))
        return scored[:top]


def is_match(candidates):
    return bool(candidates) and candidates[0]["score"] >= MATCH_AT


# ------------------------------------------------------------------------------- recording reports

def _recount(rule):
    dates = sorted(e["date"] for e in rule["examples"] if e.get("date"))
    rule["hits"] = len({e["sha256"] for e in rule["examples"]})
    rule["first_seen"], rule["last_seen"] = (dates[0], dates[-1]) if dates else (None, None)


def forget(register, sha256):
    """Remove one report's evidence from every rule (before re-reading that report)."""
    for rule in register["rules"]:
        kept = [e for e in rule["examples"] if e.get("sha256") != sha256]
        if len(kept) != len(rule["examples"]):
            rule["examples"] = kept
            _recount(rule)


def record(register, rule_id, report, sha256, date, excerpt):
    """Add one report's finding to a rule. A report counts once per rule however often it is filed."""
    rule = next((r for r in register["rules"] if r["id"] == rule_id), None)
    if rule is None:
        raise KeyError(rule_id)
    rule["examples"].append({"report": report, "sha256": sha256, "date": date, "excerpt": excerpt[:400]})
    _recount(rule)
    return rule


def stats(register):
    rules = register["rules"]
    return {"rules": len(rules),
            "by_stage": dict(Counter(r["stage"] for r in rules)),
            "by_severity": dict(Counter(r["severity"] for r in rules)),
            "by_program_checkable": dict(Counter(r["program_checkable"] for r in rules)),
            "mechanised": sum(1 for r in rules if r["mechanised"]),
            "seen_in_reports": sum(1 for r in rules if r["hits"]),
            "conflicts": len(register.get("conflicts", []))}


def main(argv):
    if not argv or argv[0] not in ("validate", "stats", "show", "match"):
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    register = load()
    if argv[0] == "validate":
        import backtest
        problems = validate(register, known_checks=set(backtest.catalog()))
        for problem in problems:
            print("PROBLEM " + problem)
        print(f"{len(register['rules'])} rules, {len(register.get('conflicts', []))} conflicts, "
              f"{len(problems)} problems")
        return 1 if problems else 0
    if argv[0] == "stats":
        print(json.dumps(stats(register), indent=1))
        return 0
    if argv[0] == "show":
        rule = next((r for r in register["rules"] if len(argv) > 1 and r["id"] == argv[1]), None)
        print(json.dumps(rule, indent=1, ensure_ascii=False) if rule else f"no rule named {argv[1:]}")
        return 0 if rule else 1
    review = argv[argv.index("--review") + 1] if "--review" in argv and argv.index("--review") + 1 < len(argv) else None
    text = " ".join(a for a in argv[1:] if a not in ("--review", review))
    found = Matcher(register).match(text, review, top=5)
    for item in found:
        mark = "MATCH " if item["score"] >= MATCH_AT else "near  "
        print(f"{mark}{item['score']:.2f}  {item['rule']}  shared: {', '.join(item['shared'])}"
              + (f"  keywords: {', '.join(item['keywords'])}" if item["keywords"] else ""))
    if not found:
        print("nothing in the register shares a word with that text")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
