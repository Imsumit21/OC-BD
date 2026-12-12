"""The '## Records' lines of a decision map: an id may carry a '#' of its own (a GitHub review or event)."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import taskfiles  # noqa: E402


class RecordLines(unittest.TestCase):
    def read(self, *lines):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / taskfiles.DECISION_MAP
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("# Decision map\n\n## Records\n\n" + "\n".join(lines) + "\n", encoding="utf-8")
            return taskfiles.records(tmp)

    def test_a_github_id_keeps_its_own_hashes(self):
        found, problems = self.read("github.github_reviews  Quillfern Systems/Quillfern Systems#587#rev_5  # seed, Anthony's review",
                                    "github.github_pull_requests  Quillfern Systems/tallowin-dbt#30  # base, the models pull request")
        self.assertEqual(problems, [])
        self.assertEqual([r["id"] for r in found], ["Quillfern Systems/Quillfern Systems#587#rev_5", "Quillfern Systems/tallowin-dbt#30"])
        self.assertEqual(found[0]["note"], "seed, Anthony's review")

    def test_a_plain_id_with_and_without_a_note(self):
        found, problems = self.read("slack.slack_messages  4bab9f994754a0b22248038aa70106a6  # seed, the ask",
                                    "linear.linear_issues  5bf093c5-fe2d-42ef-b737-4008b0301eb3",
                                    "- `gmail.gmail_messages` `john@example.com/<CACX=x@yahoo.com>`  # base, a mail")
        self.assertEqual(problems, [])
        self.assertEqual([r["id"] for r in found], ["4bab9f994754a0b22248038aa70106a6", "5bf093c5-fe2d-42ef-b737-4008b0301eb3", "john@example.com/<CACX=x@yahoo.com>"])
        self.assertEqual([r["note"] for r in found], ["seed, the ask", "", "base, a mail"])


if __name__ == "__main__":
    unittest.main()
