"""Offline integrity checks for the GTRCM new-LLM entrypoints.

Checks only relative Markdown file links on main and essential research boundaries.
It does not certify external branch links, historical completeness, or physics.
"""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import unittest

ROOT = Path(__file__).resolve().parent
ENTRYPOINTS = ("START_HERE.md", "docs/NEW_LLM_90_SECOND.md")
MARKDOWN_LINK = re.compile(r"\[[^\]]+\]\(([^)\s]+)\)")


def local_file_links(source):
    for match in MARKDOWN_LINK.finditer(source.read_text(encoding="utf-8")):
        link = match.group(1)
        parsed = urlsplit(link)
        if parsed.scheme or parsed.netloc or not parsed.path or link.startswith("#"):
            continue
        yield link, (source.parent / unquote(parsed.path)).resolve()


class NewcomerNavigationTest(unittest.TestCase):
    def test_local_links_are_inside_repo_and_exist(self):
        for relpath in ENTRYPOINTS:
            source = ROOT / relpath
            for link, target in local_file_links(source):
                with self.subTest(source=relpath, link=link):
                    self.assertTrue(
                        target.is_relative_to(ROOT),
                        f"Relative link escapes repository: {link}",
                    )
                    self.assertTrue(
                        target.is_file(),
                        f"Broken local newcomer link in {relpath}: {link}",
                    )

    def test_start_card_and_epistemic_boundaries(self):
        start = (ROOT / ENTRYPOINTS[0]).read_text(encoding="utf-8")
        card = (ROOT / ENTRYPOINTS[1]).read_text(encoding="utf-8")
        self.assertIn("docs/NEW_LLM_90_SECOND.md", start)
        for text in (start, card):
            self.assertIn("NEGATIVE_RESULTS", text)
            self.assertIn("PAUSE_UI_WRITES", text)
            self.assertNotIn(r"\n", text)


if __name__ == "__main__":
    unittest.main()
