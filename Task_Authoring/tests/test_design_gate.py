"""The design gate, on a made-up task: the horizon sketch, the window sweep and the portal pre-check, before any SQL."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import TempCase, made_up_task  # noqa: E402

import design_gate  # noqa: E402
import task_explore  # noqa: E402
import taskfiles  # noqa: E402

LINES = ("# Decision map: made_up_task\n\n"
         "1. **Question and action** (what):\n   David reports the week-3 signups to Corey in #growth.\n\n"
         "2. **Deciding facts** (which):\n   - F1. The recount says 41.\n\n"
         "3. **Where each lives** (where):\n   - F1: the thread reply of 2021-04-02.\n\n"
         "4. **Planted failure mode** (shortcut):\n   - F1: takes the first post's 38.\n\n"
         "5. **Why only one answer** (settles):\n   The reply is later and says it corrects the post.\n\n")
FITS = "## Horizon sketch\n\n- B  Read the brief\n- C  Find the recount\n- D  Check the funnel sheet against Gmail\n- C  Week 2\n- C  Week 4\n- B  Post the note\n\n"
SHORT = "## Horizon sketch\n\n- B  Read the brief\n- C  Find the recount\n- B  Week 2\n- B  Week 4\n- A  Post the note\n- B  Check\n\n"
SWEEP = "## Window sweep\n\n- growth channel, March to April 2021: one recount, no other reversal\n\n"
RECORDS = "## Records\n\nslack.slack_messages  abc123  # the recount\n"
TRAP = ("## Trap plan\n\n- pattern: Later evidence in another app\n- stack: none\n"
        "- careless path: takes the first post's 38 in #growth\n- careful path: reads the thread reply and the recount email\n"
        "- placement: a later thread reply in #growth, and the recount email in Gmail\n- right answer: 41\n- careless answer: 38\n"
        "- cascade: the week-3 figure in the post; the month's total\n\n")


def precheck(*names):
    keys = ("shallow path", "single record", "decision flip", "fork check", "horizon")
    return "## Design pre-check\n\n" + "".join(f"- {k}: {n}\n" for k, n in zip(keys, names)) + "\n"


class Gate(TempCase):
    def setUp(self):
        super().setUp()
        self.task, self.root, self.learn = made_up_task(self)
        self.context = taskfiles.open_task("made_up_task", self.tasks)[1]
        chat = self.task / "portal_reports" / "chat"
        chat.mkdir(parents=True, exist_ok=True)
        for n in range(1, 6):
            (chat / f"chat_d1_q{n}.md").write_text("an answer\n", encoding="utf-8")
        self.answers = [f"chat_d1_q{n}.md" for n in range(1, 6)]

    def gate(self, text):
        (self.task / taskfiles.DECISION_MAP).write_text(text, encoding="utf-8")
        findings, summary = design_gate.check(self.task, self.context, {"schema": 1, "checks": {}})
        return findings, summary, taskfiles.verdict_of(findings)

    def test_a_complete_design_that_fits_the_band_passes(self):
        findings, summary, verdict = self.gate(LINES + TRAP + FITS + SWEEP + precheck(*self.answers) + RECORDS)
        self.assertEqual((verdict, findings), ("PASS", []))
        self.assertEqual((summary["blocks"], summary["buckets"], summary["low"], summary["high"]), (6, "BCDCCB", 3.0, 6.0))
        self.assertEqual((summary["midpoint"], summary["band"]), (4.5, self.context["assignment"]["horizon_hours"]))
        self.assertEqual(sorted(summary["precheck"]), ["decision flip", "fork check", "horizon", "shallow path", "single record"])

    def test_a_sketch_short_of_the_band_is_reported_with_its_sums(self):
        findings, summary, verdict = self.gate(LINES + TRAP + SHORT + SWEEP + precheck(*self.answers) + RECORDS)
        self.assertEqual([f["check"] for f in findings], ["design.horizon"])
        self.assertIn("1.5–3.25 h (midpoint 2.375 h), short of the medium band 4–15 h", findings[0]["message"])   # A from 0
        self.assertEqual(findings[0]["rule"], "human_time.range_fits_horizon")
        self.assertEqual(verdict, "WARN")

    def test_missing_sections_and_unanswered_questions_stop_the_gate(self):
        findings, _, verdict = self.gate(LINES + precheck("pending", "", *self.answers[2:]) + RECORDS)
        checks = [f["check"] for f in findings]
        self.assertIn("design.sections", checks)                       # no horizon sketch
        self.assertIn("design.window_sweep", checks)
        self.assertEqual(checks.count("design.precheck"), 2)            # 'pending' and empty
        self.assertEqual([f["rule"] for f in findings if f["check"] == "design.precheck"],
                         ["design.shallow_path_fails", "design.no_single_record_verdict"])   # each question its own rule
        self.assertEqual(verdict, "FAIL")

    def test_a_named_answer_has_to_be_stored(self):
        findings, _, _ = self.gate(LINES + TRAP + FITS + SWEEP + precheck("chat_missing.md", *self.answers[1:]) + RECORDS)
        self.assertEqual([f["check"] for f in findings], ["design.precheck"])
        self.assertIn("chat_missing.md", findings[0]["message"])

    def test_empty_map_lines_and_padding_are_flagged(self):
        bare = "# Decision map\n\n1. **Question and action** (what):\n\n2. **Deciding facts** (which):\n   - F1.\n\n"
        padded = "## Horizon sketch\n\n" + "".join(f"- A  step {n}\n" for n in range(6)) + "- E  the audit\n- D  the write-up\n\n"
        findings, _, _ = self.gate(bare + padded + SWEEP + precheck(*self.answers) + RECORDS)
        messages = {f["check"]: f["message"] for f in findings}
        self.assertIn("3, 4, 5", messages["design.map_lines"])
        self.assertIn("6 of 8 blocks are Bucket 0 or A", messages["design.block_profile"])

    def test_the_questions_carry_the_design_and_ask_all_five(self):
        (self.task / taskfiles.DECISION_MAP).write_text(LINES + TRAP + FITS + RECORDS, encoding="utf-8")
        text = design_gate.questions_text(self.task, self.context)
        for fragment in ("1. **Question and action**", "   - F1: takes the first post's 38.", "- D  Check the funnel sheet against Gmail",
                         "Trap plan (assigned failure mode: Analysis error", "- pattern: Later evidence in another app", "- right answer: 41",
                         "Shallow path:", "Single record:", "Decision flip:", "Fork check:", "Horizon:"):
            self.assertIn(fragment, text)
        self.assertNotIn("slack.slack_messages  abc123", text)

    def test_the_template_has_the_sections_and_fails_the_gate_until_filled(self):
        text = task_explore.decision_map_text("made_up_task", self.context)
        for fragment in ("## Trap plan", "- pattern:", "- right answer:", "- careless answer:", "- cascade:", "Later evidence in another app",
                         "## Horizon sketch", "## Window sweep", "## Design pre-check", "- fork check:", "- horizon:"):
            self.assertIn(fragment, text)
        self.assertLess(text.index("## Trap plan"), text.index("## Horizon sketch"))
        self.assertLess(text.index("## Design pre-check"), text.index("## Records"))
        findings, _, verdict = self.gate(text)
        self.assertEqual(verdict, "FAIL")
        self.assertIn("design.trap_plan", [f["check"] for f in findings])   # the empty trap plan blocks too
        self.assertEqual(taskfiles.records(self.task), ([], []))        # the new sections are not read as records

    def test_run_saves_the_result_and_main_refuses_without_a_label(self):
        (self.task / taskfiles.DECISION_MAP).write_text(LINES + TRAP + FITS + SWEEP + precheck(*self.answers) + RECORDS, encoding="utf-8")
        _, _, result = design_gate.run("made_up_task", self.tasks, self.learn, universe_root=self.root)
        self.assertEqual(result["verdict"], "PASS")
        self.assertEqual(taskfiles.load_check(self.task, "design")["midpoint"], 4.5)
        self.assertEqual(design_gate.main([]), 2)


if __name__ == "__main__":
    unittest.main()
