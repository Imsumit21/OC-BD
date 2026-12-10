"""/task-report end to end, in a temporary workspace with a private copy of the register.

The reports are MADE-UP fixtures. These tests prove the filing is safe and repeatable; they cannot
prove a real portal report is read correctly.
"""

import contextlib
import io
import json
import shutil
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import ASSIGNMENT, FIXTURES, REFERENCES, REGISTER, TEMPLATE, TempCase  # noqa: E402

import learnings  # noqa: E402
import register  # noqa: E402
import task_new  # noqa: E402
import task_report  # noqa: E402
from common import HUMAN_WRITTEN, sha256_file  # noqa: E402

PROMPT_FAIL = FIXTURES / "report_prompt_fail_MADE_UP.md"
RUBRIC_NONFAIL = FIXTURES / "report_rubric_nonfail_MADE_UP.txt"
OE_FAIL = FIXTURES / "report_oe_fail_MADE_UP.json"


class Base(TempCase):
    LABEL = "corey_fixture"

    def setUp(self):
        super().setUp()
        self.fresh_learnings()
        self.new_task(self.LABEL)
        self.task = self.tasks / self.LABEL
        self.clock = 0

    def new_task(self, label, assignment_file=ASSIGNMENT):
        task_new.run(label, assignment_file, self.tasks, TEMPLATE, REFERENCES, self.universe("S1"), now="2026-12-08T00:00:00Z")

    def file(self, source, **options):
        self.clock += 1
        options.setdefault("task", self.LABEL)
        return task_report.intake(source, tasks_dir=self.tasks, learnings_dir=self.learnings,
                                  now=f"2026-12-09T10:{self.clock:02d}:00Z", **options)

    def rules(self):
        return {r["id"]: r for r in register.load(self.learnings / "rule_register.json")["rules"]}

    def predictions(self):
        return learnings.read_jsonl(self.learnings / learnings.PREDICTIONS)

    def candidates(self):
        return learnings.read_jsonl(self.learnings / learnings.CANDIDATES)

    def index(self):
        return json.loads((self.task / task_report.INDEX).read_text())["reports"]


class Storing(Base):
    def test_the_copy_is_byte_identical_and_the_source_is_untouched(self):
        before = PROMPT_FAIL.read_bytes()
        record, how = self.file(PROMPT_FAIL)
        stored = self.task / record["file"]
        self.assertEqual(stored.read_bytes(), before)
        self.assertEqual(PROMPT_FAIL.read_bytes(), before)
        self.assertEqual(record["sha256"], sha256_file(PROMPT_FAIL))
        self.assertEqual((record["file"], how), ("portal_reports/report_prompt_fail_MADE_UP.md", "copied and verified"))
        self.assertEqual(task_report.verify(self.task), [])

    def test_same_name_with_other_bytes_is_never_overwritten(self):
        first, _ = self.file(PROMPT_FAIL)
        other = self.tmp / "elsewhere" / PROMPT_FAIL.name
        other.parent.mkdir()
        other.write_bytes(PROMPT_FAIL.read_bytes() + b"\nround two\n")
        second, _ = self.file(other)
        self.assertEqual(second["file"], "portal_reports/report_prompt_fail_MADE_UP-2.md")
        self.assertEqual((self.task / first["file"]).read_bytes(), PROMPT_FAIL.read_bytes())
        self.assertEqual((self.task / second["file"]).read_bytes(), other.read_bytes())
        self.assertEqual((first["round"], second["round"]), (1, 2))

    def test_same_bytes_under_another_name_are_not_stored_twice(self):
        self.file(PROMPT_FAIL)
        renamed = self.tmp / "copy_of_report.md"
        shutil.copy(PROMPT_FAIL, renamed)
        record, how = self.file(renamed)
        self.assertIn("already stored", how)
        self.assertEqual(record["file"], "portal_reports/report_prompt_fail_MADE_UP.md")
        self.assertEqual(len(self.index()), 1)
        self.assertEqual(sorted(p.name for p in (self.task / "portal_reports").iterdir()),
                         ["README.md", "report_prompt_fail_MADE_UP.md"])

    def test_a_report_saved_straight_into_the_folder_is_left_where_it_is(self):
        placed = self.task / "portal_reports" / "saved by hand.md"
        shutil.copy(PROMPT_FAIL, placed)
        self.assertEqual(task_report.verify(self.task), ["portal_reports/saved by hand.md is in the folder but was "
                                                         "never filed; run /task-report on it"])
        record, how = self.file(placed, task=None)                 # the task is found from the file's place
        self.assertIn("left as it is", how)
        self.assertEqual(record["file"], "portal_reports/saved by hand.md")
        self.assertEqual(task_report.verify(self.task), [])

    def test_a_screenshot_is_stored_and_marked_unreadable(self):
        shot = self.tmp / "pass_prompt_PASS.png"
        shot.write_bytes(b"\x89PNG\r\n\x1a\n" + bytes(range(256)) * 4)
        record, _ = self.file(shot)
        self.assertEqual((self.task / record["file"]).read_bytes(), shot.read_bytes())
        self.assertEqual((record["format"], record["readable"], record["findings"]), ("binary:png", False, []))
        self.assertEqual((record["review"], record["review_from"], record["verdict"]), ("prompt", "file name", "PASS"))

    def test_unsafe_names_are_made_safe(self):
        odd = self.tmp / ".hidden report?.md"
        odd.write_text("# /oe\nFINAL VERDICT: PASS\n")
        record, _ = self.file(odd)
        self.assertEqual(record["file"], "portal_reports/report.hidden report_.md")
        self.assertEqual(task_report.safe_name("../../etc/passwd"), "passwd")

    def test_refusals_write_nothing(self):
        before = (self.tree(self.task), self.tree(self.learnings))
        for source, options, message in (
            (self.tmp / "missing.md", {}, "no such file"),
            (self.tmp, {}, "is a folder"),
            (PROMPT_FAIL, {"task": "no_such_task"}, "no task folder"),
            (PROMPT_FAIL, {"review": "grammar"}, "--review must be one of"),
            (PROMPT_FAIL, {"verdict": "MAYBE"}, "--verdict must be one of"),
            (PROMPT_FAIL, {"matches": ["3=no.such_rule"]}, "no rule 'no.such_rule'"),
            (PROMPT_FAIL, {"matches": ["99=prompt.no_markdown"]}, "no finding 99"),
            (PROMPT_FAIL, {"matches": ["three is markdown"]}, "--match takes"),
            (PROMPT_FAIL, {"candidates": ["42"]}, "no finding 42"),
        ):
            with self.assertRaisesRegex(task_report.Refused, message):
                self.file(source, **options)
        self.assertEqual((self.tree(self.task), self.tree(self.learnings)), before)

    def test_dry_run_writes_nothing(self):
        before = (self.tree(self.task), self.tree(self.learnings))
        record, how = self.file(PROMPT_FAIL, dry_run=True)
        self.assertIn("dry run", how)
        self.assertEqual(record["verdict"], "FAIL")
        self.assertEqual((self.tree(self.task), self.tree(self.learnings)), before)

    def test_the_hand_written_files_are_never_touched(self):
        for name in HUMAN_WRITTEN:
            (self.task / name).write_text(f"typed by the user in {name}\n")
        before = {name: (self.task / name).read_bytes() for name in HUMAN_WRITTEN}
        for source in (PROMPT_FAIL, RUBRIC_NONFAIL, OE_FAIL):
            self.file(source)
        self.assertEqual({name: (self.task / name).read_bytes() for name in HUMAN_WRITTEN}, before)

    def test_tampering_is_found(self):
        record, _ = self.file(PROMPT_FAIL)
        (self.task / record["file"]).write_text("edited afterwards")
        self.assertTrue(any("has changed since it was filed" in p for p in task_report.verify(self.task)))
        (self.task / record["file"]).unlink()
        self.assertTrue(any("the file is gone" in p for p in task_report.verify(self.task)))


class Recording(Base):
    def test_review_verdict_and_findings_are_recorded(self):
        record, _ = self.file(PROMPT_FAIL)
        self.assertEqual((record["review"], record["verdict"], record["counts_as_pass"], record["round"]),
                         ("prompt", "FAIL", False, 1))
        self.assertEqual(record["attempt"], {"task": "FIXTURE-ATTEMPT-0000", "report": "FIXTURE-ATTEMPT-0000", "agree": True})
        self.assertEqual([(f["n"], (f["match"] or {}).get("rule")) for f in record["findings"]], [
            (1, "prompt.unique_ground_truth"), (2, "prompt.unique_ground_truth"), (3, "prompt.no_meta_terms"),
            (4, "prompt.absolute_dates"), (5, None)])
        self.assertEqual(self.index(), [record])

    def test_matched_rules_get_the_report_once(self):
        before = self.rules()                                       # the copied register may hold real evidence already
        hits_before = sum(r["hits"] for r in before.values())
        record, _ = self.file(PROMPT_FAIL)
        rules = self.rules()
        ugt = rules["prompt.unique_ground_truth"]
        self.assertEqual(ugt["hits"], before["prompt.unique_ground_truth"]["hits"] + 1)
        self.assertLessEqual(ugt["first_seen"], "2026-12-08")
        self.assertGreaterEqual(ugt["last_seen"], "2026-12-08")
        self.assertEqual(len([e for e in ugt["examples"] if e["sha256"] == record["sha256"]]), 2)   # two findings, one report
        self.assertEqual(sum(r["hits"] for r in rules.values()) - hits_before, 3)
        self.assertEqual(register.validate(register.load(self.learnings / "rule_register.json"), REFERENCES), [])

    def test_unmatched_findings_become_candidate_rules(self):
        record, _ = self.file(PROMPT_FAIL)
        candidates = self.candidates()
        self.assertEqual(len(candidates), 1)
        self.assertEqual((candidates[0]["status"], candidates[0]["finding"], candidates[0]["review"], candidates[0]["severity"]),
                         ("candidate", 5, "prompt", "minor"))
        self.assertIn("upload limit", candidates[0]["excerpt"])
        self.assertEqual(candidates[0]["report_sha256"], record["sha256"])
        self.assertTrue(candidates[0]["nearest"])

    def test_one_prediction_line_per_report(self):
        record, _ = self.file(PROMPT_FAIL)
        (line,) = self.predictions()
        self.assertEqual(learnings.check_prediction(line), [])
        self.assertEqual((line["task"], line["slice"], line["attempt_id"], line["review"]),
                         (self.LABEL, "S1", "FIXTURE-ATTEMPT-0000", "prompt"))
        self.assertEqual((line["local"], line["agree"], line["reviewed_file"], line["reviewed_sha256"]),
                         (None, None, "04_Prompt.txt", None))
        self.assertEqual(line["portal"]["rules"], ["prompt.absolute_dates", "prompt.no_meta_terms", "prompt.unique_ground_truth"])
        self.assertEqual((line["portal"]["verdict"], line["portal"]["unmatched"], line["portal"]["report_sha256"]),
                         ("FAIL", 1, record["sha256"]))

    def test_filing_again_changes_nothing(self):
        self.file(PROMPT_FAIL)
        snapshot = (self.rules(), self.candidates(), self.predictions())
        first_index = self.index()
        for _ in range(3):
            self.file(PROMPT_FAIL)
        self.assertEqual((self.rules(), self.candidates(), self.predictions()), snapshot)
        again = self.index()
        self.assertEqual(len(again), 1)
        self.assertEqual(again[0]["filed_at"], first_index[0]["filed_at"])
        self.assertNotEqual(again[0]["read_at"], first_index[0]["read_at"])

    def test_corrections_are_applied_and_kept(self):
        self.file(PROMPT_FAIL)
        record, _ = self.file(PROMPT_FAIL, matches=["5=portal.saved_inputs_match"], candidates=["1"])
        self.assertEqual(record["findings"][4]["match"], {"rule": "portal.saved_inputs_match", "score": None, "how": "by hand"})
        self.assertIsNone(record["findings"][0]["match"])
        rules = self.rules()
        self.assertEqual(rules["portal.saved_inputs_match"]["hits"], 1)
        self.assertEqual(rules["prompt.unique_ground_truth"]["hits"], 1)          # finding 2 still matches it
        self.assertEqual(len(rules["prompt.unique_ground_truth"]["examples"]), 1)
        self.assertEqual([c["finding"] for c in self.candidates()], [1])
        kept, _ = self.file(PROMPT_FAIL)                                           # no flags: the choices stay
        self.assertEqual(kept["overrides"], {"review": None, "verdict": None, "matches": {"5": "portal.saved_inputs_match"},
                                             "candidates": [1]})
        undone, _ = self.file(PROMPT_FAIL, candidates=["5"], matches=["1=prompt.unique_ground_truth"])
        self.assertEqual(self.rules()["portal.saved_inputs_match"]["hits"], 0)
        self.assertEqual(undone["findings"][0]["match"]["how"], "by hand")

    def test_review_and_verdict_given_by_hand(self):
        vague = self.tmp / "portal_export.txt"
        vague.write_text("The reviewer left these notes.\nMajor: criterion 2 is Not Atomic.\n")
        record, _ = self.file(vague)
        self.assertEqual((record["review"], record["verdict"], record["counts_as_pass"]), (None, None, None))
        self.assertEqual(self.predictions()[0]["review"], None)
        record, _ = self.file(vague, review="/rubric", verdict="non-fail")
        self.assertEqual((record["review"], record["review_from"], record["verdict"], record["verdict_from"]),
                         ("rubric", "given by hand", "NON-FAIL", "given by hand"))
        self.assertEqual(record["findings"][0]["match"]["rule"], "rubric.atomic")
        self.assertEqual(self.predictions()[0]["reviewed_file"], "09_Rubrics.json")
        self.assertEqual(len(self.predictions()), 1)

    def test_rounds_count_per_review_and_several_reports_coexist(self):
        self.file(PROMPT_FAIL)
        self.file(RUBRIC_NONFAIL)
        self.file(OE_FAIL)
        second = self.tmp / "prompt_round2.md"
        second.write_text("# /prompt review\nReviewed at 2026-12-10 09:00:00 UTC\nFINAL VERDICT: PASS\n")
        record, _ = self.file(second)
        self.assertEqual([(r["review"], r["round"], r["verdict"]) for r in self.index()],
                         [("prompt", 1, "FAIL"), ("rubric", 1, "NON-FAIL"), ("oe", 1, "FAIL"), ("prompt", 2, "PASS")])
        self.assertEqual(len(self.predictions()), 4)
        # correcting the first report's review type recounts the rounds after it
        self.file(PROMPT_FAIL, review="injection")
        self.assertEqual([(r["review"], r["round"]) for r in self.index()],
                         [("injection", 1), ("rubric", 1), ("oe", 1), ("prompt", 1)])
        self.file(PROMPT_FAIL, review="prompt")
        self.assertEqual([(r["review"], r["round"]) for r in self.index()],
                         [("prompt", 1), ("rubric", 1), ("oe", 1), ("prompt", 2)])
        rules = self.rules()
        self.assertEqual(rules["rubric.no_vague_exemplars"]["hits"], 1)
        self.assertEqual(rules["oe.no_non_actions"]["hits"], 1)
        self.assertEqual(rules["oe.service_matches_where_fact_lives"]["hits"], 1)
        self.assertEqual(record["findings"], [])

    def test_reviewed_file_hash_once_the_user_has_written_the_file(self):
        (self.task / "04_Prompt.txt").write_text("words the user typed\n")
        self.file(PROMPT_FAIL)
        line = self.predictions()[0]
        self.assertEqual(line["reviewed_sha256"], sha256_file(self.task / "04_Prompt.txt"))
        self.file(RUBRIC_NONFAIL)                                   # 09_Rubrics.json is still the template's "[]"
        self.assertIsNone(self.predictions()[1]["reviewed_sha256"])

    def test_a_printed_hash_is_compared_with_the_file_in_the_forms_a_portal_may_hash(self):
        prompt = self.task / "04_Prompt.txt"
        prompt.write_bytes(b"words the user typed")                                   # no final newline
        import hashlib
        as_portal = hashlib.sha256(b"words the user typed\n").hexdigest()               # the portal added one
        report_file = self.tmp / "printed.md"
        report_file.write_text(f"## PROMPT EVALUATION REPORT\n### FINAL VERDICT: PASS\nReviewed prompt SHA-256: {as_portal[:12]}\n")
        record, _ = self.file(report_file)
        self.assertEqual(record["reviewed"]["printed_hashes"], {"04_Prompt.txt": "current"})
        self.assertEqual((self.task / record["reviewed"]["copy"]).read_bytes(), b"words the user typed")
        prompt.write_bytes(b"words the user typed, then edited")
        record, _ = self.file(report_file)
        self.assertEqual(record["reviewed"]["printed_hashes"], {"04_Prompt.txt": "differs"})
        self.assertTrue(any("reviewed other bytes" in n for n in record["notes"]))
        self.assertEqual(len(list((self.task / "Working_Files" / "reviewed").iterdir())), 2)   # both revisions kept

    def test_a_local_check_of_the_same_bytes_is_paired_with_the_portal_verdict(self):
        import taskfiles
        (self.task / "04_Prompt.txt").write_text("words the user typed\n")
        taskfiles.save_check(self.task, "prompt", ["04_Prompt.txt"], [taskfiles.finding("prompt.x", "prompt.absolute_dates", "warn", "m")],
                             predicts="FAIL", now="2026-12-09T09:00:00Z")
        record, _ = self.file(PROMPT_FAIL)
        self.assertEqual(record["local_check"]["verdict"], "FAIL")
        line = self.predictions()[0]
        self.assertEqual((line["local"]["verdict"], line["portal"]["verdict"], line["agree"]), ("FAIL", "FAIL", True))
        (self.task / "04_Prompt.txt").write_text("edited after the check\n")
        record, _ = self.file(RUBRIC_NONFAIL)
        self.assertIsNone(record["local_check"])

    def test_report_for_another_attempt_is_stored_with_a_note(self):
        other = self.tmp / "other_attempt.md"
        other.write_text(PROMPT_FAIL.read_text().replace("FIXTURE-ATTEMPT-0000", "FIXTURE-ATTEMPT-9999"))
        record, _ = self.file(other)
        self.assertIs(record["attempt"]["agree"], False)
        self.assertTrue(any("check that the report belongs here" in n for n in record["notes"]))


class FindingTheTask(Base):
    def test_one_task_is_found_without_a_label(self):
        record, _ = self.file(PROMPT_FAIL, task=None)
        self.assertTrue((self.task / record["file"]).is_file())

    def test_two_tasks_need_a_label(self):
        self.new_task("second_fixture")
        with self.assertRaisesRegex(task_report.Refused, "which task .* corey_fixture, second_fixture"):
            self.file(PROMPT_FAIL, task=None)
        self.file(PROMPT_FAIL, task="second_fixture")
        self.assertFalse((self.task / "portal_reports" / PROMPT_FAIL.name).exists())

    def test_no_tasks_at_all(self):
        shutil.rmtree(self.task)
        with self.assertRaisesRegex(task_report.Refused, "none yet"):
            self.file(PROMPT_FAIL, task=None)

    def test_a_task_without_a_context_still_takes_the_report(self):
        (self.task / "Working_Files" / "00_Task_Context.json").unlink()
        record, _ = self.file(PROMPT_FAIL)
        self.assertTrue(any("not bound to an attempt id" in n for n in record["notes"]))
        self.assertIsNone(self.predictions()[0]["attempt_id"])


class CommandLine(Base):
    def cli(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = task_report.main([*argv, "--tasks-dir", str(self.tasks), "--learnings-dir", str(self.learnings)])
        return code, out.getvalue(), err.getvalue()

    def test_file_list_verify_and_refusal(self):
        code, out, _ = self.cli(str(PROMPT_FAIL), "--task", self.LABEL)
        self.assertEqual(code, 0)
        for fragment in ("REPORT FILED", "review    /prompt", "verdict   FAIL", "MATCH prompt.no_meta_terms",
                         "CANDIDATE RULE", "not yet to a PY-9 one"):
            self.assertIn(fragment, out)
        code, out, _ = self.cli(str(PROMPT_FAIL), "--task", self.LABEL, "--json", "--dry-run")
        self.assertEqual(json.loads(out)["verdict"], "FAIL")
        code, out, _ = self.cli("--list", "--task", self.LABEL)
        self.assertIn("/prompt    round 1  FAIL", out)
        code, out, _ = self.cli("--verify", "--task", self.LABEL)
        self.assertEqual((code, out.strip()), (0, "1 stored report(s), 0 problem(s)"))
        code, _, err = self.cli(str(self.tmp / "nothing.md"), "--task", self.LABEL)
        self.assertEqual(code, 2)
        self.assertIn("REFUSED", err)

    def test_the_real_learnings_folder_was_not_written(self):
        before = self.tree(REGISTER.parent)
        self.file(PROMPT_FAIL)
        self.assertEqual(self.tree(REGISTER.parent), before)


if __name__ == "__main__":
    unittest.main()
