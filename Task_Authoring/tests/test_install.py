"""The skill install script, in a temporary workspace, and the two real skill definitions."""

import importlib.util
import os
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import BUNDLE, TempCase  # noqa: E402

spec = importlib.util.spec_from_file_location("skills_install", BUNDLE / "skills" / "install.py")
install = importlib.util.module_from_spec(spec)
spec.loader.exec_module(install)


class Install(TempCase):
    def setUp(self):
        super().setUp()
        self.ws = self.tmp / "workspace"
        for name in ("alpha", "beta"):
            folder = self.ws / "Task_Authoring" / "skills" / name
            folder.mkdir(parents=True)
            (folder / "SKILL.md").write_text(f"---\nname: {name}\ndescription: \"test\"\n---\n")
        self.links = self.ws / ".claude" / "skills"

    def test_links_are_relative_and_resolve(self):
        summary = install.install(self.ws)
        self.assertEqual((summary["linked"], summary["already_linked"]), (["alpha", "beta"], []))
        for name in ("alpha", "beta"):
            link = self.links / name
            self.assertEqual(os.readlink(link), os.path.join("..", "..", "Task_Authoring", "skills", name))
            self.assertTrue((link / "SKILL.md").is_file())

    def test_running_again_changes_nothing(self):
        install.install(self.ws)
        summary = install.install(self.ws)
        self.assertEqual((summary["linked"], summary["already_linked"]), ([], ["alpha", "beta"]))

    def test_dry_run_creates_nothing(self):
        summary = install.install(self.ws, dry_run=True)
        self.assertEqual(summary["linked"], ["alpha", "beta"])
        self.assertFalse((self.ws / ".claude").exists())

    def test_a_taken_name_stops_everything(self):
        (self.links / "beta").mkdir(parents=True)
        (self.links / "beta" / "SKILL.md").write_text("someone else's skill")
        with self.assertRaisesRegex(install.Refused, "was not made by this script"):
            install.install(self.ws)
        self.assertFalse((self.links / "alpha").exists())
        self.assertEqual((self.links / "beta" / "SKILL.md").read_text(), "someone else's skill")

    def test_other_peoples_links_are_left_alone(self):
        official = self.ws / "claude" / "skills" / "prompt"
        official.mkdir(parents=True)
        self.links.mkdir(parents=True)
        (self.links / "prompt").symlink_to(Path("..") / ".." / "claude" / "skills" / "prompt")
        install.install(self.ws)
        install.install(self.ws, uninstall=True)
        self.assertEqual(sorted(p.name for p in self.links.iterdir()), ["prompt"])

    def test_uninstall_removes_only_its_own_links(self):
        install.install(self.ws)
        summary = install.install(self.ws, uninstall=True)
        self.assertEqual(summary["removed"], ["alpha", "beta"])
        self.assertEqual(list(self.links.iterdir()), [])
        self.assertTrue((self.ws / "Task_Authoring" / "skills" / "alpha" / "SKILL.md").is_file())

    def test_a_removed_skill_leaves_no_dangling_link(self):
        install.install(self.ws)
        (self.ws / "Task_Authoring" / "skills" / "beta" / "SKILL.md").unlink()
        (self.ws / "Task_Authoring" / "skills" / "beta").rmdir()
        summary = install.install(self.ws)
        self.assertEqual(summary["stale_removed"], ["beta"])
        self.assertEqual(sorted(p.name for p in self.links.iterdir()), ["alpha"])

    def test_a_linked_claude_folder_is_refused(self):
        outside = self.tmp / "outside"
        outside.mkdir()
        (self.ws / ".claude").symlink_to(outside)
        with self.assertRaisesRegex(install.Refused, "is a link"):
            install.install(self.ws)
        self.assertEqual(list(outside.iterdir()), [])

    def test_front_matter_name_must_match_the_folder(self):
        (self.ws / "Task_Authoring" / "skills" / "alpha" / "SKILL.md").write_text("---\nname: other\n---\n")
        with self.assertRaisesRegex(install.Refused, "name: alpha"):
            install.install(self.ws)


class RealSkills(unittest.TestCase):
    def test_the_two_phase_1_skills_are_defined(self):
        self.assertEqual(install.skills_in(BUNDLE / "skills"), ["task-new", "task-report"])

    def test_each_skill_names_a_tool_that_exists_and_keeps_the_writing_rule(self):
        for name, tool in (("task-new", "task_new.py"), ("task-report", "task_report.py")):
            text = (BUNDLE / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn(f"python3 -I Task_Authoring/tools/{tool}", text)
            for path in re.findall(r"Task_Authoring/tools/(\w+\.py)", text):
                self.assertTrue((BUNDLE / "tools" / path).is_file(), path)
            self.assertRegex(text, r"(?s)(Never open or write|Do not draft or reword)")


if __name__ == "__main__":
    unittest.main()
