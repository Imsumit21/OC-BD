"""Tests for tools/entity.py: the identity ladder, its token rule, and its agreement with a Persona."""

import contextlib
import io
import json
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import BETTY, COREY, DAVID, TempCase, build_slice, made_up_rows, made_up_task  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import entity  # noqa: E402
import visibility  # noqa: E402
from slicedb import Slice  # noqa: E402


class Entity(TempCase):
    def setUp(self):
        super().setUp()
        self.task, self.root, _learn = made_up_task(self)
        self.label = "made_up_task"
        self.piece = Slice("S1", self.root)
        self.addCleanup(self.piece.close)

    def by(self, query):
        return entity.resolve(self.piece, query)

    def cli(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = entity.run([*argv, "--tasks-dir", str(self.tasks), "--universe-root", str(self.root)])
        return code, out.getvalue(), err.getvalue()

    def test_exact_email_is_case_and_space_insensitive(self):
        found = self.by("  David.A.Black@QuillFern.COM ")
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["basis"], "exact_email")
        self.assertEqual(found[0]["user_id"], DAVID)
        self.assertEqual(found[0]["real_name"], "David A. Black")
        self.assertEqual(found[0]["email"], "david.a.black@quillfern.com")

    def test_exact_name_is_case_and_space_insensitive(self):
        found = self.by("betty r. hamilton")
        self.assertEqual([c["user_id"] for c in found], [BETTY])
        self.assertEqual(found[0]["basis"], "exact_name")

    def test_localpart_rung_matches_the_name_when_no_address_matches(self):
        found = self.by("davidablack@quillfern.com")              # dots removed, so no exact_email match
        self.assertEqual([c["user_id"] for c in found], [DAVID])
        self.assertEqual(found[0]["basis"], "name_plus_localpart")

    def test_an_email_only_gmail_user_is_reported_without_a_slack_id(self):
        found = self.by("corey.combs2@gmail.com")                 # a Gmail address no Slack user holds
        self.assertEqual(found, [{"basis": "exact_email", "user_id": None, "real_name": "",
                                  "email": "corey.combs2@gmail.com"}])
        found = self.by("betty.hamilton@quillfern.com")           # a Gmail address a Slack user also holds
        self.assertEqual([c["user_id"] for c in found], [BETTY])

    def test_a_query_of_only_tokens_resolves_nothing(self):
        for query in ("EMPLOYEE_0032", "Resource: 1", "32", "c26cb6722d24", "UFFHG1MGS6T"):
            self.assertEqual(self.by(query), [], query)

    def test_collisions_finds_a_cloned_email_and_name(self):
        rows = made_up_rows()
        rows["slack.slack_users"] = rows["slack.slack_users"] + [
            {"id": "UCLONE00001", "name": "", "real_name": "Corey I. Combs", "email": "COREY.COMBS2@quillfern.com"}]
        root = build_slice(self.tmp / "universe_entity_clone", rows=rows)
        piece = Slice("S1", root)
        self.addCleanup(piece.close)
        found = entity.collisions(piece)
        self.assertIn({"kind": "email", "value": "corey.combs2@quillfern.com", "ids": ["UCLONE00001", COREY]}, found)
        self.assertIn({"kind": "name", "value": "Corey I. Combs", "ids": ["UCLONE00001", COREY]}, found)
        self.assertEqual(entity.collisions(self.piece), [])       # the base roster has no duplicate
        self.assertEqual(entity.render_collisions(found)[0],
                         "COLLISION  email corey.combs2@quillfern.com: UCLONE00001, UMQQFP6BKKN")

    def test_it_agrees_with_visibility_persona_on_every_seat(self):
        for row in made_up_rows()["slack.slack_users"]:
            persona = visibility.Persona(self.piece, row["real_name"], row["email"])
            self.assertIn(row["id"], persona.slack_ids, row["real_name"])
            by_email = self.by(row["email"])
            self.assertIn(row["id"], [c["user_id"] for c in by_email], row["email"])
            self.assertTrue(all(c["basis"] == "exact_email" for c in by_email if c["user_id"] == row["id"]))
            by_name = self.by(row["real_name"])
            self.assertIn(row["id"], [c["user_id"] for c in by_name], row["real_name"])
            self.assertTrue(all(c["basis"] == "exact_name" for c in by_name if c["user_id"] == row["id"]))
        nobody = "nobody.here@example.org"
        self.assertEqual(self.by(nobody), [])
        self.assertEqual(visibility.Persona(self.piece, "", nobody).slack_ids, [])

    def test_the_cli_prints_and_exits_zero(self):
        code, out, _err = self.cli(self.label, "resolve", "david.a.black@quillfern.com")
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), f"exact_email  {DAVID}  David A. Black  david.a.black@quillfern.com")
        code, out, _err = self.cli(self.label, "resolve", "EMPLOYEE_0032")
        self.assertEqual((code, out.strip()), (0, "unresolved  EMPLOYEE_0032"))
        code, out, _err = self.cli(self.label, "resolve", "david.a.black@quillfern.com", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)[0]["user_id"], DAVID)
        code, out, _err = self.cli(self.label, "collisions")
        self.assertEqual((code, out.strip()), (0, "no collisions"))
        code, out, err = self.cli("no_such_task", "resolve", "david.a.black@quillfern.com")
        self.assertEqual((code, out), (2, ""))
        self.assertIn("no task", err)


if __name__ == "__main__":
    unittest.main()
