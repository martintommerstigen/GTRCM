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
REFERENCE_DEFINITION = re.compile(
    r"^[ \t]{0,3}\[[^\]\n]+\]:[ \t]*(?:<([^>\n]+)>|([^\s]+))", re.MULTILINE
)


def local_file_links(source):
    text = source.read_text(encoding="utf-8")
    links = [m.group(1) for m in MARKDOWN_LINK.finditer(text)]
    # A broken [source][id] / [id]: path route must not pass silently.
    links.extend((m.group(1) or m.group(2)) for m in REFERENCE_DEFINITION.finditer(text))
    for link in links:
        parsed = urlsplit(link)
        if parsed.scheme or parsed.netloc or not parsed.path or link.startswith("#"):
            continue
        yield link, (source.parent / unquote(parsed.path)).resolve()


class NewcomerNavigationTest(unittest.TestCase):
    def test_local_links_are_inside_repo_and_exist(self):
        for relpath in ENTRYPOINTS + ("docs/ROLF_FIRST_CONTACT.md",):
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

    def test_rolf_peer_contact_is_not_confused_with_github(self):
        start = (ROOT / "START_HERE.md").read_text(encoding="utf-8")
        guide = (ROOT / "docs/ROLF_FIRST_CONTACT.md").read_text(encoding="utf-8")
        self.assertIn("docs/ROLF_FIRST_CONTACT.md", start)
        for phrase in ("GitHub", "INBOUND_ONLY", "PAUSE_UI_WRITES",
                       "ASSISTANT_FINISHED", "RETURN_REPORTED", "UNCERTAIN",
                       "pull/86", "pull/98", "pull/100", "pull/176"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, guide)
        self.assertIn("ingen blind gjensending", guide)
        self.assertIn("ikke en aktiv kommunikasjonskanal", guide)
        self.assertNotRegex(guide, r"/c/[0-9a-f]{8}-[0-9a-f-]{27,}")

    def test_reference_style_missing_original_is_detected(self):
        from tempfile import TemporaryDirectory

        with TemporaryDirectory() as temp:
            card = Path(temp) / "newcomer.md"
            card.write_text("[Read original][source]\n\n[source]: missing-original.md\n", encoding="utf-8")
            links = list(local_file_links(card))
            self.assertEqual(len(links), 1)
            self.assertEqual(links[0][0], "missing-original.md")
            self.assertFalse(links[0][1].exists())

    def test_r96_review_correction_is_routed(self):
        # The original R96V readout fixture was challenged and corrected on
        # the same branch. Newcomer docs must not freeze the old defect as
        # the current state after the correction has been verified.
        for relpath in ENTRYPOINTS:
            with self.subTest(path=relpath):
                text = (ROOT / relpath).read_text(encoding="utf-8")
                self.assertIn("issuecomment-6859353124", text)
                self.assertIn("ab0a095", text)
                self.assertIn("single-shot", text.lower())

    def test_branch_inventory_and_r97_route(self):
        import json

        inventory = json.loads((ROOT / "docs/BRANCH_NAME_INVENTORY.json").read_text(encoding="utf-8"))
        self.assertEqual(inventory["repository"], "martintommerstigen/GTRCM")
        self.assertEqual(inventory["branch_count"], len(inventory["branches"]))
        self.assertEqual(len(inventory["branches"]), len(set(inventory["branches"])))
        self.assertIn("RustWorld", inventory["branches"])
        for relpath in ENTRYPOINTS:
            with self.subTest(path=relpath):
                text = (ROOT / relpath).read_text(encoding="utf-8")
                self.assertIn("BRANCH_NAME_INVENTORY.json", text)
                self.assertIn("pull/166", text)
                self.assertIn("multitrial_parity_information.py", text)
                self.assertIn("n=5", text)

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
