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

KEYS = {"format", "readable", "review", "verdict", "details", "scores", "findings", "advisories", "observations",
        "unscored_sections", "notes"}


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
        self.assertEqual((got["review"]["value"], got["review"]["from"]), ("prompt", "title"))
        self.assertEqual((got["verdict"]["value"], got["verdict"]["from"], got["verdict"]["counts_as_pass"]),
                         ("FAIL", "FINAL VERDICT heading", False))
        self.assertEqual(got["details"]["reviewed_hashes"], {"04_Prompt.txt": "0123456789abcdef"})
        self.assertEqual(got["details"]["attempt_id"], "FIXTURE-ATTEMPT-0000")
        self.assertEqual(got["details"]["review_version"], "prompt-fixture-v0")
        self.assertEqual(got["details"]["clock"], "S1 2021-04-18 01:55 UTC")
        self.assertEqual(got["details"]["date"], "2026-12-08")          # the review's time, not the slice clock
        self.assertEqual([s["score"] for s in got["scores"]], ["5", "2", "3", "5"])
        self.assertEqual([(f["n"], f["severity"], f["where"]) for f in got["findings"]], [
            (1, "fail", "scoring table"), (2, "major", "under 'Major'"), (3, "major", "under 'Major'"),
            (4, "minor", "under 'Minor'"), (5, "minor", "under 'Minor'")])
        self.assertEqual(got["findings"][0]["text"], "Unique Ground Truth scored 2: Two careful readings lead to different recipients")
        self.assertTrue(got["findings"][1]["text"].endswith("while only one is accepted."))   # wrapped line joined
        self.assertEqual(got["notes"], [])

    def test_review_date_ignores_a_finding_line(self):
        text = ("## RUBRIC EVALUATION REPORT\n\n1. **R7.** New title: \"The Agent creates a Google Sheet during the run and "
                "the created sheet labels the amount owed for 2021-03-22\"\n\nReviewed at 2026-12-15 09:00 UTC\n\n"
                "### FINAL VERDICT: FAIL\n")
        got = report.parse(text.encode("utf-8"), "x_3_rubric.md")
        self.assertEqual(got["details"].get("date"), "2026-12-15")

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
        self.assertEqual(report.parse((FIXTURES / "report_oe_fail_MADE_UP.json").read_bytes(), "x.json")["review"]["value"], "oe")
        self.assertEqual(len(got["findings"]), 2)
        self.assertEqual({f["where"] for f in got["findings"]}, {"structured data"})
        self.assertIn("non-action", got["findings"][0]["text"])


# Reports in the layout of the earlier project's real ones (328 were read to fit the reader). Every word of
# their content is MADE UP: only the headings, tables and field lines follow the real layout.
RUBRIC_FAIL = """## RUBRIC EVALUATION REPORT
### Task: Made-up task
### Persona: Corey I. Combs - Founder-CEO
### Total Rubrics: 12 (Outcome: 11, Process: 1)
Clock: S1 2021-04-18 01:55 UTC
## Fix List
The candidate rubric applies every fix below.
- **R1** (Major, not atomic): the row joins the recipient and the subject. Fix: "a suggested rewrite that is not a finding" (checked)
- **R4** (Moderate, overly specific): requires the word "final".
---
### Phase 1: Structural Validation
- Five-field completeness: 12 of 12
### Phase 2: Per-Rubric Quality
| Row | Issue | Type | Severity |
|---|---|---|---|
| R1 | Recipient and subject in one row | non_atomic | Major |
| R7 | Accepts any spreadsheet | overly_broad | Minor |
### Phase 4: Issue Tally
| Severity | Count | % | Fails when | Status |
|---|---|---|---|---|
| Major | 1 (R1) | 8.3% | any | FAIL |
### Phase 5: Scoring
| Sub-Dimension | Score | Justification |
|---|---|---|
| Overall Rubric Quality | 2 | 1 Major row; any Major fails |
| Predicted All-Fail gate | PASS | No row predicted to fail every run |
## All Findings
**R1** · Major non_atomic · the row joins two properties.
### Worth a look (not scored)
- R9 might be read two ways.
### Rejected findings
- R3: said to be overly broad; rejected after checking the record.
## Deep Recheck
| DR# | Pass | Quote | Record | Section | Dimension / issue | Status | Reason |
|---|---|---|---|---|---|---|---|
| DR1 | R2 | "x" | rec | 2 | overlap | REJECTED | not the same fact |
### FINAL VERDICT: FAIL
Score: 2
Execution status: COMPLETE
Review policy: py9-rubric-qc-v3
Reviewed JSON SHA-256: 0123abcd0123abcd0123abcd0123abcd0123abcd0123abcd0123abcd0123abcd
Clock: S1 2021-04-18 01:55 UTC
Evaluator model: Opus 5.5 (claude-opus-5-5)
Next action: Fix R1 and re-run /rubric
Evidence limits: None
"""
PROMPT_FAIL = """# Prompt Quality Review (Eval 1)
## PROMPT EVALUATION REPORT
### Assigned Persona: Corey I. Combs - Founder-CEO (corey.combs2@gmail.com)
- Attempt: 6750f0c1a2b3c4d5e6f70812 (chat review)
### Injection Gate
Eval 0 verdict: PASS, with **FINAL VERDICT: PASS**, COMPLETE
## Phase 4: Final Evaluation
**Scoring Table:**
| Dimension | Sub-Dimension | Score (1-5) | Justification |
|---|---|---|---|
| Prompt | Unique Ground Truth | 2 | Two readings change the recipient |
| Prompt | Persona | 5 | **Persona:** PASS (5) |
| Universe | Cross-Service Coherence | 5 | consistent |
### Issues Found:
| # | Issue | Severity | Dimension |
|---|---|---|---|
| I1 | The label "open accounts" has no boundary in the records | Major | UGT |
| A1 | A date is written as "last week" | Advisory | Clarity |
### Recommended Improvements:
1. I1: seed a record that defines the label.
### FINAL VERDICT: FAIL

Score: 2

Execution status: COMPLETE

Reviewed prompt SHA-256: abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789
"""
INJECTION_FAIL = """# /injection — Injection data-integrity review
## 6. Checks
| Check | Result | Evidence / unresolved required check |
|---|---|---|
| A — Records, references and IDs | PASS | ok |
| C — Dates, relationships and consistency | **FAIL** | see F1 |
## 7. Findings
### F1 · Check C · FAIL: impossible weekday in the handoff emails
- **Where:** statements 7 to 12.
- **Evidence:** 2021-04-16 is a Friday.
- **Smallest fix:** replace the weekday in all rows.
### Advisories (do not affect the verdict)
- **A1 · schema snapshot:** the snapshot is a day old.
### FINAL VERDICT: FAIL
Execution status: COMPLETE
"""
HARDNESS_FAIL = """# /hardness review (py9-dual-precheck-v1)
## 1. Scope
- Review: chat review, attempt 6750f0c1a2b3c4d5e6f70812; `/hardness`
## 4. Observed failures and causes
**F1. Fable missed the correction in the DM.** Deciding record: SQL l.22.

**F2. Astra used the stale total.** It read only the summary.
### FINAL VERDICT: FAIL
Clock: S1 2021-04-18 01:55 UTC
Score: 2
Execution status: COMPLETE
Difficulty: Easy
Gate decision: HOLD
Gate reason: INSUFFICIENT_DIFFICULTY
Trajectory cleanliness: CLEAN
"""


class RealLayouts(unittest.TestCase):
    def parse(self, text, name=""):
        return report.parse(text.encode(), name)

    def test_rubric_report(self):
        got = self.parse(RUBRIC_FAIL)
        self.assertEqual((got["review"]["value"], got["review"]["from"], got["verdict"]["value"]), ("rubric", "title", "FAIL"))
        self.assertEqual((got["details"]["score"], got["details"]["review_policy"], got["verdict"]["run_state"]),
                         ("2", "py9-rubric-qc-v3", "COMPLETE"))
        self.assertEqual(got["details"]["reviewed_hashes"], {"09_Rubrics.json": "0123abcd" * 8})
        self.assertEqual([(f["text"][:2], f["severity"]) for f in got["findings"]],
                         [("R1", "major"), ("R4", "moderate"), ("R7", "minor"), ("Ov", "fail")])
        self.assertNotIn("suggested rewrite", got["findings"][0]["text"])        # the fix text is not part of a finding
        every = " ".join(f["text"] for f in got["findings"])
        for absent in ("R3", "R9", "DR1", "Five-field", "8.3%", "applies every fix"):
            self.assertNotIn(absent, every)
        self.assertEqual(got["unscored_sections"], ["Worth a look (not scored)"])
        self.assertEqual([s["dimension"] for s in got["scores"]], ["Overall Rubric Quality", "Predicted All-Fail gate"])

    def test_prompt_report_ignores_a_quoted_verdict_and_separates_advisories(self):
        got = self.parse(PROMPT_FAIL, "6750f0c1a2b3c4d5e6f70812_1_prompt (2).md")
        self.assertEqual((got["review"]["value"], got["verdict"]["value"], got["verdict"]["from"]),
                         ("prompt", "FAIL", "FINAL VERDICT heading"))
        self.assertEqual((got["details"]["score"], got["verdict"]["run_state"]), ("2", "COMPLETE"))
        self.assertEqual(got["details"]["attempt_id"], "6750f0c1a2b3c4d5e6f70812")
        self.assertEqual([f["text"] for f in got["findings"]],
                         ["Unique Ground Truth scored 2: Two readings change the recipient",
                          'I1: The label "open accounts" has no boundary in the records [UGT]'])
        self.assertEqual([f["severity"] for f in got["findings"]], ["fail", "major"])
        self.assertEqual(len(got["advisories"]), 1)
        self.assertIn("last week", got["advisories"][0]["text"])
        self.assertEqual(got["details"]["reviewed_hashes"]["04_Prompt.txt"][:8], "abcdef01")

    def test_injection_report_keeps_a_finding_with_its_evidence_and_drops_the_fix(self):
        got = self.parse(INJECTION_FAIL)
        self.assertEqual((got["review"]["value"], got["verdict"]["value"]), ("injection", "FAIL"))
        self.assertEqual(len(got["findings"]), 2)
        self.assertTrue(got["findings"][0]["text"].startswith("C — Dates, relationships and consistency scored FAIL"))
        finding = got["findings"][1]
        self.assertTrue(finding["text"].startswith("F1 · Check C · FAIL: impossible weekday"))
        self.assertIn("2021-04-16 is a Friday", finding["text"])
        self.assertNotIn("replace the weekday", finding["text"])
        self.assertEqual(finding["severity"], "fail")
        self.assertEqual(len(got["advisories"]), 1)

    def test_injection_pass_keeps_advisories_written_inside_check_sections(self):
        text = ("# /injection report: static SQL data integrity\n\n## Check A: Records, references and IDs (PASS)\n\n"
                "- **Unchanged rows:** nothing new.\n\n"
                "**A-1 ADVISORY (hygiene, only for an old universe):** the parent keeps its counters unless restored.\n"
                "`UPDATE t SET n = 1 WHERE id = 'x';`\n\n"
                "## Check B: SQL structure (PASS)\n\n"
                "- **B-1 ADVISORY (carried): `payload_json = ''` on 4 rows.** Writing NULL removes the risk.\n\n"
                "## Check C: Dates (PASS)\n\n### ADVISORY / CHECK (for /prompt and /oe; not injection defects)\n\n"
                "- **C-1 Slack visibility: resolved.** No injected record remains in the channel.\n"
                "- **C-2 Pointer (carried).** The rubric must not require opening the file.\n\n"
                "**Known base issues:** none of the base contradictions touches this task.\n\n"
                "### FINAL VERDICT: PASS\nExecution status: COMPLETE\n")
        got = self.parse(text)
        self.assertEqual((got["review"]["value"], got["verdict"]["value"], got["findings"]), ("injection", "PASS", []))
        self.assertEqual([a["text"][:4] for a in got["advisories"]], ["A-1 ", "B-1 ", "C-1 ", "C-2 "])
        self.assertNotIn("UPDATE", got["advisories"][0]["text"])
        self.assertFalse(any("Known base issues" in a["text"] for a in got["advisories"]))

    def test_hardness_report_separates_the_gate_from_what_the_models_got_wrong(self):
        got = self.parse(HARDNESS_FAIL)
        self.assertEqual((got["review"]["value"], got["verdict"]["value"]), ("hardness", "FAIL"))
        self.assertEqual(len(got["findings"]), 1)
        self.assertEqual(got["findings"][0]["text"],
                         "Gate decision: HOLD · Gate reason: INSUFFICIENT_DIFFICULTY · Difficulty: Easy · Trajectory cleanliness: CLEAN")
        self.assertEqual([o["text"][:3] for o in got["observations"]], ["F1.", "F2."])
        self.assertEqual((got["details"]["gate_decision"], got["details"]["difficulty"]), ("HOLD", "Easy"))

    def test_file_name_conventions_of_stored_reports(self):
        for name, review, verdict in (("3_rubric_FAIL2_r5.md", "rubric", "FAIL"), ("2_oe_PASS5_r1.md", "oe", "PASS"),
                                      ("1a_hardness_NONFAIL_r2.md", "hardness", "NON-FAIL"), ("0_injection_PASS_rev3b.md", "injection", "PASS")):
            got = self.parse("no layout at all", name)
            self.assertEqual((got["review"]["value"], got["verdict"]["value"]), (review, verdict), name)

    def test_a_report_quoted_in_a_code_fence_is_not_read_as_this_one(self):
        got = self.parse("## OE EVALUATION REPORT\n```\n### FINAL VERDICT: FAIL\n```\n### FINAL VERDICT: PASS\nExecution status: COMPLETE\n")
        self.assertEqual((got["review"]["value"], got["verdict"]["value"]), ("oe", "PASS"))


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
