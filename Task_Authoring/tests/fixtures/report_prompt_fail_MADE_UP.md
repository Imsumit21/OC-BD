<!-- MADE-UP TEST FIXTURE. Not a real Eval Portal report. No real PY-9 report existed when this was
     written; the layout is a guess from guideline 04 section 5 and guideline 11 section 5. -->
# /prompt review

MADE-UP TEST FIXTURE: not a real Eval Portal report.

Attempt ID: FIXTURE-ATTEMPT-0000
review_version: prompt-fixture-v0
Clock: S1 2021-04-18 01:55 UTC
Reviewed prompt SHA-256: 0123456789abcdef
Reviewed at 2026-12-08 10:15:00 UTC

## Scoring

| Dimension | Score | Note |
|---|---|---|
| Assignment alignment | 5 | Slice, persona and required apps line up |
| Unique Ground Truth | 2 | Two careful readings lead to different recipients |
| Naturalness | 3 | One relative date |
| Feasibility under persona ACL | 5 | Evidence is visible to the persona |

## Issues Found

### Major
1. Unique Ground Truth: the request can be read two ways, and the two readings send the summary to
   different recipients while only one is accepted.
2. Meta leakage: the prompt uses the word "rubric", a task-creation meta term.

### Minor
- Relative phrasing: "last week" is used instead of an absolute date.
- The attachment named in the request is larger than the upload limit of the review sandbox.

### FINAL VERDICT: FAIL
