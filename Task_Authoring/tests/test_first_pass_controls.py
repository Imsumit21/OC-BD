"""Tests for tools/first_pass_controls.py: the stage gate's checks, in warn mode from the start."""

import json
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import TempCase, made_up_task  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import backtest  # noqa: E402
import common  # noqa: E402
import first_pass_controls  # noqa: E402
import stage_gate  # noqa: E402
import taskfiles  # noqa: E402


class FirstPassControls(TempCase):
    def setUp(self):
        super().setUp()
        self.task, _root, _learn = made_up_task(self)
        self.label = "made_up_task"

    def test_the_policy_holds_constants_only(self):
        path = common.REFERENCES / "first_pass_policy.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertNotIn("modes", data)                                     # modes live in check_modes.json only
        self.assertEqual(data["schema"], "first-pass-policy-v1")
        loaded = first_pass_controls.policy()
        self.assertEqual(loaded["constants"]["promote_min_confirmations"], 2)
        self.assertEqual(first_pass_controls.policy(self.tmp / "absent.json")["constants"],
                         {"promote_min_confirmations": 2})                  # a missing file cannot crash

    def test_every_first_pass_check_starts_as_a_warn(self):
        found_modes = first_pass_controls.modes(learnings_dir=self.learnings)  # no check_modes.json here
        self.assertEqual(found_modes, {check: "warn" for check in stage_gate.CHECKS})

        found = first_pass_controls.check_stage("prompt", self.label, tasks_dir=self.tasks, learnings_dir=self.learnings)
        self.assertEqual(found["verdict"], "WARN")
        self.assertEqual({item["check"] for item in found["findings"]}, set(stage_gate.CHECKS))
        for item in found["findings"]:
            self.assertEqual(item["level"], "warn")
            self.assertIn(first_pass_controls.SUFFIX, item["message"])

    def test_a_mode_in_check_modes_json_blocks_without_the_suffix(self):
        registry = {"schema": 1, "checks": {"gate.chain_current": {"mode": "block"}}}
        (self.learnings / taskfiles.MODES).write_text(json.dumps(registry), encoding="utf-8")
        self.assertEqual(first_pass_controls.modes(learnings_dir=self.learnings)["gate.chain_current"], "block")

        found = first_pass_controls.check_stage("prompt", self.label, tasks_dir=self.tasks, learnings_dir=self.learnings)
        mine = [item for item in found["findings"] if item["check"] == "gate.chain_current"]
        self.assertTrue(mine)
        for item in mine:
            self.assertEqual(item["level"], "block")
            self.assertNotIn(first_pass_controls.SUFFIX, item["message"])

    def test_a_broken_helper_does_not_take_the_first_pass_down(self):
        with mock.patch.object(stage_gate, "chain_findings", side_effect=RuntimeError("boom")):
            found = first_pass_controls.check_stage("prompt", self.label, tasks_dir=self.tasks, learnings_dir=self.learnings)
        broken = [item for item in found["findings"] if item["check"] == "gate.chain_current"]
        self.assertEqual(len(broken), 1)
        self.assertEqual(broken[0]["level"], "warn")
        self.assertIn("boom", broken[0]["message"])
        self.assertIn(first_pass_controls.SUFFIX, broken[0]["message"])
        self.assertEqual(broken[0]["rule"], stage_gate.CHECKS["gate.chain_current"][0])

    @unittest.skipUnless(any(spec.get("tool", "").startswith("stage_gate") for spec in backtest.catalog().values()),
                         "catalog wiring lands in the parent session")
    def test_every_gate_check_is_in_the_backtest_catalog(self):
        self.assertLessEqual(set(stage_gate.CHECKS), set(backtest.catalog()))


if __name__ == "__main__":
    unittest.main()
