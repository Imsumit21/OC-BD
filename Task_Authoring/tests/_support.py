"""Shared set-up for the Task_Authoring tests. Standard library only.

    python3 -I -m unittest discover -s Task_Authoring/tests          every test
    python3 -I Task_Authoring/tests/test_assignment.py               one file

The tests read the real reference documents (that is the point: they pin what the documents say) and
write only inside a temporary folder. They need no universe data: a slice folder is faked with a
slice.json and an empty search.sqlite.

Every fixture under fixtures/ is MADE UP and says so in its first lines. There is no real assignment
and no real portal report in this repository yet.
"""

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
BUNDLE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BUNDLE / "tools"))

FIXTURES = Path(__file__).resolve().parent / "fixtures"
REFERENCES = BUNDLE / "references"
TEMPLATE = REFERENCES / "Task_Template"
REGISTER = BUNDLE / "learnings" / "rule_register.json"
ASSIGNMENT = FIXTURES / "assignment_s1_MADE_UP.md"
CUTOFFS = {"S1": "2021-04-18 01:55:00+00", "S2": "2022-05-25 16:35:00+00", "S3": "2023-04-12 15:00:00+00",
           "S4": "2024-04-07 20:06:00+00", "S5": "2025-07-14 14:21:00+00"}


class TempCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="task-authoring-test-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.tasks = self.tmp / "tasks"
        self.learnings = self.tmp / "learnings"

    def universe(self, *slices, cutoff=None, database=True):
        """A stand-in for universe_export/ holding the named slices."""
        root = self.tmp / "universe_export"
        for name in slices:
            folder = root / f"py9-s{name[1]}"
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "slice.json").write_text(json.dumps({
                "universe": "py9" if name == "S5" else f"py9-s{name[1]}", "cutoff": cutoff or CUTOFFS[name]}))
            if database:
                (folder / "search.sqlite").write_bytes(b"")
        root.mkdir(parents=True, exist_ok=True)
        return root

    def fresh_learnings(self):
        """A private copy of the register, so no test writes into the real learnings folder."""
        self.learnings.mkdir(parents=True, exist_ok=True)
        shutil.copy(REGISTER, self.learnings / "rule_register.json")
        return self.learnings

    def tree(self, folder):
        return {str(p.relative_to(folder)): p.read_bytes() for p in sorted(Path(folder).rglob("*")) if p.is_file()}
