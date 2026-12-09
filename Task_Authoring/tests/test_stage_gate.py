"""Tests for tools/stage_gate.py: a LOCAL pass block per stage, the chain, and the paste contract."""

import json
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import TempCase, made_up_task  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import stage_gate  # noqa: E402
import taskfiles  # noqa: E402

SELF_REVIEW = "Working_Files/self_review"
SQL, PROMPT = "01_Universe_Inject.sql", "04_Prompt.txt"
NOW = "2026-12-09T00:00:00Z"


class StageGate(TempCase):
    def setUp(self):
        super().setUp()
        self.task, _root, _learn = made_up_task(self)
        self.label = "made_up_task"

    def review_file(self, stage="injection"):
        return self.task / SELF_REVIEW / f"{stage}.md"

    def write_self_review(self, stage="injection"):
        path = self.review_file(stage)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("## Self-review\n\nThe strongest case against this stage's judgements.\n", encoding="utf-8")
        return path

    def check(self, stage="inject", files=(SQL,), findings=None):
        return taskfiles.save_check(self.task, stage, list(files), findings or [], now=NOW)

    def ids(self, run):
        return [item["check"] for item in run["findings"]]


class RunAndPaste(StageGate):
    def test_without_a_local_check_the_gate_fails(self):
        run = stage_gate.gate_run(self.label, "injection", tasks_dir=self.tasks)
        self.assertEqual(run["verdict"], "FAIL")
        self.assertIn("gate.no_check", self.ids(run))
        self.assertIsNone(run["check"])
        self.assertIsNone(run["pasted"])

    def test_a_clean_stage_passes_and_paste_writes_one_block_in_working_files(self):
        self.check()
        self.write_self_review()
        run = stage_gate.gate_run(self.label, "injection", tasks_dir=self.tasks)
        self.assertEqual(run["verdict"], "PASS")
        self.assertFalse(run["pasted"])                                    # a block is not there yet

        before = self.tree(self.task)
        done, message = stage_gate.paste(self.label, "injection", tasks_dir=self.tasks)
        self.assertTrue(done, message)
        after = self.tree(self.task)
        changed = {name for name in set(before) | set(after) if before.get(name) != after.get(name)}
        self.assertEqual(changed, {f"{SELF_REVIEW}/injection.md"})         # nothing outside Working_Files/

        text = self.review_file().read_text(encoding="utf-8")
        self.assertIn("## Self-review", text)
        self.assertIn("\n```\n", text)
        self.assertIn("STAGE GATE injection: LOCAL PASS", text)
        self.assertIn("LOCAL, not a portal verdict", text)
        self.assertEqual(text.count("STAGE GATE injection:"), 1)
        block = stage_gate.latest_block(self.task, "injection")
        self.assertIsNotNone(block)
        self.assertEqual(block["files"], run["check"]["files"])
        self.assertEqual([name for name in block["files"]], sorted(block["files"]))

    def test_paste_is_idempotent_and_a_rerun_finds_no_block_finding(self):
        self.check()
        self.write_self_review()
        self.assertTrue(stage_gate.paste(self.label, "injection", tasks_dir=self.tasks)[0])
        self.assertTrue(stage_gate.paste(self.label, "injection", tasks_dir=self.tasks)[0])
        text = self.review_file().read_text(encoding="utf-8")
        self.assertEqual(text.count("STAGE GATE injection:"), 1)
        self.assertEqual(len(stage_gate.parse_blocks(text)), 1)

        run = stage_gate.gate_run(self.label, "injection", tasks_dir=self.tasks)
        self.assertEqual(run["verdict"], "PASS")
        self.assertNotIn("gate.local_block", self.ids(run))
        self.assertTrue(run["pasted"])

    def test_an_edit_after_paste_fails_the_check_and_stales_the_chain(self):
        self.check()
        self.write_self_review()
        self.assertTrue(stage_gate.paste(self.label, "injection", tasks_dir=self.tasks)[0])
        with open(self.task / SQL, "a", encoding="utf-8") as handle:
            handle.write("\n-- edited after the block was pasted\n")

        run = stage_gate.gate_run(self.label, "injection", tasks_dir=self.tasks)
        self.assertEqual(run["verdict"], "FAIL")
        self.assertIn("gate.stale_check", self.ids(run))
        self.assertIn("gate.local_block", self.ids(run))                   # the pasted block is of older bytes

        self.check("prompt", [SQL, PROMPT])                                # prompt's own check is of today's SQL
        prompt = stage_gate.gate_run(self.label, "prompt", tasks_dir=self.tasks)
        self.assertIn("gate.chain_current", self.ids(prompt))              # injection's block no longer matches

    def test_a_warn_finding_in_the_local_check_makes_the_gate_warn(self):
        self.check(findings=[taskfiles.finding("madeup.read", "qc.made_up", "warn", "something to read")])
        self.write_self_review()
        run = stage_gate.gate_run(self.label, "injection", tasks_dir=self.tasks)
        self.assertEqual(run["verdict"], "WARN")
        self.assertIn("madeup.read", self.ids(run))

    def test_the_verdict_and_the_block_do_not_depend_on_the_self_review_bytes(self):
        self.check()
        path = self.write_self_review()
        first = stage_gate.gate_run(self.label, "injection", tasks_dir=self.tasks)
        self.assertTrue(stage_gate.paste(self.label, "injection", tasks_dir=self.tasks)[0])
        second = stage_gate.gate_run(self.label, "injection", tasks_dir=self.tasks)
        self.assertEqual(first["verdict"], second["verdict"])

        before = stage_gate.block_text(self.label, "injection", second["check"]["files"], second["check"], made_at=NOW)
        with open(path, "a", encoding="utf-8") as handle:
            handle.write("\nmore notes, and no block of their own.\n")
        third = stage_gate.gate_run(self.label, "injection", tasks_dir=self.tasks)
        after = stage_gate.block_text(self.label, "injection", third["check"]["files"], third["check"], made_at=NOW)
        self.assertEqual(second["verdict"], third["verdict"])
        self.assertEqual(before, after)                                    # the block hashes the check's files only
        self.assertEqual(third["verdict"], "PASS")

    def test_a_file_name_with_a_space_round_trips_through_the_block(self):
        self.check()
        self.write_self_review("injection")
        self.assertTrue(stage_gate.paste(self.label, "injection", tasks_dir=self.tasks)[0])
        self.check("prompt", [SQL, PROMPT])
        self.write_self_review("prompt")
        self.assertTrue(stage_gate.paste(self.label, "prompt", tasks_dir=self.tasks)[0])
        run_file = self.task / "Working_Files/runs/run 1.json"
        run_file.parent.mkdir(parents=True, exist_ok=True)
        run_file.write_text(json.dumps({"made": "up"}), encoding="utf-8")
        self.check("precheck", [SQL, "Working_Files/runs/run 1.json"])
        self.write_self_review("hardness")

        done, message = stage_gate.paste(self.label, "hardness", tasks_dir=self.tasks)
        self.assertTrue(done, message)
        block = stage_gate.latest_block(self.task, "hardness")
        self.assertIn("Working_Files/runs/run 1.json", block["files"])
        rerun = stage_gate.gate_run(self.label, "hardness", tasks_dir=self.tasks)
        self.assertEqual(rerun["verdict"], "PASS")
        self.assertNotIn("gate.local_block", self.ids(rerun))

    def test_an_unknown_stage_is_refused(self):
        with self.assertRaises(stage_gate.StageGateProblem):
            stage_gate.gate_run(self.label, "nonsense", tasks_dir=self.tasks)
        with self.assertRaises(stage_gate.StageGateProblem):
            stage_gate.paste(self.label, "nonsense", tasks_dir=self.tasks)


class CounterReadingMinimum(StageGate):
    """The object-derived minimum: every decision-map record, OE Expected value and rubric parent needs an entry."""

    def test_a_self_review_missing_entries_warns_and_lists_them(self):
        self.check("inject")
        decision = self.task / taskfiles.DECISION_MAP
        decision.parent.mkdir(parents=True, exist_ok=True)
        decision.write_text("# Decision map\n\n1. The ask\n\n## Records\n\nslack.slack_messages  abc  # note\n", encoding="utf-8")
        (self.task / "08_Oracle_Events.md").write_text("OE 1 reads the scoreboard\nExpected: 5 of 5\nTime: Bucket B\n", encoding="utf-8")
        (self.task / "09_Rubrics.json").write_text(json.dumps([{"title": "The Agent reads the scoreboard", "weight": 0}]), encoding="utf-8")
        review = self.review_file("injection")
        review.parent.mkdir(parents=True, exist_ok=True)
        review.write_text("## Self-review\n\n- record slack.slack_messages abc: nothing contradicts it\n", encoding="utf-8")
        run = stage_gate.gate_run(self.label, "injection", tasks_dir=self.tasks)
        finding = next(f for f in run["findings"] if f["check"] == "gate.self_review")
        self.assertEqual(finding["level"], "warn")
        self.assertIn("OE 1", finding["message"])
        self.assertIn("reads the scoreboard", finding["message"])
        self.assertEqual(run["verdict"], "WARN")

    def test_a_complete_self_review_covers_every_object(self):
        self.check("inject")
        decision = self.task / taskfiles.DECISION_MAP
        decision.parent.mkdir(parents=True, exist_ok=True)
        decision.write_text("# Decision map\n\n1. The ask\n\n## Records\n\nslack.slack_messages  abc  # note\n", encoding="utf-8")
        (self.task / "08_Oracle_Events.md").write_text("OE 1 reads the scoreboard\nExpected: 5 of 5\nTime: Bucket B\n", encoding="utf-8")
        (self.task / "09_Rubrics.json").write_text(json.dumps([{"title": "The Agent reads the scoreboard", "weight": 0}]), encoding="utf-8")
        review = self.review_file("injection")
        review.parent.mkdir(parents=True, exist_ok=True)
        review.write_text("## Self-review\n\n- record slack.slack_messages abc: holds\n- expected OE 1: matches the ledger\n"
                          "- parent The Agent reads the scoreboard: one answer only\n", encoding="utf-8")
        run = stage_gate.gate_run(self.label, "injection", tasks_dir=self.tasks)
        self.assertNotIn("gate.self_review", {f["check"] for f in run["findings"] if f["level"] != "info"})


if __name__ == "__main__":
    unittest.main()
