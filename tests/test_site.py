from html.parser import HTMLParser
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
HTML_PATH = ROOT / "index.html"


class PortfolioParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.fragment_links = []
        self.links = []
        self.title_depth = 0
        self.title_text = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if "id" in attributes:
            self.ids.add(attributes["id"])
        if tag == "a":
            href = attributes.get("href", "")
            self.links.append(href)
            if href.startswith("#") and len(href) > 1:
                self.fragment_links.append(href[1:])
        if tag == "title":
            self.title_depth += 1

    def handle_endtag(self, tag):
        if tag == "title" and self.title_depth:
            self.title_depth -= 1

    def handle_data(self, data):
        if self.title_depth:
            self.title_text.append(data)


class PortfolioTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = HTML_PATH.read_text(encoding="utf-8")
        cls.parser = PortfolioParser()
        cls.parser.feed(cls.html)
        cls.parser.close()

    def test_document_has_title_and_language(self):
        self.assertIn('<html lang="en">', self.html)
        self.assertIn("Shubham Singh", "".join(self.parser.title_text))
        self.assertIn("AI Evaluation", "".join(self.parser.title_text))

    def test_all_static_fragment_links_resolve(self):
        # Ignore the JavaScript template literal used by the scroll observer.
        missing = [
            target for target in self.parser.fragment_links
            if target not in self.parser.ids and target != "${e.target.id}"
        ]
        self.assertEqual(missing, [])

    def test_resume_asset_is_present(self):
        self.assertTrue((ROOT / "Shubham_Singh_Resume.pdf").is_file())

    def test_selected_research_projects_are_linked(self):
        required = {
            "https://github.com/singhsubm/new-one",
            "https://github.com/singhsubm/SHOP",
            "https://github.com/singhsubm/popX",
            "https://github.com/singhsubm/Smart_Assistant",
            "https://github.com/singhsubm/AI-Code-Reviewer",
        }
        self.assertTrue(required.issubset(set(self.parser.links)))

    def test_each_openfoam_case_study_is_linked_separately(self):
        required = {
            "case-studies/openfoam-cfd/slot-die-release.md",
            "case-studies/openfoam-cfd/slot-die-envelope.md",
            "case-studies/openfoam-cfd/slot-die-generator.md",
            "case-studies/openfoam-cfd/compressible-air-seal.md",
            "case-studies/openfoam-cfd/buffered-labyrinth-seal.md",
        }
        self.assertTrue(required.issubset(set(self.parser.links)))
        self.assertIn('data-filter="research"', self.html)

    def test_company_supplied_build_dates_are_visible(self):
        for build_date in ("26 Dec 2025", "27 Sep 2026", "02 Dec 2025", "07 Dec 2026", "28 Dec 2025"):
            self.assertIn(build_date, self.html)


if __name__ == "__main__":
    unittest.main()
