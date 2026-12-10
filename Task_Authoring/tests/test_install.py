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
    # skill -> (the tool it runs, words of its own rule that must stay in the file)
    SKILLS = {
        "create-goal": ("task_new.py", r"Never open or write"),
        "create-scenario": ("task_explore.py", r"Prompt, Oracle Event, rubric and\s+bucket wording"),
        "create-injection": ("task_inject.py", r"Never run SQL against Universe Explorer"),
        "create-error-async": ("register.py", r"Friction is never a difficulty lever"),
        "create-reference-files": ("register.py", r"only when the\s+scenario genuinely calls for them"),
        "create-prompt-writing": ("prompt_check.py", r"Draft openly or not at all"),
        "create-hardening": ("task_precheck.py", r"A tainted run is not evidence"),
        "create-oe-writing": ("oe_check.py", r"Draft openly or not at all"),
        "create-humantime": ("oe_check.py", r"Draft openly or not at all"),
        "create-rubric-writing": ("rubric_check.py", r"Draft openly or not at all"),
        "create-allfail": ("task_baseline.py", r"Draft openly or not at all"),
        "create-difficulty": ("task_baseline.py", r"Never delete valid rows"),
        "task-report": ("task_report.py", r"A report's findings on the prompt"),
        "task-status": ("gate.py", r"it writes nothing"),
        "task-archive": ("task_archive.py", r"Commit only when the user asks"),
    }
    # the names contributors know from the earlier project; each must still be a skill here
    EARLIER_PROJECT = ("create-goal", "create-scenario", "create-injection", "create-reference-files", "create-error-async",
                       "create-prompt-writing", "create-hardening", "create-humantime", "create-oe-writing", "create-rubric-writing",
                       "create-allfail", "create-difficulty")

    def test_one_skill_per_stage_is_defined(self):
        self.assertEqual(install.skills_in(BUNDLE / "skills"), sorted(self.SKILLS))

    def test_each_skill_names_a_tool_that_exists_and_keeps_its_rule(self):
        for name, (tool, rule) in self.SKILLS.items():
            text = (BUNDLE / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn(f"python3 -I Task_Authoring/tools/{tool}", text, name)
            for path in re.findall(r"Task_Authoring/tools/(\w+\.py)", text):
                self.assertTrue((BUNDLE / "tools" / path).is_file(), f"{name}: {path}")
            self.assertRegex(text, rule, name)

    def test_every_flag_a_skill_shows_is_one_its_tool_reads(self):
        for name in self.SKILLS:
            text = (BUNDLE / "skills" / name / "SKILL.md").read_text(encoding="utf-8").replace("\\\n", " ")
            for tool, arguments in re.findall(r"python3 -I Task_Authoring/tools/(\w+\.py)([^\n]*)", text):
                source = (BUNDLE / "tools" / tool).read_text(encoding="utf-8")
                for flag in re.findall(r"(?<![\w-])--[a-z][a-z-]+", arguments):
                    self.assertIn(f'"{flag}"', source, f"{name}: {tool} {flag}")

    def test_the_hand_written_stages_say_so_at_the_top(self):
        for name, phrase in (("create-prompt-writing", "written by the\nuser"), ("create-oe-writing", "typed by the user"),
                             ("create-humantime", "typed by the user"), ("create-rubric-writing", "written by the user")):
            head = (BUNDLE / "skills" / name / "SKILL.md").read_text(encoding="utf-8")[:1900]
            self.assertIn(phrase.replace("\n", " "), head.replace("\n", " "), name)

    def test_the_earlier_projects_command_names_are_kept(self):
        self.assertLessEqual(set(self.EARLIER_PROJECT), set(install.skills_in(BUNDLE / "skills")))

    def test_the_writing_skills_keep_the_three_forms(self):
        for name in ("create-prompt-writing", "create-oe-writing", "create-rubric-writing"):
            text = (BUNDLE / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn(f"`/{name} <label>` |", text)
            self.assertIn(f"`/{name} <label> draft` |", text)
            self.assertIn(f"`/{name} <label> check` |", text)
            self.assertIn("owner rule O02", text)

    def test_every_rule_a_skill_cites_is_in_the_register(self):
        import register
        known = {rule["id"] for rule in register.load(BUNDLE / "learnings" / "rule_register.json")["rules"]}
        conflicts = {c["id"] for c in register.load(BUNDLE / "learnings" / "rule_register.json")["conflicts"]}
        for name in self.SKILLS:
            text = (BUNDLE / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
            for rule in re.findall(r"register\.py show ([a-z_]+\.[a-z_]+)", text) + re.findall(r"^\s*\| `([a-z_]+\.[a-z_]+)` \|", text, flags=re.M):
                self.assertIn(rule, known, f"{name}: {rule}")
            for conflict in re.findall(r"register conflict `([a-z-]+)`", text) + re.findall(r"\(`([a-z-]+)` in the\s+register\)", text):
                self.assertIn(conflict, conflicts, f"{name}: {conflict}")


if __name__ == "__main__":
    unittest.main()
