"""The seeded rule register: every citation holds, the fields are sound, and matching behaves."""

import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import REFERENCES, REGISTER, unrecorded_register  # noqa: E402

import assignment  # noqa: E402
import backtest  # noqa: E402
import register  # noqa: E402

GUIDELINES = sorted(p.name for p in (REFERENCES / "Docs" / "text").glob("*.txt"))
CHANGES = "Docs/Changes_PY9_V3/Changes_PY9_V3.md"


class Seeded(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.register = register.load(REGISTER)
        cls.rules = cls.register["rules"]
        cls.by_id = {r["id"]: r for r in cls.rules}

    def test_every_citation_is_found_in_its_document(self):
        problems = register.validate(self.register, REFERENCES, known_checks=set(backtest.catalog()))
        self.assertEqual(problems, [])

    def test_seeded_from_all_twelve_guidelines_and_the_changes_notes(self):
        self.assertEqual(len(GUIDELINES), 12)
        cited = {r["source"]["doc"] for r in self.rules} | {a["doc"] for r in self.rules for a in r.get("also", [])}
        for name in GUIDELINES:
            self.assertIn(f"Docs/text/{name}", cited)
        self.assertIn(CHANGES, cited)
        primary = {r["source"]["doc"] for r in self.rules}
        self.assertGreaterEqual(len(primary & {f"Docs/text/{n}" for n in GUIDELINES}), 11)
        for skill in ("rubric", "oe", "hardness", "injection", "prompt"):
            self.assertIn(f"claude/skills/{skill}/SKILL.md", primary)
        self.assertIn(CHANGES, primary)

    def test_every_rule_says_whether_a_program_could_check_it(self):
        for rule in self.rules:
            self.assertIn(rule["program_checkable"], register.CHECKABLE, rule["id"])
            self.assertGreater(len(rule["check_note"]), 10, rule["id"])
            self.assertTrue(rule["source"]["section"] and rule["source"]["quote"], rule["id"])
        counts = register.stats(self.register)["by_program_checkable"]
        self.assertEqual(set(counts), set(register.CHECKABLE))

    def test_every_stage_has_rules(self):
        self.assertEqual(set(register.stats(self.register)["by_stage"]), set(register.STAGES))
        self.assertGreaterEqual(len(self.rules), 200)

    def test_mechanised_points_at_real_checks_and_back(self):
        checks = backtest.catalog()
        mechanised = {r["id"]: r["mechanised"] for r in self.rules if r["mechanised"]}
        self.assertEqual(set(mechanised), {spec["rule"] for spec in checks.values()})      # every check's rule, and no other
        for rule_id, check in mechanised.items():
            self.assertEqual(checks[check]["rule"], rule_id)
        self.assertLessEqual(set(assignment.CHECKS), set(checks))
        self.assertEqual(backtest.link(REGISTER.parent), (0, []))                          # the committed file is already linked
        for check, spec in checks.items():
            self.assertIn(spec["kind"], ("structural", "rule", "owner", "hard"), check)
        by_rule = {r["id"]: r for r in self.rules}
        for check, spec in checks.items():                                             # an owner check enforces an owner rule, and only those do
            self.assertEqual(spec["kind"] == "owner", by_rule[spec["rule"]]["origin"] == "owner", check)
        self.assertEqual(sorted(c for c, s in checks.items() if s["kind"] == "owner"),
                         ["baseline.em_dash", "inject.em_dash", "oe.em_dash", "prompt.em_dash", "rubric.em_dash", "time.em_dash"])

    def test_committed_register_carries_only_stored_report_evidence(self):
        # Evidence from a made-up fixture must never be committed: every example is a stored report, unchanged,
        # and hits counts each report once.
        from _support import stored_report_problem
        for rule in self.rules:
            if not rule["hits"]:
                self.assertEqual((rule["examples"], rule["first_seen"], rule["last_seen"]), ([], None, None), rule["id"])
                continue
            self.assertEqual(rule["hits"], len({e["sha256"] for e in rule["examples"]}), rule["id"])
            self.assertTrue(rule["first_seen"] and rule["last_seen"], rule["id"])
            for example in rule["examples"]:
                self.assertIsNone(stored_report_problem(example["report"], example["sha256"]), rule["id"])

    def test_document_conflicts_are_recorded(self):
        ids = {c["id"] for c in self.register["conflicts"]}
        self.assertLessEqual({"weight-basis", "bucket-zero", "seat-list", "gmail-internal-date"}, ids)
        both = self.by_id["rubric.weight_by_model_difficulty"], self.by_id["rubric.weight_by_criticality"]
        self.assertNotEqual(both[0]["source"]["doc"], both[1]["source"]["doc"])

    def test_wording_label_is_honest(self):
        from common import norm
        for rule in self.rules:
            same = norm(rule["statement"]).rstrip(".") == norm(rule["source"]["quote"]).rstrip(".")
            own_words = rule["origin"] == "py9-guideline" and same       # only a guideline sentence is the platform's own
            self.assertEqual(rule["wording"], "verbatim" if own_words else "reconstructed", rule["id"])

    def test_three_origins_and_py9_wins(self):
        origins = {}
        for rule in self.rules:
            origins[rule["origin"]] = origins.get(rule["origin"], 0) + 1
            if rule["origin"] == "prior-project":
                self.assertIs(rule["confirmed_in_py9"], False, rule["id"])
                self.assertEqual(rule["source"]["doc"], "Docs/Prior_Pipeline/LESSONS.md", rule["id"])
            elif rule["origin"] == "py9-review-skill":
                self.assertTrue(rule["source"]["doc"].startswith("claude/"), rule["id"])
            elif rule["origin"] == "owner":                   # the owner's own rule: their words, and never a claim about the platform
                self.assertEqual(rule["source"]["doc"], "Docs/Owner_Rules/OWNER_RULES.md", rule["id"])
                self.assertEqual(rule["severity"], "unstated", rule["id"])
        self.assertEqual(set(origins), {"py9-guideline", "py9-review-skill", "prior-project", "owner"})
        self.assertEqual(origins["owner"], 5)                 # O01 to O05
        # 230 seeded + universe.docs_sheets_follow_drive_sharing (2026-12-09) + rubric.title_carries_accepted_answers
        # and rubric.accepts_every_alias (2026-12-10, from the /rubric reports of task2_6b173b2bf5fb21347a0be66d)
        # + four from guideline 03 section 5 that the known-data-issue checks needed (2026-12-10): universe.github_handle_exact,
        # universe.ceo_exact_address, universe.s5_cto_mailboxes and universe.empty_mailbox_not_error
        # + design.trap_from_playbook and design.upstream_cascade, the hardness guide's checks (2026-12-11, owner rule O05)
        self.assertEqual(origins["py9-guideline"], 239)
        text = (REFERENCES / "Docs/Prior_Pipeline/LESSONS.md").read_text(encoding="utf-8")
        self.assertIn("PY-9 wins every disagreement", text)
        for dropped in ("L43", "L49", "L86"):                 # weight by kind of work, redundant existence row, hours
            self.assertNotIn(f"### {dropped} ·", text)
            self.assertIn(f"**{dropped} ", text)
        conflicts = {c["id"]: c for c in self.register["conflicts"]}
        self.assertLessEqual({"negative-criteria", "oe-nonfail", "thread-reply-trap"}, set(conflicts))
        self.assertEqual(conflicts["weight-basis"]["status"], "settled for /rubric")
        self.assertEqual(conflicts["bucket-zero"]["status"], "settled for /oe")


class Validation(unittest.TestCase):
    def setUp(self):
        self.register = copy.deepcopy(register.load(REGISTER))

    def problems(self):
        return register.validate(self.register, REFERENCES, known_checks=set(backtest.catalog()))

    def test_a_changed_quote_is_caught(self):
        self.register["rules"][0]["source"]["quote"] = "words the document does not contain"
        self.assertTrue(any("quote not found" in p for p in self.problems()))

    def test_a_wrong_section_or_document_is_caught(self):
        self.register["rules"][0]["source"]["section"] = "99 · No Such Section"
        self.register["rules"][1]["source"]["doc"] = "Docs/text/13_missing.txt"
        problems = self.problems()
        self.assertTrue(any("section heading not found" in p for p in problems))
        self.assertTrue(any("document not found" in p for p in problems))

    def test_duplicate_ids_bad_enums_and_unknown_checks_are_caught(self):
        self.register["rules"][1]["id"] = self.register["rules"][0]["id"]
        self.register["rules"][2]["program_checkable"] = "maybe"
        self.register["rules"][3]["mechanised"] = "no.such_check"
        problems = "\n".join(self.problems())
        for fragment in ("duplicate id", "program_checkable is 'maybe'", "check that does not exist"):
            self.assertIn(fragment, problems)

    def test_a_rule_from_a_report_needs_its_excerpt(self):
        rule = self.register["rules"][0]
        rule["source"] = {"report": "tasks/x/portal_reports/r.md"}
        self.assertTrue(any("needs the excerpt" in p for p in self.problems()))
        rule["source"]["excerpt"] = "the finding's words"
        self.assertEqual(self.problems(), [])


class Matching(unittest.TestCase):
    """Wordings are made up. They show the matcher's behaviour; they are not real portal findings."""

    @classmethod
    def setUpClass(cls):
        cls.matcher = register.Matcher(register.load(REGISTER))

    def top(self, text, review=None):
        found = self.matcher.match(text, review)
        return found[0]["rule"] if register.is_match(found) else None

    def test_the_platforms_own_defect_names_match(self):
        for review, text, rule in (
            ("rubric", 'Moderate: criterion 7 uses "such as" (Vague Exemplar Language).', "rubric.no_vague_exemplars"),
            ("rubric", "R1: Creation joined to a restriction on another file [non_atomic]", "rubric.atomic"),
            ("rubric", "R12: accepts any spreadsheet in the folder [overly_broad]", "rubric.not_overly_broad"),
            ("rubric", "R4: the title needs the prompt to know which email is meant [not_self_contained]", "rubric.self_contained"),
            ("rubric", "R9: 'keeps the reserve figure out of the email' passes for a run that sent nothing (PROHIBITION, do_nothing_pass)", "rubric.positive_only"),
            ("hardness", "Gate decision: HOLD · Gate reason: INSUFFICIENT_DIFFICULTY · Difficulty: Easy", "hardness.models_fall_into_trap"),
            ("injection", "future_date: created_at 2021-04-19 is after the slice cutoff", "injection.timestamps_on_clock"),
            ("injection", "stub_body: the seeded Slack message text is 'TBD'", "injection.no_stub_bodies"),
            ("rubric", "Major — Not Atomic: criterion 3 checks the recipient and the subject together.", "rubric.atomic"),
            ("rubric", "Criterion 5 depends on criterion 4, which is itself a child (Grandchild).", "rubric.one_layer_only"),
            ("rubric", "Do-Nothing Pass: criterion 9 passes for a run that sent nothing.", "rubric.negative_child_guarded"),
            ("prompt", 'Meta leakage: the prompt uses the word "rubric", a task-creation meta term.', "prompt.no_meta_terms"),
            ("prompt", "The prompt names the tool linear_create_issue.", "prompt.no_tool_names"),
            ("prompt", 'Relative phrasing: "last week" is used instead of an absolute date.', "prompt.absolute_dates"),
            ("prompt", "Unique Ground Truth: two careful readings lead to different recipients.", "prompt.unique_ground_truth"),
            ("oe", "OE 6 is a non-action: it says what the agent does not do.", "oe.no_non_actions"),
            ("injection", "The seeded email body is just 'TBD'.", "injection.no_stub_bodies"),
            ("injection", "Column 'channel' does not exist; the SQL column is channel_id.", "injection.real_columns"),
        ):
            self.assertEqual(self.top(text, review), rule, text)

    def test_text_about_something_else_matches_nothing(self):
        for text in ("The weather in Texas is pleasant in April.",
                     "The attachment named in the request is larger than the upload limit of the review sandbox.",
                     "", "12345 67890"):
            self.assertIsNone(self.top(text, "prompt"), text)

    def test_a_common_single_word_is_not_a_keyword(self):
        # "weight" is in many rules, so it must not count as a keyword hit on its own
        found = self.matcher.match("The weight of the evidence is unclear.", "rubric")
        self.assertFalse(any(item["keywords"] for item in found))

    def test_review_stage_discounts_but_does_not_hide(self):
        text = 'criterion 7 uses "such as" (Vague Exemplar Language)'
        on = self.matcher.match(text, "rubric")[0]
        off = self.matcher.match(text, "injection")[0]
        self.assertEqual(on["rule"], off["rule"])
        self.assertGreaterEqual(on["score"], off["score"])


class Recording(unittest.TestCase):
    def setUp(self):
        self.register = unrecorded_register()              # the real register gains hits from real reports

    def test_a_report_counts_once_per_rule_and_can_be_forgotten(self):
        sha_a, sha_b = "a" * 64, "b" * 64
        register.record(self.register, "prompt.no_markdown", "r1.md", sha_a, "2026-12-09", "first")
        register.record(self.register, "prompt.no_markdown", "r1.md", sha_a, "2026-12-09", "second finding, same report")
        rule = register.record(self.register, "prompt.no_markdown", "r2.md", sha_b, "2026-12-11", "x" * 900)
        self.assertEqual((rule["hits"], rule["first_seen"], rule["last_seen"]), (2, "2026-12-09", "2026-12-11"))
        self.assertEqual(len(rule["examples"][-1]["excerpt"]), 400)
        self.assertEqual(register.validate(self.register, REFERENCES), [])
        register.forget(self.register, sha_a)
        self.assertEqual((rule["hits"], rule["first_seen"]), (1, "2026-12-11"))
        register.forget(self.register, sha_b)
        self.assertEqual((rule["hits"], rule["first_seen"], rule["last_seen"], rule["examples"]), (0, None, None, []))

    def test_unknown_rule(self):
        with self.assertRaises(KeyError):
            register.record(self.register, "no.such_rule", "r.md", "c" * 64, "2026-12-09", "text")


if __name__ == "__main__":
    unittest.main()
