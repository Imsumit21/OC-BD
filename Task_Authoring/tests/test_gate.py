"""/task-status (the stage gate), the backtest and /task-archive, on a MADE-UP task with MADE-UP portal reports."""

import json
import shutil
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import ASTRA, BUNDLE, FABLE, REFERENCES, TempCase, made_up_run, made_up_task  # noqa: E402

import backtest  # noqa: E402
import gate  # noqa: E402
import learnings  # noqa: E402
import prompt_check  # noqa: E402
import register  # noqa: E402
import rubric_check  # noqa: E402
import task_archive  # noqa: E402
import task_baseline  # noqa: E402
import task_report  # noqa: E402
import taskfiles  # noqa: E402
from test_runs import SEARCH, SEND, paste, rubric  # noqa: E402

TITLES = {"injection": "INJECTION EVALUATION REPORT", "prompt": "PROMPT EVALUATION REPORT", "hardness": "HARDNESS EVALUATION REPORT",
          "oe": "ORACLE EVENTS EVALUATION REPORT", "rubric": "RUBRIC EVALUATION REPORT"}
FILES = {"01_Universe_Inject.sql": "BEGIN;\nCOMMIT;\n", "04_Prompt.txt": "a made-up prompt for the gate test\n",
         "08_Oracle_Events.md": "made-up oracle events for the gate test\n", "05_Human_Time.md": "made-up time for the gate test\n"}


class GateCase(TempCase):
    def setUp(self):
        super().setUp()
        self.task, self.root, self.learn = made_up_task(self)
        shutil.copy(BUNDLE / "learnings" / "LEARNINGS.md", self.learn / "LEARNINGS.md")
        self.minute = 0

    def write_files(self):
        for name, text in FILES.items():
            (self.task / name).write_text(text, encoding="utf-8")
        (self.task / rubric_check.RUBRIC).write_text(json.dumps(rubric(), indent=1), encoding="utf-8")

    def file_report(self, review, verdict="PASS", body=""):
        self.minute += 1
        source = self.tmp / f"{review}_{self.minute}.md"
        source.write_text(f"## {TITLES[review]}\nMADE-UP TEST REPORT number {self.minute}\n### FINAL VERDICT: {verdict}\n"     # the number makes each
                          f"Score: {5 if verdict == 'PASS' else 2}\n{body}", encoding="utf-8")                                    # report's bytes its own
        return task_report.intake(source, "made_up_task", review=review, tasks_dir=self.tasks, learnings_dir=self.learn,
                                  now=f"2026-12-09T10:{self.minute:02d}:00Z")[0]

    def baseline(self, marks):
        for n, model in enumerate((FABLE, FABLE, ASTRA, ASTRA), 1):
            made_up_run(self.task / task_baseline.FOLDER / f"run{n}.json", model, [SEARCH, SEND], f"reply {n}")
        (self.task / task_baseline.VERIFIER).write_text(paste(marks), encoding="utf-8")
        (self.task / task_baseline.AUDIT).write_text("# All-fail rubric audit\n\nRow 4: made-up entry for the test.\n", encoding="utf-8")
        return task_baseline.run("made_up_task", self.tasks, self.root, REFERENCES, self.learn)

    def everything_passes(self):
        self.write_files()
        for review in TITLES:
            self.file_report(review)
            (self.task / "pass_screens" / f"{review}_pass.png").write_bytes(b"made-up screen")
        self.baseline([[1, 1, 1, 0, 1], [1, 1, 0, 0, 1], [0, 1, 1, 0, 0], [1, 1, 1, 0, 1]])

    def status(self):
        return gate.status("made_up_task", self.tasks)

    def states(self):
        return {s["review"]: s["state"] for s in self.status()["stages"]}


class Gate(GateCase):
    def test_a_new_task(self):
        found = self.status()
        self.assertEqual(self.states(), {"injection": "no injection", "prompt": "not reviewed", "hardness": "not reviewed",
                                         "oe": "not reviewed", "rubric": "not reviewed"})
        self.assertEqual([s["written"] for s in found["stages"]], [False, False, None, False, False])     # templates only; /hardness has no file of its own
        self.assertEqual((found["ready_to_submit"], found["baseline"], found["slice"]), (False, None, "S1"))
        self.assertIn("run /create-scenario", found["next"])
        self.assertIn("NEXT:", gate.render(found))

    def test_a_task_with_seeded_data_waits_for_the_injection_review(self):
        (self.task / "01_Universe_Inject.sql").write_text("BEGIN;\nDELETE FROM slack.slack_messages WHERE id = 'x';\nCOMMIT;\n", encoding="utf-8")
        found = self.status()
        self.assertEqual(self.states()["injection"], "not reviewed")
        self.assertIn("/create-injection first", found["next"])
        self.assertIn("/injection in the Eval Portal", found["next"])

    def test_a_no_injection_task_is_ready_without_the_injection_review(self):
        self.write_files()
        (self.task / "01_Universe_Inject.sql").write_text("-- nothing seeded\nBEGIN;\n\nCOMMIT;\n", encoding="utf-8")
        for review in ("prompt", "hardness", "oe", "rubric"):
            self.file_report(review)
            (self.task / "pass_screens" / f"{review}_pass.png").write_bytes(b"made-up screen")
        self.baseline([[1, 1, 1, 0, 1], [1, 1, 0, 0, 1], [0, 1, 1, 0, 0], [1, 1, 1, 0, 1]])
        found = self.status()
        self.assertEqual((self.states()["injection"], found["ready_to_submit"]), ("no injection", True))
        self.assertIn("/injection is skipped", gate.render(found))
        self.assertIn("say so in the portal", gate.render(found))

    def test_everything_passing_is_ready(self):
        self.everything_passes()
        found = self.status()
        self.assertEqual(set(self.states().values()), {"passed"})
        self.assertTrue(found["baseline"]["inside_the_bar"])
        self.assertEqual((found["ready_to_submit"], found["next"]), (True, "everything passes on the current files: submit"))

    def test_a_blank_time_file_of_either_template_is_unwritten(self):
        # /oe filed while 05_Human_Time.md was still blank: swapping one blank template for the other is no edit
        self.write_files()
        earlier = ("# Human time (OE buckets)\n\nType the bucket for each Oracle Event or work block here (0, A–F), then the low and high totals.\n"
                   "This is typed by you in the task builder; the field blocks pasting.\n")
        (self.task / "05_Human_Time.md").write_text(earlier, encoding="utf-8")                  # the blank until 2026-12-11
        self.assertIsNone(taskfiles.artifact_hashes(self.task)["05_Human_Time.md"])
        for review in ("injection", "prompt", "hardness", "oe"):
            self.file_report(review)
        shutil.copy(REFERENCES / "Task_Template" / "05_Human_Time.md", self.task / "05_Human_Time.md")
        self.assertIsNone(taskfiles.artifact_hashes(self.task)["05_Human_Time.md"])
        self.assertEqual(self.states()["oe"], "passed")
        (self.task / "05_Human_Time.md").write_text(earlier + "OE 1 → Bucket A\n", encoding="utf-8")
        self.assertEqual(self.states()["oe"], "passed on an older version")

    def test_the_rerun_cascade(self):
        self.everything_passes()
        (self.task / "09_Rubrics.json").write_text(json.dumps(rubric()[:4], indent=1), encoding="utf-8")
        self.assertEqual([r for r, s in self.states().items() if s != "passed"], ["rubric"])
        self.assertFalse(self.status()["baseline"]["inside_the_bar"])                  # the numbers belong to the older rubric
        (self.task / "05_Human_Time.md").write_text("edited\n", encoding="utf-8")
        self.assertEqual([r for r, s in self.states().items() if s != "passed"], ["oe", "rubric"])        # /rubric from the edit before
        (self.task / "04_Prompt.txt").write_text("edited\n", encoding="utf-8")
        self.assertEqual([r for r, s in self.states().items() if s != "passed"], ["prompt", "hardness", "oe", "rubric"])
        (self.task / "01_Universe_Inject.sql").write_text("BEGIN;\n-- edited\nCOMMIT;\n", encoding="utf-8")
        self.assertEqual(set(self.states().values()), {"passed on an older version"})
        found = self.status()
        self.assertFalse(found["ready_to_submit"])
        self.assertIn("01_Universe_Inject.sql changed after /injection passed", found["next"])

    def test_an_oracle_events_edit_reopens_oe_only(self):
        self.everything_passes()                                                       # guideline 11 section 6: /rubric again only if the rubric changed
        (self.task / "08_Oracle_Events.md").write_text("edited\n", encoding="utf-8")
        self.assertEqual([r for r, s in self.states().items() if s != "passed"], ["oe"])
        self.assertTrue(self.status()["baseline"]["inside_the_bar"])

    def test_an_sql_edit_makes_the_baseline_numbers_stale(self):
        self.everything_passes()
        (self.task / "01_Universe_Inject.sql").write_text("BEGIN;\n-- edited\nCOMMIT;\n", encoding="utf-8")
        self.assertFalse(self.status()["baseline"]["inside_the_bar"])                  # four new runs are needed

    def test_putting_the_reviewed_bytes_back_restores_the_pass(self):
        self.everything_passes()
        (self.task / "04_Prompt.txt").write_text("edited\n", encoding="utf-8")
        self.assertEqual(self.states()["prompt"], "passed on an older version")
        (self.task / "04_Prompt.txt").write_text(FILES["04_Prompt.txt"], encoding="utf-8")
        self.assertEqual(self.states()["prompt"], "passed")

    def test_a_fail_and_the_round_after_it(self):
        self.write_files()
        self.file_report("injection")
        self.file_report("prompt", "FAIL", "\n### Issues Found\n\n| # | Issue | Severity |\n|---|---|---|\n| I1 | The prompt names a tool | Major |\n")
        found = self.status()
        self.assertEqual((self.states()["prompt"], found["stages"][1]["rounds"]), ("failed", 1))
        self.assertIn("/prompt failed", found["next"])
        (self.task / "04_Prompt.txt").write_text("a second made-up prompt\n", encoding="utf-8")
        self.assertEqual(self.states()["prompt"], "failed; edited since")
        self.file_report("prompt")
        found = self.status()
        self.assertEqual((self.states()["prompt"], found["stages"][1]["rounds"], found["stages"][1]["portal"]["round"]), ("passed", 2, 2))

    def test_a_pass_without_its_screen_is_not_ready(self):
        self.everything_passes()
        (self.task / "pass_screens" / "oe_pass.png").unlink()
        found = self.status()
        self.assertFalse(found["ready_to_submit"])
        self.assertIn("pass screen of /oe", found["next"])
        (self.task / "pass_screens" / "Screenshot does not say which.png").write_bytes(b"made-up screen")
        self.assertFalse(self.status()["ready_to_submit"])                             # "does" is not "oe"
        (self.task / "pass_screens" / "2_oe.png").write_bytes(b"made-up screen")
        self.assertTrue(self.status()["ready_to_submit"])

    def test_baseline_outside_the_bar_is_not_ready(self):
        self.everything_passes()
        self.baseline([[1, 1, 1, 1, 1]] * 4)
        found = self.status()
        self.assertEqual((found["baseline"]["inside_the_bar"], found["ready_to_submit"]), (False, False))
        self.assertIn("/create-difficulty", found["next"])

    def test_the_local_check_is_marked_when_the_file_moved_on(self):
        self.write_files()
        prompt_check.run("made_up_task", tasks_dir=self.tasks, references_dir=REFERENCES, learnings_dir=self.learn)
        self.assertTrue(self.status()["stages"][1]["local"]["current"])
        (self.task / "04_Prompt.txt").write_text("edited after the check\n", encoding="utf-8")
        found = self.status()
        self.assertFalse(found["stages"][1]["local"]["current"])
        self.assertIn("of an older file", gate.render(found))

    def test_status_writes_nothing(self):
        self.everything_passes()
        before = self.tree(self.tmp)
        self.status()
        gate.render(self.status())
        self.assertEqual(self.tree(self.tmp), before)

    def test_an_unknown_task(self):
        with self.assertRaises(taskfiles.TaskProblem):
            gate.status("no_such_task", self.tasks)


class Backtest(GateCase):
    def test_the_catalog_covers_every_tool_and_the_register_knows_every_rule(self):
        checks = backtest.catalog()
        ids = {r["id"] for r in register.load(self.learn / "rule_register.json")["rules"]}
        self.assertEqual({spec["rule"] for spec in checks.values()} - ids, set())
        for prefix in ("assignment", "inject.", "prompt.", "oe.", "time.", "rubric.", "precheck.", "baseline."):
            self.assertTrue(any(c.startswith(prefix) or spec["tool"].startswith(prefix) for c, spec in checks.items()), prefix)

    def pair(self, body, verdict="FAIL"):
        """A local rubric check of the made-up rubric, then a portal report on the same bytes."""
        rows = rubric() + [{"title": "The Agent does not post in #exec.", "category": "Outcome", "weight": 3, "justification": "j", "evidence": "e"}]
        (self.task / rubric_check.RUBRIC).write_text(json.dumps(rows, indent=1) + "\n" * (self.minute + 1), encoding="utf-8")   # new bytes each time
        rubric_check.run("made_up_task", tasks_dir=self.tasks, references_dir=REFERENCES, learnings_dir=self.learn)
        return self.file_report("rubric", verdict, body)

    NEGATIVE = "\n### Issues Found\n\n| # | Issue | Severity |\n|---|---|---|\n| R6 | Negative criterion: the row grades something the agent does not do; positive-only | Major |\n"

    def test_a_check_is_promoted_only_after_two_confirmations(self):
        record = self.pair(self.NEGATIVE)
        self.assertEqual([f["match"]["rule"] for f in record["findings"]], ["rubric.positive_only"])
        found = backtest.measure(self.learn)
        self.assertEqual((found["lines"], found["paired"]), (1, 1))
        self.assertEqual(found["reviews"]["rubric"]["agree"], 1)                       # the local check expected FAIL; the portal said FAIL
        self.assertEqual(found["checks"]["rubric.negative"], {"confirmed": 1, "false_alarm": 0, "missed": 0, "fired": 1})
        done, why = backtest.promote("rubric.negative", self.learn)
        self.assertFalse(done)
        self.assertIn("1 time(s); 2 are needed", why)
        self.pair(self.NEGATIVE)
        done, why = backtest.promote("rubric.negative", self.learn, now="2026-12-09T12:00:00Z")
        self.assertTrue(done, why)
        registry = taskfiles.checks_registry(self.learn)
        self.assertEqual(registry["checks"]["rubric.negative"]["mode"], "block")
        self.assertEqual(taskfiles.level_of("rubric.negative", "rule", registry), "block")
        result = rubric_check.run("made_up_task", tasks_dir=self.tasks, references_dir=REFERENCES, learnings_dir=self.learn)
        self.assertEqual(result["verdict"], "FAIL")                                    # it blocks from now on
        done, why = backtest.demote("rubric.negative", "the portal changed its rule", self.learn)
        self.assertTrue(done)
        self.assertEqual(taskfiles.level_of("rubric.negative", "rule", taskfiles.checks_registry(self.learn)), "warn")

    def test_a_false_alarm_keeps_a_check_a_warning(self):
        self.pair(self.NEGATIVE)
        self.pair(self.NEGATIVE)
        self.pair("", "PASS")                                                          # the portal passed a rubric the check flagged
        found = backtest.measure(self.learn)["checks"]["rubric.negative"]
        self.assertEqual((found["confirmed"], found["false_alarm"]), (2, 1))
        done, why = backtest.promote("rubric.negative", self.learn)
        self.assertFalse(done)
        self.assertIn("false alarm", why)

    def test_a_portal_finding_the_local_check_did_not_raise_is_counted_as_missed(self):
        (self.task / rubric_check.RUBRIC).write_text(json.dumps(rubric(), indent=1), encoding="utf-8")
        rubric_check.run("made_up_task", tasks_dir=self.tasks, references_dir=REFERENCES, learnings_dir=self.learn)
        self.file_report("rubric", "FAIL", self.NEGATIVE)
        found = backtest.measure(self.learn)
        self.assertEqual(found["checks"]["rubric.negative"]["missed"], 1)
        self.assertEqual(found["reviews"]["rubric"]["local_pass_portal_fail"], 1)

    def test_a_report_is_paired_with_its_own_stage_not_with_a_later_run_that_lists_the_same_file(self):
        self.write_files()
        (self.task / "04_Prompt.txt").write_text("a made-up line with the rubric word and gmail_send_message in it\n", encoding="utf-8")
        prompt_check.run("made_up_task", tasks_dir=self.tasks, references_dir=REFERENCES, learnings_dir=self.learn)
        self.baseline([[1, 1, 1, 0, 1]] * 4)                                           # a later run of another stage; it records the prompt's hash too
        record = self.file_report("prompt", "FAIL", "\n### Issues Found\n\n| # | Issue | Severity |\n|---|---|---|\n"
                                  "| I1 | Explicit Tool Mention: the prompt contains the tool name gmail_send_message | Major |\n")
        self.assertIn("prompt.tool_name", learnings.read_jsonl(self.learn / "predictions.jsonl")[-1]["local"]["checks"])
        found = backtest.measure(self.learn)
        self.assertEqual(found["reviews"]["prompt"], {"paired": 1, "agree": 1, "local_fail_portal_pass": 0, "local_pass_portal_fail": 0})
        self.assertEqual(found["checks"]["prompt.tool_name"], {"confirmed": 1, "false_alarm": 0, "missed": 0, "fired": 1})
        self.assertEqual(found["checks"]["baseline.all_fail_not_audited"]["fired"], 0)
        self.assertIsNone(taskfiles.check_for_hash(self.task, "04_Prompt.txt", record["reviewed"]["sha256"], "rubric"))

    def test_an_owner_rule_is_not_measured_against_the_portal(self):
        self.write_files()
        (self.task / "04_Prompt.txt").write_text("a made-up line \u2014 with an em dash in it\n", encoding="utf-8")
        local = prompt_check.run("made_up_task", tasks_dir=self.tasks, references_dir=REFERENCES, learnings_dir=self.learn)
        self.assertEqual((local["verdict"], local["predicts"]), ("FAIL", "PASS"))
        self.file_report("prompt")                                                     # the portal passes it: it does not check em dashes
        found = backtest.measure(self.learn)
        self.assertEqual(found["reviews"]["prompt"], {"paired": 1, "agree": 1, "local_fail_portal_pass": 0, "local_pass_portal_fail": 0})
        self.assertEqual(found["checks"]["prompt.em_dash"], {"confirmed": 0, "false_alarm": 0, "missed": 0, "fired": 1})
        done, why = backtest.promote("prompt.em_dash", self.learn)
        self.assertFalse(done)
        self.assertIn("owner's own rule", why)
        done, _ = backtest.demote("prompt.em_dash", "made-up reason for the test", self.learn)     # the owner can switch it off
        self.assertTrue(done)
        again = prompt_check.run("made_up_task", tasks_dir=self.tasks, references_dir=REFERENCES, learnings_dir=self.learn)
        self.assertEqual(again["verdict"], "WARN")

    def test_refusals(self):
        self.assertEqual(backtest.promote("no.such_check", self.learn)[0], False)
        self.assertIn("blocks already", backtest.promote("rubric.unreadable", self.learn)[1])
        self.assertEqual(backtest.demote("rubric.negative", "", self.learn)[0], False)
        self.assertFalse((self.learn / taskfiles.MODES).exists())

    def test_a_report_with_no_local_check_is_not_a_pair(self):
        self.write_files()
        self.file_report("prompt")
        found = backtest.measure(self.learn)
        self.assertEqual((found["lines"], found["paired"]), (1, 0))


class Archive(GateCase):
    def archive(self, *args, **kwargs):
        return task_archive.archive("made_up_task", *args, tasks_dir=self.tasks, learnings_dir=self.learn, now="2026-12-09T12:00:00Z", **kwargs)

    def test_an_unfinished_task_is_not_archived_as_submitted(self):
        self.write_files()
        before = self.tree(self.tmp)
        with self.assertRaises(task_archive.Refused) as refusal:
            self.archive()
        self.assertIn("not ready to submit", str(refusal.exception))
        with self.assertRaises(task_archive.Refused):
            self.archive("skipped")                                                    # no reason given
        with self.assertRaises(task_archive.Refused):
            self.archive("finished", "x")                                              # not one of the three outcomes
        self.assertEqual(self.tree(self.tmp), before)

    def test_a_submitted_task_moves_whole_and_opens_its_section(self):
        self.everything_passes()
        before = self.tree(self.task)
        target, block = self.archive()
        self.assertEqual(target, self.tasks / "_completed" / "made_up_task_2026-12-09")
        self.assertFalse(self.task.exists())
        self.assertEqual(self.tree(target), before)                                    # every file, byte for byte
        notes = (self.learn / "LEARNINGS.md").read_text(encoding="utf-8")
        self.assertIn("## made_up_task · S1 · attempt not recorded · 2026-12-09", notes)
        self.assertNotIn("No tasks recorded yet.", notes)
        self.assertIn("### 1. No round failed", block)
        self.assertEqual(learnings.check_learnings_md(notes), [])
        self.assertEqual(learnings.unfilled(notes), ["made_up_task · S1 · attempt not recorded · 2026-12-09 / lesson 1. No round failed: "
                                                     "Root cause, Fix that worked, General rule"])

    def test_one_lesson_per_round_that_did_not_pass_with_the_facts_filled_in(self):
        self.write_files()
        self.file_report("injection")
        failed = self.file_report("prompt", "FAIL", "\n### Issues Found\n\n| # | Issue | Severity |\n|---|---|---|\n| I1 | Explicit Tool Mention: the prompt contains the tool name gmail_send_message | Major |\n")
        self.file_report("prompt")
        target, block = self.archive("abandoned", "the storyline had too little data")
        self.assertIn("Archived as **abandoned**: the storyline had too little data", block)
        self.assertIn("Portal rounds: /injection 1, /prompt 2.", block)
        self.assertEqual(block.count("### "), 1)
        self.assertIn("- **Review:** /prompt round 1, FAIL", block)
        self.assertIn(f"`tasks/_completed/made_up_task_2026-12-09/{failed['file']}` (sha256 {failed['sha256'][:12]}), 1 finding(s); matched rules: prompt.no_tool_names", block)
        self.assertIn("- **What failed:** \n", block + "\n")                           # left for a person to write
        self.assertTrue((target / failed["file"]).is_file())
        self.assertEqual(len(learnings.unfilled((self.learn / "LEARNINGS.md").read_text(encoding="utf-8"))), 1)

    def test_a_second_archive_is_newest_first_and_an_existing_target_is_refused(self):
        self.write_files()
        self.archive("skipped", "first reason")
        made_up_task(self, "second_task", learnings=False)
        task_archive.archive("second_task", "skipped", "second reason", self.tasks, self.learn, now="2026-12-10T09:00:00Z")
        notes = (self.learn / "LEARNINGS.md").read_text(encoding="utf-8")
        self.assertLess(notes.index("## second_task"), notes.index("## made_up_task"))
        self.assertEqual(learnings.check_learnings_md(notes), [])
        made_up_task(self, "second_task", learnings=False)
        with self.assertRaises(task_archive.Refused):
            task_archive.archive("second_task", "skipped", "again", self.tasks, self.learn, now="2026-12-10T10:00:00Z")
        self.assertTrue((self.tasks / "second_task").is_dir())

    def test_a_learnings_file_without_its_marker_is_refused_before_anything_moves(self):
        self.write_files()
        (self.learn / "LEARNINGS.md").write_text("# notes with no marker line\n", encoding="utf-8")
        with self.assertRaises(task_archive.Refused):
            self.archive("skipped", "reason")
        self.assertTrue(self.task.is_dir())


if __name__ == "__main__":
    unittest.main()
