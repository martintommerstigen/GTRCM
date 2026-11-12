"""Negative controls for the curated RustWorld source-map verifier."""
import unittest
from check_rustworld_code_map import check_map

GOOD = "a" * 40
URL = "https://github.com/martintommerstigen/GTRCM/blob/RustWorld/"


def row(path, sha=GOOD, base=URL):
    return f"| Example | [source]({base}{path}) | \\x60{sha}\\x60 | A file |".replace("\\x60", "`")


class CodeMapTests(unittest.TestCase):
    def test_valid_percent_encoded_space(self):
        self.assertEqual([], check_map(row("source/525%20Core.swift"),
                                       lambda p: GOOD if p == "source/525 Core.swift" else None,
                                       expected_count=1))

    def test_missing_source(self):
        self.assertTrue(any("missing source" in e for e in
                            check_map(row("source/a.rs"), lambda _: None, expected_count=1)))

    def test_changed_blob(self):
        self.assertTrue(any("SHA drift" in e for e in
                            check_map(row("source/a.rs"), lambda _: "b" * 40, expected_count=1)))

    def test_wrong_branch(self):
        errors = check_map(row("source/a.rs", base=URL.replace("/RustWorld/", "/main/")),
                           lambda _: GOOD, expected_count=1)
        self.assertTrue(any("wrong repo/ref" in e for e in errors))

    def test_duplicate_source(self):
        errors = check_map("\\n".join([row("source/a.rs"), row("source/a.rs")]).replace("\\n", "\n"),
                           lambda _: GOOD, expected_count=2)
        self.assertTrue(any("duplicate" in e for e in errors))

    def test_path_traversal(self):
        errors = check_map(row("source/../AGENTS.md"), lambda _: GOOD, expected_count=1)
        self.assertTrue(any("unsafe path" in e for e in errors))

    def test_empty_map_fails_closed(self):
        self.assertTrue(check_map("", lambda _: GOOD))

    def test_invalid_sha_row(self):
        self.assertTrue(any("malformed" in e for e in
                            check_map(row("source/a.rs", sha="not-a-sha"),
                                      lambda _: GOOD, expected_count=1)))


if __name__ == "__main__":
    unittest.main()
