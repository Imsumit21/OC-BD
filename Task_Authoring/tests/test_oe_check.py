"""/create-oe-writing on a MADE-UP task. The Oracle Event and human-time texts below are throwaway test strings written to trip
one check each; none of it is task material, and the tool is shown never to write either file."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _support  # noqa: E402
from _support import CH_GROWTH, DAVID, EXEC_MSG, PARENT, REFERENCES, REPLY, TempCase, made_up_task, slack_id  # noqa: E402

import oe_check  # noqa: E402
import reference  # noqa: E402
import taskfiles  # noqa: E402
import visibility  # noqa: E402
from common import write_json_atomic  # noqa: E402


def oes(*steps):
    """steps: (what, expected, time line or None) -> the text of a made-up Oracle Events file."""
    lines = []
    for n, (what, expected, timed) in enumerate(steps, 1):
        lines.append(f"OE {n} {what}")
        if expected is not None:
            lines.append(f"Expected: {expected}")
        if timed is not None:
            lines.append(timed)
        lines.append("")
    return "\n".join(lines)


GOOD = oes(("Search Slack for the scoreboard thread in the growth channel and open it", f"message {PARENT} holds the first figure", "Time: Bucket C, grouped with OE 1-2"),
           ("Read the reply in that Slack thread", f"message {REPLY} gives 38", "Time: Bucket C, grouped with OE 1-2"),
           ("Search Gmail for the week 3 targets", "the email of 10 April 2021 says staffing is at 5 of 5", "Time: Bucket C"),
           ("Send an email to Corey with the four numbers", "one email, to corey.combs2@gmail.com, stating 38", "Time: Bucket D"))
GOOD_TIME = "OE 1–2 → Bucket C\nOE 3 → Bucket C\nOE 4 → Bucket D\n\nTotal: 2–4 h\n"


class Parsing(unittest.TestCase):
    def test_oracle_events(self):
        events, stray = oe_check.parse_oes("a note above\n" + GOOD)
        self.assertEqual([e["n"] for e in events], [1, 2, 3, 4])
        self.assertEqual(stray, [(1, "a note above")])
        self.assertEqual((len(events[0]["expected"]), events[0]["time_lines"][0][1]), (1, "Time: Bucket C, grouped with OE 1-2"))
        self.assertIn("Search Slack", events[0]["text"])

    def test_time_file_lines(self):
        blocks, stated, loose = oe_check.parse_time_file("OE 1–3 → Bucket C\nOE 4 -> bucket d\nOE 5: Bucket E\nbucket B for OE 6\nTotal 3.5–7 h\n")
        self.assertEqual([(b["first"], b["last"], b["bucket"], b["exact"]) for b in blocks], [(1, 3, "C", True), (4, 4, "D", False), (5, 5, "E", False)])
        self.assertEqual(stated, (3.5, 7.0))
        self.assertEqual([number for number, _ in loose], [4])

    def test_sums_by_both_tables(self):
        blocks = [{"bucket": "A"}, {"bucket": "C"}, {"bucket": "F"}]
        self.assertEqual(oe_check.sums(blocks, oe_check.SKILL_ENDS), (4.5, 7.25))       # A counts from 0 in the /oe review skill
        self.assertEqual(oe_check.sums(blocks, oe_check.GUIDE_ENDS), (4.6, 7.25))       # and from 0.1 in guideline 06


class Checks(TempCase):
    def setUp(self):
        super().setUp()
        self.task, self.root, self.learn = made_up_task(self)
        self.context = taskfiles.open_task("made_up_task", self.tasks)[1]
        self.ref = reference.load(REFERENCES)
        self.piece = taskfiles.open_slice(self.context, self.root)
        self.addCleanup(self.piece.close)
        person = self.context["assignment"]["persona"]
        self.persona = visibility.Persona(self.piece, person["name"], person["email"])

    def found(self, oe_text, time_text="", registry=None, seeded=()):
        return oe_check.check(oe_text, time_text, self.context, self.ref, registry or {"schema": 1, "checks": {}}, self.piece, self.persona, seeded)

    def ids(self, oe_text, time_text=""):
        return {f["check"] for f in self.found(oe_text, time_text)[0] if f["level"] != "info"}

    def test_a_well_formed_file_leaves_only_the_horizon(self):
        findings, summary = self.found(GOOD, GOOD_TIME)
        self.assertEqual({f["check"] for f in findings if f["level"] != "info"}, {"time.horizon"})     # 2–4 h; medium is 4–15 h
        self.assertEqual((summary["events"], summary["work_blocks"], summary["low"], summary["high"], summary["midpoint"]), (4, 3, 2.0, 4.0, 3.0))
        self.assertEqual(summary["stated"], (2.0, 4.0))

    def test_no_oracle_event_at_all_blocks(self):
        findings, _ = self.found("some notes, no numbered steps\n")
        self.assertEqual([(f["check"], f["level"]) for f in findings], [("oe.unreadable", "block")])

    def test_numbering_heading_and_fields(self):
        text = "OE 1 Search Slack for the thread\nExpected: found\nTime: Bucket A\n\nOE 3 Search Gmail\nTime: Bucket A\n\n## Oe 4 Send an email\nExpected: sent\ntime: bucket b\n"
        got = self.ids(text)
        self.assertLessEqual({"oe.numbering", "oe.expected_missing", "oe.heading_form", "oe.time_line"}, got)

    def test_time_line_must_be_the_exact_form(self):
        for line in ("Time: bucket B", "time: Bucket B", "Time: Bucket G", "Time: 30 minutes", "Time: Bucket B (about half an hour)"):
            text = oes(("Search Slack and Gmail", "found", line))
            self.assertIn("oe.time_line", self.ids(text), line)
        for line in ("Time: Bucket B", "Time: Bucket C, grouped with OE 1-2"):
            self.assertNotIn("oe.time_line", self.ids(oes(("Search Slack and Gmail", "found", line))), line)

    def test_what_an_oracle_event_must_not_be(self):
        cases = {"oe.non_action": "Read the Slack thread and do not reply to it",
                 "oe.final_response": "In its final response the agent names the Slack thread",
                 "oe.hedge": "Post in Slack or send a Gmail note, either is fine",
                 "oe.hidden_tool": "Use gmail_insert_email to place the Slack summary",
                 "oe.service": "Search Slack, then open the Linear ticket"}                    # Linear starts at S3
        for check, what in cases.items():
            self.assertIn(check, self.ids(oes((what, "something", "Time: Bucket A"))), check)
        self.assertIn("oe.service", self.ids(oes(("Open the Trello card for the Slack thread", "x", "Time: Bucket A"))))

    def test_every_required_app_must_appear(self):
        only_slack = oes(("Search Slack for the thread", "found", "Time: Bucket A"))
        missing = [f for f in self.found(only_slack)[0] if f["check"] == "oe.required_app"]
        self.assertEqual(len(missing), 1)
        self.assertIn("Gmail", missing[0]["message"])

    def test_cited_records_are_checked_against_the_slice_and_the_persona(self):
        unknown = "0" * 32
        text = oes((f"Read Slack message {unknown} and Gmail", "x", "Time: Bucket A"), (f"Read Slack message {EXEC_MSG}", "x", "Time: Bucket A"),
                   (f"Read Slack message {REPLY}", "x", "Time: Bucket A"))
        records = [f for f in self.found(text)[0] if f["check"] == "oe.record"]
        self.assertEqual([f["where"][:4] for f in records], ["OE 1", "OE 2"])
        self.assertIn("not a record of S1", records[0]["message"])
        self.assertIn("cannot read", records[1]["message"])                                # #exec is private; David is not a member
        self.assertEqual([f for f in self.found(text, seeded={unknown})[0] if f["check"] == "oe.record" and f["where"].startswith("OE 1")], [])

    def test_an_em_dash_in_either_file_breaks_the_owners_rule(self):
        text = GOOD + "OE 5 Read the Slack thread \u2014 all of it\nExpected: the reply\nTime: Bucket A\n"
        findings, _ = self.found(text, GOOD_TIME + "OE 5 \u2192 Bucket A \u2014 quick\n")
        got = [(f["check"], f["level"], f["where"]) for f in findings if f["rule"] == "qc.no_em_dash"]
        self.assertEqual(got, [("oe.em_dash", "block", "OE 5, line 16"), ("time.em_dash", "block", "05_Human_Time.md line 6")])
        self.assertEqual([f for f in self.found(GOOD, GOOD_TIME)[0] if f["rule"] == "qc.no_em_dash"], [])   # 'OE 1\u20132' is an en dash

    def test_a_date_after_the_clock_is_a_note(self):
        late = [f for f in self.found(oes(("Read the Slack and Gmail threads", "the reply of 2021-04-20 14:00 gives 38", "Time: Bucket A")))[0]
                if f["check"] == "oe.date_after_clock"]
        self.assertEqual([f["level"] for f in late], ["info"])

    def test_error_recovery_needs_its_own_step(self):
        self.context["assignment"]["task_characteristic"] = ["Error Recovery"]
        self.assertIn("oe.error_or_async", self.ids(GOOD, GOOD_TIME))
        with_retry = GOOD + "OE 5 The Gmail search times out; retry it after the error\nExpected: the second attempt returns the email\nTime: Bucket A\n"
        self.assertNotIn("oe.error_or_async", self.ids(with_retry, GOOD_TIME + "OE 5 → Bucket A\n"))

    def test_time_file_format_and_letters(self):
        got = self.found(GOOD, "OE 1-2 -> bucket c\nOE 3 → Bucket 0\nOE 4 → Bucket D\nbucket B is for OE 9\nTotal: 1.5–3 h\n")[0]
        by_check = {}
        for f in got:
            by_check.setdefault(f["check"], []).append(f["message"])
        self.assertEqual(len(by_check["time.line_format"]), 2)                             # the loose line and the inexact arrow
        self.assertIn("Bucket 0", by_check["time.bucket_letter"][0])
        self.assertIn("A to F only", by_check["time.bucket_letter"][0])

    def test_every_oe_in_exactly_one_line(self):
        message = next(f["message"] for f in self.found(GOOD, "OE 1–2 → Bucket C\nOE 2–3 → Bucket C\nOE 6 → Bucket A\nTotal: 1–2.25 h\n")[0]
                       if f["check"] == "time.coverage")
        self.assertIn("not covered: OE 4", message)
        self.assertIn("covered twice: OE 2", message)
        self.assertIn("beyond the last OE: 6", message)

    def test_stated_total_and_the_two_bucket_tables(self):
        time_text = "OE 1–2 → Bucket A\nOE 3 → Bucket C\nOE 4 → Bucket D\n"
        self.assertIn("no stated total", next(f["message"] for f in self.found(GOOD, time_text)[0] if f["check"] == "time.sum"))
        wrong = next(f["message"] for f in self.found(GOOD, time_text + "Total: 3–5 h\n")[0] if f["check"] == "time.sum")
        self.assertIn("is not the sum of the buckets, 1.5–3.25 h", wrong)
        guideline = next(f["message"] for f in self.found(GOOD, time_text + "Total: 1.6–3.25 h\n")[0] if f["check"] == "time.sum")
        self.assertIn("bucket-zero", guideline)                                            # the sum by guideline 06's table: named, not silently accepted
        self.assertEqual([f for f in self.found(GOOD, time_text + "Total: 1.5–3.25 h\n")[0] if f["check"] == "time.sum"], [])

    def test_time_file_and_oe_time_lines_must_agree(self):
        got = [f for f in self.found(GOOD, "OE 1–2 → Bucket C\nOE 3 → Bucket C\nOE 4 → Bucket E\nTotal: 3–6 h\n")[0] if f["check"] == "time.disagrees_with_oes"]
        self.assertEqual([f["message"][:5] for f in got], ["OE 4 "])                         # D on the OE, E in the file
        regrouped = [f["message"] for f in self.found(GOOD, "OE 1 → Bucket C\nOE 2–3 → Bucket C\nOE 4 → Bucket D\nTotal: 2–4 h\n")[0]
                     if f["check"] == "time.disagrees_with_oes"]
        self.assertEqual(len(regrouped), 3)                                                # OE 1, 2 and 3 sit in other blocks than their Time lines say
        self.assertIn("grouped with OE 1-2", regrouped[0])
        self.assertIn("no group", regrouped[2])

    def test_a_group_that_does_not_contain_its_own_oe(self):
        text = oes(("Search Slack and Gmail", "found", "Time: Bucket B, grouped with OE 2-3"))
        self.assertIn("does not contain OE 1", " ".join(f["message"] for f in self.found(text)[0] if f["check"] == "oe.time_line"))

    def test_horizon_band_uses_the_midpoint(self):
        inside = "OE 1–2 → Bucket D\nOE 3 → Bucket D\nOE 4 → Bucket E\nTotal: 4–8 h\n"
        self.assertNotIn("time.horizon", {f["check"] for f in self.found(GOOD, inside)[0]})
        self.assertEqual(self.found(GOOD, inside)[1]["midpoint"], 6.0)

    def test_buckets_are_read_from_the_oes_when_the_time_file_is_unwritten(self):
        findings, summary = self.found(GOOD, "")
        self.assertIn("time.source", {f["check"] for f in findings})
        self.assertEqual((summary["work_blocks"], summary["low"], summary["high"]), (3, 2.0, 4.0))      # OE 1-2 is one block, counted once
        partial = oes(("Search Slack and Gmail", "found", "Time: Bucket A"), ("Send the email", "sent", None))
        self.assertIn("time.missing", {f["check"] for f in self.found(partial, "")[0]})

    def test_five_single_a_buckets_in_a_row(self):
        steps = [(f"Search Slack and Gmail for item {i}", "found", "Time: Bucket A") for i in range(6)]
        time_text = "".join(f"OE {i} → Bucket A\n" for i in range(1, 7)) + "Total: 0–1.5 h\n"
        self.assertIn("time.ungrouped", self.ids(oes(*steps), time_text))

    def test_rule_checks_warn_and_name_their_rule(self):
        for f in self.found(oes(("Read the Slack thread and do not reply", "x", "time: bucket b")), "OE 1 → Bucket 0\n")[0]:
            if f["level"] == "info" and f["rule"] is None:
                continue
            self.assertEqual(oe_check.CHECKS[f["check"]][0], f["rule"])
            self.assertIn(f["level"], ("warn", "info"))                                # no em dash in this text, so nothing blocks


class Run(TempCase):
    def setUp(self):
        super().setUp()
        self.task, self.root, self.learn = made_up_task(self)

    def run_it(self, **kwargs):
        return oe_check.run("made_up_task", tasks_dir=self.tasks, universe_root=self.root, references_dir=REFERENCES, learnings_dir=self.learn, **kwargs)

    def test_unwritten_oracle_events_are_refused(self):
        with self.assertRaises(taskfiles.TaskProblem):
            self.run_it()

    def test_neither_hand_written_file_is_touched(self):
        (self.task / oe_check.OE_FILE).write_text(GOOD, encoding="utf-8")
        (self.task / oe_check.TIME_FILE).write_text(GOOD_TIME, encoding="utf-8")
        before = self.tree(self.task)
        result = self.run_it()
        after = self.tree(self.task)
        for name in (oe_check.OE_FILE, oe_check.TIME_FILE, "04_Prompt.txt", "09_Rubrics.json"):
            self.assertEqual(after[name], before[name], name)
        self.assertEqual((result["stage"], result["verdict"], result["summary"]["midpoint"]), ("oe", "WARN", 3.0))
        self.assertEqual(set(result["files"]), {oe_check.OE_FILE, oe_check.TIME_FILE})
        report = (self.task / oe_check.REPORT).read_text(encoding="utf-8")
        self.assertIn("2–4 h", report)
        self.assertIn("Nothing above is a suggested wording", report)

    def test_the_human_time_view_shows_the_sums_and_only_the_time_findings(self):
        (self.task / oe_check.OE_FILE).write_text(GOOD + "OE 5 Read the Slack thread and do not reply\nExpected: x\nTime: Bucket A\n", encoding="utf-8")
        (self.task / oe_check.TIME_FILE).write_text(GOOD_TIME, encoding="utf-8")
        result = self.run_it()
        self.assertIn("oe.non_action", {f["check"] for f in result["findings"]})
        view = oe_check.render_time(result)
        self.assertIn("HUMAN TIME: WARN", view)
        self.assertIn("sum of the buckets   2–4 h", view)
        self.assertIn("midpoint             3 h   medium is 4–15 h", view)
        self.assertIn("not covered: OE 5", view)
        self.assertNotIn("non-action", view)                                           # an Oracle Events finding, shown by the full check

    def test_the_ledger_lists_records_with_what_the_persona_can_read(self):
        (self.task / taskfiles.DECISION_MAP).write_text(
            f"# Decision map\n\n## Records\n\nslack.slack_messages  {REPLY}  # the revised figure\nslack.slack_messages  {EXEC_MSG}  # board only\n"
            f"slack.slack_messages  {'0' * 32}  # a wrong id\n", encoding="utf-8")
        self.run_it(ledger_only=True)
        ledger = (self.task / oe_check.LEDGER).read_text(encoding="utf-8")
        self.assertIn("marketplace signups revised to 38 after the recount", ledger)        # the record's exact text
        self.assertIn("Persona: **yes**", ledger)
        self.assertIn("Persona: **no**", ledger)
        self.assertIn("**Not found** in S1", ledger)
        self.assertIn("holds no Oracle Event text", ledger)
        self.assertIn("## Your own rules", ledger)
        self.assertIn("`qc.no_em_dash`", ledger)
        self.assertFalse((self.task / "Working_Files/checks/oe.json").exists())

    def test_a_row_seeded_by_the_sql_is_known_to_the_ledger_and_the_check(self):
        ts = "1618707000.000100"
        new = slack_id(CH_GROWTH, ts)
        columns = ("id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, "
                   "is_activity_message, reactions_json, files_json, attachments_json, created_at, metadata_json")
        (self.task / "01_Universe_Inject.sql").write_text(
            f"BEGIN;\nDELETE FROM slack.slack_messages WHERE id = '{new}';\nINSERT INTO slack.slack_messages ({columns}) VALUES ('{new}', '{ts}', "
            f"'{CH_GROWTH}', 'message', '{DAVID}', 'a made-up seeded line for the test', NULL, NULL, 0, 0, FALSE, '[]', '[]', '[]', "
            f"'2021-04-18 00:50:00+00', '{{}}');\nCOMMIT;\n", encoding="utf-8")
        (self.task / taskfiles.DECISION_MAP).write_text(f"# Decision map\n\n## Records\n\nslack.slack_messages  {new}  # seeded\n", encoding="utf-8")
        self.run_it(ledger_only=True)
        ledger = (self.task / oe_check.LEDGER).read_text(encoding="utf-8")
        self.assertIn("Source: seeded by your SQL", ledger)
        self.assertIn("a made-up seeded line for the test", ledger)
        (self.task / oe_check.OE_FILE).write_text(oes((f"Read Slack message {new} and the Gmail thread", "x", "Time: Bucket A")), encoding="utf-8")
        self.assertEqual([f for f in self.run_it()["findings"] if f["check"] == "oe.record"], [])


if __name__ == "__main__":
    unittest.main()
