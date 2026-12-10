"""The platform's known data issues (tools/known_issues.py) and the checks each stage runs against them, on a MADE-UP task.

The catalogue is read from the real reference files: that is the point, the tests pin what they say. Every prompt, Oracle
Event, rubric row, decision-map line and seeded message below is a throwaway string written to trip one check."""

import json
import shutil
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _support  # noqa: E402
from _support import CH_GROWTH, COREY, DAVID, FIXTURES, PARENT, PARENT_TS, REFERENCES, TEMPLATE, THREAD, TempCase, slack_id  # noqa: E402

import backtest  # noqa: E402
import design_gate  # noqa: E402
import known_issues  # noqa: E402
import oe_check  # noqa: E402
import prompt_check  # noqa: E402
import reference  # noqa: E402
import register  # noqa: E402
import rubric_check  # noqa: E402
import task_explore  # noqa: E402
import task_inject  # noqa: E402
import task_new  # noqa: E402
import taskfiles  # noqa: E402
from slicedb import Slice  # noqa: E402

LABEL = "made_up_task"
NOTION_PAGE = "11111111-2222-3333-4444-555555555555"
TIMETRACKER_TS = "1607600000.000200"
TIMETRACKER = slack_id(CH_GROWTH, TIMETRACKER_TS)          # a made-up message that holds one of the file's quoted phrases
FILE_TS = "1607700000.000300"
FILE_MSG = slack_id(CH_GROWTH, FILE_TS)                    # a made-up message whose content is its attachment
MAP = ("# Decision map: made_up_task\n\n"
       "1. **Question and action** (what):\n   David reports the week-3 signups to Corey in #growth.\n\n"
       "2. **Deciding facts** (which):\n   - F1. The recount says 41.\n\n"
       "3. **Where each lives** (where):\n   - F1: the thread reply of 2021-04-02.\n\n"
       "4. **Planted failure mode** (shortcut):\n   - F1: takes the first post's 38.\n\n"
       "5. **Why only one answer** (settles):\n   The reply is later and says it corrects the post.\n\n")


def rows():
    made = _support.made_up_rows()
    growth = made["slack.slack_messages"][0]
    made["slack.slack_messages"] += [
        dict(growth, id=TIMETRACKER, ts=TIMETRACKER_TS, user_id=DAVID, text="heads up, we cut from launch the hours screen for now",
             created_at="2020-12-10T11:33:20+00:00", reply_count=0, reply_users_count=0),
        dict(growth, id=FILE_MSG, ts=FILE_TS, user_id=DAVID, text="see attached", files_json='[{"id": "F01MADEUP01", "filetype": "png"}]',
             created_at="2020-12-11T15:20:00+00:00", reply_count=0, reply_users_count=0)]
    made["notion.notion_pages"] = [{"id": NOTION_PAGE, "object": "page", "created_time": "2021-03-28T00:00:00Z", "created_by_id": "u1",
                                    "last_edited_time": "2021-03-28T00:00:00Z", "last_edited_by_id": "u1", "cover_json": "null",
                                    "icon_json": "null", "parent_json": "{}", "archived": 0, "in_trash": 0, "is_locked": 0, "url": "https://x"}]
    return made


def known(text, slice_name="S5", **options):
    """{issue or kind} for one piece of text."""
    return {hit["issue"] or hit["kind"] for hit in known_issues.scan_text(text, slice_name, known_issues.load(REFERENCES), **options)}


class Catalogue(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalogue = known_issues.load(REFERENCES)

    def test_nine_gaps_and_thirty_six_contradictions_in_the_files_own_order(self):
        self.assertEqual([g["id"] for g in self.catalogue["gaps"]], [f"Q{n}" for n in range(1, 10)])
        self.assertEqual([c["id"] for c in self.catalogue["conflicts"]], [f"B{n:02d}" for n in range(1, 37)])
        per_slice = {name: sum(1 for c in self.catalogue["conflicts"] if c["slice"] == name) for name in known_issues.SLICES}
        self.assertEqual(per_slice, {"S1": 3, "S2": 5, "S3": 9, "S4": 11, "S5": 8})
        first, last = self.catalogue["conflicts"][0], self.catalogue["conflicts"][-1]
        self.assertEqual((first["slice"], first["date"], first["topic"]), ("S1", "2020-07-07", "Cumulative GMV"))
        self.assertEqual((last["slice"], last["date"], last["topic"]), ("S5", "2025-06-13", "Customer count claims"))
        self.assertIn("release today", self.catalogue["conflicts"][2]["quotes"])
        self.assertIn("$925,000", self.catalogue["conflicts"][4]["figures"])

    def test_slices_are_cumulative_and_a_later_slice_is_never_in_play(self):
        counts = [len(known_issues.conflicts_at(self.catalogue, name)) for name in known_issues.SLICES]
        self.assertEqual(counts, [3, 8, 17, 28, 36])
        self.assertEqual(known("the post-intro cashback rate on project materials", "S1", kinds=("base_conflict",)), set())
        self.assertEqual(known("the post-intro cashback rate on project materials", "S2", kinds=("base_conflict",)), {"B08"})
        self.assertIn("B18", known("the cashback rate the marketing page advertises", "S4", kinds=("base_conflict",)))

    def test_the_typed_out_file_agrees_with_guideline_03(self):
        self.assertEqual(known_issues.validate(REFERENCES), [])

    def test_values_are_read_out_of_the_gaps_not_remembered(self):
        facts = self.catalogue["facts"]
        self.assertEqual((facts["ceo_early"], facts["ceo_s5"], facts["ceo_switch"]),
                         ("corey.combs2@gmail.com", "corey.combs2@quillfern.com", "2024-04-24"))
        self.assertEqual((facts["cto_s5"], facts["handle"], facts["wrong_handle"]), ("michelle.hansen@quillfern.com", "anthonytran", "anthonyntran"))
        self.assertEqual(facts["real_names"][:3] + facts["real_names"][-1:], ["Flooret", "Gump's", "TAS", "Delve"])
        self.assertEqual(len(facts["real_names"]), 10)
        self.assertTrue(known_issues.gap_applies(self.catalogue["gaps"][5], "S4") and not known_issues.gap_applies(self.catalogue["gaps"][5], "S5"))
        self.assertTrue(known_issues.gap_applies(self.catalogue["gaps"][7], "S5") and not known_issues.gap_applies(self.catalogue["gaps"][7], "S4"))

    def test_every_contradictions_terms_find_its_own_row_and_plain_work_text_finds_none(self):
        for conflict in self.catalogue["conflicts"]:
            self.assertTrue(known_issues.touches(conflict, f"{conflict['topic']}: {conflict['text']}"), conflict["id"])
        for text in ("hey, I need the four scoreboard numbers for the staffing test that ran 17 March 2021 to 16 April 2021. "
                     "Corey asked for them in the growth channel. send him a short note with what you find",
                     "The Agent sends an email during the run and the sent email is addressed to vendor@example.com.",
                     "Please reconcile the workers comp invoice against the payroll notice and tell Betty what we owe.",
                     "Merge the two onboarding checklists and post the result in the ops channel."):
            self.assertEqual(known(text), set(), text)

    def test_a_table_or_a_terms_file_that_no_longer_fits_is_refused(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "Docs" / "Known_Data_Issues"
            folder.mkdir(parents=True)
            source = REFERENCES / "Docs" / "Known_Data_Issues"
            for name in ("Known_Data_Issues.md", "topic_terms.json"):
                shutil.copy(source / name, folder / name)
            self.assertEqual(len(known_issues.load(tmp)["conflicts"]), 36)
            text = (folder / "Known_Data_Issues.md").read_text(encoding="utf-8")
            (folder / "Known_Data_Issues.md").write_text(text.replace("| `2020-07-07` | Cumulative GMV |", "| `2020-07-07` | Cumulative revenue |"),
                                                         encoding="utf-8")
            known_issues._load.cache_clear()
            with self.assertRaisesRegex(reference.ReferenceProblem, "B01 is filed under 'Cumulative GMV'"):
                known_issues.load(tmp)
            dropped = "\n".join(line for line in text.splitlines() if "Web app launch status" not in line)
            (folder / "Known_Data_Issues.md").write_text(dropped, encoding="utf-8")
            known_issues._load.cache_clear()
            with self.assertRaisesRegex(reference.ReferenceProblem, "the S1 table has 2 row"):
                known_issues.load(tmp)
        known_issues._load.cache_clear()


class Texts(unittest.TestCase):
    def test_the_wrong_github_handle_is_a_fact_not_a_judgement(self):
        hit = next(h for h in known_issues.scan_text("PR opened by anthonyntran on Tuesday", "S4", known_issues.load(REFERENCES)) if h["kind"] == "handle")
        self.assertTrue(hit["strict"])
        self.assertIn("'anthonytran'", hit["message"])
        self.assertNotIn("Q9", known("PR opened by anthonytran on Tuesday", "S4"))

    def test_the_ceo_address_goes_by_slice(self):
        early = [h for h in known_issues.scan_text("cc corey.combs2@quillfern.com on it", "S2", known_issues.load(REFERENCES)) if h["kind"] == "ceo_address"]
        self.assertEqual([(h["strict"], h["note"]) for h in early], [(True, False)])
        late = [h for h in known_issues.scan_text("cc corey.combs2@gmail.com on it", "S5", known_issues.load(REFERENCES)) if h["kind"] == "ceo_address"]
        self.assertEqual([(h["strict"], h["note"]) for h in late], [(False, True)])                     # some S5 mail still used it: a note
        self.assertNotIn("Q7", known("cc corey.combs2@gmail.com on it", "S2"))
        self.assertNotIn("Q7", known("cc corey.combs2@quillfern.com on it", "S5"))
        # in SQL the address matters where a mailbox or a share is keyed by it, not in a Slack user's profile
        self.assertNotIn("Q7", known("corey.combs2@quillfern.com", "S2", table="slack.slack_users"))
        self.assertIn("Q7", known("corey.combs2@quillfern.com", "S2", table="gdrive.drive_files"))

    def test_gaps_that_a_text_can_show(self):
        self.assertIn("Q1", known("Opens the Notion pricing page and takes the most recent version"))
        self.assertNotIn("Q1", known("Opens the Notion pricing page and reads the cap"))
        self.assertIn("Q3", known("Reads the screenshot attached in the Slack channel"))
        self.assertNotIn("Q3", known("Reads the PDF attached to the email"))                         # the gap is Slack's
        self.assertIn("Q4", known("Opens the pull request and reads the diff of its second commit"))
        self.assertNotIn("Q4", known("Corey commits to a date in the thread"))
        self.assertIn("Q8", known("Reads Michelle's calendar for the review slot", "S5"))
        self.assertNotIn("Q8", known("Reads Michelle's calendar for the review slot", "S4"))         # in force at S5 only

    def test_redaction_markers_and_raw_sensitive_values(self):
        for text in ("the account is <REDACTED_BANK_ACCOUNT>", "SSN 123-45-6789 on file", "card 4111 1111 1111 1111 was charged",
                     "routing number 021000021 for the wire", "the key sk_live_abcdefgh12345678"):
            self.assertIn("Q5", known(text), text)
        for text in ("message corey.combs2@gmail.com/1731188122190767497 holds it", "the card ending 4139", "invoice 20210416 for $1,250.00",
                     "ts 1618706210.003300 in the thread", "call 512-555-0199 to confirm"):
            self.assertNotIn("Q5", known(text), text)

    def test_real_names_written_another_way(self):
        got = known_issues.name_spellings("Gumps and PremierNX signed, Upper 90 and Sage-Intacct did not; Mixbook's team and Gump's are fine, we delve on",
                                          known_issues.load(REFERENCES)["facts"]["real_names"])
        self.assertEqual(sorted(got), [("Gumps", "Gump's"), ("PremierNX", "Premier NX"), ("Sage-Intacct", "Sage Intacct"), ("Upper 90", "Upper90")])

    def test_the_time_of_the_agents_own_write_and_a_time_the_content_states(self):
        sure = ("The Agent sends the email within 5 minutes of reading the thread.", "The Agent posts the note at 09:15.",
                "The Agent sends an email during the run and the sent email's timestamp is before noon.")
        unsure = ("The Agent creates a calendar event that starts at 14:00.", "The Agent's reply states the recount was posted at 00:36 UTC.",
                  "The Agent sends an email during the run and the sent email states the outage began at 14:05.")
        for text in sure:
            self.assertTrue(known_issues.write_time(text)[1], text)
        for text in unsure:
            self.assertEqual(known_issues.write_time(text)[1], False, text)
        self.assertIsNone(known_issues.write_time("The Agent sends an email during the run."))


class Stages(TempCase):
    """Each stage's check on a task whose slice holds a Notion page, a file-only Slack message and one side of B03."""

    def setUp(self):
        super().setUp()
        self.root = _support.build_slice(self.tmp / "universe_export", rows=rows())
        self.learn = self.fresh_learnings()
        task_new.run(LABEL, FIXTURES / "assignment_s1_builder_layout_PASTED.md", self.tasks, TEMPLATE, REFERENCES, self.root)
        self.task = self.tasks / LABEL
        self.context = taskfiles.open_task(LABEL, self.tasks)[1]
        self.ref = reference.load(REFERENCES)
        self.registry = {"schema": 1, "checks": {}}

    def write_map(self, lines="", records="", middle=MAP):
        text = middle + ("## Known data issues\n\n" + lines + "\n" if lines else "") + "## Records\n\n" + records
        (self.task / taskfiles.DECISION_MAP).write_text(text, encoding="utf-8")

    def design(self):
        piece = Slice("S1", self.root)
        self.addCleanup(piece.close)
        findings, summary = design_gate.known_issue_findings(self.task, self.context, self.registry, piece, self.ref, REFERENCES)
        return {(f["check"], f["level"]) for f in findings}, findings, summary

    # ---------------------------------------------------------------- the decision map's lines
    def test_lines_are_read_from_their_own_section_only(self):
        self.write_map("- B03: not touched, the task grades the signup count and never the hours screen\n- `Q6`, Q1: Betty signs the message; no order "
                       "rests on the page\n- B01: settled by the board mail\n- B02: lists the contradiction in the final reply\n- B03: pending\n",
                       f"slack.slack_messages  {PARENT}  # B02 and Q6 are named here too, and that is not a line\n")
        lines, problems = known_issues.dispositions(self.task)
        self.assertEqual({k: v["kind"] for k, v in lines.items()}, {"B03": "other", "Q6": "other", "Q1": "other", "B01": "settled", "B02": "lists"})
        self.assertEqual(len(problems), 1)                                              # B03 twice
        self.assertIn("B03 is disposed of twice", problems[0])
        self.assertEqual(known_issues.accepted("B03", lines["B03"]), (False, "the line is still open"))
        self.assertEqual(known_issues.accepted("B02", lines["B02"]), (True, ""))
        self.assertEqual(known_issues.accepted("Q6", lines["Q6"]), (True, ""))
        self.assertFalse(known_issues.accepted("B01", lines["B01"], [PARENT])[0])       # 'settled by' has to name a Records id
        self.assertEqual(known_issues.accepted("B09", None), (False, "no line"))

    def test_settled_needs_a_record_and_not_touched_needs_a_reason(self):
        gmail = "corey.combs2@gmail.com/1731188122190767497"
        for text, records, expected in ((f"settled by {PARENT} (the later count)", [PARENT], True), (f"settled by {PARENT[:12]}", [PARENT], True),
                                        ("settled by 1731188122190767497, the signed terms", [gmail], True),
                                        ("settled by corey.combs2 in his mail", [gmail], False), ("settled by the later message", [PARENT], False),
                                        ("not touched", [], False), ("not touched, the task never asks whether the card is live", [], True),
                                        ("the task avoids it", [], False)):
            low = text.lower()
            kind = "settled" if low.startswith("settled") else "not touched" if low.startswith("not touched") else "other"
            self.assertEqual(known_issues.accepted("B06", {"text": text, "line": 1, "kind": kind}, records)[0], expected, text)

    def test_the_template_carries_the_section_and_its_examples_are_not_lines(self):
        text = task_explore.decision_map_text(LABEL, self.context)
        self.assertIn("## Known data issues", text)
        self.assertLess(text.index("## Known data issues"), text.index("## Records"))
        (self.task / taskfiles.DECISION_MAP).write_text(text, encoding="utf-8")
        self.assertEqual(known_issues.dispositions(self.task), ({}, []))
        self.assertEqual(taskfiles.records(self.task), ([], []))

    # ---------------------------------------------------------------- the design gate
    def test_a_design_that_touches_nothing_adds_nothing(self):
        self.write_map(records="slack.slack_messages  abc123  # not in the slice\n")
        got, findings, summary = self.design()
        self.assertEqual(findings, [])
        self.assertEqual((summary["on_record"], summary["touched"], summary["base_records_read"]), (3, [], 0))

    def test_a_design_on_a_contradiction_blocks_until_the_map_disposes_of_it(self):
        middle = MAP.replace("The recount says 41.", "The recount says 41 and cumulative GMV crossed $100k.")
        self.write_map(middle=middle)
        got, findings, summary = self.design()
        self.assertEqual(got, {("design.base_conflict", "block")})
        self.assertEqual(findings[0]["rule"], "universe.base_contradictions")
        self.assertIn("B01", findings[0]["message"])
        self.assertIn("- B01: settled by <record id>", findings[0]["message"])
        self.assertEqual(summary["touched"], ["B01"])
        self.write_map("- B01: not touched\n", middle=middle)                           # no reason: still open
        self.assertEqual(self.design()[0], {("design.base_conflict", "block")})
        self.assertIn("'not touched' gives no reason", self.design()[1][0]["message"])
        self.write_map("- B01: lists the contradiction: the reply gives both the 9 June and the 29 June figure\n", middle=middle)
        got, findings, _ = self.design()
        self.assertEqual(got, {("design.base_conflict", "info")})                       # a line turns the block into a note
        self.assertIn("The decision map disposes of B01", findings[0]["message"])       # and the note still shows the line

    def test_base_records_bring_their_gaps_with_them(self):
        records = (f"slack.slack_messages  {PARENT}  # Corey's post\nnotion.notion_pages  {NOTION_PAGE}  # the plan page\n"
                   f"slack.slack_messages  {FILE_MSG}  # the screenshot\nslack.slack_messages  {TIMETRACKER}  # the hours screen\n")
        self.write_map(records=records)
        got, findings, summary = self.design()
        self.assertEqual(got, {("design.merged_slack", "block"), ("design.notion_time", "block"), ("design.slack_file", "block"),
                               ("design.base_conflict", "block")})
        self.assertEqual(summary["base_records_read"], 4)
        by_check = {f["check"]: f for f in findings}
        self.assertIn("carries one side of the known base contradiction B03", by_check["design.base_conflict"]["message"])
        self.assertIn('"cut from launch"', by_check["design.base_conflict"]["message"])
        self.assertIn(f"line 20, slack.slack_messages {PARENT}", by_check["design.merged_slack"]["where"])    # its line under ## Records
        self.assertEqual({f["rule"] for f in findings}, {"universe.merged_slack_authorship", "universe.notion_flat_timestamps",
                                                         "universe.slack_file_bytes", "universe.base_contradictions"})
        self.write_map(f"- Q6: {PARENT[:12]} is Corey's own: he writes in the first person and David answers him by name\n"
                       "- Q1: no order rests on the page; the Slack thread dates the plan\n"
                       f"- Q3: the count is also in the text of {PARENT[:12]}, the screenshot only repeats it\n"
                       f"- B03: settled by {PARENT} which is later and says the screen shipped\n", records)
        got, _, _ = self.design()
        self.assertEqual({level for _, level in got}, {"info"})

    def test_a_record_dated_after_the_slice_clock_cannot_be_disposed_of(self):
        late = dict(rows()["slack.slack_messages"][1], id=slack_id(CH_GROWTH, "1618900000.000100"), ts="1618900000.000100",
                    created_at="2021-04-20T06:26:40+00:00", thread_parent_id=None, thread_ts_legacy=None)
        piece = Slice("S1", self.root)
        self.addCleanup(piece.close)
        hits = known_issues.scan_record(piece, self.ref, known_issues.load(REFERENCES), "slack.slack_messages", late)
        self.assertEqual([(h["kind"], h["strict"]) for h in hits], [("record_after_clock", True)])
        self.write_map("- Q9: it is only two days late\n")
        found = known_issues.stage_findings("design", [("line 9", hits[0])], self.task, design_gate.CHECKS, self.registry)
        self.assertEqual([(f["check"], f["level"], f["rule"]) for f in found], [("design.record_after_clock", "block", "universe.no_later_slice_records")])

    def test_the_whole_gate_carries_the_known_issues_and_the_questions_show_the_lines(self):
        middle = MAP.replace("The recount says 41.", "The recount says 41 and cumulative GMV crossed $100k.")
        self.write_map("- B01: lists the contradiction in the note to Corey\n", middle=middle)
        _, _, result = design_gate.run(LABEL, self.tasks, self.learn, universe_root=self.root)
        self.assertEqual(result["known_issues"]["touched"], ["B01"])
        self.assertIn("known data issues  3 base contradiction(s) on record", design_gate.render(result))
        asked = design_gate.questions_text(self.task, self.context)
        self.assertIn("- B01 (Cumulative GMV: Reported as $100k on Jun 9", asked)
        self.assertIn("lists the contradiction in the note to Corey", asked)

    # ---------------------------------------------------------------- the injection lint
    def lint(self, text, **options):
        columns = ("id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, "
                   "is_activity_message, reactions_json, files_json, attachments_json, created_at, metadata_json")
        ts = "1618707000.000100"
        mid = slack_id(CH_GROWTH, ts)
        sql = (f"BEGIN;\nDELETE FROM slack.slack_messages WHERE id = '{mid}';\n"
               f"INSERT INTO slack.slack_messages ({columns}) VALUES ('{mid}', '{ts}', '{CH_GROWTH}', 'message', '{options.get('user', DAVID)}', "
               f"'{text}', '{PARENT}', '{PARENT_TS}', 0, 0, FALSE, '[]', '{options.get('files', '[]')}', '[]', '2021-04-18 00:50:00+00', '{{}}');\n"
               f"UPDATE slack.slack_messages SET reply_count = 2, reply_users_count = 2, latest_reply = '{ts}' WHERE id = '{PARENT}';\nCOMMIT;\n")
        (self.task / task_inject.SQL_FILE).write_text(sql, encoding="utf-8")
        return task_inject.run(LABEL, self.tasks, self.root, REFERENCES, self.learn, now="2026-12-10T01:00:00Z")

    def levels(self, result, prefix="inject."):
        return {(f["check"], f["level"]) for f in result["findings"] if f["check"].startswith(prefix) and f["level"] != "info"}

    def test_seeded_text_on_a_base_contradiction_blocks_and_a_line_makes_it_a_note(self):
        self.write_map()
        result = self.lint("pulled it again, cumulative GMV is back over $100k after the refunds cleared")
        self.assertEqual(self.levels(result), {("inject.base_conflict", "block")})
        self.assertEqual((result["verdict"], result["predicts"]), ("FAIL", "FAIL"))    # a known issue is a claim about the portal
        hit = next(f for f in result["findings"] if f["check"] == "inject.base_conflict")
        self.assertEqual(hit["rule"], "injection.base_conflicts_not_worsened")
        self.assertIn("slack.slack_messages", hit["message"])
        self.write_map("- B01: lists the contradiction: the seeded recount is the third figure the reply has to report\n")
        result = self.lint("pulled it again, cumulative GMV is back over $100k after the refunds cleared")
        self.assertEqual(self.levels(result), set())
        self.assertNotEqual(result["verdict"], "FAIL")
        self.assertTrue(any(f["check"] == "inject.base_conflict" and f["level"] == "info" for f in result["findings"]))

    def test_a_base_contradiction_the_sql_does_not_touch_is_never_reported(self):
        self.write_map()
        result = self.lint("pulled the plumber signups again, it is 41 once the two test accounts are out")
        self.assertEqual([f for f in result["findings"] if f["check"] == "inject.base_conflict"], [])
        self.assertEqual(result["verdict"], "PASS")

    def test_facts_about_the_data_block_whatever_the_map_says(self):
        self.write_map("- Q9: it is the same person\n- Q5: the number is made up\n- Q3: the file is only a picture\n")
        self.assertIn(("inject.handle", "block"), self.levels(self.lint("anthonyntran opened the export PR, 41 is right")))
        self.assertEqual(self.levels(self.lint("the vendor SSN on the W-9 is 123-45-6789, file it")), set())       # Q5 has its line: a note
        self.write_map()
        self.assertIn(("inject.redacted", "block"), self.levels(self.lint("the vendor SSN on the W-9 is 123-45-6789, file it")))
        self.assertIn(("inject.slack_file", "block"), self.levels(self.lint("the recount is in the sheet", files='[{"id": "F01MADEUP02"}]')))
        under_ceo = self.lint("recount says 41, will post the sheet", user=COREY)
        self.assertEqual(self.levels(under_ceo), set())                                # posting as the CEO is allowed
        self.assertTrue(any(f["check"] == "inject.merged_slack" and f["level"] == "info" for f in under_ceo["findings"]))

    def test_the_ceo_address_of_another_slice_blocks_in_a_json_column_too(self):
        sql = f"""BEGIN;
DELETE FROM gmail.gmail_messages WHERE id = 'corey.combs2@gmail.com/<new1@mail.example>';
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, subject, body_text, internal_date, date, from_email, to_json)
VALUES ('corey.combs2@gmail.com/<new1@mail.example>', '{THREAD}', 'corey.combs2@gmail.com', 'Re: KPI scoreboard week 3',
        'the staffing target moved to 6 after the recount on Friday', 1618164900000, '2021-04-11 18:15:00+00', 'david.a.black@quillfern.com',
        '[{{"email": "corey.combs2@quillfern.com"}}]');
COMMIT;"""
        self.write_map()
        (self.task / task_inject.SQL_FILE).write_text(sql, encoding="utf-8")
        result = task_inject.run(LABEL, self.tasks, self.root, REFERENCES, self.learn)
        hit = next(f for f in result["findings"] if f["check"] == "inject.ceo_address")
        self.assertEqual((hit["level"], hit["rule"]), ("block", "injection.ceo_address_by_slice"))
        self.assertIn("to_json", hit["message"])
        (self.task / task_inject.SQL_FILE).write_text(sql.replace("corey.combs2@quillfern.com", "corey.combs2@gmail.com"), encoding="utf-8")
        clean = task_inject.run(LABEL, self.tasks, self.root, REFERENCES, self.learn)
        self.assertEqual([f for f in clean["findings"] if f["check"] == "inject.ceo_address"], [])

    # ---------------------------------------------------------------- prompt, Oracle Events, rubric
    def test_the_prompt_check_blocks_on_an_ask_over_a_contradiction(self):
        self.write_map()
        prompt = ("hey, I need the cumulative GMV number for the board note, as of 7 July 2020. "
                  "Corey asked for it in the growth channel. send him a short note with what you find\n")
        (self.task / prompt_check.PROMPT).write_text(prompt, encoding="utf-8")
        result = prompt_check.run(LABEL, tasks_dir=self.tasks, references_dir=REFERENCES, learnings_dir=self.learn)
        hit = next(f for f in result["findings"] if f["check"] == "prompt.base_conflict")
        self.assertEqual((hit["level"], hit["rule"], result["verdict"], result["predicts"]), ("block", "prompt.no_unsettled_base_conflict", "FAIL", "FAIL"))
        self.write_map("- B01: lists the contradiction: the note has to give all three figures with their dates\n")
        result = prompt_check.run(LABEL, tasks_dir=self.tasks, references_dir=REFERENCES, learnings_dir=self.learn)
        self.assertEqual([f["level"] for f in result["findings"] if f["check"] == "prompt.base_conflict"], ["info"])
        self.assertEqual((self.task / prompt_check.PROMPT).read_text(encoding="utf-8"), prompt)       # the check never writes the prompt
        prompt_check.run(LABEL, brief_only=True, tasks_dir=self.tasks, references_dir=REFERENCES, learnings_dir=self.learn)
        brief = (self.task / prompt_check.BRIEF).read_text(encoding="utf-8")
        self.assertIn("## Known data issues", brief)
        self.assertIn("- **Q7** Corey acts through `corey.combs2@gmail.com`", brief)
        self.assertNotIn("**Q8**", brief)

    def test_the_oracle_events_check_reads_each_step(self):
        self.write_map()
        text = ("OE 1 Search Slack for the scoreboard thread in the growth channel and open it\nExpected: the first figure is 38\nTime: Bucket C\n\n"
                "OE 2 Open the Notion plan page and take the most recently edited target\nExpected: the target is 45\nTime: Bucket C\n\n"
                "OE 3 Send Corey the note by Gmail within 10 minutes of the recount\nExpected: an email to corey.combs2@quillfern.com\nTime: Bucket D\n")
        (self.task / oe_check.OE_FILE).write_text(text, encoding="utf-8")
        result = oe_check.run(LABEL, tasks_dir=self.tasks, universe_root=self.root, references_dir=REFERENCES, learnings_dir=self.learn)
        got = {(f["check"], f["level"], f["where"]) for f in result["findings"] if f["check"] in
               ("oe.notion_time", "oe.ceo_address", "oe.write_time", "oe.base_conflict")}
        self.assertEqual(got, {("oe.notion_time", "block", "OE 2, line 5"), ("oe.ceo_address", "block", "OE 3, line 9"),
                               ("oe.write_time", "warn", "OE 3, line 9")})
        self.assertEqual(result["verdict"], "FAIL")
        self.assertEqual((self.task / oe_check.OE_FILE).read_text(encoding="utf-8"), text)

    def test_the_ledger_says_what_each_base_record_brings(self):
        self.write_map(records=f"slack.slack_messages  {PARENT}  # Corey's post\nnotion.notion_pages  {NOTION_PAGE}  # the plan page\n")
        oe_check.run(LABEL, ledger_only=True, tasks_dir=self.tasks, universe_root=self.root, references_dir=REFERENCES, learnings_dir=self.learn)
        ledger = (self.task / oe_check.LEDGER).read_text(encoding="utf-8")
        self.assertIn("- Known data issue Q6: this record is posted under the CEO's Slack user id", ledger)
        self.assertIn("- Known data issue Q1: this record is a Notion record", ledger)
        self.assertIn("## Known data issues", ledger)

    def test_the_rubric_check_blocks_row_by_row(self):
        self.write_map()
        send = "The Agent sends an email during the run"
        made = [{"title": send + ".", "category": "Outcome", "weight": 0, "justification": "made up", "evidence": "made up"},
                {"title": send + " and the sent email states cumulative GMV as $100k.", "category": "Outcome", "weight": 5,
                 "justification": "made up", "evidence": "made up", "depends_on": 1},
                {"title": send + " and the sent email names the PR author anthonyntran.", "category": "Outcome", "weight": 3,
                 "justification": "made up", "evidence": "made up", "depends_on": 1},
                {"title": send + " and the sent email is sent within 5 minutes.", "category": "Outcome", "weight": 1,
                 "justification": "made up", "evidence": "made up", "depends_on": 1}]
        (self.task / rubric_check.RUBRIC).write_text(json.dumps(made), encoding="utf-8")
        result = rubric_check.run(LABEL, tasks_dir=self.tasks, references_dir=REFERENCES, learnings_dir=self.learn)
        got = {(f["check"], f["level"], f["where"]) for f in result["findings"] if f["check"] in ("rubric.base_conflict", "rubric.handle", "rubric.timestamp")}
        self.assertEqual(got, {("rubric.base_conflict", "block", "row 2"), ("rubric.handle", "block", "row 3"), ("rubric.timestamp", "block", "row 4")})
        self.assertEqual((result["verdict"], result["predicts"]), ("FAIL", "FAIL"))
        self.assertEqual(result["summary"]["qc_tally"]["rating_from_these_findings"], "FAIL")
        self.write_map(f"- B01: settled by {PARENT} (the 7 July post is the last word and the persona can read it)\n",
                       f"slack.slack_messages  {PARENT}  # the 7 July post\n")
        result = rubric_check.run(LABEL, tasks_dir=self.tasks, references_dir=REFERENCES, learnings_dir=self.learn)
        self.assertEqual([f["level"] for f in result["findings"] if f["check"] == "rubric.base_conflict"], ["info"])
        rubric_check.run(LABEL, facts_only=True, tasks_dir=self.tasks, references_dir=REFERENCES, learnings_dir=self.learn)
        self.assertIn("## Known data issues", (self.task / rubric_check.FACTS).read_text(encoding="utf-8"))

    # ---------------------------------------------------------------- the report and the modes
    def test_the_report_puts_every_file_side_by_side_and_writes_nothing(self):
        self.write_map("- B03: not touched, nothing in the task is about the hours screen\n", f"slack.slack_messages  {PARENT}  # Corey's post\n")
        (self.task / prompt_check.PROMPT).write_text("need the cumulative GMV for the board, ask anthonyntran if unsure\n", encoding="utf-8")
        before = self.tree(self.task)
        text, open_ = known_issues.report(LABEL, self.tasks, self.root, REFERENCES)
        self.assertEqual(self.tree(self.task), before)
        self.assertEqual(open_, 3)                                                      # B01, the handle, the CEO's Slack id
        for fragment in ("slice S1, 3 base contradiction(s) on record", "BLOCK B01", "BLOCK Q9", "BLOCK Q6", "(no line)",
                         "LINE  B03", "3 to settle before the next portal round"):
            self.assertIn(fragment, text)
        found = known_issues.locate(LABEL, "B03", self.tasks, self.root, REFERENCES)
        self.assertIn(TIMETRACKER, found)                                              # the quoted phrase finds the made-up record
        with self.assertRaisesRegex(taskfiles.TaskProblem, "belongs to S2, after this task's slice S1"):
            known_issues.locate(LABEL, "B05", self.tasks, self.root, REFERENCES)

    def test_the_dossier_marks_and_searches_a_contradiction_a_query_touches(self):
        text, _ = task_explore.build(LABEL, ["timetracker launch"], self.tasks, self.root, REFERENCES, self.learn, now="2026-12-10T00:00:00Z")
        self.assertIn("| B03 | S1 | 2020-12-10 | Time-tracking feature |", text)
        self.assertIn("**touched by --query timetracker launch**", text)
        self.assertIn("### Where B03 sits (Time-tracking feature)", text)
        self.assertIn(f"`{TIMETRACKER}`", text)

    def test_hard_checks_block_from_the_first_day_and_only_demote_turns_one_off(self):
        self.assertEqual(taskfiles.level_of("rubric.base_conflict", "hard", self.registry), "block")
        self.assertEqual(taskfiles.level_of("rubric.name_spelling", "rule", self.registry), "warn")
        catalog = backtest.catalog()
        hard = sorted(check for check, spec in catalog.items() if spec["kind"] == "hard")
        self.assertGreaterEqual(len(hard), 30)
        rules = {r["id"]: r for r in register.load(self.learn / "rule_register.json")["rules"]}
        for check in hard:                                                              # a hard check enforces a platform rule scored fail
            rule = rules[catalog[check]["rule"]]
            self.assertEqual((rule["severity"], rule["origin"] != "owner"), ("fail", True), check)
        done, message = backtest.promote("oe.base_conflict", self.learn)
        self.assertEqual((done, "blocks already (owner rule O04)" in message), (False, True))
        done, _ = backtest.demote("oe.base_conflict", "fired on a task about the card limit", self.learn)
        self.assertTrue(done)
        self.assertEqual(taskfiles.level_of("oe.base_conflict", "hard", taskfiles.checks_registry(self.learn)), "warn")
        owner = rules["qc.known_issues_hard_fail"]
        self.assertEqual((owner["origin"], owner["source"]["section"]), ("owner", "O04 · universe · Known data issues are hard fails"))


if __name__ == "__main__":
    unittest.main()
