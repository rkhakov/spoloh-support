#!/usr/bin/env python3
"""Checks the texts and the finished pages: ./test.py. Run ./build.py first."""
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urldefrag

from texts import MAIL, QUESTIONS, TEXTS

ROOT = Path(__file__).parent
SITE = "https://rkhakov.github.io/spoloh-support/"
PAGES = [ROOT / ("" if code == "en" else code) / file for code in TEXTS for file in ("index.html", "privacy.html")]


class Links(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.found, self.language = [], None
        self.feed(page.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attributes):
        a = dict(attributes)
        self.language = a["lang"] if tag == "html" else self.language
        self.found += [a[k] for k in ("href", "src") if k in a]
        self.found += [a["content"]] if a.get("property") == "og:image" else []


class Site(unittest.TestCase):
    def test_every_language_has_every_text(self):
        english = TEXTS["en"]
        for code, t in TEXTS.items():
            with self.subTest(code):
                self.assertEqual(t.keys(), english.keys())
                self.assertEqual(len(t["sections"]), len(english["sections"]))
                texts = [x for v in t.values() for x in ([v] if isinstance(v, str) else [y for z in v for y in ([z] if isinstance(z, str) else z)])]
                self.assertTrue(all(x.strip() for x in texts))
                self.assertEqual(sum("{mail}" in p for _, p in t["sections"]), 1)

    def test_a_translation_is_not_the_english_text(self):
        for code, t in TEXTS.items():
            for key in [k for _, k in QUESTIONS] + ["lead", "bug", "none", "none2"]:
                if code != "en":
                    self.assertNotEqual(t[key], TEXTS["en"][key], f"{key} in {code}")

    def test_every_link_leads_somewhere(self):
        for page in PAGES:
            for link in Links(page).found:
                if link.startswith("mailto:"):
                    self.assertTrue(link.removeprefix("mailto:").startswith(MAIL), link)
                    continue
                self.assertTrue(link.startswith(SITE) or "://" not in link, f"{link} leaves the site")
                target = ROOT / link.removeprefix(SITE) if link.startswith(SITE) else page.parent / urldefrag(link).url
                self.assertTrue((target / "index.html" if target.is_dir() else target).is_file(), f"{link} in {page.relative_to(ROOT)}")

    def test_pages_name_their_language(self):
        for code in TEXTS:
            for page in PAGES:
                if page.parent == ROOT / ("" if code == "en" else code):
                    self.assertEqual(Links(page).language, code)


if __name__ == "__main__":
    unittest.main()
