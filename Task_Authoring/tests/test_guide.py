"""The contributor guide (Task_Authoring/Guide/) against the skills and tools it describes.

A guide that names a command, a tool, a flag or a rule that does not exist sends a contributor down a dead end,
so each of those is checked here against the real thing."""

import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import BUNDLE  # noqa: E402

sys.path.insert(0, str(BUNDLE / "skills"))
import install  # noqa: E402
import register  # noqa: E402
import task_baseline  # noqa: E402

GUIDE = BUNDLE / "Guide"
PAGES = ("00_Start_Here.md", "How_To_Author_A_Task.md", "Manual_Commands.md")
WORKSPACE = BUNDLE.parent
COMMAND = re.compile(r"(?<![\w/.-])/((?:create|task)-[a-z]+(?:-[a-z]+)*)")


class Guide(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skills = set(install.skills_in(BUNDLE / "skills"))
        cls.pages = {name: (GUIDE / name).read_text(encoding="utf-8") for name in PAGES}

    def test_every_skill_is_in_every_page(self):
        for page, text in self.pages.items():
            named = set(COMMAND.findall(text))
            self.assertEqual(self.skills - named, set(), f"{page} does not mention these skills")

    def test_no_document_or_tool_names_a_command_that_is_not_a_skill(self):
        files = [GUIDE / name for name in PAGES] + [BUNDLE / "README.md", BUNDLE / "PLAN.md", BUNDLE / "learnings" / "README.md",
                                                    WORKSPACE / "CLAUDE.md", WORKSPACE / "README.md"]
        files += sorted((BUNDLE / "skills").glob("*/SKILL.md")) + sorted((BUNDLE / "tools").glob("*.py"))
        files += sorted((BUNDLE / "references" / "Task_Template").rglob("*.md")) + [BUNDLE / "tasks" / "README.md"]
        for path in files:
            for name in COMMAND.findall(path.read_text(encoding="utf-8")):
                self.assertIn(name, self.skills, f"{path.relative_to(WORKSPACE)} names /{name}")

    def test_every_tool_and_flag_shown_exists(self):
        shown = 0
        for page, text in self.pages.items():
            for where, tool, rest in re.findall(r"python3 -I (\$T|Task_Authoring/tools|Task_Authoring/skills)/(\w+\.py)([^\n#]*)", text):
                folder = BUNDLE / ("skills" if where.endswith("skills") else "tools")
                self.assertTrue((folder / tool).is_file(), f"{page}: {tool}")
                source = (folder / tool).read_text(encoding="utf-8")
                for flag in re.findall(r"(?<![\w-])--[a-z][a-z-]+", rest):
                    self.assertIn(f'"{flag}"', source, f"{page}: {tool} {flag}")
                    shown += 1
            for tool in re.findall(r"universe_export/tools/(\w+\.py)", text):
                self.assertTrue((WORKSPACE / "universe_export" / "tools" / tool).is_file(), f"{page}: {tool}")
        self.assertGreater(shown, 20)                                 # the pattern still finds the command lines

    def test_every_rule_and_conflict_cited_is_in_the_register(self):
        data = register.load(BUNDLE / "learnings" / "rule_register.json")
        rules, conflicts = {r["id"] for r in data["rules"]}, {c["id"] for c in data["conflicts"]}
        for page, text in self.pages.items():
            for rule in re.findall(r"register\.py show ([a-z_]+\.[a-z_]+)", text):
                self.assertIn(rule, rules, f"{page}: {rule}")
            for conflict in re.findall(r"`(bucket-zero|negative-criteria|oe-nonfail|thread-reply-trap)`", text):
                self.assertIn(conflict, conflicts, f"{page}: {conflict}")

    def test_the_bars_are_the_ones_the_tool_applies(self):
        average, passes = f"{task_baseline.AVERAGE_CAP:.0%}", f"{task_baseline.PASS_CAP:.0%}"
        self.assertEqual((average, passes), ("80%", "26%"))
        for page, text in self.pages.items():
            self.assertIn(average, text, page)
            self.assertIn(passes, text, page)

    def test_the_guide_says_who_writes_the_hand_written_files(self):
        flow = self.pages["How_To_Author_A_Task.md"]
        for name in ("04_Prompt.txt", "08_Oracle_Events.md", "05_Human_Time.md", "09_Rubrics.json"):
            row = next(line for line in flow.splitlines() if line.startswith("|") and name in line and "**You" in line)
            self.assertNotIn("Claude may draft", row, name)
        start = self.pages["00_Start_Here.md"]
        self.assertIn("There is no `draft` in PY-9", start)

    def test_files_the_guide_points_to_exist(self):
        for page, text in self.pages.items():
            for name in re.findall(r"`(Guide/\w+\.md|PLAN\.md|learnings/\w+\.md|references/Docs/Prior_Pipeline/LESSONS\.md|references/Task_Template/README\.md)`", text):
                self.assertTrue((BUNDLE / name).is_file(), f"{page}: {name}")
            for name in re.findall(r"`(universe_export/README\.md)`", text):
                self.assertTrue((WORKSPACE / name).is_file(), f"{page}: {name}")


if __name__ == "__main__":
    unittest.main()
