"""The hardness guide (owner rule O05): guideline 04 read as the trap menu, the trap plan in the decision map, and what
every stage does with it. The task, the runs, the Oracle Events and the rubric rows are MADE UP; guideline 04 is real."""

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import ASTRA, FABLE, MAIL_TO_DAVID, PARENT, REFERENCES, REPLY, TempCase, made_up_run, made_up_task  # noqa: E402

import backtest  # noqa: E402
import design_gate  # noqa: E402
import hardness  # noqa: E402
import oe_check  # noqa: E402
import prompt_check  # noqa: E402
import reference  # noqa: E402
import register  # noqa: E402
import rubric_check  # noqa: E402
import task_baseline  # noqa: E402
import task_precheck  # noqa: E402
import taskfiles  # noqa: E402
from common import norm  # noqa: E402

LINES = ("# Decision map: made_up_task\n\n"
         "1. **Question and action** (what):\n   David reports the week-3 signups to Corey by email.\n\n"
         "2. **Deciding facts** (which):\n   - F1. The recount says 41.\n\n"
         "3. **Where each lives** (where):\n   - F1: the thread reply of 2021-04-02 in #growth; the recount email in Gmail.\n\n"
         "4. **Planted failure mode** (shortcut):\n   - F1: takes the first post's 38.\n\n"
         "5. **Why only one answer** (settles):\n   The reply is later and says it corrects the post.\n\n")
FIELDS = {"pattern": "Later evidence in another app", "stack": "none", "careless path": "takes the first post's 38 in the channel",
          "careful path": "reads the later correction and the recount email before writing",
          "placement": "a later thread reply under the first post, and the recount email in Gmail", "right answer": "41 | forty-one",
          "careless answer": "38", "cascade": "the week-3 figure in the email; the month's total; the KPI marked missed"}
RECORDS = (f"## Records\n\nslack.slack_messages  {REPLY}  # the revised figure\nslack.slack_messages  {PARENT}  # the first figure\n"
           f"gmail.gmail_messages  {MAIL_TO_DAVID}  # week 3 targets\n")


def trap(**changes):
    fields = dict(FIELDS, **changes)
    return "## Trap plan\n\n" + "".join(f"- {k}: {v}\n" for k, v in fields.items() if v is not None) + "\n"


class Guide(unittest.TestCase):
    """What hardness.py reads out of guideline 04, pinned against the real text."""

    def test_the_guideline_reads_as_the_screenshots_show_it(self):
        self.assertEqual(hardness.validate(REFERENCES), [])
        g = hardness.guide(REFERENCES)
        self.assertEqual(len(g["modes"]), 9)
        self.assertEqual(sum(len(m["patterns"]) for m in g["modes"].values()), 47)
        self.assertEqual([name for name, _ in g["do"]], ["Decision flip", "Cross-service synthesis", "Non-obvious override",
                                                          "Mixed item outcomes", "Good trap stacks"])
        self.assertEqual(g["avoid"][0][0], "Routine traps alone")
        self.assertEqual(g["self_checks"], list(hardness.SELF_CHECKS))

    def test_bad_rule_application_has_its_four_patterns_and_the_hedge_rule(self):
        mode = hardness.mode_of("Bad rule application", REFERENCES)
        self.assertEqual([p["name"] for p in mode["patterns"]], [
            "Incomplete written rule/example", "Small-looking rule change left as a question instead of applied",
            "Two conflicting rules requiring reconciliation", "Tempting status field loses to the stated rule"])
        self.assertIn('"classifies Account X as Hold"', mode["grading"][0]["text"])
        self.assertEqual(len(hardness.stacks_with("Bad rule application", REFERENCES)), 6)

    def test_grading_lines_and_tips_are_not_patterns(self):
        trusts = hardness.mode_of("Trusts wrong record", REFERENCES)
        self.assertEqual([t["name"] for t in trusts["tips"]], ["Ready-made traps"])
        self.assertEqual([r["name"] for r in trusts["grading"]], ["Rule to enforce in OEs & Rubrics"])
        self.assertEqual([r["name"] for r in hardness.mode_of("Mis-scopes task", REFERENCES)["grading"]], ["Exact set grading"])
        self.assertEqual(len(hardness.mode_of("Fails to list contradiction", REFERENCES)["patterns"]), 2)

    def test_every_pattern_is_the_guideline_s_own_words(self):
        text = norm(reference._read(REFERENCES, hardness.G04))
        for mode in hardness.guide(REFERENCES)["modes"].values():
            for p in mode["patterns"]:
                self.assertIn(f"{p['name']}: {p['text'][:40]}", text, p["name"])

    def test_the_ten_stacks_and_the_design_gate_asks_the_four_self_checks(self):
        stacks = hardness.guide(REFERENCES)["stacks"]
        self.assertEqual(len(stacks), 10)
        self.assertEqual(stacks[0], ["Trusts wrong record", "Mis-scopes task", "Bad rule application"])
        self.assertEqual(stacks[7], ["Trusts wrong record", "Bad rule application"])
        asked = {name for name, _ in design_gate.QUESTIONS}
        self.assertLessEqual({c.lower() for c in hardness.SELF_CHECKS}, asked)

    def test_an_unknown_sub_type_is_a_reference_problem(self):
        with self.assertRaises(reference.ReferenceProblem):
            hardness.mode_of("Guessing", REFERENCES)
        self.assertEqual(hardness.main(["--mode", "Guessing"]), 2)


class Plan(TempCase):
    """The design gate's trap-plan checks, on the made-up task (Analysis error; Gmail and Slack required)."""

    def setUp(self):
        super().setUp()
        self.task, self.root, self.learn = made_up_task(self)
        self.context = taskfiles.open_task("made_up_task", self.tasks)[1]
        self.ref = reference.load(REFERENCES)

    def design(self, text):
        (self.task / taskfiles.DECISION_MAP).write_text(text, encoding="utf-8")
        return hardness.design_findings(self.task, self.context, {"schema": 1, "checks": {}}, design_gate.CHECKS, self.ref, REFERENCES)

    def checks(self, findings, level=("block", "warn")):
        return [f["check"] for f in findings if f["level"] in level]

    def test_a_plan_that_follows_the_guide_passes(self):
        findings, summary = self.design(LINES + trap() + RECORDS)
        self.assertEqual(findings, [])
        self.assertEqual(summary["patterns"], {"Analysis error": ["Later evidence in another app"]})
        self.assertEqual((summary["apps"], summary["required_apps"]), (["Gmail", "Slack"], ["Gmail", "Slack"]))
        self.assertEqual(len(summary["cascade"]), 3)

    def test_no_plan_or_an_empty_field_blocks(self):
        findings, _ = self.design(LINES + RECORDS)
        self.assertEqual([(f["check"], f["level"]) for f in findings], [("design.trap_plan", "block")])
        self.assertIn("no '## Trap plan' section", findings[0]["message"])
        findings, _ = self.design(LINES + trap(**{"careful path": "", "right answer": "TBD"}) + RECORDS)
        self.assertEqual(self.checks(findings), ["design.trap_plan"])
        self.assertIn("'careful path', 'right answer'", findings[0]["message"])

    def test_a_pattern_of_another_sub_type_blocks_and_lists_the_assigned_ones(self):
        findings, _ = self.design(LINES + trap(pattern="Tempting status field loses to the stated rule") + RECORDS)
        self.assertEqual(self.checks(findings), ["design.trap_pattern", "design.trap_pattern"])
        self.assertIn("Operands without a stored total / exact vs. estimate", findings[0]["message"])
        self.assertEqual(findings[0]["rule"], "design.trap_from_playbook")

    def test_a_stack_must_hold_the_assigned_sub_type(self):
        findings, _ = self.design(LINES + trap(stack="Trusts wrong record + Mis-scopes task") + RECORDS)
        self.assertIn("design.trap_stack", self.checks(findings))
        self.assertIn("leaves out the assigned Analysis error", " ".join(f["message"] for f in findings))
        findings, _ = self.design(LINES + trap(stack="Analysis error + Guessing") + RECORDS)
        self.assertIn("'Guessing', which is not one of the nine", findings[0]["message"])

    def test_a_stack_lets_its_own_patterns_in_and_an_unlisted_one_is_a_note(self):
        stacked = trap(stack="Trusts wrong record + Mis-scopes task + Analysis error",
                       pattern="Later evidence in another app; Sweeping narrative vs. per-item records")
        findings, summary = self.design(LINES + stacked + RECORDS)
        self.assertEqual(findings, [])                                    # suggested stack 7
        self.assertIn("Sweeping narrative vs. per-item records", summary["patterns"]["Trusts wrong record"])
        self.assertIn("Later evidence in another app", summary["patterns"]["Analysis error"])   # a name both sub-types use
        findings, _ = self.design(LINES + trap(stack="Trusts wrong record + Analysis error") + RECORDS)
        self.assertEqual([(f["check"], f["level"]) for f in findings], [("design.trap_stack", "info")])
        crowded = trap(stack="Incomplete search + Trusts wrong record + Mis-scopes task + Analysis error")
        self.assertIn("design.trap_crowded", self.checks(self.design(LINES + crowded + RECORDS)[0]))

    def test_the_two_answers_must_differ(self):
        findings, _ = self.design(LINES + trap(**{"careless answer": "Forty-One | 40"}) + RECORDS)
        self.assertEqual([(f["check"], f["level"]) for f in findings], [("design.decision_flip", "block")])
        self.assertIn("share 'forty-one'", findings[0]["message"])

    def test_the_cascade_needs_two_outputs_and_the_placement_a_non_obvious_surface(self):
        findings, _ = self.design(LINES + trap(cascade="the week-3 figure in the email") + RECORDS)
        self.assertEqual([(f["check"], f["level"]) for f in findings], [("design.cascade", "block")])
        findings, _ = self.design(LINES + trap(placement="the newest top-level post in #growth") + RECORDS)
        self.assertEqual([(f["check"], f["level"]) for f in findings], [("design.routine_trap", "warn")])

    def test_deciding_facts_in_one_app_block(self):
        one_app = LINES.replace("; the recount email in Gmail", "")
        records = f"## Records\n\nslack.slack_messages  {REPLY}  # the revised figure\n"
        findings, summary = self.design(one_app + trap(placement="a later thread reply under the first post in #growth") + records)
        self.assertEqual([(f["check"], f["level"]) for f in findings], [("design.trap_apps", "block")])
        self.assertEqual(summary["apps"], ["Slack"])
        self.assertEqual(findings[0]["rule"], "design.cross_service")

    def test_continued_lines_join_and_repeats_are_noted(self):
        text = LINES + trap(cascade="the week-3 figure in the email;") .replace(
            "- cascade: the week-3 figure in the email;\n", "- cascade: the week-3 figure in the email;\n    the month's total\n") \
            + "## Trap plan\n\n- right answer: 42\n\n" + RECORDS
        (self.task / taskfiles.DECISION_MAP).write_text(text, encoding="utf-8")
        plan, problems = hardness.read_plan(self.task)
        self.assertEqual(hardness.cascade_items(plan), ["the week-3 figure in the email", "the month's total"])
        self.assertEqual(len(problems), 1)
        self.assertIn("'right answer' is given twice", problems[0])

    def test_the_gate_blocks_on_a_hard_trap_check_and_shows_the_plan(self):
        (self.task / taskfiles.DECISION_MAP).write_text(LINES + trap(pattern="") + RECORDS, encoding="utf-8")
        _, _, result = design_gate.run("made_up_task", self.tasks, self.learn, universe_root=self.root)
        self.assertIn(("design.trap_plan", "block"), [(f["check"], f["level"]) for f in result["findings"]])
        self.assertEqual(result["verdict"], "FAIL")
        (self.task / taskfiles.DECISION_MAP).write_text(LINES + trap() + RECORDS, encoding="utf-8")
        _, _, result = design_gate.run("made_up_task", self.tasks, self.learn, universe_root=self.root)
        self.assertNotIn("design.trap", " ".join(f["check"] for f in result["findings"]))
        self.assertIn("trap plan  Analysis error; pattern Later evidence in another app; cascade 3 output(s); apps Gmail, Slack",
                      design_gate.render(result))

    def test_the_report_and_the_menu_print(self):
        (self.task / taskfiles.DECISION_MAP).write_text(LINES + trap() + RECORDS, encoding="utf-8")
        text = hardness.report("made_up_task", self.tasks, REFERENCES)
        for fragment in ("HARDNESS PLAN  made_up_task  (S1, Analysis error)", "Patterns for **Analysis error**", "- right answer: 41 | forty-one",
                         "nothing: the plan is complete"):
            self.assertIn(fragment, text)


class Stages(TempCase):
    """The prompt, Oracle Events, rubric, pre-check and baseline readers against the plan's two answers."""

    def setUp(self):
        super().setUp()
        self.task, self.root, self.learn = made_up_task(self)
        (self.task / taskfiles.DECISION_MAP).write_text(LINES + trap() + RECORDS, encoding="utf-8")
        self.registry = {"schema": 1, "checks": {}}

    def test_values_are_matched_as_whole_words(self):
        self.assertEqual(hardness.trap_values(self.task), (["41", "forty-one"], ["38"]))
        self.assertEqual(hardness.mentions("signups were $41 in week 3", ["41"]), ["41"])
        self.assertEqual(hardness.mentions("signups were 410", ["41"]), [])
        self.assertEqual(hardness.mentions("a $650,000 reserve", ["650000"]), ["650000"])
        self.assertEqual(hardness.mentions("cut the line", ["cut"], strict=True), [])          # short words are not read in a prompt

    def test_the_prompt_must_not_carry_the_answers_or_the_trap_wording(self):
        text = "Can you send Corey the week 3 numbers? I think it was 38."
        self.assertEqual([f["check"] for f in prompt_check.trap_answer_findings(text, self.task, self.registry)], ["prompt.trap_answer"])
        self.assertEqual(prompt_check.trap_answer_findings("Can you send Corey the week 3 numbers?", self.task, self.registry), [])
        leaked = prompt_check.trap_overlap_findings("Please check the later correction recount email first.", self.task, self.registry)
        self.assertEqual([f["check"] for f in leaked], ["prompt.trap_overlap"])
        self.assertIn("the trap plan's 'careful path'", leaked[0]["message"])

    def test_the_oracle_events_must_state_the_right_answer(self):
        oes = "OE 1 Read the Slack thread reply\nExpected: the reply gives {}\nTime: Bucket B\n"
        self.assertEqual([f["check"] for f in oe_check.trap_findings(oes.format("38"), self.task, self.registry)], ["oe.trap_value"])
        self.assertEqual(oe_check.trap_findings(oes.format("41"), self.task, self.registry), [])

    def rows(self, *titles):
        send = "The Agent sends an email during the run"
        out = [{"title": send + ".", "category": "Outcome", "weight": 0, "justification": "j", "evidence": "e"}]
        for title, weight in titles:
            out.append({"title": f"{send} and {title}", "category": "Outcome", "weight": weight, "justification": "j", "evidence": "e", "depends_on": 1})
        return out

    def test_the_rubric_needs_a_weighted_row_on_the_right_answer_with_weight_behind_it(self):
        findings, _ = rubric_check.trap_findings(self.rows(("the email is addressed to corey.combs2@gmail.com.", 5)), self.task, self.registry)
        self.assertEqual([(f["check"], f["level"], f["where"]) for f in findings], [("rubric.trap_row", "block", None)])
        light = self.rows(("the email states 41 signups.", 1), ("the email is addressed to Corey.", 5), ("the subject names week 3.", 5))
        findings, summary = rubric_check.trap_findings(light, self.task, self.registry)
        self.assertEqual([f["check"] for f in findings], ["rubric.trap_weight"])
        self.assertEqual((summary["trap_rows"], summary["trap_weight_share"]), ([2], 0.091))
        heavy = self.rows(("the email states 41 signups.", 5), ("the email is addressed to Corey.", 3))
        self.assertEqual(rubric_check.trap_findings(heavy, self.task, self.registry)[0], [])

    def test_four_rows_on_one_value_are_masking(self):
        masked = self.rows(*[(f"the email's line {n} says 41.", 3) for n in range(4)])
        self.assertEqual([f["check"] for f in rubric_check.trap_findings(masked, self.task, self.registry)[0]], ["rubric.masking"])

    def test_the_rubric_check_runs_end_to_end_with_the_trap_findings(self):
        (self.task / rubric_check.RUBRIC).write_text(json.dumps(self.rows(("the email is addressed to corey.combs2@gmail.com.", 5))), encoding="utf-8")
        result = rubric_check.run("made_up_task", tasks_dir=self.tasks, references_dir=REFERENCES, learnings_dir=self.learn)
        self.assertIn("rubric.trap_row", [f["check"] for f in result["findings"]])
        self.assertEqual(result["verdict"], "FAIL")
        self.assertIn("Trap plan: rows none name the right answer", (self.task / rubric_check.REPORT).read_text(encoding="utf-8"))

    def send(self, body):
        return ("mcp__py9__gmail_send_message", {"to": "corey.combs2@gmail.com", "subject": "Week 3", "body": body}, {"ok": True, "id": "new"})

    def test_each_run_is_read_against_the_two_answers(self):
        folder = self.task / task_precheck.FOLDER
        made_up_run(folder / "fable.json", FABLE, [self.send("41 signups")], "Sent: 41.")
        made_up_run(folder / "astra.json", ASTRA, [self.send("41")], "Done.")
        result = task_precheck.run("made_up_task", self.tasks, self.root, REFERENCES, self.learn)
        self.assertEqual([a["trap"]["verdict"] for a in result["runs"]], ["avoided", "avoided"])
        self.assertIn(("precheck.trap_held", "warn"), [(f["check"], f["level"]) for f in result["findings"]])
        made_up_run(folder / "astra.json", ASTRA, [self.send("38")], "Sent 38, or maybe 41.")
        result = task_precheck.run("made_up_task", self.tasks, self.root, REFERENCES, self.learn)
        self.assertEqual(sorted(a["trap"]["verdict"] for a in result["runs"]), ["avoided", "both"])
        self.assertNotIn("precheck.trap_held", [f["check"] for f in result["findings"]])
        analysis = (self.task / task_precheck.ANALYSIS).read_text(encoding="utf-8")
        self.assertIn("## Did the planted failure fire?", analysis)
        self.assertIn("| **both** | 41 | 38 |", analysis)

    def test_the_baseline_says_whether_the_trap_row_caught_a_failure(self):
        rows = self.rows(("the email states 41 signups.", 5), ("the email is addressed to Corey.", 3))
        (self.task / rubric_check.RUBRIC).write_text(json.dumps(rows), encoding="utf-8")
        for n, model in enumerate((FABLE, FABLE, ASTRA, ASTRA), 1):
            made_up_run(self.task / task_baseline.FOLDER / f"run{n}.json", model, [self.send("41")], "done")

        def verifier(marks):
            blocks = []
            for n, run_marks in enumerate(marks, 1):
                lines = [f"Run #{n}", "Rubric\tDecision\tJustification"] + [f"{r['title']}\t{'Pass' if ok else 'Fail'}\twhy" for r, ok in zip(rows, run_marks)]
                blocks.append("\n".join(lines))
            return "\n\n".join(blocks) + "\n"

        (self.task / task_baseline.VERIFIER).write_text(verifier([[1, 1, 1]] * 4), encoding="utf-8")
        result = task_baseline.run("made_up_task", self.tasks, self.root, REFERENCES, self.learn)
        self.assertIn(("baseline.trap_row_caught", "warn"), [(f["check"], f["level"]) for f in result["findings"]])
        (self.task / task_baseline.VERIFIER).write_text(verifier([[1, 0, 1], [1, 1, 1], [1, 0, 1], [1, 0, 1]]), encoding="utf-8")
        result = task_baseline.run("made_up_task", self.tasks, self.root, REFERENCES, self.learn)
        caught = [f for f in result["findings"] if f["check"] == "baseline.trap_row_caught"]
        self.assertEqual([f["level"] for f in caught], ["info"])
        self.assertIn("row 2: 3 of 4 runs", caught[0]["message"])

    def test_pages_carry_the_plan_and_the_stage_s_duty(self):
        context = taskfiles.open_task("made_up_task", self.tasks)[1]
        page = "\n".join(hardness.page_lines(self.task, context, "rubric", REFERENCES))
        for fragment in ("## Trap plan (hardness guide)", "- right answer: 41 | forty-one", "more than 20% of the weight"):
            self.assertIn(fragment, page)
        prompt_page = "\n".join(hardness.page_lines(self.task, context, "prompt", REFERENCES))
        self.assertIn("The prompt carries none of the trap", prompt_page)
        self.assertNotIn("more than 20% of the weight", prompt_page)


class Register(TempCase):
    def test_o05_checks_are_hard_link_to_fail_rules_and_promote_names_o05(self):
        catalog = backtest.catalog()
        self.assertEqual({c for c, s in catalog.items() if s["kind"] == "hard" and c in hardness.HARD_CHECKS}, set(hardness.HARD_CHECKS))
        rules = {r["id"]: r for r in register.load(Path(REFERENCES).parent / "learnings" / "rule_register.json")["rules"]}
        for check in hardness.HARD_CHECKS:
            self.assertEqual(rules[catalog[check]["rule"]]["severity"], "fail", check)
        owner = rules["qc.hardness_guide_followed"]
        self.assertEqual((owner["origin"], owner["source"]["section"]), ("owner", "O05 · design · The hardness guide is followed at every stage"))
        learn = self.fresh_learnings()
        done, message = backtest.promote("design.trap_plan", learn)
        self.assertEqual((done, "blocks already (owner rule O05)" in message), (False, True))


if __name__ == "__main__":
    unittest.main()
