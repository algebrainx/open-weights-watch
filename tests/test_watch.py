import copy
import datetime
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import watch  # noqa: E402


def good():
    return {"id": "x", "title": "T", "category": "law", "status": "proposed", "confidence": "reported",
            "date": "2026-12-01", "checked": "2026-12-02", "summary": "S",
            "sources": [{"title": "A", "url": "https://example.com/a", "type": "press"}]}


class Validate(unittest.TestCase):
    def test_real_data_is_valid(self):
        self.assertEqual(watch.validate(watch.load()), [])

    def test_good_entry_passes(self):
        self.assertEqual(watch.validate([good()]), [])

    def test_missing_and_bad_values(self):
        e = good()
        del e["summary"]
        e["status"] = "banned"
        e["date"] = "12/01/2026"
        text = " | ".join(watch.validate([e]))
        self.assertIn("missing 'summary'", text)
        self.assertIn("status must be one of", text)
        self.assertIn("date must be an ISO date", text)

    def test_duplicate_id_and_checked_before_date(self):
        a, b = good(), good()
        b["checked"] = "2026-11-01"
        text = " | ".join(watch.validate([a, b]))
        self.assertIn("duplicate id", text)
        self.assertIn("'checked' is before 'date'", text)

    def test_source_rules(self):
        e = good()
        e["sources"][0]["url"] = "http://example.com"
        self.assertIn("https://", " ".join(watch.validate([e])))
        e = good()
        e["status"] = "enacted"
        self.assertIn("primary source", " ".join(watch.validate([e])))
        e = good()
        e["confidence"] = "confirmed"
        self.assertIn("primary source", " ".join(watch.validate([e])))
        e["sources"].append({"title": "Law", "url": "https://congress.gov/x", "type": "primary"})
        self.assertEqual(watch.validate([e]), [])

    def test_no_sources_is_an_error(self):
        e = good()
        e["sources"] = []
        self.assertIn("missing 'sources'", " ".join(watch.validate([e])))


class Render(unittest.TestCase):
    def test_html_escapes_and_sorts_newest_first(self):
        a, b = good(), good()
        b["id"], b["date"], b["checked"] = "y", "2026-12-05", "2026-12-06"
        a["title"] = "<script>alert(1)</script>"
        page = watch.render_html([a, b])
        self.assertNotIn("<script>alert", page)
        self.assertIn("&lt;script&gt;", page)
        self.assertLess(page.index('id="y"'), page.index('id="x"'))

    def test_markdown_shows_disputed_and_sources(self):
        e = good()
        e["disputed"] = "fines differ"
        md = watch.render_md([e])
        self.assertIn("Disputed / open:** fines differ", md)
        self.assertIn("[A](https://example.com/a) (press)", md)

    def test_generated_files_are_current(self):
        entries = watch.load()
        with open(os.path.join(ROOT, "ENTRIES.md"), encoding="utf-8") as f:
            self.assertEqual(f.read(), watch.render_md(entries))
        with open(os.path.join(ROOT, "docs", "index.html"), encoding="utf-8") as f:
            self.assertEqual(f.read(), watch.render_html(entries))


class Stale(unittest.TestCase):
    def test_stale_by_days(self):
        e = good()
        today = datetime.date(2026, 12, 2) + datetime.timedelta(days=31)
        self.assertEqual([x["id"] for x in watch.stale([e], 30, today)], ["x"])
        self.assertEqual(watch.stale([e], 30, datetime.date(2026, 12, 20)), [])


class Cli(unittest.TestCase):
    def test_validate_cli_and_failure_exit(self):
        self.assertEqual(watch.main(["validate"]), 0)
        bad = good()
        bad["category"] = "nope"
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "entries.json")
            with open(p, "w", encoding="utf-8") as f:
                json.dump([bad], f)
            self.assertEqual(watch.main(["--data", p, "validate"]), 1)

    def test_build_writes_into_data_parent(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "data"))
            p = os.path.join(d, "data", "entries.json")
            with open(p, "w", encoding="utf-8") as f:
                json.dump([copy.deepcopy(good())], f)
            self.assertEqual(watch.main(["--data", p, "build"]), 0)
            self.assertTrue(os.path.exists(os.path.join(d, "docs", "index.html")))
            self.assertTrue(os.path.exists(os.path.join(d, "ENTRIES.md")))


if __name__ == "__main__":
    unittest.main()
