"""Tests for visibility.py check-sql: one replay of 01_Universe_Inject.sql, the decision map's records as it
leaves them, and never a guessed yes (port plan, Phase 3, review M6). Nothing is executed anywhere: the
MADE-UP slice from _support stands in and tools/task_inject.py plays the SQL forward in memory."""

import contextlib
import io
import json
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import (CH_EXEC, CH_GROWTH, COREY, FIXTURES, REFERENCES, TEMPLATE, TempCase, THREAD, build_slice,  # noqa: E402
                      made_up_rows, made_up_task, slack_id)

import task_inject  # noqa: E402
import task_new  # noqa: E402
import taskfiles  # noqa: E402
import visibility  # noqa: E402

TS = "1618706210.009900"
NEW = slack_id(CH_GROWTH, TS)
MAIL = "corey.combs2@gmail.com/<seeded@mail.example>"
COLUMNS = ("id, ts, channel_id, type, user_id, text, thread_parent_id, thread_ts_legacy, reply_count, reply_users_count, "
           "is_activity_message, reactions_json, files_json, attachments_json, created_at, metadata_json")


def slack_sql(mid=NEW, channel=CH_GROWTH, user=COREY, text="pulled the plumber signups again, it is 41 once the two "
                                                          "test accounts are out"):
    """One seeded Slack message, dated the same moment as its ts (2021-04-18 00:36:50 UTC, before the clock)."""
    return f"""BEGIN;
DELETE FROM slack.slack_messages WHERE id = '{mid}';
INSERT INTO slack.slack_messages ({COLUMNS})
VALUES ('{mid}', '{TS}', '{channel}', 'message', '{user}', '{text}', NULL, NULL, 0, 0, FALSE, '[]', '[]', '[]',
        '2021-04-18 00:36:50+00', '{{}}');
COMMIT;
"""


def gmail_sql():
    """One message to David, stored in Corey's mailbox: the recipient basis, which is marked confirm."""
    return f"""BEGIN;
DELETE FROM gmail.gmail_messages WHERE id = '{MAIL}';
INSERT INTO gmail.gmail_messages (id, thread_id, user_email, subject, body_text, internal_date, date, from_email, to_json)
VALUES ('{MAIL}', '{THREAD}', 'corey.combs2@gmail.com', 'KPI scoreboard week 4',
        'the staffing target holds at 5 for week 4', 1618164900000, '2021-04-11 18:15:00+00',
        'corey.combs2@gmail.com', '[{{"email": "david.a.black@quillfern.com"}}]');
COMMIT;
"""


class CheckSql(TempCase):
    def setUp(self):
        super().setUp()
        self.task, self.root, self.learn = made_up_task(self)
        self.label = "made_up_task"

    def write_records(self, *rows):
        body = ["# Decision map: made_up_task", "", "## Records", ""]
        body += [f"{table}  {key}  # {note}" for table, key, note in rows]
        (self.task / taskfiles.DECISION_MAP).write_text("\n".join(body) + "\n", encoding="utf-8")

    def prepare(self, sql, *rows):
        """Write the SQL, run the injection check on those bytes, and list the records the task relies on."""
        (self.task / task_inject.SQL_FILE).write_text(sql, encoding="utf-8")
        task_inject.run(self.label, tasks_dir=self.tasks, universe_root=self.root, references_dir=REFERENCES,
                        learnings_dir=self.learn, now="2026-12-09T01:00:00Z")
        self.write_records(*rows)

    def check(self, load_bearing=None):
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            entries, problems = visibility.check_sql(self.label, load_bearing, tasks_dir=self.tasks, universe_root=self.root,
                                                     references_dir=REFERENCES, learnings_dir=self.learn)
        return entries, problems, printed.getvalue()

    # 1
    def test_refuses_without_the_injection_check(self):
        (self.task / task_inject.SQL_FILE).write_text(slack_sql(), encoding="utf-8")
        self.write_records(("slack.slack_messages", NEW, "seeded growth message"))
        entries, problems, printed = self.check()
        self.assertEqual(entries, [])
        self.assertTrue(any("inject.json" in problem for problem in problems), problems)
        self.assertEqual(printed, "")

    # 2
    def test_refuses_when_the_sql_bytes_changed_after_the_check(self):
        self.prepare(slack_sql(), ("slack.slack_messages", NEW, "seeded growth message"))
        with open(self.task / task_inject.SQL_FILE, "a", encoding="utf-8") as handle:
            handle.write("-- an edit the check never read\n")
        entries, problems, _ = self.check()
        self.assertEqual(entries, [])
        self.assertTrue(any("has not read these bytes" in problem for problem in problems), problems)

    # 3
    def test_a_message_in_the_personas_channel_is_yes_and_one_in_another_channel_is_no(self):
        self.prepare(slack_sql(), ("slack.slack_messages", NEW, "seeded growth message"))
        entries, problems, printed = self.check()
        self.assertEqual(problems, [])
        self.assertEqual([(e["table"], e["id"], e["visible"], e["downgraded"]) for e in entries],
                         [("slack.slack_messages", NEW, "yes", None)])
        self.assertIn(f"YES  slack.slack_messages {NEW}: ", printed)

        other = slack_id(CH_EXEC, TS)
        self.prepare(slack_sql(mid=other, channel=CH_EXEC), ("slack.slack_messages", other, "seeded exec message"))
        entries, problems, _ = self.check()
        self.assertEqual(problems, [])
        self.assertEqual([(e["visible"], e["downgraded"]) for e in entries], [("no", None)])

    # 4
    def test_a_recipient_in_another_mailbox_is_unsure_until_the_portal_chat_confirms_it(self):
        self.prepare(gmail_sql(), ("gmail.gmail_messages", MAIL, "seeded mail to David"))
        entries, problems, printed = self.check()
        self.assertEqual(problems, [])
        entry = entries[0]
        self.assertEqual((entry["visible"], entry["basis"], entry["downgraded"], entry["confirm"]),
                         ("unsure", "confirm needed", "confirm-needed", True))
        self.assertIn("[confirm in the portal chat]", printed)
        self.assertIn("[downgraded: confirm-needed]", printed)

    # 5
    def test_load_bearing_narrows_the_records_and_refuses_an_id_that_is_not_on_them(self):
        self.prepare(slack_sql(), ("slack.slack_messages", NEW, "seeded growth message"))
        kept = self.tmp / "kept.txt"
        kept.write_text(f"slack.slack_messages  {NEW}\n", encoding="utf-8")
        entries, problems, _ = self.check(load_bearing=str(kept))
        self.assertEqual(problems, [])
        self.assertEqual([e["id"] for e in entries], [NEW])

        stranger = self.tmp / "stranger.txt"
        stranger.write_text(f"slack.slack_messages  {NEW}\nslack.slack_messages  {'0' * 32}\n", encoding="utf-8")
        entries, problems, printed = self.check(load_bearing=str(stranger))
        self.assertEqual(entries, [])
        self.assertTrue(any("not in the decision map's Records list" in problem for problem in problems), problems)
        self.assertEqual(printed, "")

    # 6
    def test_the_answer_agrees_with_the_value_the_injection_check_recorded(self):
        self.prepare(slack_sql(), ("slack.slack_messages", NEW, "seeded growth message"))
        recorded = {(row["table"], row["id"]): row["visible"] for row in taskfiles.load_check(self.task, "inject")["rows"]}
        self.assertEqual(recorded[("slack.slack_messages", NEW)], "yes")
        entries, problems, _ = self.check()
        self.assertEqual(problems, [])
        self.assertEqual(entries[0]["visible"], recorded[("slack.slack_messages", NEW)])

    # 7
    def test_a_changelog_row_the_current_sql_does_not_produce_is_reported_as_residue(self):
        self.prepare(slack_sql(), ("slack.slack_messages", NEW, "seeded growth message"))
        stale = "0" * 32
        (self.task / task_inject.CHANGELOG_FILE).write_text(
            f"- INSERT · slack.slack_messages · row `{NEW}`\n- INSERT · slack.slack_messages · row `{stale}`\n",
            encoding="utf-8")
        entries, problems, printed = self.check()
        self.assertEqual(problems, [])
        self.assertIn(f"RESIDUE  slack.slack_messages {stale}: in _changelog but the current SQL does not produce it", printed)
        self.assertNotIn(f"RESIDUE  slack.slack_messages {NEW}", printed)
        self.assertEqual([e["id"] for e in entries], [NEW])              # a residue line is printed, never an entry

    # 8
    def test_it_writes_nothing_on_disk(self):
        self.prepare(slack_sql(), ("slack.slack_messages", NEW, "seeded growth message"))
        before = self.tree(self.task)
        self.check()
        self.assertEqual(self.tree(self.task), before)

    def test_a_disagreement_with_the_injection_check_is_unsure(self):
        self.prepare(slack_sql(), ("slack.slack_messages", NEW, "seeded growth message"))
        path = self.task / taskfiles.CHECKS / "inject.json"
        saved = taskfiles.load_check(self.task, "inject")
        for row in saved["rows"]:
            row["visible"] = "no"
        path.write_text(json.dumps(saved), encoding="utf-8")
        entries, problems, _ = self.check()
        self.assertEqual(problems, [])
        self.assertEqual((entries[0]["visible"], entries[0]["basis"], entries[0]["downgraded"]),
                         ("unsure", "replay_disagreement", "replay_disagreement"))

    def test_a_computed_value_is_never_a_yes(self):
        self.prepare(slack_sql(text="now()").replace("'now()'", "now()"), ("slack.slack_messages", NEW, "seeded growth message"))
        entries, problems, _ = self.check()
        self.assertEqual(problems, [])
        self.assertEqual((entries[0]["visible"], entries[0]["downgraded"]), ("unsure", "expression value"))

    def test_a_statement_the_replay_could_not_apply_is_never_a_yes(self):
        self.prepare(slack_sql().replace("COMMIT;", "DROP TABLE slack.slack_messages;\nCOMMIT;"),
                     ("slack.slack_messages", NEW, "seeded growth message"))
        entries, problems, _ = self.check()
        self.assertEqual(problems, [])
        self.assertEqual((entries[0]["visible"], entries[0]["downgraded"]), ("unsure", "unapplied statement"))

    def test_a_failed_replay_makes_every_record_unsure(self):
        self.prepare(slack_sql(), ("slack.slack_messages", NEW, "seeded growth message"))
        (self.task / task_inject.CHANGELOG_FILE).write_text(f"- INSERT · slack.slack_messages · row `{'9' * 32}`\n",
                                                           encoding="utf-8")
        original = task_inject.lint

        def broken(*_args, **_kwargs):
            raise RuntimeError("the replay broke")

        task_inject.lint = broken
        try:
            entries, problems, printed = self.check()
        finally:
            task_inject.lint = original
        self.assertEqual(problems, [])
        self.assertEqual([(e["visible"], e["downgraded"]) for e in entries], [("unsure", "replay failed")])
        self.assertNotIn("RESIDUE", printed)                 # a replay that did not run says nothing about _changelog


class CheckSqlBaseOnly(TempCase):
    """The thread path reads base messages with piece.rows, so a thread row is never answered from the overlay."""

    LABEL = "base_only_thread"

    def test_a_gmail_thread_record_is_unsure_on_the_base_only_path(self):
        thread = "david.a.black@quillfern.com/<seededthread@mail.example>"
        rows = made_up_rows()
        rows["gmail.gmail_threads"].append({"id": thread, "user_email": "david.a.black@quillfern.com"})
        root = build_slice(self.tmp / "universe_export", rows=rows)
        learn = self.fresh_learnings()
        task_new.run(self.LABEL, FIXTURES / "assignment_s1_builder_layout_PASTED.md", self.tasks, TEMPLATE, REFERENCES, root,
                     now="2026-12-09T00:00:00Z")
        task = self.tasks / self.LABEL
        (task / task_inject.SQL_FILE).write_text(slack_sql(), encoding="utf-8")
        task_inject.run(self.LABEL, tasks_dir=self.tasks, universe_root=root, references_dir=REFERENCES, learnings_dir=learn,
                        now="2026-12-09T01:00:00Z")
        (task / taskfiles.DECISION_MAP).write_text(f"# Decision map\n\n## Records\n\ngmail.gmail_threads  {thread}  # own thread\n",
                                                   encoding="utf-8")
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            entries, problems = visibility.check_sql(self.LABEL, None, tasks_dir=self.tasks, universe_root=root,
                                                     references_dir=REFERENCES, learnings_dir=learn)
        self.assertEqual(problems, [])
        self.assertEqual((entries[0]["visible"], entries[0]["basis"], entries[0]["downgraded"]),
                         ("unsure", "own mailbox", "base-only acl path"))
        self.assertIn(f"[downgraded: base-only acl path]", printed.getvalue())


if __name__ == "__main__":
    unittest.main()
