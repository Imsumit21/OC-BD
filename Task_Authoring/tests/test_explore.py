"""Slice access, persona visibility and /create-scenario, on the small MADE-UP slice from _support."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _support  # noqa: E402
from _support import FIXTURES, REFERENCES, TEMPLATE, TempCase  # noqa: E402

import reference  # noqa: E402
import register  # noqa: E402
import task_explore  # noqa: E402
import task_new  # noqa: E402
import taskfiles  # noqa: E402
import visibility  # noqa: E402
from slicedb import Slice, SliceProblem, emails_in, parse_time  # noqa: E402

PASTED = FIXTURES / "assignment_s1_builder_layout_PASTED.md"


class Base(TempCase):
    LABEL = "david_fixture"

    def setUp(self):
        super().setUp()
        self.root = _support.build_slice(self.tmp / "universe_export")
        self.fresh_learnings()
        self.ref = reference.load(REFERENCES)
        task_new.run(self.LABEL, PASTED, self.tasks, TEMPLATE, REFERENCES, self.root, now="2026-12-09T00:00:00Z")
        self.task = self.tasks / self.LABEL
        self.piece = Slice("S1", self.root)
        self.addCleanup(self.piece.close)
        self.david = visibility.Persona(self.piece, "David A. Black", "david.a.black@quillfern.com")
        self.corey = visibility.Persona(self.piece, "Corey I. Combs", "corey.combs2@gmail.com")

    def see(self, persona, table, key):
        return visibility.check(self.piece, persona, self.ref, table, self.piece.row(table, key))


class SliceAccess(Base):
    def test_clock_tables_and_keys(self):
        self.assertEqual(self.piece.clock, parse_time("2021-04-18 01:55:00+00"))
        table = self.piece.table("slack.slack_messages")
        self.assertEqual(table["pk"], ["id"])
        self.assertIn((["channel_id"], "slack.slack_channels", ["id"]), table["fks"])
        self.assertEqual(table["columns"]["created_at"]["type"], "timestamp with time zone")
        self.assertEqual(self.piece.table("gmail.gmail_messages")["columns"]["internal_date"]["type"], "bigint")
        self.assertIsNone(self.piece.table("slack.no_such_table"))

    def test_rows_and_search_are_cut_at_the_clock(self):
        self.assertEqual(self.piece.row("slack.slack_messages", _support.PARENT)["channel_id"], _support.CH_GROWTH)
        self.assertIsNone(self.piece.row("slack.slack_messages", "nope"))
        self.assertTrue(self.piece.exists("slack.slack_channels", "id", _support.CH_EXEC))
        hits = self.piece.search("scoreboard", services=["slack"], before="2021-04-17T00:00:00Z")
        self.assertEqual({h["ref"] for h in hits}, {_support.PARENT, _support.EXEC_MSG})
        self.assertEqual(self.piece.search('"no such phrase"'), [])
        self.assertEqual(self.piece.search(""), [])

    def test_it_is_read_only(self):
        with self.assertRaises(Exception):
            self.piece.db.execute("DELETE FROM slack_messages")

    def test_a_slice_that_is_not_there_is_refused(self):
        with self.assertRaisesRegex(SliceProblem, "S2 is not downloaded"):
            Slice("S2", self.root)
        with self.assertRaisesRegex(SliceProblem, "not a slice"):
            Slice("S9", self.root)

    def test_time_and_address_helpers(self):
        same = parse_time("2021-04-18T00:36:50Z")
        for spelling in ("2021-04-18 00:36:50+00", "2021-04-17 17:36:50-07:00", "1618706210", "1618706210.000000", 1618706210000):
            self.assertEqual(parse_time(spelling), same, spelling)
        self.assertIsNone(parse_time("next Friday"))
        self.assertIsNone(parse_time(None))
        self.assertEqual(emails_in('[{"email": "A@x.com"}, "b@y.org"]'), ["a@x.com", "b@y.org"])
        self.assertEqual(emails_in('{"c@z.io": "writer"}'), ["c@z.io"])
        self.assertEqual(emails_in(None), [])


class Visibility(Base):
    def test_slack_is_by_channel_membership(self):
        self.assertEqual(self.see(self.david, "slack.slack_messages", _support.PARENT)["visible"], "yes")
        hidden = self.see(self.david, "slack.slack_messages", _support.EXEC_MSG)
        self.assertEqual((hidden["visible"], hidden["basis"]), ("no", "not a member of the channel"))
        self.assertEqual(self.see(self.corey, "slack.slack_messages", _support.EXEC_MSG)["visible"], "yes")
        self.assertEqual(self.see(self.david, "slack.slack_channels", _support.CH_DM)["basis"], "member of the DM")

    def test_the_ceo_is_found_in_slack_by_name_because_his_slack_address_differs(self):
        self.assertEqual(self.corey.slack_ids, [_support.COREY])
        self.assertEqual(self.david.slack_ids, [_support.DAVID])

    def test_gmail_own_mailbox_against_addressed_copy(self):
        own = self.see(self.corey, "gmail.gmail_messages", _support.MAIL_PRIVATE)
        self.assertEqual((own["visible"], own["basis"], own["confirm"]), ("yes", "own mailbox", False))
        copy = self.see(self.david, "gmail.gmail_messages", _support.MAIL_TO_DAVID)
        self.assertEqual((copy["visible"], copy["basis"], copy["confirm"]), ("yes", "on to, in another mailbox", True))
        self.assertEqual(self.see(self.david, "gmail.gmail_messages", _support.MAIL_PRIVATE)["visible"], "no")
        self.assertEqual(self.see(self.david, "gmail.gmail_threads", _support.THREAD)["visible"], "yes")

    def test_drive_and_docs(self):
        self.assertEqual(self.see(self.david, "gdrive.drive_files", "f_cccccccccccccccccccccc")["visible"], "yes")
        self.assertEqual(self.see(self.david, "gdrive.drive_files", "f_aaaaaaaaaaaaaaaaaaaaaa")["visible"], "no")
        self.assertEqual(self.see(self.david, "gdrive.drive_files", "f_bbbbbbbbbbbbbbbbbbbbbb")["visible"], "unsure")
        outside = self.see(self.corey, "gdrive.drive_files", "f_bbbbbbbbbbbbbbbbbbbbbb")          # a gmail.com address
        self.assertEqual((outside["visible"], outside["basis"]), ("no", "domain sharing, persona outside the domain"))
        self.assertEqual(self.see(self.david, "gdocs.docs_documents", "f_bbbbbbbbbbbbbbbbbbbbbb")["visible"], "unsure")
        # The Docs copy says "domain" but its Drive file is private: Drive decides (Eval Portal chat, 2026-12-09)
        hidden = self.see(self.david, "gdocs.docs_documents", "f_dddddddddddddddddddddd")
        self.assertEqual((hidden["visible"], hidden["basis"]), ("no", "not shared with the persona"))

    def test_unscoped_services_and_services_not_at_the_slice(self):
        self.assertEqual(self.see(self.david, "github.github_pull_requests", f"{_support.REPO}#744")["basis"], "unscoped service")
        event = self.see(self.david, "gcal.gcal_events", "evt_1")                                  # his own calendar, but S1
        self.assertEqual((event["visible"], event["basis"]), ("no", "service not at this slice"))

    def test_reach_summary_warns_about_an_empty_mailbox(self):
        found = visibility.reach(self.piece, self.david, self.ref)
        self.assertEqual(found["apps"]["gmail"], {"own_mailbox_messages": 0, "on_messages_in_other_mailboxes": 1, "all_messages": 2})
        self.assertEqual((found["apps"]["slack"]["channels"], found["apps"]["slack"]["direct_messages"],
                          found["apps"]["slack"]["messages_in_them"]), (1, 1, 2))
        self.assertTrue(any("no mailbox of its own" in w for w in found["warnings"]))
        self.assertNotIn("calendar", found["apps"])
        self.assertFalse(any("mailbox" in w for w in visibility.reach(self.piece, self.corey, self.ref)["warnings"]))

    def test_from_task_needs_a_ready_assignment(self):
        piece, persona, _, context = visibility.from_task(self.LABEL, self.tasks, self.root, REFERENCES)
        self.assertEqual((piece.name, persona.email, context["label"]), ("S1", "david.a.black@quillfern.com", self.LABEL))
        piece.close()
        with self.assertRaisesRegex(SliceProblem, "no task context"):
            visibility.from_task("nobody", self.tasks, self.root, REFERENCES)


class Explore(Base):
    def explore(self, *queries, **options):
        return task_explore.build(self.LABEL, list(queries), self.tasks, self.root, REFERENCES, self.learnings,
                                  now="2026-12-09T00:00:00Z", **options)

    def test_dossier_has_every_section_and_the_guidelines_own_words(self):
        text, summary = self.explore("scoreboard")
        for heading in ("## 1. The assignment", "## 2. What the assignment demands", "### E. Analysis — Analysis error",
                        "## 3. What the persona can read", "## 4. Search hits", "## 5. Known data issues at this slice",
                        "### Data gaps in force", "### Contradictions already in the base data (3 on record up to S1)",
                        "| B01 | S1 | 2020-07-07 | Cumulative GMV |", "- **Q6** Card-era Slack is merged", "## 6. Records in the decision map"):
            self.assertIn(heading, text)
        self.assertNotIn("| B04 |", text)                            # a later slice's conflicts never appear
        self.assertNotIn("**Q8**", text)                             # nor a gap that is only in force at S5
        self.assertNotIn("touched by", text)                         # the made-up storyline stands on none of the three
        self.assertIn("approximate/stale headline number", text)     # guideline 04's words for the assigned sub-type
        self.assertIn("`design.ambiguity_in_where`", text)           # the assigned characteristic's rule
        self.assertIn("no mailbox of its own", text)
        self.assertEqual((self.task / taskfiles.DOSSIER).read_text(encoding="utf-8"), text)
        self.assertTrue(summary["decision_map_created"])

    def test_hits_are_marked_and_hidden_ones_counted(self):
        text, summary = self.explore("scoreboard")
        required = next(q for q in summary["queries"] if q["query"] == "scoreboard" and q["where"] == "required apps")
        self.assertEqual((required["yes"], required["no"]), (2, 2))  # growth message + mail to David; exec message + private mail
        self.assertIn(f"`{_support.PARENT}`", text)
        self.assertIn("**visible?**", text)                          # the addressed mail is marked for confirmation
        self.assertNotIn(_support.EXEC_MSG, text)
        shown, _ = self.explore("scoreboard", show_all=True)
        self.assertIn(_support.EXEC_MSG, shown)
        self.assertIn("**NOT visible**", shown)

    def test_other_services_and_date_window(self):
        text, summary = self.explore("scoreboard")
        other = next(q for q in summary["queries"] if q["query"] == "scoreboard" and q["where"] == "other services")
        self.assertGreaterEqual(other["yes"], 1)                      # the GitHub pull request
        self.assertNotIn("evt_1", text)                               # Calendar does not exist at S1
        late, _ = self.explore("scoreboard", after="2021-04-17")
        self.assertNotIn(_support.PARENT, late)
        early, _ = self.explore("scoreboard", before="2021-04-09")
        self.assertNotIn(_support.MAIL_TO_DAVID, early)

    def test_decision_map_is_created_once_and_never_overwritten(self):
        self.explore()
        path = self.task / taskfiles.DECISION_MAP
        text = path.read_text(encoding="utf-8")
        for fragment in ("1. **Question and action**", "5. **Why only one answer**", "## Records", "Analysis — Analysis error"):
            self.assertIn(fragment, text)
        path.write_text(text + f"slack.slack_messages  {_support.PARENT}  # the scoreboard post\n"
                        f"slack.slack_messages  {_support.EXEC_MSG}  # board-only numbers\n"
                        "gmail.gmail_messages  no-such-id\nthis line is not a record\n", encoding="utf-8")
        kept = path.read_text(encoding="utf-8")
        dossier, summary = self.explore()
        self.assertEqual(path.read_text(encoding="utf-8"), kept)
        self.assertFalse(summary["decision_map_created"])
        self.assertEqual(summary["records"], 3)
        self.assertIn("**visible** (UFFHG1MGS6T is in members_json of growth)", dossier)
        self.assertIn("**NOT visible**", dossier)
        self.assertIn("**not in S1**", dossier)
        self.assertIn("is not 'service.table  <row id>  # note'", dossier)

    def test_it_stops_without_a_ready_task_or_its_slice(self):
        with self.assertRaises(taskfiles.TaskProblem):
            task_explore.build("nobody", [], self.tasks, self.root, REFERENCES, self.learnings)
        empty = self.tmp / "nothing_downloaded"
        empty.mkdir()
        with self.assertRaisesRegex(SliceProblem, "No other slice's data may stand in"):
            task_explore.build(self.LABEL, [], self.tasks, empty, REFERENCES, self.learnings)

    def test_the_rules_it_names_exist_in_the_register(self):
        ids = {r["id"] for r in register.load(_support.REGISTER)["rules"]}
        named = set(task_explore.ALWAYS) | {r for rules in task_explore.CHARACTERISTIC_RULES.values() for r in rules}
        self.assertLessEqual(named, ids)
        self.assertEqual(set(task_explore.CHARACTERISTIC_RULES), set(self.ref["task_characteristics"]))

    def test_storyline_terms_drop_dates_and_filler(self):
        title = "Four-KPI test scoreboard for staffing and marketplace, Mar 17-Apr 16 2021: targets, revisions and 5/5 vs 2/5"
        self.assertEqual(task_explore.storyline_terms(title), ["kpi", "scoreboard", "staffing", "marketplace", "targets", "revisions"])


if __name__ == "__main__":
    unittest.main()
