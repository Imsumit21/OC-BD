"""The tolerant report reader, on MADE-UP fixtures and on content it cannot read.

No real PY-9 portal report existed when these were written. They prove the reader is safe on any
bytes and reads the layouts it was guessed for; they do not prove it reads a real report.
"""

import json
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import FIXTURES  # noqa: E402

import report  # noqa: E402

KEYS = {"format", "readable", "review", "verdict", "details", "scores", "findings", "notes"}


def read(name):
    return report.parse((FIXTURES / name).read_bytes(), name)


class Fixtures(unittest.TestCase):
    def test_every_fixture_says_what_it_is(self):
        # made up here, or pasted by the user: nothing under fixtures/ may pass for a real report or a live task
        for path in FIXTURES.iterdir():
            head = path.read_text(encoding="utf-8")[:400]
            if "MADE_UP" in path.name:
                self.assertIn("MADE-UP TEST FIXTURE", head, path.name)
            else:
                self.assertIn("PASTED", path.name)
                self.assertTrue(head.startswith("> LAYOUT SAMPLE, PASTED BY THE USER"), path.name)
        self.assertEqual(sorted(p.name for p in FIXTURES.glob("report_*")),
                         sorted(p.name for p in FIXTURES.glob("report_*MADE_UP*")))

    def test_markdown_fail_report(self):
        got = read("report_prompt_fail_MADE_UP.md")
        self.assertEqual((got["format"], got["readable"]), ("markdown", True))
        self.assertEqual((got["review"]["value"], got["review"]["from"]), ("prompt", "review_version line"))
        self.assertEqual((got["verdict"]["value"], got["verdict"]["from"], got["verdict"]["counts_as_pass"]),
                         ("FAIL", "FINAL VERDICT line", False))
        self.assertEqual(got["details"]["attempt_id"], "FIXTURE-ATTEMPT-0000")
        self.assertEqual(got["details"]["review_version"], "prompt-fixture-v0")
        self.assertEqual(got["details"]["clock"], "S1 2021-04-18 01:55 UTC")
        self.assertEqual(got["details"]["date"], "2026-12-08")          # the review's time, not the slice clock
        self.assertEqual([s["score"] for s in got["scores"]], ["5", "2", "3", "5"])
        self.assertEqual([(f["n"], f["severity"], f["where"]) for f in got["findings"]], [
            (1, "fail", "scoring table"), (2, "major", "under 'Major'"), (3, "major", "under 'Major'"),
            (4, "minor", "under 'Minor'"), (5, "minor", "under 'Minor'")])
        self.assertTrue(got["findings"][1]["text"].endswith("while only one is accepted."))   # wrapped line joined
        self.assertEqual(got["notes"], [])

    def test_pass_screen_text(self):
        got = read("report_rubric_nonfail_MADE_UP.txt")
        self.assertEqual((got["review"]["value"], got["review"]["from"]), ("rubric", "pass-screen line"))
        self.assertEqual(got["verdict"], {"value": "NON-FAIL", "from": "pass-screen line", "run_state": "COMPLETE",
                                          "counts_as_pass": True})
        self.assertEqual(got["details"]["verification_code"], "EVP-FIXT-0000-TEST")
        self.assertEqual(got["details"]["hashes"], [{"label": "report hash", "value": "9f8e7d6c5b4a"}])
        self.assertEqual(len(got["findings"]), 1)
        self.assertEqual(got["findings"][0]["severity"], "moderate")

    def test_json_report(self):
        got = read("report_oe_fail_MADE_UP.json")
        self.assertEqual((got["format"], got["review"]["value"], got["verdict"]["value"]), ("json", "oe", "FAIL"))
        self.assertEqual(len(got["findings"]), 2)
        self.assertEqual({f["where"] for f in got["findings"]}, {"structured data"})
        self.assertIn("non-action", got["findings"][0]["text"])


class Verdicts(unittest.TestCase):
    def parse(self, text, name="report.md"):
        return report.parse(text.encode(), name)

    def test_the_last_final_verdict_wins(self):
        got = self.parse("# /prompt\nFINAL VERDICT: FAIL (round 1, quoted)\n\nlater\n### FINAL VERDICT: **PASS**\n")
        self.assertEqual((got["verdict"]["value"], got["verdict"]["counts_as_pass"]), ("PASS", True))

    def test_nonfail_spellings_and_run_state(self):
        for spelling in ("NON-FAIL", "NON FAIL", "NONFAIL", "Non-fail"):
            got = self.parse(f"/rubric review\nFINAL VERDICT: {spelling}\nRun: COMPLETE\n")
            self.assertEqual((got["verdict"]["value"], got["verdict"]["counts_as_pass"]), ("NON-FAIL", True), spelling)
        partial = self.parse("/injection review\nFINAL VERDICT: NON-FAIL\nRun: PARTIAL\n")
        self.assertIs(partial["verdict"]["counts_as_pass"], False)
        unknown = self.parse("/injection review\nFINAL VERDICT: NON-FAIL\n")
        self.assertIsNone(unknown["verdict"]["counts_as_pass"])
        self.assertTrue(any("complete run" in n for n in unknown["notes"]))

    def test_nonfail_on_oe_is_flagged_as_a_misread(self):
        got = self.parse("/oe review\nFINAL VERDICT: NON-FAIL\nCOMPLETE\n")
        self.assertIsNone(got["verdict"]["counts_as_pass"])
        self.assertTrue(any("only PASS or FAIL" in n for n in got["notes"]))

    def test_prose_is_not_a_verdict(self):
        got = self.parse("The task did not pass review yet. It may fail later.\nStatus: failed to load the page\n")
        self.assertIsNone(got["verdict"]["value"])
        self.assertTrue(any("--verdict" in n for n in got["notes"]))
        self.assertTrue(any("--review" in n for n in got["notes"]))

    def test_review_from_title_and_file_name(self):
        self.assertEqual(self.parse("# Oracle Events Evaluation Report\nVerdict: PASS\n")["review"]["value"], "oe")
        self.assertEqual(self.parse("RUBRIC EVALUATION REPORT\nResult: FAIL\n")["review"]["value"], "rubric")
        got = self.parse("nothing useful", "attempt9_hardness_FAIL.txt")
        self.assertEqual((got["review"]["value"], got["review"]["from"], got["verdict"]["value"]),
                         ("hardness", "file name", "FAIL"))

    def test_a_report_that_mentions_other_reviews_keeps_its_own(self):
        got = self.parse("# /prompt review\nInjection gate: /injection PASS earlier; /injection re-run not needed.\n"
                         "FINAL VERDICT: FAIL\n")
        self.assertEqual(got["review"]["value"], "prompt")
        self.assertEqual(got["review"]["commands_seen"], {"injection": 2, "prompt": 1})

    def test_findings_none_and_tagged_lines(self):
        got = self.parse("# /oe\n## Issues Found\nNone\n\n## Notes\nMajor: OE 4 cites a channel the persona is not in.\n"
                         "FINAL VERDICT: FAIL\n")
        self.assertEqual([(f["severity"], f["where"]) for f in got["findings"]], [("major", "severity-tagged line")])

    def test_html_report(self):
        page = ("<html><body><h1>/rubric review</h1><h2>Issues Found</h2><ul><li>Major: criterion 2 is not atomic"
                "</li><li>Minor: criterion 9 is in the past tense</li></ul><p>FINAL VERDICT: FAIL</p>"
                + "<div></div>" * 12 + "</body></html>")
        got = self.parse(page, "page.html")
        self.assertEqual((got["format"], got["review"]["value"], got["verdict"]["value"]), ("html", "rubric", "FAIL"))
        self.assertEqual([f["severity"] for f in got["findings"]], ["major", "minor"])


class NeverRaises(unittest.TestCase):
    def check(self, data, name=""):
        got = report.parse(data, name)
        self.assertEqual(set(got), KEYS)
        self.assertFalse(any("the reader stopped" in n for n in got["notes"]), got["notes"])
        json.dumps(got)
        return got

    def test_binary_and_empty(self):
        png = self.check(b"\x89PNG\r\n\x1a\n" + bytes(range(256)), "pass_prompt_PASS.png")
        self.assertEqual((png["format"], png["readable"], png["findings"]), ("binary:png", False, []))
        self.assertEqual((png["review"]["value"], png["verdict"]["value"]), ("prompt", "PASS"))   # from the name only
        self.assertEqual(self.check(b"%PDF-1.7 ...", "r.pdf")["format"], "binary:pdf")
        self.assertEqual(self.check(b"", "r.md")["format"], "empty")
        self.assertEqual(self.check(b"\x00\x01\x02\xff\xfe", "r.bin")["readable"], False)

    def test_odd_text(self):
        for text in ("|||||\n|---|\n| | |\n", "#\n##\n###  \n", "- \n* \n1. \n", "Issues Found:\n" + "x" * 200000,
                     "{not json", "[1, 2, 3]", '{"issues": [1, null, {"x": 2}, ["nested"]]}', "﻿FINAL VERDICT: PASS",
                     "FINAL VERDICT:", "| a | b |\n" * 500, "Major: " + "word " * 2000):
            self.check(text.encode("utf-8"), "odd.txt")
        self.assertEqual(self.check("﻿FINAL VERDICT: PASS".encode("utf-8"))["verdict"]["value"], "PASS")
        self.assertEqual(self.check("FINAL VERDICT: PASS".encode("utf-16"))["verdict"]["value"], "PASS")
        self.assertTrue(self.check("Verdict: FAIL caf\xe9".encode("latin-1"))["readable"])

    def test_random_bytes_and_random_report_like_text(self):
        rng = random.Random(20261208)
        pieces = ["# ", "## Issues Found\n", "| ", " | ", "\n", "- ", "FINAL VERDICT: ", "FAIL", "PASS", "NON-FAIL", "/prompt",
                  "/oe ", "Major: ", "minor", "1. ", "```", "{", "}", "[", "]", '"', ":", "EVP-AAAA-BBBB-CCCC", "\t", "·",
                  "attempt id 123456", "review_version: rubric-v3", "2026-12-08 10:00", "Clock: S1", "<div>", "</td>", "é", "\x00"]
        for _ in range(300):
            self.check(bytes(rng.randrange(256) for _ in range(rng.randrange(0, 400))))
            self.check("".join(rng.choice(pieces) for _ in range(rng.randrange(0, 120))).encode("utf-8"), "x_rubric.md")


if __name__ == "__main__":
    unittest.main()
