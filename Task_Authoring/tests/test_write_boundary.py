"""The write boundary (port plan review M2): submitted files stay clean, and stage tools write only inside Working_Files/.

A submitted file is one the task builder reads: the SQL, reference files, the error/async config, the prompt,
the human time, the Oracle Events, the rubric export and the all-fail audit. Nothing the pipeline writes, pastes
or attests may ever land in one, and the marker words of the certification loop (STAGE GATE, [PASS], Self-review)
are forbidden there.
"""

import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import REFERENCES, TEMPLATE, TempCase, made_up_task  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import prompt_check  # noqa: E402
import task_inject  # noqa: E402

BUNDLE = Path(__file__).resolve().parent.parent
SUBMITTED = ("01_Universe_Inject.sql", "03_Error_Async_Config.txt", "04_Prompt.txt", "05_Human_Time.md",
             "08_Oracle_Events.md", "09_Rubrics.json", "11_AllFail_Audit.md")
MARKERS = ("STAGE GATE", "[PASS]", "Self-review", "LOCAL, not a portal verdict")


class SubmittedFiles(TempCase):
    def test_the_template_and_every_task_keep_the_markers_out_of_submitted_files(self):
        roots = [TEMPLATE] + [p for p in sorted((BUNDLE / "tasks").iterdir()) if p.is_dir() and not p.name.startswith("_")]
        checked = 0
        for root in roots:
            for name in SUBMITTED:
                path = root / name
                if not path.is_file() or not path.stat().st_size:
                    continue
                text = path.read_text(encoding="utf-8", errors="replace")
                for marker in MARKERS:
                    self.assertNotIn(marker, text, f"{path} holds {marker!r}")
                checked += 1
            for extra in (root / "02_Reference_Files").rglob("*"):
                if extra.is_file():
                    for marker in MARKERS:
                        self.assertNotIn(marker, extra.read_text(encoding="utf-8", errors="replace"), str(extra))
        self.assertGreater(checked, 0)

    def test_stage_tools_write_only_inside_working_files(self):
        task, root, learn = made_up_task(self)
        (task / "04_Prompt.txt").write_text("plain prompt for the boundary test, asking about the scoreboard sheet\n",
                                            encoding="utf-8")
        before = self.tree(task)
        task_inject.run("made_up_task", tasks_dir=self.tasks, universe_root=root, references_dir=REFERENCES,
                        learnings_dir=learn, now="2026-12-09T00:00:00Z")
        prompt_check.run("made_up_task", tasks_dir=self.tasks, references_dir=REFERENCES, learnings_dir=learn,
                         now="2026-12-09T00:00:00Z")
        after = self.tree(task)
        for path in after:
            if path not in before:
                self.assertTrue(path.startswith("Working_Files/"), f"{path} was created outside Working_Files/")
        for path in before:
            if path not in after and path.startswith(("Working_Files/",)):
                continue
            self.assertEqual(before[path], after.get(path), f"{path} changed")


if __name__ == "__main__":
    unittest.main()
