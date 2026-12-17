#!/usr/bin/env python3
"""Tests for the data check in site_data.py. Run from the repo root: python3 scripts/test_site_data.py"""
import contextlib, csv, html, io, json, pathlib, re, tempfile, unittest, urllib.parse
from unittest import mock

import site_data
from site_data import check_problems, featured_problems, launch_problems, needs_rows

LOGO = "data:image/png;base64,iVBORw0KGgo="


def entry(**changes):
    e = {"outlet": "Sample Outlet", "excerpt": "A short excerpt.", "logo": LOGO,
         "source_url": "https://example.com/article", "date": "2026-10-15", "as_of": "2026-11-04"}
    e.update(changes)
    return {k: v for k, v in e.items() if v is not None}


class FeaturedEntries(unittest.TestCase):
    def test_entry_without_a_link_is_a_problem(self):
        problems = featured_problems([entry(source_url=None)])
        self.assertEqual(len(problems), 1)
        self.assertIn("source_url", problems[0])
        self.assertIn("Sample Outlet", problems[0])

    def test_entry_without_a_date_is_a_problem(self):
        problems = featured_problems([entry(date=None)])
        self.assertEqual(len(problems), 1)
        self.assertIn("date", problems[0])

    def test_date_the_page_cannot_show_is_a_problem(self):
        self.assertEqual(len(featured_problems([entry(date="October 2026")])), 1)
        self.assertEqual(len(featured_problems([entry(date="2026-13-45")])), 1)

    def test_month_only_date_is_fine(self):
        self.assertEqual(featured_problems([entry(date="2026-10")]), [])

    def test_entry_without_as_of_is_a_problem(self):
        problems = featured_problems([entry(as_of=None)])
        self.assertEqual(len(problems), 1)
        self.assertIn("as_of", problems[0])

    def test_logo_on_another_site_is_a_problem(self):
        problems = featured_problems([entry(logo="https://example.com/logo.png")])
        self.assertEqual(len(problems), 1)
        self.assertIn("logo", problems[0])

    def test_entry_without_a_logo_is_a_problem(self):
        self.assertEqual(len(featured_problems([entry(logo=None)])), 1)

    def test_logo_with_no_image_data_is_a_problem(self):
        self.assertEqual(len(featured_problems([entry(logo="data:image/")])), 1)

    def test_entry_without_an_outlet_or_excerpt_is_a_problem(self):
        self.assertEqual(len(featured_problems([entry(outlet=None)])), 1)
        self.assertEqual(len(featured_problems([entry(excerpt=None)])), 1)

    def test_complete_entry_and_no_entries_are_fine(self):
        self.assertEqual(featured_problems([entry()]), [])
        self.assertEqual(featured_problems([]), [])



class ProgramStatus(unittest.TestCase):
    def test_offered_program_is_fine(self):
        self.assertEqual(launch_problems({"status": "offered"}, "program x"), [])

    def test_offered_with_a_note_is_fine(self):
        self.assertEqual(launch_problems({"status": "offered (2024-25 catalog)"}, "program x"), [])

    def test_program_not_launched_is_a_problem(self):
        for status in ["launching fall 2026", "approved", "announced", "offered soon"]:
            problems = launch_problems({"status": status}, "program x")
            self.assertEqual(len(problems), 1, status)
            self.assertIn("NEEDS-VERIFICATION.md", problems[0])

    def test_program_without_a_status_is_a_problem(self):
        self.assertEqual(len(launch_problems({}, "program x")), 1)


NEEDS_MD = """## Still off the map (1 rows)

| # | College | Program | Why it is still off | Program source |
|---|---|---|---|---|
| 1 | Sample College, Townville, NJ | AI Certificate | No program page. | https://example.edu/ai |
"""


def result(**changes):
    r = {"unitid": "1", "college": "C", "program": "P", "outcome": "confirmed", "method": "website",
         "checked_on": "2026-11-30", "found_launch_year": "", "evidence_url": "", "note": ""}
    r.update(changes)
    return r


def save(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(rows)


class Worklist(unittest.TestCase):
    def test_needs_verification_table_rows_become_worklist_rows(self):
        [r] = needs_rows(NEEDS_MD)
        self.assertEqual((r["college"], r["state"], r["program"]), ("Sample College", "NJ", "AI Certificate"))
        self.assertEqual((r["status"], r["source_url"]), ("Still off the map", "https://example.edu/ai"))
        self.assertIn("No program page.", r["to_confirm"])

    def test_complete_result_is_fine(self):
        self.assertEqual(check_problems(result(found_launch_year="2024", evidence_url="https://example.edu"), "x"), [])

    def test_contact_details_in_a_note_are_a_problem(self):
        for note in ["asked dean@example.edu", "call (555) 123-4567", "555.123.4567"]:
            self.assertEqual(len(check_problems(result(note=note), "x")), 1, note)

    def test_unknown_outcome_method_or_date_is_a_problem(self):
        self.assertEqual(len(check_problems(result(outcome="yes"), "x")), 1)
        self.assertEqual(len(check_problems(result(method="fax"), "x")), 1)
        self.assertEqual(len(check_problems(result(checked_on="Nov 30"), "x")), 1)
        self.assertEqual(len(check_problems(result(checked_on="2999-01-01"), "x")), 1)

    def test_recorded_sample_result_passes_the_data_check(self):
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            sheet, log = d / "worklist.csv", d / "checks.csv"
            with mock.patch.object(site_data, "CHECKS", log), contextlib.redirect_stdout(io.StringIO()):
                site_data.worklist(sheet)
                with sheet.open(encoding="utf-8-sig") as f:
                    rows = list(csv.reader(f))
                rows[1][9:15] = ["Confirmed", "Catalog", "11/30/2026", "2024", "https://example.edu", "AAS page"]
                rows[2][9:12] = ["confirmed", "email", "2026-11-30"]
                rows[2][14] = "registrar said yes, registrar@example.edu"
                save(sheet, rows)
                with self.assertRaises(SystemExit):
                    site_data.record(sheet)
                self.assertFalse(log.exists())

                rows[2][9] = ""
                save(sheet, rows)
                site_data.record(sheet)
                site_data.record(sheet)
                self.assertEqual(site_data.check(), 0)
            [r] = site_data.read_checks(log)
            self.assertEqual((r["unitid"], r["outcome"], r["checked_on"]), (rows[1][0], "confirmed", "2026-11-30"))


def college(*awards):
    return {"id": "999999", "name": "Sample College", "city": "Townville", "state": "NJ", "type": "Community college",
            "kind": "prog", "programs": [{"name": f"P{i}", "award": a, "source_url": "https://example.edu/p", "as_of": "2026-12-01"}
                                         for i, a in enumerate(awards)]}


class CollegePages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.D = site_data.read_embedded()
        cls.html = site_data.INDEX.read_text(encoding="utf-8")
        cls.files = site_data.build_pages(cls.D, cls.html)

    def test_one_page_per_college_on_the_map_and_each_in_the_sitemap(self):
        cs = [c for c in self.D["inst"] if c["kind"] == "prog"]
        pages = [r for r in self.files if re.fullmatch(r"college/\d{6}/index.html", r)]
        self.assertEqual(len(pages), len(cs))
        sitemap = self.files["sitemap.xml"].decode()
        for c in cs:
            self.assertIn(f"<loc>{site_data.BASE}/college/{c['id']}/</loc>", sitemap)

    def test_every_program_source_link_is_on_its_college_page(self):
        for c in (c for c in self.D["inst"] if c["kind"] == "prog"):
            page = self.files[f"college/{c['id']}/index.html"].decode()
            for p in c["programs"]:
                self.assertIn(f'href="{html.escape(p["source_url"])}"', page, c["id"])

    def test_canonical_and_share_links_use_the_base_address(self):
        page = self.files["college/135717/index.html"].decode()
        url = f"{site_data.BASE}/college/135717/"
        self.assertIn(f'<link rel="canonical" href="{url}">', page)
        self.assertIn(f'<meta property="og:url" content="{url}">', page)
        self.assertIn(urllib.parse.quote(url, safe=""), page)

    def test_pages_hold_no_email_addresses_and_load_nothing_from_other_sites(self):
        for rel, data in self.files.items():
            if rel.endswith(".html"):
                page = data.decode()
                self.assertIsNone(re.search(r"[\w.+-]+@[\w-]+\.\w", page), rel)
                self.assertIsNone(re.search(r'<(script|img)[^>]+src="https?://|<link rel="stylesheet"[^>]+href="https?://', page), rel)

    def test_feedback_link_fills_in_the_college(self):
        page = self.files["college/135717/index.html"].decode()
        self.assertIn("rff035dbd189648d1998133f46d60f6f5=Miami%20Dade%20College%2C%20FL", page)
        self.assertIn("r5b0c33d3c1054d1698a8331fa0a1c121=%22A%20college%27s%20information%20is%20wrong%22", page)

    def test_post_text_names_the_range_of_credentials(self):
        post = lambda *a: site_data.post_text(college(*a), "URL").split(". ")[0]
        self.assertEqual(post("Certificate"), "Sample College (Townville, NJ) offers an AI certificate")
        self.assertEqual(post("Certificate", "Certificate"), "Sample College (Townville, NJ) offers 2 AI certificates")
        self.assertEqual(post("Certificate", "AAS/AS (associate)"),
                         "Sample College (Townville, NJ) offers 2 AI programs, from a certificate to an associate degree")
        self.assertEqual(post("BAS/Bachelor's", "AAS/AS (associate)"),
                         "Sample College (Townville, NJ) offers 2 AI programs, from an associate degree to a bachelor's degree")

    def test_program_names_drop_codes_unless_two_programs_would_look_the_same(self):
        c = college("Certificate", "AAS/AS (associate)", "Certificate")
        for p, name in zip(c["programs"], ["AI (A25710)", "AI (C25710)", "AI Data Specialist (10-156-4)"]):
            p["name"] = name
        self.assertEqual([site_data.shown_name(p, c) for p in c["programs"]], ["AI (A25710)", "AI (C25710)", "AI Data Specialist"])
        keep = {"name": "AI Foundations certificate (9 credits)"}
        self.assertEqual(site_data.shown_name(keep, {"programs": [keep]}), keep["name"])

    def test_a_data_edit_without_pages_is_a_problem(self):
        self.assertEqual(site_data.pages_problems(self.D, self.html), [])
        D = json.loads(json.dumps(self.D))
        next(c for c in D["inst"] if c["kind"] == "prog")["programs"][0]["name"] = "Renamed program"
        self.assertTrue(any("run pages" in p for p in site_data.pages_problems(D, self.html)))


if __name__ == "__main__":
    unittest.main()
