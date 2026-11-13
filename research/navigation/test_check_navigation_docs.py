import unittest
from check_navigation_docs import check_docs

URL1 = "https://github.com/martintommerstigen/GTRCM/blob/ref/a.md"
URL2 = "https://github.com/martintommerstigen/GTRCM/blob/ref/b.md"
INV = {"repositories": [
    {"full_name": "martintommerstigen/GTRCM", "branch_count": 2, "branches": []},
    {"full_name": "martintommerstigen/Baton", "branch_count": 1, "branches": []}],
    "selected_source_file_anchors": [{}, {}]}
FIX = {"grading": {"denominator": 2}, "tasks": [
    {"id": "S37", "canonical": {"url": URL1}},
    {"id": "S38", "canonical": {"url": URL2}}]}
CARD = "**2 GTRCM + 1 Baton = 3**; **2** selected source anchors; [2-case routing fixture]; S37/S38 " + URL1 + " " + URL2
ROUTER = "**2 GTRCM + 1 Baton = 3 REST-observed**; **2 selected source anchors**; [2-case source-routing fixture]; S37/S38 " + URL1 + " " + URL2


class NavigationDocsTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(check_docs(INV, FIX, CARD, ROUTER), [])

    def test_stale_branch_count(self):
        self.assertTrue(check_docs(INV, FIX, CARD.replace("= 3", "= 2"), ROUTER))

    def test_stale_anchor_count(self):
        self.assertTrue(check_docs(INV, FIX, CARD, ROUTER.replace("2 selected", "1 selected")))

    def test_stale_fixture_denominator(self):
        broken = {**FIX, "grading": {"denominator": 1}}
        self.assertTrue(check_docs(INV, broken, CARD, ROUTER))

    def test_missing_new_source_url(self):
        self.assertTrue(check_docs(INV, FIX, CARD.replace(URL2, "missing"), ROUTER))

    def test_missing_new_route_id(self):
        self.assertTrue(check_docs(INV, FIX, CARD, ROUTER.replace("S37/S38", "S37")))

    def test_stale_protocol_fixture_count(self):
        self.assertTrue(check_docs(INV, FIX, CARD, ROUTER, "Evaluator opens the 28-case canonical fixture"))

    def test_protocol_without_hardcoded_count(self):
        self.assertEqual(check_docs(INV, FIX, CARD, ROUTER, "Read the current grading.denominator"), [])

    def test_missing_repository(self):
        self.assertTrue(check_docs({"repositories": [], "selected_source_file_anchors": []}, FIX, CARD, ROUTER))


if __name__ == "__main__":
    unittest.main()
