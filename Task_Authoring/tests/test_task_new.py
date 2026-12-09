"""/create-goal: the folder it creates, the context it writes, and what it refuses to touch."""

import contextlib
import io
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import ASSIGNMENT, REFERENCES, TEMPLATE, TempCase  # noqa: E402

import reference  # noqa: E402
import task_new  # noqa: E402
from common import HUMAN_WRITTEN  # noqa: E402


class TaskNew(TempCase):
    def setUp(self):
        super().setUp()
        self.root = self.universe("S1")

    def run_new(self, label="corey_fixture", assignment_file=None, references=REFERENCES):
        return task_new.run(label, assignment_file, self.tasks, TEMPLATE, references, self.root, now="2026-12-08T00:00:00Z")

    def cli(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = task_new.main([*argv, "--tasks-dir", str(self.tasks), "--template-dir", str(TEMPLATE),
                                  "--references-dir", str(REFERENCES), "--universe-root", str(self.root)])
        return code, out.getvalue(), err.getvalue()

    def test_first_run_copies_the_template_and_waits_for_the_assignment(self):
        context, notes = self.run_new()
        task = self.tasks / "corey_fixture"
        expected = {k: v for k, v in self.tree(TEMPLATE).items() if not k.endswith(".DS_Store")}
        got = self.tree(task)
        written = got.pop("Working_Files/00_Task_Context.json")
        self.assertEqual(got, expected)
        self.assertEqual(context["status"], "no_assignment")
        self.assertEqual(json.loads(written), context)
        self.assertIn("from the template", notes[0])

    def test_with_the_fixture_assignment_it_is_ready(self):
        context, _ = self.run_new(assignment_file=ASSIGNMENT)
        task = self.tasks / "corey_fixture"
        self.assertEqual(context["status"], "ready", context["findings"])
        self.assertEqual((task / "00_Assignment.md").read_bytes(), ASSIGNMENT.read_bytes())
        for field in ("schema", "written_at", "label", "task_dir", "status", "assignment_file", "assignment",
                      "reference", "slice_data", "findings", "raw", "unparsed", "human_written"):
            self.assertIn(field, context)
        self.assertEqual(context["assignment"]["slice"], "S1")
        self.assertEqual(context["reference"]["universe_id"], "py9-s1")
        self.assertEqual(len(context["assignment_file"]["sha256"]), 64)
        self.assertEqual(context["human_written"], list(HUMAN_WRITTEN))

    def test_paste_then_run_again(self):
        self.run_new()
        task = self.tasks / "corey_fixture"
        (task / "00_Assignment.md").write_bytes(ASSIGNMENT.read_bytes())          # the user pastes
        context, notes = self.run_new()
        self.assertEqual(context["status"], "ready")
        self.assertIn("already exists; nothing was copied over it", notes[0])

    def test_a_second_run_never_touches_the_users_files(self):
        self.run_new(assignment_file=ASSIGNMENT)
        task = self.tasks / "corey_fixture"
        (task / "04_Prompt.txt").write_text("words the user typed\n")
        (task / "08_Oracle_Events.md").write_text("OE 1 typed by the user\n")
        (task / "01_Universe_Inject.sql").write_text("BEGIN;\n-- edited\nCOMMIT;\n")
        before = self.tree(task)
        self.run_new()
        after = self.tree(task)
        before.pop("Working_Files/00_Task_Context.json"), after.pop("Working_Files/00_Task_Context.json")
        self.assertEqual(before, after)

    def test_it_never_writes_the_hand_written_files(self):
        self.run_new(assignment_file=ASSIGNMENT)
        task = self.tasks / "corey_fixture"
        for name in HUMAN_WRITTEN:
            self.assertEqual((task / name).read_bytes(), (TEMPLATE / name).read_bytes(), name)

    def test_a_filled_in_assignment_is_not_replaced(self):
        self.run_new(assignment_file=ASSIGNMENT)
        other = self.tmp / "other.md"
        other.write_text(ASSIGNMENT.read_text().replace("Competency: Ops", "Competency: Finance"))
        with self.assertRaisesRegex(task_new.Refused, "already filled in"):
            self.run_new(assignment_file=other)
        self.assertEqual((self.tasks / "corey_fixture" / "00_Assignment.md").read_bytes(), ASSIGNMENT.read_bytes())
        self.run_new(assignment_file=ASSIGNMENT)                                   # the same bytes again are fine

    def test_bad_labels_create_nothing(self):
        for label in ("Bad Label", "../escape", "_completed", "a", "with/slash", "", "UPPER", "x" * 65, "trailing.dot"):
            with self.assertRaises(task_new.Refused, msg=label):
                self.run_new(label)
        self.assertFalse(self.tasks.exists() and any(self.tasks.iterdir()))

    def test_a_reference_problem_creates_nothing(self):
        empty = self.tmp / "no_references"
        empty.mkdir()
        with self.assertRaises(reference.ReferenceProblem):
            self.run_new(references=empty)
        self.assertFalse(self.tasks.exists())

    def test_a_missing_template_creates_nothing(self):
        with self.assertRaisesRegex(task_new.Refused, "template is missing"):
            task_new.run("corey_fixture", None, self.tasks, self.tmp / "no_template", REFERENCES, self.root)
        self.assertFalse((self.tasks / "corey_fixture").exists())

    def test_invalid_assignment_is_reported_and_still_written_to_the_context(self):
        bad = self.tmp / "bad.md"
        bad.write_text(ASSIGNMENT.read_text().replace("Gmail, Slack, Google Sheets", "Gmail, Linear"))
        context, _ = self.run_new(assignment_file=bad)
        self.assertEqual(context["status"], "invalid")
        saved = json.loads((self.tasks / "corey_fixture" / "Working_Files" / "00_Task_Context.json").read_text())
        self.assertEqual(saved["status"], "invalid")
        self.assertTrue(any(f["rule"] == "assignment.apps_exist_at_slice" for f in saved["findings"]))

    def test_changed_attempt_id_warns(self):
        self.run_new(assignment_file=ASSIGNMENT)
        path = self.tasks / "corey_fixture" / "00_Assignment.md"
        path.write_text(path.read_text().replace("FIXTURE-ATTEMPT-0000", "FIXTURE-ATTEMPT-0001"))
        context, _ = self.run_new()
        self.assertTrue(any("attempt id changed" in f["message"] for f in context["findings"]))

    def test_exit_codes_and_output(self):
        code, out, _ = self.cli("corey_fixture")
        self.assertEqual(code, 1)
        self.assertIn("NO_ASSIGNMENT", out)
        self.assertIn("paste the assignment into", out)
        code, out, _ = self.cli("corey_fixture", "--assignment", str(ASSIGNMENT))
        self.assertEqual(code, 0)
        self.assertIn("ASSIGNMENT: READY", out)
        code, out, _ = self.cli("corey_fixture", "--json")
        self.assertEqual(json.loads(out)["status"], "ready")
        code, _, err = self.cli("Not A Label")
        self.assertEqual(code, 2)
        self.assertIn("REFUSED", err)


if __name__ == "__main__":
    unittest.main()
