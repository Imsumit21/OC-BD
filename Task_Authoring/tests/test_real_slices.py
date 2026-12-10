"""The facts about the real slice data that the pipeline's checks are built on, read from the downloaded slices.

Each class is skipped when its slice is not on this machine (universe_export/py9-sN/search.sqlite), so the suite
runs anywhere. Where a slice is present, these pin what /create-injection and the visibility rules assume: the database
is cut at the slice clock, Slack ids are a hash of channel and ts, Gmail ids start with the mailbox, and which
seats own a mailbox. If one fails after a new download, the data changed: fix the tool, not the test."""

import hashlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import BUNDLE, REFERENCES  # noqa: E402

import known_issues  # noqa: E402
import reference  # noqa: E402
import slicedb  # noqa: E402
import visibility  # noqa: E402

UNIVERSE = BUNDLE.parent / "universe_export"
SAMPLE = 3000


class RealSlice:
    NAME = None
    MAILBOX_SEATS = None            # the seats that own a Gmail mailbox at this slice, when that is pinned

    @classmethod
    def setUpClass(cls):
        folder = UNIVERSE / f"py9-s{cls.NAME[1]}"
        if not (folder / "search.sqlite").is_file() or not (folder / "search.sqlite").stat().st_size:
            raise unittest.SkipTest(f"{cls.NAME} is not downloaded on this machine")
        cls.ref = reference.load(REFERENCES)
        cls.piece = slicedb.Slice(cls.NAME, UNIVERSE)
        cls.addClassCleanup(cls.piece.close)

    def name_of(self, table):
        return self.piece.tables[table]["sqlite"]

    def test_the_clock_is_the_one_the_references_give(self):
        self.assertEqual(self.piece.clock, slicedb.parse_time(self.ref["slices"][self.NAME]["clock_utc"]))

    def test_the_database_is_cut_at_the_clock(self):
        for table, column in (("slack.slack_messages", "created_at"), ("gmail.gmail_messages", "date")):
            latest = self.piece.scalar(f'SELECT max({column}) FROM "{self.name_of(table)}"')
            self.assertLessEqual(slicedb.parse_time(latest), self.piece.clock, f"{table}.{column}")

    def test_what_the_known_data_issue_checks_assume(self):
        """references/Docs/Known_Data_Issues/What_The_Slices_Show.md, held against this slice (tools/known_issues.py)."""
        facts = known_issues.load(REFERENCES)["facts"]
        # Q6: the CEO seat resolves to Slack user ids, and one of them posts a large share of all messages
        ceo = known_issues.ceo_slack_ids(self.piece, self.ref)
        self.assertIn("UMQQFP6BKKN", ceo)
        total = self.piece.scalar(f'SELECT count(*) FROM "{self.name_of("slack.slack_messages")}"')
        under = self.piece.scalar(f'SELECT count(*) FROM "{self.name_of("slack.slack_messages")}" WHERE user_id = ?', ("UMQQFP6BKKN",))
        self.assertGreater(under / total, 0.05)
        # Q7: before S5 no mail carries the later CEO address
        if self.NAME != "S5":
            late = self.piece.scalar(f'SELECT count(*) FROM "{self.name_of("gmail.gmail_messages")}" WHERE lower(coalesce(from_email, \'\') || '
                                     "coalesce(to_json, '') || coalesce(cc_json, '')) LIKE ?", (f"%{facts['ceo_s5']}%",))
            self.assertEqual(late, 0)
        # Q9: a user row carries the wrong handle, but no pull request is authored under it
        users = self.name_of("github.github_users")
        self.assertEqual(self.piece.scalar(f'SELECT count(*) FROM "{users}" WHERE login = ?', (facts["wrong_handle"],)), 1)
        pulls = self.name_of("github.github_pull_requests")
        self.assertEqual(self.piece.scalar(f'SELECT count(*) FROM "{pulls}" WHERE author_login = ?', (facts["wrong_handle"],)), 0)
        # Q1: a Notion page's edit time is its creation time on almost every row, and most stamps are date-only
        pages = self.name_of("notion.notion_pages")
        count = self.piece.scalar(f'SELECT count(*) FROM "{pages}"')
        self.assertLess(self.piece.scalar(f'SELECT count(*) FROM "{pages}" WHERE created_time <> last_edited_time') / count, 0.01)
        self.assertLess(self.piece.scalar(f'SELECT count(*) FROM "{pages}" WHERE created_time NOT LIKE \'%T00:00:00%\'') / count, 0.05)
        # Q3: no Slack file carries its content inline
        files = self.name_of("slack.slack_files")
        self.assertEqual(self.piece.scalar(f'SELECT count(*) FROM "{files}" WHERE coalesce(content_inline, \'\') <> \'\''), 0)
        # Q5: redaction markers have the shape the checks look for
        marked = self.piece.rows("gmail.gmail_messages", "body_text LIKE '%<REDACTED_%'", limit=5, columns="body_text")
        self.assertTrue(marked and all(known_issues.RX_MARKER.search(row["body_text"]) for row in marked))

    def test_slack_ids_are_a_hash_of_channel_and_ts(self):
        rows = self.piece.rows("slack.slack_messages", limit=SAMPLE, columns="id, channel_id, ts, created_at")
        self.assertGreater(len(rows), 100)
        for row in rows:
            self.assertEqual(row["id"], hashlib.sha256(f"{row['channel_id']}|{row['ts']}".encode()).hexdigest()[:32])
            self.assertEqual(int(slicedb.parse_time(row["created_at"]).timestamp()), int(float(row["ts"])))

    def test_a_slack_reply_points_at_its_parent(self):
        replies = self.piece.rows("slack.slack_messages", "thread_parent_id IS NOT NULL", limit=500,
                                  columns="id, channel_id, thread_parent_id, thread_ts_legacy")
        self.assertGreater(len(replies), 50)
        for reply in replies:
            parent = self.piece.row("slack.slack_messages", reply["thread_parent_id"])
            self.assertIsNotNone(parent, reply["id"])
            self.assertEqual((parent["channel_id"], parent["ts"]), (reply["channel_id"], reply["thread_ts_legacy"]))

    def test_gmail_ids_start_with_the_mailbox_and_internal_date_is_date_in_milliseconds(self):
        rows = self.piece.rows("gmail.gmail_messages", limit=SAMPLE, columns="id, thread_id, user_email, internal_date, date")
        self.assertGreater(len(rows), 100)
        for row in rows:
            self.assertTrue(row["id"].startswith(row["user_email"] + "/"), row["id"])
            self.assertTrue(row["thread_id"].startswith(row["user_email"] + "/"), row["thread_id"])
            self.assertEqual(row["internal_date"], int(slicedb.parse_time(row["date"]).timestamp() * 1000))

    def test_every_seat_is_found_in_slack(self):
        for seat in self.ref["slices"][self.NAME]["seats"]:
            persona = visibility.Persona(self.piece, seat["name"], seat["email"])
            self.assertTrue(persona.slack_ids, seat["name"])

    def test_which_seats_own_a_mailbox(self):
        if self.MAILBOX_SEATS is None:
            self.skipTest("not pinned for this slice yet")
        mailboxes = {row["user_email"].lower() for row in self.piece.rows("gmail.gmail_messages", columns="DISTINCT user_email")}
        seats = {seat["email"].lower() for seat in self.ref["slices"][self.NAME]["seats"]}
        self.assertEqual(mailboxes & seats, self.MAILBOX_SEATS)

    def test_every_table_of_the_schema_can_be_read_except_the_internal_ones(self):
        absent = [table for table, spec in self.piece.tables.items() if self.piece.scalar(f'SELECT count(*) FROM "{spec["sqlite"]}"') is None]
        self.assertTrue(absent)                                              # the download leaves out raw file bytes and clock bookkeeping
        self.assertEqual({table.split(".")[1] for table in absent}, {"_clock_binding", "_files"})


class S1(RealSlice, unittest.TestCase):
    NAME = "S1"
    # the other four seats (David A. Black among them) reach Gmail only as a recipient of mail stored in these two
    MAILBOX_SEATS = {"corey.combs2@gmail.com", "betty.hamilton@quillfern.com"}


class S2(RealSlice, unittest.TestCase):
    NAME = "S2"
    MAILBOX_SEATS = {"corey.combs2@gmail.com", "betty.hamilton@quillfern.com"}


class S3(RealSlice, unittest.TestCase):
    NAME = "S3"


class S4(RealSlice, unittest.TestCase):
    NAME = "S4"


class S5(RealSlice, unittest.TestCase):
    NAME = "S5"


if __name__ == "__main__":
    unittest.main()
