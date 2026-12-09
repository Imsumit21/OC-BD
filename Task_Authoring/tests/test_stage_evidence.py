"""Tests for tools/stage_evidence.py: content-addressed stage attestations (port plan, Phase 1)."""

import hashlib
import json
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import TempCase, made_up_task  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import common  # noqa: E402
import gate  # noqa: E402
import stage_evidence  # noqa: E402
import taskfiles  # noqa: E402


class StageEvidence(TempCase):
    def setUp(self):
        super().setUp()
        self.task, _root, _learn = made_up_task(self)
        self.label = "made_up_task"

    def check(self, stage):
        return taskfiles.save_check(self.task, stage, ["01_Universe_Inject.sql"], [], now="2026-12-09T00:00:00Z")

    def test_make_attests_and_addresses_by_content(self):
        self.check("inject")
        body, eid = stage_evidence.make(self.label, "injection", tasks_dir=self.tasks)
        self.assertEqual(eid, stage_evidence.evidence_id(body))
        self.assertEqual(body["label"], self.label)
        self.assertEqual(body["stage"], "injection")
        record = self.task / stage_evidence.FOLDER / f"{eid}.json"
        self.assertTrue(record.is_file())
        self.assertEqual(eid, record.name[:64])
        self.assertNotIn(str(self.tmp), json.dumps(body))                       # identity is the label, never a path

    def test_make_refuses_without_a_local_check(self):
        with self.assertRaises(stage_evidence.EvidenceProblem):
            stage_evidence.make(self.label, "prompt", tasks_dir=self.tasks)

    def test_validate_reports_current_then_stale_then_current_again(self):
        self.check("inject")
        stage_evidence.make(self.label, "injection", tasks_dir=self.tasks)
        states = {v["stage"]: v for v in stage_evidence.validate(self.label, tasks_dir=self.tasks)}
        self.assertEqual(states["injection"]["state"], "current")
        self.assertEqual(states["prompt"]["state"], "none")
        sql = self.task / "01_Universe_Inject.sql"
        original = sql.read_bytes()
        sql.write_bytes(original + b"\n-- edited\n")
        states = {v["stage"]: v for v in stage_evidence.validate(self.label, tasks_dir=self.tasks)}
        self.assertEqual(states["injection"]["state"], "stale")
        sql.write_bytes(original)                                              # hash-only: restoring the bytes restores the attestation
        states = {v["stage"]: v for v in stage_evidence.validate(self.label, tasks_dir=self.tasks)}
        self.assertEqual(states["injection"]["state"], "current")

    def test_a_forged_body_does_not_attest(self):
        self.check("inject")
        _body, eid = stage_evidence.make(self.label, "injection", tasks_dir=self.tasks)
        record = self.task / stage_evidence.FOLDER / f"{eid}.json"
        body = json.loads(record.read_text(encoding="utf-8"))
        body["files"] = {name: "f" * 64 for name in body["files"]}             # forged PASS over fake hashes
        record.write_text(json.dumps(body, indent=1), encoding="utf-8")
        states = {v["stage"]: v for v in stage_evidence.validate(self.label, tasks_dir=self.tasks)}
        self.assertEqual(states["injection"]["state"], "corrupt")

    def test_unknown_stage_refused(self):
        with self.assertRaises(stage_evidence.EvidenceProblem):
            stage_evidence.make(self.label, "nonsense", tasks_dir=self.tasks)

    def test_role_review_records_the_self_review_and_the_records_it_covers(self):
        self.check("inject")
        review = self.task / "Working_Files/self_review/injection.md"
        review.parent.mkdir(parents=True, exist_ok=True)
        review.write_text("## Self-review\n\nthe strongest case this passes wrongly: none found in the slice\n",
                          encoding="utf-8")
        decision = self.task / taskfiles.DECISION_MAP
        decision.parent.mkdir(parents=True, exist_ok=True)
        decision.write_text("# Decision map\n\n1. The ask\n\n## Records\n\nslack.slack_messages  abc  # note\n", encoding="utf-8")
        store = stage_evidence.role_review(self.label, "injection", "the contributor", tasks_dir=self.tasks)
        entry = store["role_reviews"]["injection"]
        self.assertEqual(entry["reviewer"], "the contributor")
        self.assertEqual(entry["source_ids"], ["slack.slack_messages abc"])
        self.assertEqual(entry["rationale_hash"], common.sha256_file(review))
        self.assertEqual(entry["artifact"], "01_Universe_Inject.sql")
        self.assertEqual(entry["artifact_hash"], common.sha256_file(self.task / "01_Universe_Inject.sql"))
        on_disk = (self.task / stage_evidence.EVIDENCE_FILE)
        self.assertTrue(on_disk.is_file())

    def test_role_review_refuses_without_a_self_review(self):
        with self.assertRaises(stage_evidence.EvidenceProblem):
            stage_evidence.role_review(self.label, "prompt", "the contributor", tasks_dir=self.tasks)


class GateEvidenceChannel(TempCase):
    def setUp(self):
        super().setUp()
        self.task, _root, _learn = made_up_task(self)
        self.label = "made_up_task"

    def without_evidence(self):
        found = gate.status(self.label, tasks_dir=self.tasks)
        return {k: v for k, v in found.items() if k != "stages"}, \
               [{k: v for k, v in s.items() if k != "evidence"} for s in found["stages"]]

    def test_rule_h_output_is_identical_without_the_evidence_field(self):
        baseline = self.without_evidence()
        folder = self.task / gate.EVIDENCE
        folder.mkdir(parents=True)
        forged = {"schema": 1, "kind": "stage-evidence-v1", "label": self.label, "attempt_id": None,
                  "stage": "injection", "made_at": "2026-12-09T00:00:00Z",
                  "check": {"stage": "inject", "verdict": "PASS", "predicts": None, "at": None, "checks": []},
                  "files": {"01_Universe_Inject.sql": "f" * 64}, "files_digest": "f" * 64}
        eid = hashlib.sha256(json.dumps(forged, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        (folder / f"{eid}.json").write_text(json.dumps(forged), encoding="utf-8")
        (folder / "index.json").write_text(json.dumps({"schema": 1, "entries": [{"stage": "injection", "evidence_id": eid}]}),
                                           encoding="utf-8")
        self.assertEqual(baseline, self.without_evidence())                   # Rule H: only the evidence field is added
        found = gate.status(self.label, tasks_dir=self.tasks)
        self.assertIn("evidence", found["stages"][0])

    def test_status_ignores_evidence_for_the_next_step(self):
        baseline = gate.status(self.label, tasks_dir=self.tasks)
        folder = self.task / gate.EVIDENCE
        folder.mkdir(parents=True)
        (folder / "index.json").write_text(json.dumps({"schema": 1, "entries": [{"stage": "injection", "evidence_id": "abc"}]}),
                                           encoding="utf-8")
        found = gate.status(self.label, tasks_dir=self.tasks)
        self.assertEqual(baseline["ready_to_submit"], found["ready_to_submit"])
        self.assertEqual(baseline["next"], found["next"])


if __name__ == "__main__":
    unittest.main()
