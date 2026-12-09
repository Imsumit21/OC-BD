"""/create-prompt-writing on a MADE-UP task. Every prompt text below is a throwaway test string written to trip one check;
none of it is task material, and the tool is shown never to write the prompt file."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _support  # noqa: E402
from _support import REFERENCES, TempCase, made_up_task  # noqa: E402

import prompt_check  # noqa: E402
import reference  # noqa: E402
import taskfiles  # noqa: E402
from common import write_json_atomic  # noqa: E402

PLAIN = ("hey, I need the four scoreboard numbers for the staffing test that ran 17 March 2021 to 16 April 2021. "
         "Corey asked for them in the growth channel. there is an email from him about week 3 too. send him a short note with what you find\n")
RUN_ON = ("hey, can you pull together where the four scoreboard numbers ended up for the staffing and marketplace test that ran "
          "17 March 2021 to 16 April 2021 and send Corey a short note with what you find, he asked for it in the growth channel "
          "and there is an email from him about week 3 too\n")


class Checks(TempCase):
    def setUp(self):
        super().setUp()
        self.task, self.root, self.learn = made_up_task(self)
        self.context = taskfiles.open_task("made_up_task", self.tasks)[1]
        self.ref = reference.load(REFERENCES)
        self.tools = reference.tool_names(REFERENCES)

    def found(self, text, registry=None):
        return prompt_check.check(text, self.context, self.ref, registry or {"schema": 1, "checks": {}}, self.tools)

    def ids(self, text):
        return {f["check"] for f in self.found(text) if f["level"] != "info"}

    def test_a_plain_prompt_raises_nothing(self):
        self.assertEqual(self.ids(PLAIN), set())

    def test_two_ai_text_signals_together_are_flagged_and_one_alone_is_a_note(self):
        both = [f for f in self.found(RUN_ON) if f["check"] == "prompt.cluster"]
        self.assertEqual([f["level"] for f in both], ["warn", "info", "info"])           # an and-chain and a run-on of 45 words
        self.assertIn("2 of the four", both[0]["message"])
        one = [f for f in self.found(PLAIN + "pull the staffing and marketplace and plumbing and signup numbers") if f["check"] == "prompt.cluster"]
        self.assertEqual([f["level"] for f in one], ["info"])

    def test_an_em_dash_breaks_the_owners_rule_and_an_en_dash_does_not(self):
        found = [f for f in self.found(PLAIN + "send it to Corey \u2014 he asked twice\n") if f["check"] == "prompt.em_dash"]
        self.assertEqual([(f["level"], f["rule"]) for f in found], [("block", "qc.no_em_dash")])
        self.assertIn("Corey \u2014 he asked", found[0]["message"])
        self.assertIn("line 2", found[0]["where"])
        self.assertEqual([f for f in self.found(PLAIN + "the test ran 17 March\u201316 April 2021\n") if f["check"] == "prompt.em_dash"], [])
        self.assertEqual([f for f in self.found(PLAIN) if f["check"] == "prompt.em_dash"], [])

    def test_tool_names_and_server_words(self):
        self.assertIn("prompt.tool_name", self.ids(PLAIN + "use slack_conversations_history for it"))
        self.assertIn("prompt.server_word", self.ids(PLAIN + "the Slack tool has it"))
        self.assertNotIn("prompt.tool_name", self.ids(PLAIN + "the history of it is in slack"))

    def test_evaluation_words_and_markdown(self):
        self.assertIn("prompt.meta_term", self.ids(PLAIN + "the rubric wants it"))
        self.assertIn("prompt.markdown", self.ids(PLAIN + "- first the numbers\n- then the note\n"))
        self.assertIn("prompt.markdown", self.ids(PLAIN + "**important**"))

    def test_relative_dates(self):
        for phrase in ("last week", "yesterday", "by Friday", "two days ago"):
            self.assertIn("prompt.relative_date", self.ids(PLAIN + f"he sent it {phrase}"), phrase)
        self.assertNotIn("prompt.relative_date", self.ids(PLAIN + "he sent it on Friday 16 April 2021"))

    def test_a_weekday_that_contradicts_its_date(self):
        wrong = [f for f in self.found(PLAIN + "he sent it on Thursday 16 April 2021") if f["check"] == "prompt.weekday"]
        self.assertEqual(len(wrong), 1)
        self.assertIn("Friday", wrong[0]["message"])
        self.assertNotIn("prompt.weekday", self.ids(PLAIN + "he sent it on Friday 16 April 2021"))

    def test_a_date_after_the_slice_clock(self):
        late = [f for f in self.found(PLAIN + "it went out on 25 April 2021") if f["check"] == "prompt.date_after_clock"]
        self.assertEqual([f["level"] for f in late], ["info"])                           # a deadline may be later; a past event may not
        self.assertIn("18 April 2021", late[0]["message"])
        self.assertEqual([f for f in self.found(PLAIN) if f["check"] == "prompt.date_after_clock"], [])

    def test_internal_ids_and_services(self):
        self.assertIn("prompt.internal_id", self.ids(PLAIN + f"it is message {_support.PARENT}"))
        self.assertIn("prompt.internal_id", self.ids(PLAIN + f"in {_support.CH_GROWTH}"))
        self.assertIn("prompt.app_not_at_slice", self.ids(PLAIN + "and file it in Linear"))            # Linear starts at S3
        self.assertIn("prompt.retired_service", self.ids(PLAIN + "the Trello card has it"))

    def test_every_finding_names_a_register_rule_and_quotes_the_words(self):
        for item in self.found(PLAIN + "use slack_conversations_history, he sent it last week, the rubric wants it"):
            if item["level"] == "info":
                continue
            self.assertEqual(prompt_check.CHECKS[item["check"]][0], item["rule"])
            self.assertEqual(item["level"], "warn")                                    # a rule check; only the owner's rule blocks from the start
            self.assertTrue(item["where"])

    def test_rule_checks_warn_until_the_registry_says_block(self):
        text = PLAIN + "the rubric wants it"
        self.assertEqual({f["level"] for f in self.found(text) if f["check"] == "prompt.meta_term"}, {"warn"})
        blocked = self.found(text, {"schema": 1, "checks": {"prompt.meta_term": {"mode": "block"}}})
        self.assertEqual({f["level"] for f in blocked if f["check"] == "prompt.meta_term"}, {"block"})


class Run(TempCase):
    def setUp(self):
        super().setUp()
        self.task, self.root, self.learn = made_up_task(self)

    def run_it(self, **kwargs):
        return prompt_check.run("made_up_task", tasks_dir=self.tasks, references_dir=REFERENCES, learnings_dir=self.learn, **kwargs)

    def test_an_unwritten_prompt_is_refused(self):
        with self.assertRaises(taskfiles.TaskProblem):
            self.run_it()
        self.assertFalse((self.task / "Working_Files/checks/prompt.json").exists())

    def test_the_prompt_file_is_never_written(self):
        path = self.task / "04_Prompt.txt"
        path.write_text(PLAIN + "the rubric wants it, he sent it last week\n", encoding="utf-8")
        before = path.read_bytes()
        result = self.run_it()
        self.assertEqual(path.read_bytes(), before)
        self.assertEqual((result["verdict"], result["predicts"], result["stage"]), ("WARN", "FAIL", "prompt"))
        report = (self.task / prompt_check.REPORT).read_text(encoding="utf-8")
        self.assertIn("Nothing here is a suggested wording", report)
        self.assertEqual(taskfiles.check_for_hash(self.task, "04_Prompt.txt", result["files"]["04_Prompt.txt"])["verdict"], "WARN")

    def test_an_em_dash_fails_the_local_check_without_predicting_a_portal_fail(self):
        (self.task / "04_Prompt.txt").write_text(PLAIN + "one more thing \u2014 keep it short\n", encoding="utf-8")
        result = self.run_it()
        self.assertEqual((result["verdict"], result["predicts"]), ("FAIL", "PASS"))    # the owner's rule blocks; the portal does not judge it
        self.assertIn("## Blocking", (self.task / prompt_check.REPORT).read_text(encoding="utf-8"))

    def test_a_clean_prompt_passes_the_mechanical_checks_only(self):
        (self.task / "04_Prompt.txt").write_text(PLAIN, encoding="utf-8")
        result = self.run_it()
        self.assertEqual((result["verdict"], result["predicts"]), ("PASS", "PASS"))
        self.assertIn("cannot see whether the ask has one answer", (self.task / prompt_check.REPORT).read_text(encoding="utf-8"))

    def test_the_trap_overlap_check_fires_only_when_the_prompt_repeats_trap_wording(self):
        map_file = self.task / taskfiles.DECISION_MAP
        map_file.parent.mkdir(parents=True, exist_ok=True)
        map_file.write_text("1. The ask\nsettled by one answer\n\n2. Where the records are\n3. What they hold\n"
                            "4. The trap\nstaffing scoreboard test numbers quietly doubled\n"
                            "5. What must not appear\nscoreboard recount\n", encoding="utf-8")
        (self.task / "04_Prompt.txt").write_text("the staffing scoreboard test numbers quietly doubled last week\n", encoding="utf-8")
        result = self.run_it()
        self.assertIn("prompt.trap_overlap", {f["check"] for f in result["findings"]})
        (self.task / "04_Prompt.txt").write_text(PLAIN, encoding="utf-8")
        result = self.run_it()
        self.assertNotIn("prompt.trap_overlap", {f["check"] for f in result["findings"]})

    def test_trap_overlap_is_silent_without_a_decision_map(self):
        (self.task / "04_Prompt.txt").write_text("the staffing scoreboard test numbers quietly doubled\n", encoding="utf-8")
        result = self.run_it()
        self.assertNotIn("prompt.trap_overlap", {f["check"] for f in result["findings"]})

    def test_the_brief_states_the_assignment_and_holds_no_prompt(self):
        before = _support.TempCase.tree(self, self.task)
        self.run_it(brief_only=True)
        brief = (self.task / prompt_check.BRIEF).read_text(encoding="utf-8")
        self.assertIn("Sunday 18 April 2021", brief)                       # the S1 clock, as the persona's today
        self.assertIn("David A. Black", brief)
        self.assertIn("Gmail, Slack", brief)
        self.assertIn("`prompt.no_tool_names`", brief)
        self.assertIn("## Your own rules", brief)
        self.assertIn("`qc.no_em_dash`: No em dash appears in any text submitted with a task", brief)
        after = _support.TempCase.tree(self, self.task)
        self.assertEqual(set(after) - set(before), {prompt_check.BRIEF})
        self.assertEqual(after["04_Prompt.txt"], before["04_Prompt.txt"])

    def test_the_brief_carries_what_is_written_under_each_decision_map_line(self):
        path = self.task / taskfiles.DECISION_MAP
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# Decision map\n\nFive lines.\n\n"
                        "1. **Question and action** (what gets written where):\n\n   One post in #general.\n\n"
                        "2. **Deciding facts**: on the same line\n   - 8 of 10, missed\n\n"
                        "## Still to confirm\n\n- nothing\n\n"
                        "## Records\n\nslack.slack_messages  abc  # a record\n", encoding="utf-8")
        self.run_it(brief_only=True)
        brief = (self.task / prompt_check.BRIEF).read_text(encoding="utf-8")
        self.assertIn("1. **Question and action** (what gets written where):", brief)
        self.assertIn("   One post in #general.", brief)                     # the answer sits under the numbered line
        self.assertIn("   - 8 of 10, missed", brief)
        self.assertNotIn("Five lines.", brief)                              # nothing from before the first numbered line
        self.assertNotIn("nothing", brief.split("## Rules the /prompt review applies")[0].split("```text")[1])
        self.assertNotIn("slack.slack_messages  abc", brief)                # and nothing from the sections after them

    def test_a_task_whose_assignment_is_not_ready_is_refused(self):
        context = self.task / taskfiles.CONTEXT
        data = taskfiles.read_json(context)
        data["status"] = "invalid"
        write_json_atomic(context, data)
        (self.task / "04_Prompt.txt").write_text(PLAIN, encoding="utf-8")
        with self.assertRaises(taskfiles.TaskProblem):
            self.run_it()


if __name__ == "__main__":
    unittest.main()
