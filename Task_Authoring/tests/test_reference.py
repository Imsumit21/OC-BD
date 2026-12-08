"""What tools/reference.py extracts from the reference documents, pinned value by value."""

import re
import shutil
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _support import REFERENCES, TempCase  # noqa: E402

import reference  # noqa: E402

READ_BY_EXTRACTOR = [reference.G01, reference.G03, reference.G04, reference.G06, reference.G10, reference.OVERVIEW]


class Extracted(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ref = reference.load(REFERENCES)

    def test_slices_clocks_and_universe_ids(self):
        got = {n: (s["universe_id"], s["clock_utc"], s["weekday"]) for n, s in self.ref["slices"].items()}
        self.assertEqual(got, {
            "S1": ("py9-s1", "2021-04-18T01:55:00Z", "Sunday"),
            "S2": ("py9-s2", "2022-05-25T16:35:00Z", "Wednesday"),
            "S3": ("py9-s3", "2023-04-12T15:00:00Z", "Wednesday"),
            "S4": ("py9-s4", "2024-04-07T20:06:00Z", "Sunday"),
            "S5": ("py9", "2025-07-14T14:21:00Z", "Monday"),
        })

    def test_apps_by_slice(self):
        early = ["contacts", "docs", "drive", "github", "gmail", "notion", "sheets", "slack"]
        self.assertEqual(self.ref["slices"]["S1"]["apps"], early)
        self.assertEqual(self.ref["slices"]["S2"]["apps"], early)
        for name in ("S3", "S4", "S5"):
            self.assertEqual(self.ref["slices"][name]["apps"], sorted(early + ["calendar", "linear"]))
        self.assertEqual(self.ref["apps"]["linear"]["slices"], ["S3", "S4", "S5"])
        self.assertEqual(self.ref["apps"]["calendar"]["slices"], ["S3", "S4", "S5"])

    def test_acl_classes_and_servers(self):
        scoped = sorted(k for k, a in self.ref["apps"].items() if a["acl"] == "scoped")
        unscoped = sorted(k for k, a in self.ref["apps"].items() if a["acl"] == "unscoped")
        self.assertEqual(scoped, ["calendar", "docs", "drive", "gmail", "sheets", "slack"])
        self.assertEqual(unscoped, ["contacts", "github", "linear", "notion"])
        self.assertEqual({k: a["server"] for k, a in self.ref["apps"].items()}, {
            "gmail": "gmail", "notion": "notion", "github": "github", "drive": "gdrive", "calendar": "gcal",
            "slack": "slack", "linear": "linear", "contacts": "contacts", "sheets": "gsheets", "docs": "gdocs"})
        self.assertEqual(self.ref["apps"]["sheets"]["name"], "Google Sheets")

    def test_unused_services(self):
        self.assertEqual(self.ref["unused_services"], ["Trello", "Confluence", "Snowflake", "Google Slides"])
        self.assertEqual(self.ref["unused_servers"], ["gslides"])
        unused = reference.unused_aliases(self.ref)
        for spelling in ("trello", "googleslides", "slides", "gslides", "snowflake"):
            self.assertIn(spelling, unused)

    def test_axes(self):
        self.assertEqual(self.ref["competencies"],
                         ["Finance", "Ops", "Engineering", "Marketing", "Product Management", "Leadership"])
        self.assertEqual(self.ref["task_types"], ["Retrieval", "Analysis and synthesis",
                                                  "Planning and decision support", "Authoring", "Actions",
                                                  "Contradictions"])
        self.assertEqual(self.ref["task_characteristics"], ["Ambiguity", "Multi-Source", "Dynamic Environment", "ACL",
                                                            "Error Recovery", "Async Tool Calls"])
        self.assertEqual(self.ref["horizons"], {"normal": [2, 4], "medium": [4, 15], "long": [20, 50]})

    def test_nine_failure_modes_in_seven_categories(self):
        modes = [(m["category"], m["subtype"]) for m in self.ref["failure_modes"]]
        self.assertEqual(modes, [
            ("Retrieval", "Incomplete search"), ("Conflict Resolution", "Trusts wrong record"),
            ("Conflict Resolution", "Fails to list contradiction"), ("Ambiguity", "Mis-scopes task"),
            ("Analysis", "Analysis error"), ("Analysis", "Bad rule application"),
            ("Planning", "Deliverable conflicts evidence"), ("Authoring", "Misrepresentation"),
            ("Execution", "Leaves bad info")])
        self.assertEqual(len({c for c, _ in modes}), 7)

    def test_seats(self):
        s1 = self.ref["slices"]["S1"]["seats"]
        self.assertEqual([s["name"] for s in s1], ["Corey I. Combs", "Betty R. Hamilton", "David A. Black",
                                                   "Amanda N. Frazier", "Megan A. Martin", "Anthony U. Stephens"])
        self.assertEqual(s1[0]["role"], "Founder-CEO")
        self.assertEqual(s1[0]["email"], "corey.combs2@gmail.com")
        self.assertEqual(self.ref["slices"]["S5"]["seats"][0]["email"], "corey.combs2@quillfern.com")
        self.assertEqual([len(self.ref["slices"][n]["seats"]) for n in reference.SLICES], [6, 9, 7, 6, 5])
        self.assertNotIn("(", " ".join(s["name"] for n in reference.SLICES for s in self.ref["slices"][n]["seats"]))
        self.assertEqual(self.ref["slices"]["S1"]["others_in_records"], ["Kelli N. Moore", "Leslie I. Beltran"])
        self.assertNotIn("gmail", next(s for s in s1 if s["name"] == "Megan A. Martin")["accounts"])

    def test_slice_descriptions(self):
        self.assertEqual(self.ref["slices"]["S1"]["headline"],
                         "The company exits W-2 staffing and starts testing emergency trades")
        self.assertEqual(len({s["headline"] for s in self.ref["slices"].values()}), 5)

    def test_every_value_has_a_source(self):
        for name in ("slice.S1", "apps", "acl", "servers", "unused_services", "competencies", "task_types",
                     "task_characteristics", "horizons", "failure_modes"):
            self.assertTrue(self.ref["sources"][name], name)


class OtherDocumentsAgree(unittest.TestCase):
    """The same facts as other documents state them. A failure here means two references disagree."""

    @classmethod
    def setUpClass(cls):
        cls.ref = reference.load(REFERENCES)

    def test_changes_notes_give_the_same_clocks(self):
        text = (REFERENCES / "Docs/Changes_PY9_V3/Changes_PY9_V3.md").read_text(encoding="utf-8")
        found = dict(re.findall(r"\((S[1-5]), (\d{4}-\d\d-\d\d \d\d:\d\d) UTC\)", text))
        self.assertEqual(found, {n: s["clock_utc"][:16].replace("T", " ") for n, s in self.ref["slices"].items()})

    def test_guideline_01_names_the_same_nine_subtypes(self):
        text = re.sub(r"\s+", " ", (REFERENCES / reference.G01).read_text(encoding="utf-8"))
        listed = re.search(r"across 7 categories \((.+?)\)", text).group(1)
        self.assertEqual([p.strip() for p in listed.split(",")], [m["subtype"] for m in self.ref["failure_modes"]])

    def test_guideline_10_counts_six_scoped_and_four_unscoped(self):
        text = re.sub(r"\s+", " ", (REFERENCES / reference.G10).read_text(encoding="utf-8"))
        m = re.search(r"6 Scoped: ([^.]+)\. 4 unscoped\? Unscoped: ([^.]+)\.", text)
        key = lambda names: sorted(n.strip().lower() for n in names.split(","))  # noqa: E731
        self.assertEqual(key(m.group(1)), sorted(k for k, a in self.ref["apps"].items() if a["acl"] == "scoped"))
        self.assertEqual(key(m.group(2)), sorted(k for k, a in self.ref["apps"].items() if a["acl"] == "unscoped"))

    def test_guideline_03_roster_people_are_seats_where_it_says_so(self):
        seats = {n: {s["name"] for s in d["seats"]} for n, d in self.ref["slices"].items()}
        for name, where in (("Corey I. Combs", reference.SLICES), ("Betty R. Hamilton", ("S1", "S2")),
                            ("Michelle J. Hansen", ("S3", "S4", "S5")), ("Megan A. Martin", ("S1", "S2", "S3")),
                            ("John C. Morrow", ("S5",))):
            for slice_name in where:
                self.assertIn(name, seats[slice_name])
        self.assertNotIn("Michelle J. Hansen", seats["S2"])


class LayoutChangeIsLoud(TempCase):
    """A reference that no longer says what the extractor expects must stop the run, not fall back."""

    def copy(self):
        refs = self.tmp / "references"
        for relpath in READ_BY_EXTRACTOR + [str(p.relative_to(REFERENCES)) for p in REFERENCES.glob(reference.TOOLS_GLOB)]:
            (refs / relpath).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(REFERENCES / relpath, refs / relpath)
        return refs

    def edit(self, refs, relpath, old, new):
        path = refs / relpath
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new), encoding="utf-8")

    def test_copy_loads(self):
        self.assertEqual(len(reference.load(self.copy())["failure_modes"]), 9)

    def test_missing_file(self):
        refs = self.copy()
        (refs / reference.G04).unlink()
        with self.assertRaisesRegex(reference.ReferenceProblem, "04_building"):
            reference.load(refs)

    def test_a_failure_mode_heading_removed(self):
        refs = self.copy()
        self.edit(refs, reference.G04, "H. Authoring — Misrepresentation", "Authoring: Misrepresentation")
        with self.assertRaisesRegex(reference.ReferenceProblem, "8 headings"):
            reference.load(refs)

    def test_clock_disagreement_between_documents(self):
        refs = self.copy()
        self.edit(refs, reference.OVERVIEW, "<h2>S1 · April 18, 2021 01:55 UTC</h2>", "<h2>S1 · April 18, 2021 02:55 UTC</h2>")
        with self.assertRaisesRegex(reference.ReferenceProblem, "slice clock disagrees for S1"):
            reference.load(refs)

    def test_app_table_and_slice_tab_disagree(self):
        refs = self.copy()
        self.edit(refs, reference.OVERVIEW, "<td>Linear</td><td>Engineering tickets (ENG-####) and projects</td><td>S3–S5</td>",
                  "<td>Linear</td><td>Engineering tickets (ENG-####) and projects</td><td>All</td>")
        with self.assertRaisesRegex(reference.ReferenceProblem, "S1 tab lists apps"):
            reference.load(refs)

    def test_horizon_names_disagree(self):
        refs = self.copy()
        self.edit(refs, reference.G06, "          medium : 4–15 h", "          middle : 4–15 h")
        with self.assertRaisesRegex(reference.ReferenceProblem, "horizons disagree"):
            reference.load(refs)


if __name__ == "__main__":
    unittest.main()
