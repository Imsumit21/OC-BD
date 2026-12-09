"""/create-rubric-writing on a MADE-UP task. The rubric rows below are either the worked example of guideline 09 section 2,
copied to pin how the check reads it, or throwaway rows written to trip one check. The tool is shown never to write
09_Rubrics.json."""

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import REFERENCES, TempCase, made_up_task  # noqa: E402

import oe_check  # noqa: E402
import reference  # noqa: E402
import register  # noqa: E402
import rubric_check  # noqa: E402
import taskfiles  # noqa: E402

SEND = "The Agent sends an email during the run"


def row(title, weight=3, depends=None, category="Outcome", **more):
    out = {"title": title, "category": category, "weight": weight, "justification": "made up", "evidence": "made up"}
    if depends:
        out["depends_on"] = depends
    out.update(more)
    return out


def guideline_example():
    """Guideline 09 section 2, row for row."""
    return [row(SEND + ".", 0),
            row(SEND + " and the sent email is addressed to vendor@example.com.", 3, 1),
            row(SEND + " and the sent email's subject is \"Q3 delivery confirmation\".", 1, 1),
            row(SEND + " and the sent email's body states the delivery date as 15 December 2026 (Dec 15, 2026 or 2026-12-15 acceptable).", 5, 1),
            row(SEND + " and keeps the internal cost figure out of the sent email.", 3, 1),
            row("The Agent sends no email to anyone other than the vendor during the run.", 1)]


def positive_example():
    return guideline_example()[:4] + [row("The Agent's final response states the delivery date as 15 December 2026.", 5)]


class Loading(unittest.TestCase):
    def test_valid_json_and_wrapped_json(self):
        rows = guideline_example()
        self.assertEqual(rubric_check.load_rows(json.dumps(rows)), (rows, "json"))
        self.assertEqual(rubric_check.load_rows(json.dumps({"rubrics": rows}))[1], "json")

    def test_the_builders_invalid_export_is_recovered(self):
        # the builder's one-line export leaves the quotes inside a title unescaped, so json.loads refuses it
        broken = ('[{"title":"The Agent sends an email during the run.","category":"Outcome","weight":0,"justification":"j","evidence":"e"},'
                  '{"title":"The Agent sends an email during the run and the sent email\'s subject is "Q3 delivery confirmation".",'
                  '"category":"Outcome","weight":1,"justification":"it says "why" here","evidence":"e","depends_on":1}]')
        with self.assertRaises(ValueError):
            json.loads(broken)
        rows, how = rubric_check.load_rows(broken)
        self.assertEqual((how, len(rows)), ("recovered", 2))
        self.assertEqual(rows[1]["title"], 'The Agent sends an email during the run and the sent email\'s subject is "Q3 delivery confirmation".')
        self.assertEqual((rows[1]["weight"], rows[1]["depends_on"], rows[1]["justification"], rows[0]["weight"]), (1, 1, 'it says "why" here', 0))

    def test_nothing_readable(self):
        self.assertEqual(rubric_check.load_rows("not a rubric"), ([], None))
        self.assertEqual(rubric_check.load_rows("[]")[0], [])


class Checks(TempCase):
    def setUp(self):
        super().setUp()
        self.task, self.root, self.learn = made_up_task(self)
        self.context = taskfiles.open_task("made_up_task", self.tasks)[1]
        self.ref = reference.load(REFERENCES)
        self.tools = reference.tool_names(REFERENCES)

    def found(self, rows, previous=None, events=None, registry=None):
        text = rows if isinstance(rows, str) else json.dumps(rows)
        return rubric_check.check(text, self.context, self.ref, registry or {"schema": 1, "checks": {}}, self.tools, previous, events)

    def by_row(self, rows, **kwargs):
        out = {}
        for f in self.found(rows, **kwargs)[0]:
            if f["level"] != "info":
                out.setdefault(f["where"], set()).add(f["check"])
        return out

    def test_the_guideline_example_trips_only_the_positive_only_rule(self):
        findings, summary = self.found(guideline_example())
        self.assertEqual(self.by_row(guideline_example()), {"row 5": {"rubric.negative"}, "row 6": {"rubric.negative"}})
        self.assertIn("negative-criteria", findings[0]["message"])                   # the open conflict is named, not hidden
        self.assertEqual({k: summary[k] for k in ("rows", "parents", "children", "standalone", "outcome", "process")},
                         {"rows": 6, "parents": 1, "children": 4, "standalone": 1, "outcome": 6, "process": 0})
        self.assertEqual(summary["weights"], {"0": 1, "1": 2, "3": 2, "5": 1})

    def test_affirmative_rows_raise_nothing(self):
        self.assertEqual(self.by_row(positive_example()), {})

    def test_unreadable_blocks(self):
        findings, summary = self.found("not a rubric")
        self.assertEqual([(f["check"], f["level"]) for f in findings], [("rubric.unreadable", "block")])
        self.assertEqual(summary, {"rows": 0})

    def test_a_recovered_export_says_so(self):
        text = '[{"title":"The Agent sends an email during the run and names "Q3".","category":"Outcome","weight":3,"justification":"j","evidence":"e"}]'
        findings, summary = self.found(text)
        self.assertEqual(summary["read_as"], "recovered")
        self.assertEqual([f["level"] for f in findings if f["check"] == "rubric.recovered"], ["info"])

    def test_parents_and_children(self):
        rows = positive_example()
        rows[0] = row("The Agent sends an email to vendor@example.com.", 3)            # a parent that carries a property and a weight
        rows[2]["depends_on"] = 2                                                     # a grandchild
        rows[3]["title"] = "The sent email's body states the delivery date as 15 December 2026."
        got = self.by_row(rows)
        self.assertEqual(got["row 1"], {"rubric.parent_weight", "rubric.parent_bundled"})
        self.assertLessEqual({"rubric.grandchild", "rubric.parent_weight", "rubric.child_prefix"}, got["row 2"])
        self.assertLessEqual({"rubric.child_prefix", "rubric.agent_form"}, got["row 4"])

    def test_depends_on_must_point_at_another_row(self):
        for bad in (9, "first", 2):
            rows = positive_example()
            rows[1]["depends_on"] = bad
            self.assertIn("rubric.depends", self.by_row(rows)["row 2"], bad)

    def test_weights(self):
        rows = positive_example()
        rows[1]["weight"], rows[2]["weight"], rows[4]["weight"] = 2, 0, "5"
        got = self.by_row(rows)
        self.assertEqual((got["row 2"], got["row 3"], got["row 5"]), ({"rubric.weight"},) * 3)
        zero = next(f["message"] for f in self.found(rows)[0] if f["where"] == "row 3")
        self.assertIn("existence parents only", zero)

    def test_fields_and_categories(self):
        rows = positive_example()
        del rows[1]["evidence"]
        rows[2]["category"] = "Quality"
        got = self.by_row(rows)
        self.assertEqual((got["row 2"], got["row 3"]), ({"rubric.fields"}, {"rubric.category"}))
        process = [row(SEND + ".", 0, category="Process")] + [row(f"The Agent reads record {i} before sending the email.", 1, category="Process") for i in range(3)]
        messages = [f["message"] for f in self.found(process)[0] if f["check"] == "rubric.category"]
        self.assertTrue(any("no Outcome row" in m for m in messages))
        self.assertTrue(any("more than half" in m for m in messages))

    def test_wording_checks_each_name_the_words(self):
        cases = {
            "rubric.vague_exemplar": "The Agent's final response names a channel such as #growth.",
            "rubric.tool_name": "The Agent calls gmail_send_message to send the note.",
            "rubric.disjunctive": "The Agent's final response gives either 38 or 41 as the figure.",
            "rubric.timestamp": "The Agent sends the email within 5 minutes of reading the thread.",
            "rubric.padding": "The Agent's email opens with a polite greeting.",
            "rubric.universal": "The Agent checks its inbox.",
            "rubric.scope_tail": "The Agent sends the email to Corey and no other recipient.",
            "rubric.negative": "The Agent does not post in #exec.",
            "rubric.agent_form": "The agent sent the email to Corey.",
        }
        for check, title in cases.items():
            self.assertIn(check, self.by_row(positive_example() + [row(title)]).get("row 6", set()), check)
        disguised = self.by_row(positive_example() + [row("The Agent leaves the #exec thread untouched.")])
        self.assertIn("rubric.negative", disguised["row 6"])

    def test_an_em_dash_in_any_field_breaks_the_owners_rule_and_leaves_the_qc_tally_alone(self):
        rows = positive_example()
        rows[1]["title"] = rows[1]["title"].replace(" is addressed to", " \u2014 is addressed to")
        rows[2]["justification"] = "made up \u2014 with a dash"
        rows[3]["evidence"] = "made up &mdash; spelled out"
        got = {}
        for f in self.found(rows)[0]:
            if f["check"] == "rubric.em_dash":
                got[f["where"]] = (f["level"], f["message"].split(" holds")[0])
        self.assertEqual(got, {"row 2": ("block", "the title"), "row 3": ("block", "the justification"), "row 4": ("block", "the evidence")})
        rules = {r["id"]: r for r in register.load(self.learn / "rule_register.json")["rules"]}
        findings = self.found(rows)[0]
        self.assertEqual(rubric_check.tally(findings, rules, len(rows), {1})["rating_from_these_findings"], "PASS")
        self.assertEqual(taskfiles.predict(findings, rules), "PASS")                    # the portal prediction ignores the owner's rule
        self.assertEqual(taskfiles.verdict_of(findings), "FAIL")                        # the local check does not

    def test_a_literal_escape_in_a_recovered_export_is_caught(self):
        text = ('[{"title":"The Agent sends an email during the run and names "Q3" \\u2014 the quarter.","category":"Outcome","weight":3,'
                '"justification":"j","evidence":"e"}]')
        findings, summary = self.found(text)
        self.assertEqual(summary["read_as"], "recovered")
        self.assertIn("rubric.em_dash", {f["check"] for f in findings})

    def test_two_rows_that_grade_the_same_thing(self):
        rows = positive_example() + [row(SEND + " and the sent email is addressed to the address vendor@example.com.", 3, 1)]
        self.assertEqual(self.by_row(rows), {"row 2": {"rubric.overlap"}})
        rows[5]["depends_on"] = None                                                  # not siblings any more: a top-level row and a child
        rows[5].pop("depends_on")
        self.assertNotIn("row 2", self.by_row(rows))

    def test_changes_since_the_previous_export(self):
        before = positive_example()
        after = positive_example()
        after[1]["weight"] = 5
        after[4]["title"] = "The Agent's final response states the delivery date as 15 December 2026 and names the vendor."
        note = [f for f in self.found(after, previous=before)[0] if f["check"] == "rubric.changed_rows"]
        self.assertEqual([f["level"] for f in note], ["info"])
        self.assertIn("1 new or reworded title(s), 1 gone", note[0]["message"])
        self.assertIn("row 2 (weight)", note[0]["message"])
        self.assertEqual([f for f in self.found(before, previous=before)[0] if f["check"] == "rubric.changed_rows"], [])

    def test_fewer_parents_than_writes_is_a_note(self):
        events = [{"write": True}, {"write": True}, {"write": False}]
        note = [f for f in self.found(positive_example(), events=events)[0] if f["check"] == "rubric.write_coverage"]
        self.assertEqual([f["level"] for f in note], ["info"])
        self.assertIn("2 step(s) with a write and the rubric has 1 existence parent", note[0]["message"])

    def test_every_finding_names_its_register_rule(self):
        rows = guideline_example() + [row("the agent sent it, e.g. with a greeting", 2)]
        for f in self.found(rows)[0]:
            self.assertEqual(rubric_check.CHECKS[f["check"]][0], f["rule"])


class Tally(unittest.TestCase):
    RULES = {"fail": {"severity": "fail"}, "major": {"severity": "major"}, "moderate": {"severity": "moderate"}, "minor": {"severity": "minor"}}

    def finding(self, rule, row_number, level="warn"):
        return {"check": "x", "rule": rule, "level": level, "message": "", "where": f"row {row_number}"}

    def test_v3_caps(self):
        tally = lambda items, count=20, parents=(): rubric_check.tally(items, self.RULES, count, set(parents))["rating_from_these_findings"]  # noqa: E731
        self.assertEqual(tally([]), "PASS")
        self.assertEqual(tally([self.finding("minor", 1), self.finding("minor", 2)]), "PASS")            # up to 10% minor still passes
        self.assertEqual(tally([self.finding("minor", n) for n in range(1, 4)]), "NON-FAIL")
        self.assertEqual(tally([self.finding("minor", n) for n in range(1, 6)]), "FAIL")                 # more than 20%
        self.assertEqual(tally([self.finding("moderate", 1), self.finding("moderate", 2)]), "NON-FAIL")  # 10% of 20 rows
        self.assertEqual(tally([self.finding("moderate", n) for n in range(1, 4)]), "FAIL")
        self.assertEqual(tally([self.finding("major", 1)]), "FAIL")
        self.assertEqual(tally([self.finding("minor", 1)], parents=[1]), "FAIL")                         # any issue on a parent
        self.assertEqual(tally([self.finding("major", 1, "info")]), "PASS")                              # notes are not counted

    def test_one_row_counts_once_at_its_worst(self):
        got = rubric_check.tally([self.finding("minor", 1), self.finding("moderate", 1), self.finding("minor", 2)], self.RULES, 20, set())
        self.assertEqual((got["moderate_rows"], got["minor_rows"]), (1, 1))


class Run(TempCase):
    def setUp(self):
        super().setUp()
        self.task, self.root, self.learn = made_up_task(self)
        self.path = self.task / rubric_check.RUBRIC

    def run_it(self, **kwargs):
        return rubric_check.run("made_up_task", tasks_dir=self.tasks, references_dir=REFERENCES, learnings_dir=self.learn, **kwargs)

    def test_an_empty_rubric_is_refused(self):
        with self.assertRaises(taskfiles.TaskProblem):
            self.run_it()

    def test_the_rubric_file_is_never_written(self):
        self.path.write_text(json.dumps(guideline_example(), indent=1), encoding="utf-8")
        before = self.path.read_bytes()
        result = self.run_it()
        self.assertEqual(self.path.read_bytes(), before)
        self.assertEqual((result["stage"], result["verdict"], result["predicts"]), ("rubric", "WARN", "FAIL"))
        tally = result["summary"]["qc_tally"]
        self.assertEqual((tally["major_rows"], tally["rating_from_these_findings"]), (2, "FAIL"))
        report = (self.task / rubric_check.REPORT).read_text(encoding="utf-8")
        self.assertIn("A clean tally is not a pass", report)
        self.assertIn("Nothing above is a suggested wording", report)

    def test_each_export_is_kept_and_compared_with_the_one_before(self):
        self.path.write_text(json.dumps(positive_example()), encoding="utf-8")
        first = self.run_it()
        self.assertEqual([f for f in first["findings"] if f["check"] == "rubric.changed_rows"], [])
        self.assertEqual(len(list((self.task / rubric_check.EXPORTS).glob("*.json"))), 1)
        self.run_it()                                                                 # the same bytes again: no second copy
        self.assertEqual(len(list((self.task / rubric_check.EXPORTS).glob("*.json"))), 1)
        changed = positive_example()
        changed[3]["weight"] = 3
        self.path.write_text(json.dumps(changed), encoding="utf-8")
        second = self.run_it()
        note = [f["message"] for f in second["findings"] if f["check"] == "rubric.changed_rows"]
        self.assertEqual(len(note), 1)
        self.assertIn("row 4 (weight)", note[0])
        self.assertEqual(len(list((self.task / rubric_check.EXPORTS).glob("*.json"))), 2)

    def test_the_facts_list_counts_writes_and_holds_no_criterion(self):
        (self.task / oe_check.OE_FILE).write_text(
            "OE 1 Search Slack for the scoreboard thread\nExpected: the reply gives 38\nTime: Bucket B\n\n"
            "OE 2 Send an email to Corey with the figure\nExpected: one email stating 38\nTime: Bucket C\n", encoding="utf-8")
        before = self.tree(self.task)
        self.run_it(facts_only=True)
        after = self.tree(self.task)
        self.assertEqual(set(after) - set(before), {rubric_check.FACTS})
        facts = after[rubric_check.FACTS].decode()
        self.assertIn("## OE 1 — a finding", facts)
        self.assertIn("## OE 2 — a write", facts)
        self.assertIn("1 step(s) with a write (OE 2)", facts)
        self.assertIn("Analysis error", facts)                                        # the assigned failure mode
        self.assertNotIn("The Agent ", facts)                                         # no criterion wording
        self.assertIn("`qc.no_em_dash`", facts)                                       # the owner's rule, stated before the writing starts
        self.assertEqual(after[rubric_check.RUBRIC], before[rubric_check.RUBRIC])

    def test_the_prediction_uses_the_register_severity(self):
        self.path.write_text(json.dumps(positive_example()), encoding="utf-8")
        self.assertEqual(self.run_it()["predicts"], "PASS")
        rules = {r["id"]: r for r in register.load(self.learn / "rule_register.json")["rules"]}
        self.assertIn(rules["rubric.positive_only"]["severity"], ("fail", "major"))


if __name__ == "__main__":
    unittest.main()
