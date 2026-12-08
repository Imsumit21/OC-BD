"""Assignment reading and validation, against the MADE-UP S1 fixture and edited copies of it."""

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import ASSIGNMENT, FIXTURES, REFERENCES, TEMPLATE, TempCase  # noqa: E402

import assignment  # noqa: E402
import reference  # noqa: E402

PASTED = FIXTURES / "assignment_s1_builder_layout_PASTED.md"

SLICE_LINE = "S1, 2021-04-18 01:55 UTC, py9-s1"
PERSONA_LINE = "Corey I. Combs, Founder-CEO, corey.combs2@gmail.com"


class Base(TempCase):
    def setUp(self):
        super().setUp()
        self.text = ASSIGNMENT.read_text(encoding="utf-8")
        self.root = self.universe("S1")

    def read(self, text=None, root=None):
        path = self.tmp / "00_Assignment.md"
        path.write_text(self.text if text is None else text, encoding="utf-8")
        return assignment.read(path, REFERENCES, root or self.root, TEMPLATE)

    def swap(self, old, new):
        self.assertIn(old, self.text)
        return self.read(self.text.replace(old, new))

    def messages(self, result, level, check=None):
        return [f["message"] for f in result["findings"] if f["level"] == level and (check is None or f["check"] == check)]

    def assertError(self, result, check, fragment=""):
        found = self.messages(result, "error", check)
        self.assertTrue(any(fragment in m for m in found), f"no {check} error containing {fragment!r}: {result['findings']}")
        self.assertEqual(result["status"], "invalid")

    def assertWarn(self, result, check, fragment=""):
        found = self.messages(result, "warn", check)
        self.assertTrue(any(fragment in m for m in found), f"no {check} warning containing {fragment!r}: {result['findings']}")


class FixtureIsValid(Base):
    def test_the_fixture_says_it_is_made_up(self):
        self.assertIn("MADE-UP TEST FIXTURE", self.text)
        self.assertIn("not a real assignment", self.text)

    def test_ready_with_every_value_read(self):
        result = self.read()
        self.assertEqual(result["status"], "ready", result["findings"])
        self.assertEqual(self.messages(result, "error"), [])
        self.assertEqual(self.messages(result, "warn"), [])
        a = result["assignment"]
        self.assertEqual((a["slice"], a["clock_utc"], a["universe_id"]), ("S1", "2021-04-18T01:55:00Z", "py9-s1"))
        self.assertEqual(a["storyline"], {"id": "FIXTURE-S1-00", "title": "Made-up storyline for the tests"})
        self.assertEqual((a["persona"]["name"], a["persona"]["role"], a["persona"]["email"]),
                         ("Corey I. Combs", "Founder-CEO", "corey.combs2@gmail.com"))
        self.assertEqual(a["competency"], ["Ops"])
        self.assertEqual(a["task_type"], ["Retrieval", "Contradictions"])
        self.assertEqual((a["horizon"], a["horizon_hours"]), ("normal", [2, 4]))
        self.assertEqual(a["task_characteristic"], ["Multi-Source"])
        self.assertEqual(a["failure_modes"], [{"category": "Conflict Resolution", "subtype": "Trusts wrong record"}])
        self.assertEqual(a["required_apps"], ["gmail", "slack", "sheets"])
        self.assertEqual(a["attempt_id"], "FIXTURE-ATTEMPT-0000")
        self.assertEqual(result["unparsed"], [])
        self.assertEqual(result["reference"]["clock_utc"], "2021-04-18T01:55:00Z")
        self.assertTrue(result["slice_data"]["downloaded"])

    def test_blank_template_is_no_assignment(self):
        result = self.read((TEMPLATE / "00_Assignment.md").read_text(encoding="utf-8"))
        self.assertEqual(result["status"], "no_assignment")
        self.assertEqual(result["unparsed"], [])

    def test_every_finding_names_a_check_and_known_checks_name_a_rule(self):
        result = self.swap("Required Apps: Gmail, Slack, Google Sheets", "Required Apps: Linear")
        for finding in result["findings"]:
            self.assertTrue(finding["check"])
            if finding["check"] in assignment.CHECKS:
                self.assertEqual(finding["rule"], assignment.CHECKS[finding["check"]])


class SliceAndClock(Base):
    def test_slice_is_never_inferred_from_clock_or_universe(self):
        result = self.swap(SLICE_LINE, "2021-04-18 01:55 UTC, py9-s1")
        self.assertError(result, "assignment.slice", "never inferred")
        self.assertIsNone(result["assignment"]["slice"])
        self.assertIsNone(result["assignment"]["clock_utc"])
        self.assertIsNone(result["reference"])

    def test_two_slices(self):
        self.assertError(self.swap(SLICE_LINE, "S1 or S2, 2021-04-18 01:55 UTC, py9-s1"), "assignment.single_valued", "S1, S2")

    def test_not_a_slice(self):
        result = self.read(self.text.replace("- Time Slice & UTC date (time_slice, current_datetime_utc, universe_id): " + SLICE_LINE,
                                             "- time_slice: S7\n- current_datetime_utc: 2021-04-18 01:55 UTC"))
        self.assertError(result, "assignment.slice", "'S7' is not a time slice")

    def test_wrong_clock(self):
        result = self.swap("2021-04-18 01:55 UTC", "2021-04-18 02:55 UTC")
        self.assertError(result, "assignment.clock", "is not the S1 clock 2021-04-18T01:55:00Z (Sunday)")

    def test_clock_of_another_slice(self):
        self.assertError(self.swap("2021-04-18 01:55 UTC", "2022-05-25 16:35 UTC"), "assignment.clock")

    def test_clock_spellings_that_mean_the_same_moment(self):
        for spelling in ("2021-04-18T01:55:00Z", "2021-04-18 01:55:00+00", "April 18, 2021 01:55 UTC",
                         "2021-04-17 18:55 -07:00", "2021-04-18T01:55:00.000+00:00"):
            result = self.swap("2021-04-18 01:55 UTC", spelling)
            self.assertEqual(result["status"], "ready", (spelling, result["findings"]))
            self.assertEqual(result["assignment"]["clock_utc"], "2021-04-18T01:55:00Z")

    def test_clock_without_time_or_zone(self):
        self.assertWarn(self.swap("2021-04-18 01:55 UTC", "2021-04-18"), "assignment.clock", "no time of day")
        result = self.swap("2021-04-18 01:55 UTC", "2021-04-18 01:55")
        self.assertEqual(result["status"], "ready")
        self.assertTrue(any("no time zone" in m for m in self.messages(result, "info")))

    def test_same_moment_given_twice_is_one_value_and_two_moments_are_an_error(self):
        extra = self.text + "\n- current_datetime_utc: 2021-04-18T01:55:00Z\n"
        self.assertEqual(self.read(extra)["status"], "ready")
        clash = self.text + "\n- current_datetime_utc: 2021-04-18T03:00:00Z\n"
        self.assertError(self.read(clash), "assignment.single_valued", "current_datetime_utc")

    def test_universe_id(self):
        self.assertError(self.swap("py9-s1", "py9-s2"), "assignment.universe_id", "does not belong to S1")
        self.assertWarn(self.swap(", py9-s1", ""), "assignment.universe_id", "not in the assignment")

    def test_s5_universe_id_spelling_from_the_official_skill_only_warns(self):
        text = (self.text.replace(SLICE_LINE, "S5, 2025-07-14 14:21 UTC, py9-s5")
                .replace(PERSONA_LINE, "Corey I. Combs, Co-founder & CEO, corey.combs2@quillfern.com"))
        result = self.read(text, self.universe("S5"))
        self.assertEqual(result["status"], "ready", result["findings"])
        self.assertWarn(result, "assignment.universe_id", "'py9'")
        self.assertEqual(result["assignment"]["universe_id"], "py9")

    def test_slice_not_downloaded_blocks(self):
        nothing_downloaded = self.tmp / "empty_universe_export"
        nothing_downloaded.mkdir()
        result = self.read(root=nothing_downloaded)
        self.assertEqual(result["status"], "blocked")
        self.assertFalse(result["slice_data"]["downloaded"])
        self.assertTrue(any("has not been downloaded" in m for m in self.messages(result, "error", "slice_data.not_downloaded")))

    def test_downloaded_slice_with_the_wrong_cutoff(self):
        result = self.read(root=self.universe("S1", cutoff="2021-04-19 00:00:00+00"))
        self.assertTrue(self.messages(result, "error", "slice_data.cutoff"))
        self.assertEqual(result["status"], "blocked")


class Persona(Base):
    def test_ceo_address_of_another_slice(self):
        result = self.swap("corey.combs2@gmail.com", "corey.combs2@quillfern.com")
        self.assertError(result, "assignment.persona_seat", "'corey.combs2@gmail.com'")
        self.assertTrue(any("used at S5" in m for m in self.messages(result, "error")))

    def test_person_who_is_a_seat_only_later(self):
        result = self.swap(PERSONA_LINE, "Michelle J. Hansen, New eng lead, michelle.hansen@quillfern.com")
        self.assertError(result, "assignment.persona_seat", "is a seat at S3, S4, S5")

    def test_person_in_the_records_who_is_not_a_seat(self):
        result = self.swap(PERSONA_LINE, "Kelli N. Moore, Recruiter, kelli.moore@quillfern.com")
        self.assertError(result, "assignment.persona_seat", "appears in the records around S1 but is not a seat")

    def test_unknown_person(self):
        self.assertError(self.swap(PERSONA_LINE, "Nobody Q. Here, Intern, nobody@quillfern.com"),
                         "assignment.persona_seat", "Seats at S1: Corey I. Combs")

    def test_name_without_middle_initial_is_matched_with_a_warning(self):
        result = self.swap("Corey I. Combs,", "Corey Combs,")
        self.assertEqual(result["status"], "ready")
        self.assertWarn(result, "assignment.persona_seat", "spelling differs")
        self.assertEqual(result["assignment"]["persona"]["name"], "Corey I. Combs")

    def test_role_worded_differently_warns(self):
        self.assertWarn(self.swap("Founder-CEO", "Chief Executive"), "assignment.persona_seat", "'Founder-CEO'")

    def test_role_with_a_comma(self):
        result = self.swap(PERSONA_LINE, "Betty R. Hamilton, Co-founder, tech, betty.hamilton@quillfern.com")
        self.assertEqual(result["status"], "ready", result["findings"])
        self.assertEqual(result["assignment"]["persona"]["role"], "Co-founder, tech")

    def test_missing_email(self):
        self.assertError(self.swap(", corey.combs2@gmail.com", ""), "assignment.axis_missing", "persona email is missing")

    def test_scoped_app_without_an_account_warns(self):
        result = self.swap(PERSONA_LINE, "Megan A. Martin, Ops/QA associate, megan.a.martin@quillfern.com")
        self.assertEqual(result["status"], "ready", result["findings"])
        self.assertWarn(result, "assignment.account_coverage", "no Gmail account")
        self.assertWarn(result, "assignment.account_coverage", "Google Sheets is a scoped service")


class Axes(Base):
    def test_linear_and_calendar_do_not_exist_in_s1(self):
        for app, name in (("Linear", "Linear"), ("Google Calendar", "Google Calendar"), ("gcal", "Google Calendar")):
            result = self.swap("Gmail, Slack, Google Sheets", f"Gmail, {app}")
            self.assertError(result, "assignment.apps_at_slice", f"{name} does not exist at S1; it exists in S3–S5 only")

    def test_linear_is_fine_at_s3(self):
        text = (self.text.replace(SLICE_LINE, "S3, 2023-04-12 15:00 UTC, py9-s3").replace("Founder-CEO", "CEO")
                .replace("Gmail, Slack, Google Sheets", "Gmail, Linear, Google Calendar"))
        result = self.read(text, self.universe("S3"))
        self.assertEqual(result["status"], "ready", result["findings"])
        self.assertEqual(result["assignment"]["required_apps"], ["gmail", "linear", "calendar"])

    def test_services_that_are_not_used(self):
        for app in ("Trello", "Confluence", "Snowflake", "Google Slides", "gslides"):
            self.assertError(self.swap("Google Sheets", app), "assignment.apps_unused", "is not used in PY-9")

    def test_unknown_app(self):
        self.assertError(self.swap("Google Sheets", "Jira"), "assignment.apps_at_slice", "'Jira' is not one of the PY-9 services")

    def test_app_spellings(self):
        result = self.swap("Gmail, Slack, Google Sheets", "gsheets; gdrive / Docs, GitHub (40%), notion: 0.2")
        self.assertEqual(result["status"], "ready", result["findings"])
        self.assertEqual(result["assignment"]["required_apps"], ["sheets", "drive", "docs", "github", "notion"])

    def test_one_app_warns(self):
        self.assertWarn(self.swap("Gmail, Slack, Google Sheets", "Gmail"), "assignment.single_service")

    def test_failure_mode_must_be_one_of_the_nine(self):
        result = self.swap("Conflict Resolution — Trusts wrong record", "Conflict Resolution — Ignores the newest record")
        self.assertError(result, "assignment.failure_mode", "names none of the 9 sub-types")

    def test_failure_mode_spellings_and_stacking(self):
        result = self.swap("Conflict Resolution — Trusts wrong record",
                           "conflict_resolution — trusts_wrong_record + Ambiguity - Mis-scopes task; Leaves bad info")
        self.assertEqual(result["status"], "ready", result["findings"])
        self.assertEqual([m["subtype"] for m in result["assignment"]["failure_modes"]],
                         ["Trusts wrong record", "Mis-scopes task", "Leaves bad info"])
        self.assertEqual(result["assignment"]["failure_modes"][2]["category"], "Execution")

    def test_failure_mode_under_the_wrong_category_warns(self):
        result = self.swap("Conflict Resolution — Trusts wrong record", "Analysis — Trusts wrong record")
        self.assertEqual(result["status"], "ready")
        self.assertWarn(result, "assignment.failure_mode", "'Conflict Resolution'")

    def test_horizon(self):
        self.assertError(self.swap("long): normal", "long): super-long"), "assignment.horizon", "Allowed: normal, medium, long")
        self.assertError(self.swap("long): normal", "long): normal / medium"), "assignment.single_valued", "more than one horizon")
        self.assertEqual(self.swap("long): normal", "long): Long (20–50 h)")["assignment"]["horizon_hours"], [20, 50])

    def test_task_type_competency_and_characteristic(self):
        self.assertError(self.swap("Retrieval; Contradictions", "Retrieval; Summarising"), "assignment.task_type", "'Summarising'")
        self.assertError(self.swap("Competency: Ops", "Competency: Sales"), "assignment.competency", "'Sales'")
        self.assertError(self.swap("(1+): Multi-Source", "(1+): Multi Step"), "assignment.characteristic", "'Multi Step'")
        result = self.swap("Retrieval; Contradictions", "analysis and synthesis, planning and decision support")
        self.assertEqual(result["assignment"]["task_type"], ["Analysis and synthesis", "Planning and decision support"])

    def test_acl_with_error_recovery_warns(self):
        self.assertWarn(self.swap("(1+): Multi-Source", "(1+): ACL; Error Recovery"), "assignment.acl_with_errors")

    def test_missing_axes_are_errors_and_a_missing_attempt_id_is_a_warning(self):
        self.assertError(self.swap("- Competency: Ops\n", ""), "assignment.axis_missing", "competency is missing")
        self.assertError(self.swap("FIXTURE-S1-00 — Made-up storyline for the tests", ""), "assignment.axis_missing", "storyline is missing")
        result = self.swap("FIXTURE-ATTEMPT-0000", "")
        self.assertEqual(result["status"], "ready")
        self.assertWarn(result, "assignment.attempt_id")


class Layouts(Base):
    VALUES = {
        "time_slice": "S1", "current_datetime_utc": "2021-04-18T01:55:00Z", "universe_id": "py9-s1",
        "storyline_id": "FIXTURE-S1-00", "storyline_title": "Made-up storyline for the tests",
        "persona_name": "Corey I. Combs", "persona_role": "Founder-CEO", "persona_email": "corey.combs2@gmail.com",
        "competency": "Ops", "task_type": "Retrieval; Contradictions", "horizon": "normal",
        "task_characteristic": "Multi-Source", "failure_mode_category": "Conflict Resolution",
        "failure_mode_subtype": "Trusts wrong record", "tool_call_distribution": "gmail, slack, gsheets",
        "attempt_id": "FIXTURE-ATTEMPT-0000",
    }

    def same_as_fixture(self, text):
        result = self.read(text)
        self.assertEqual(result["status"], "ready", result["findings"])
        self.assertEqual(result["assignment"], self.read()["assignment"])
        return result

    def test_key_value_lines(self):
        self.same_as_fixture("\n".join(f"{k}: {v}" for k, v in self.VALUES.items()))

    def test_json_object(self):
        data = dict(self.VALUES, task_type=["Retrieval", "Contradictions"],
                    tool_call_distribution={"gmail": 0.5, "slack": 0.3, "gsheets": 0.2})
        self.same_as_fixture(json.dumps(data, indent=1))
        self.same_as_fixture("Pasted from the builder:\n```json\n" + json.dumps(data) + "\n```\n")

    def test_markdown_table(self):
        rows = "\n".join(f"| {k} | {v} |" for k, v in self.VALUES.items())
        self.same_as_fixture("| Field | Value |\n|---|---|\n" + rows)

    def test_portal_style_labels(self):
        self.same_as_fixture("""\
Time Slice: S1
Current datetime (UTC): 2021-04-18 01:55
Universe: py9-s1
Slice Context & Storyline: FIXTURE-S1-00 — Made-up storyline for the tests
Persona & Role: Corey I. Combs | Founder-CEO | corey.combs2@gmail.com
Competency: Ops
Task Skill: Retrieval, Contradictions
Horizon: normal (2–4 h)
Task Characteristic: Multi-Source
Planted Failure Mode: Trusts wrong record (Conflict Resolution)
Required Apps (tool_call_distribution): Gmail, Slack, Google Sheets
Attempt ID: FIXTURE-ATTEMPT-0000
""")

    def test_lines_it_cannot_place_are_returned_not_dropped(self):
        result = self.read(self.text + "\nDifficulty tier: Hard\nplease be quick\n")
        self.assertEqual([u["text"] for u in result["unparsed"]], ["Difficulty tier: Hard", "please be quick"])
        self.assertEqual(result["status"], "ready")


class BuilderLayout(Base):
    """The task builder's "task assigned inputs" block. The S1 sample is the user's paste; the blocks for other
    slices and personas are generated here in the same structure, with values from the reference documents."""

    def setUp(self):
        super().setUp()
        self.text = PASTED.read_text(encoding="utf-8")
        self.ref = reference.load(REFERENCES)

    def block(self, slice_name, seat, apps="GitHub, Notion"):
        s = self.ref["slices"][slice_name]
        clock = s["clock_utc"][:16].replace("T", " ")
        return f"""\
🕒 Time Slice: {slice_name} · {clock} UTC ({s['universe_id']})
{s['headline']}

📖 Storyline: {slice_name}-07 — Generated storyline title, with a comma: and a colon
👤 Assigned Persona (auto-set): {seat['name']} — {seat['role']}
Email: {seat['email']} (auto-wired into agent runs & scoped ACL — never switch personas)

🎯 Competency & Task Skill: Ops · Retrieval
⏱️ Horizon: long
normal 2–4 h · medium 4–15 h · long 20–50 h of manual human effort (no AI)

🪤 Planted Failure Mode: Execution — Leaves bad info
Task Characteristic: Dynamic Environment

🧩 Required Apps: {apps}
"""

    def test_the_sample_says_where_it_came_from(self):
        self.assertTrue(self.text.startswith("> LAYOUT SAMPLE, PASTED BY THE USER"))

    def test_the_pasted_sample_reads_completely(self):
        result = self.read()
        self.assertEqual(result["status"], "ready", result["findings"])
        a = result["assignment"]
        self.assertEqual((a["slice"], a["clock_utc"], a["universe_id"]), ("S1", "2021-04-18T01:55:00Z", "py9-s1"))
        self.assertEqual(a["storyline"], {"id": "S1-38", "title": "Four-KPI test scoreboard for staffing and marketplace, "
                                          "Mar 17-Apr 16 2021: targets, revisions and 5/5 vs 2/5"})
        self.assertEqual((a["persona"]["name"], a["persona"]["role"], a["persona"]["email"]),
                         ("David A. Black", "Director, community & marketplace ops", "david.a.black@quillfern.com"))
        self.assertEqual((a["competency"], a["task_type"]), (["Leadership"], ["Analysis and synthesis"]))
        self.assertEqual((a["horizon"], a["horizon_hours"]), ("medium", [4, 15]))
        self.assertEqual(a["failure_modes"], [{"category": "Analysis", "subtype": "Analysis error"}])
        self.assertEqual((a["task_characteristic"], a["required_apps"]), (["Ambiguity"], ["gmail", "slack"]))
        self.assertEqual(result["unparsed"], [])
        self.assertEqual(result["context_lines"], {
            "slice_description": "The company exits W-2 staffing and starts testing emergency trades",
            "horizon_legend": "normal 2–4 h · medium 4–15 h · long 20–50 h of manual human effort (no AI)"})
        self.assertEqual(self.messages(result, "error"), [])
        self.assertEqual([f["check"] for f in result["findings"] if f["level"] == "warn"], ["assignment.attempt_id"])

    def test_pasted_under_the_template_with_the_attempt_id(self):
        template = (TEMPLATE / "00_Assignment.md").read_text(encoding="utf-8")
        text = template.replace("Platform attempt ID:", "Platform attempt ID: 6750f0c1a2b3c4d5e6f70812") + "\n" + self.text
        result = self.read(text)
        self.assertEqual(result["status"], "ready")
        self.assertEqual(result["assignment"]["attempt_id"], "6750f0c1a2b3c4d5e6f70812")
        self.assertEqual(self.messages(result, "warn"), [])
        self.assertEqual(result["unparsed"], [])

    def test_the_same_structure_for_every_seat_at_every_slice(self):
        root = self.universe(*reference.SLICES)
        checked = 0
        for slice_name in reference.SLICES:
            for seat in self.ref["slices"][slice_name]["seats"]:
                apps = "GitHub, Notion" + (", Linear" if slice_name in ("S3", "S4", "S5") else "")
                result = self.read(self.block(slice_name, seat, apps), root)
                where = f"{slice_name} {seat['name']}"
                self.assertEqual(result["status"], "ready", (where, result["findings"]))
                a = result["assignment"]
                self.assertEqual((a["slice"], a["clock_utc"]), (slice_name, self.ref["slices"][slice_name]["clock_utc"]), where)
                self.assertEqual(a["universe_id"], self.ref["slices"][slice_name]["universe_id"], where)
                self.assertEqual((a["persona"]["name"], a["persona"]["role"], a["persona"]["email"]),
                                 (seat["name"], seat["role"], seat["email"]), where)
                self.assertEqual(a["storyline"]["id"], f"{slice_name}-07", where)
                self.assertEqual((a["horizon"], a["failure_modes"][0]["subtype"]), ("long", "Leaves bad info"), where)
                self.assertEqual(result["unparsed"], [], where)
                self.assertEqual([f["check"] for f in result["findings"] if f["level"] == "warn"],
                                 ["assignment.attempt_id"], where)
                checked += 1
        self.assertEqual(checked, 33)

    def test_a_seat_of_one_slice_pasted_under_another_slice_fails(self):
        s5_ceo = self.ref["slices"]["S5"]["seats"][0]
        result = self.read(self.block("S1", s5_ceo))
        self.assertError(result, "assignment.persona_seat", "'corey.combs2@gmail.com'")
        newcomer = next(s for s in self.ref["slices"]["S5"]["seats"] if s["name"] == "Christine W. Briggs")
        self.assertError(self.read(self.block("S1", newcomer)), "assignment.persona_seat", "is a seat at S5")

    def test_linear_in_the_s2_block_fails(self):
        seat = self.ref["slices"]["S2"]["seats"][0]
        result = self.read(self.block("S2", seat, "Gmail, Linear"), self.universe("S2"))
        self.assertError(result, "assignment.apps_at_slice", "Linear does not exist at S2")

    def test_description_line_of_another_slice(self):
        result = self.swap("The company exits W-2 staffing and starts testing emergency trades",
                           self.ref["slices"]["S2"]["headline"])
        self.assertError(result, "assignment.slice", "description of S2, but the slice line says S1")

    def test_legend_that_differs_from_the_guideline_warns(self):
        result = self.swap("medium 4–15 h", "medium 4–12 h")
        self.assertWarn(result, "assignment.horizon", "medium 4–12 h (guideline 06: 4–15 h)")
        self.assertEqual(result["unparsed"], [])

    def test_storyline_id_of_another_slice_warns(self):
        self.assertWarn(self.swap("S1-38 —", "S3-38 —"), "assignment.storyline", "begins with S3, but the slice is S1")

    def test_stacked_values_on_the_combined_line(self):
        result = self.swap("Leadership · Analysis and synthesis", "Leadership, Finance · Analysis and synthesis + Retrieval")
        self.assertEqual(result["status"], "ready", result["findings"])
        self.assertEqual(result["assignment"]["competency"], ["Leadership", "Finance"])
        self.assertEqual(result["assignment"]["task_type"], ["Analysis and synthesis", "Retrieval"])

    def test_unknown_value_on_the_combined_line(self):
        result = self.swap("Leadership · Analysis and synthesis", "Leadership · Number crunching")
        self.assertError(result, "assignment.competency", "'Number crunching' on the competency and task skill line is neither")
        self.assertError(result, "assignment.axis_missing", "task type is missing")

    def test_slice_is_still_not_inferred_in_this_layout(self):
        result = self.swap("S1 · 2021-04-18 01:55 UTC (py9-s1)", "2021-04-18 01:55 UTC (py9-s1)")
        self.assertError(result, "assignment.slice", "never inferred")
        self.assertIsNone(result["assignment"]["slice"])


if __name__ == "__main__":
    unittest.main()
