"""The formats of predictions.jsonl, candidate_rules.jsonl and LEARNINGS.md."""

import hashlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import BUNDLE, TempCase  # noqa: E402

import learnings  # noqa: E402

REAL = BUNDLE / "learnings"
SHA = "a" * 64


class RealFiles(unittest.TestCase):
    def test_the_committed_learnings_folder_is_sound(self):
        self.assertEqual(learnings.check_all(REAL), [])

    def test_predictions_and_candidates_exist_and_hold_nothing_made_up(self):
        """Every line names a report that is stored, unchanged, in some task's portal_reports/ (archived tasks included)."""
        stored = {hashlib.sha256(path.read_bytes()).hexdigest()
                  for path in (BUNDLE / "tasks").glob("**/portal_reports/*") if path.is_file()}
        for name in (learnings.PREDICTIONS, learnings.CANDIDATES):
            self.assertTrue((REAL / name).is_file(), name)
            for row in learnings.read_jsonl(REAL / name):
                sha = (row.get("portal") or row).get("report_sha256")
                self.assertIn(sha, stored, f"{name}: no stored report has sha256 {sha}")

    def test_learnings_md_documents_the_section_format(self):
        text = (REAL / learnings.LEARNINGS_MD).read_text(encoding="utf-8")
        self.assertIn(learnings.SECTION_FORMAT.strip(), text)
        self.assertIn(learnings.FORMAT_HEADING, text)
        tasks = text.split("<!-- task sections start below this line, newest first -->", 1)[-1]
        if "\n## " not in tasks:                                   # the placeholder stays only until the first task section
            self.assertIn("No tasks recorded yet.", text)
        else:
            self.assertNotIn("No tasks recorded yet.", text)


class SectionFormat(unittest.TestCase):
    def filled(self):
        skeleton = learnings.section_skeleton("corey_fixture", "S1", "FIXTURE-ATTEMPT-0000", "2026-12-09")
        return skeleton.replace("### 1. ", "### 1. A lesson").replace(":** ", ":** something")

    def test_skeleton_passes_once_filled(self):
        self.assertEqual(learnings.check_learnings_md("# Title\n\n" + self.filled()), [])

    def test_two_lessons_and_two_sections(self):
        text = self.filled() + "\n" + self.filled().split("\n", 2)[2] + "\n" + self.filled().replace("corey_fixture", "second")
        self.assertEqual(learnings.check_learnings_md(text), [])

    def test_fenced_examples_are_not_read_as_sections(self):
        self.assertEqual(learnings.check_learnings_md("```text\n## not · a · real · heading\n```\n"), [])

    def test_problems_are_reported(self):
        self.assertTrue(any("heading does not follow" in p for p in learnings.check_learnings_md("## corey fixture, S1\n")))
        no_lesson = "## corey_fixture · S1 · attempt X · 2026-12-09\n\ntext only\n"
        self.assertTrue(any("has no '### ' lesson" in p for p in learnings.check_learnings_md(no_lesson)))
        missing_field = self.filled().replace("- **Root cause:** something\n", "")
        self.assertTrue(any("fields are" in p for p in learnings.check_learnings_md(missing_field)))
        wrong_order = self.filled().replace("- **Review:** something\n", "") + "- **Review:** something\n"
        self.assertTrue(any("fields are" in p for p in learnings.check_learnings_md(wrong_order)))


class Predictions(TempCase):
    def line(self, **changes):
        portal = {"verdict": "FAIL", "counts_as_pass": False, "report": "tasks/x/portal_reports/r.md",
                  "report_sha256": SHA, "round": 1, "rules": [], "unmatched": 0}
        row = learnings.prediction("x", "S1", "ATTEMPT", "prompt", "04_Prompt.txt", SHA, portal, at="2026-12-09T10:00:00Z")
        row.update(changes)
        return row

    def test_a_line_without_a_local_check(self):
        row = self.line()
        self.assertEqual(learnings.check_prediction(row), [])
        self.assertEqual((row["local"], row["agree"]), (None, None))

    def test_agreement_is_computed_when_both_sides_have_a_verdict(self):
        portal = self.line()["portal"]
        for local, expected in (("FAIL", True), ("PASS", False)):
            row = learnings.prediction("x", "S1", "A", "prompt", "04_Prompt.txt", SHA, portal,
                                       local={"verdict": local, "rules": [], "check": "prompt-check"})
            self.assertIs(row["agree"], expected)
            self.assertEqual(learnings.check_prediction(row), [])

    def test_bad_lines_are_reported(self):
        self.assertTrue(learnings.check_prediction(self.line(review="grammar")))
        self.assertTrue(learnings.check_prediction(self.line(reviewed_sha256="short")))
        self.assertTrue(learnings.check_prediction(self.line(portal={"verdict": "FAIL"})))
        self.assertTrue(learnings.check_prediction(self.line(local={"verdict": "MAYBE"})))
        row = self.line()
        del row["agree"]
        self.assertEqual(learnings.check_prediction(row), ["missing 'agree'"])

    def test_replace_rows_keeps_others_and_their_order(self):
        path = self.tmp / "p.jsonl"
        learnings.write_jsonl(path, [{"k": 1}, {"k": 2}, {"k": 3}])
        learnings.replace_rows(path, [{"k": 2, "new": True}], lambda row: row["k"] == 2)
        self.assertEqual(learnings.read_jsonl(path), [{"k": 1}, {"k": 3}, {"k": 2, "new": True}])
        self.assertEqual(learnings.read_jsonl(self.tmp / "absent.jsonl"), [])

    def test_a_broken_line_names_its_number(self):
        path = self.tmp / "p.jsonl"
        path.write_text('{"k": 1}\n\n{not json}\n')
        with self.assertRaisesRegex(ValueError, "line 3"):
            learnings.read_jsonl(path)


if __name__ == "__main__":
    unittest.main()
