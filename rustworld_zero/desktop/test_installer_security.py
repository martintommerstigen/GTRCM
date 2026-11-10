"""Negative controls for RustWorld Zero's user-scoped launcher installer.

Baton B1/B5 PR #24 is historical security prior art; this tests the
RustWorld installer separately, not the Baton client or its UI.
No real user launcher, Core journal or network is touched.
"""
from __future__ import annotations

import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent))
from core_bridge import BridgeError
from install import write_once


class InstallerSecurityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=str(Path.home()))
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def test_symlinked_parent_refused_without_external_write(self):
        external = self.root / "external"
        external.mkdir()
        (self.root / "link").symlink_to(external, target_is_directory=True)
        with self.assertRaises(BridgeError):
            write_once(self.root / "link" / "rustworld.desktop", "safe", 0o755)
        self.assertFalse((external / "rustworld.desktop").exists())

    def test_shared_writable_parent_refused(self):
        directory = self.root / "unsafe"
        directory.mkdir()
        directory.chmod(0o777)
        with self.assertRaises(BridgeError):
            write_once(directory / "rustworld.desktop", "safe", 0o755)
        self.assertFalse((directory / "rustworld.desktop").exists())

    def test_existing_hardlink_refused_even_if_bytes_match(self):
        source = self.root / "source"
        source.write_text("safe")
        destination = self.root / "rustworld.desktop"
        os.link(source, destination)
        with self.assertRaises(BridgeError):
            write_once(destination, "safe", 0o755)
        self.assertEqual(source.read_text(), "safe")

    def test_fifo_leaf_refused_without_blocking(self):
        destination = self.root / "rustworld.desktop"
        os.mkfifo(destination)
        with self.assertRaises(BridgeError):
            write_once(destination, "safe", 0o755)

    def test_existing_group_writable_file_refused(self):
        destination = self.root / "rustworld.desktop"
        destination.write_text("safe")
        destination.chmod(0o666)
        with self.assertRaises(BridgeError):
            write_once(destination, "safe", 0o755)

    def test_existing_unrelated_file_preserved(self):
        destination = self.root / "rustworld.desktop"
        destination.write_text("unrelated")
        with self.assertRaises(BridgeError):
            write_once(destination, "safe", 0o755)
        self.assertEqual(destination.read_text(), "unrelated")

    def test_identical_reinstall_is_idempotent(self):
        destination = self.root / "rustworld.desktop"
        write_once(destination, "safe", 0o755)
        before = destination.stat()
        write_once(destination, "safe", 0o755)
        self.assertEqual(destination.read_text(), "safe")
        self.assertEqual(destination.stat().st_ino, before.st_ino)
        self.assertEqual(destination.stat().st_mode & 0o777, 0o755)

    def test_matching_but_nonexecutable_shortcut_is_not_accepted(self):
        """Existing matching bytes are insufficient if the desktop file cannot launch."""
        destination = self.root / "RustWorld Zero.desktop"
        write_once(destination, "safe", 0o755)
        destination.chmod(0o644)
        with self.assertRaises(BridgeError):
            write_once(destination, "safe", 0o755)
        self.assertEqual(destination.read_text(), "safe")
        self.assertEqual(destination.stat().st_mode & 0o777, 0o644)

    def test_private_matching_icon_remains_idempotent(self):
        """Owner-readable icon with stricter group/other bits remains valid."""
        destination = self.root / "rustworld-zero.svg"
        write_once(destination, "<svg/>", 0o644)
        destination.chmod(0o600)
        write_once(destination, "<svg/>", 0o644)
        self.assertEqual(destination.read_text(), "<svg/>")
        self.assertEqual(destination.stat().st_mode & 0o777, 0o600)

    def test_partial_creation_is_removed_on_fsync_failure(self):
        destination = self.root / "rustworld.desktop"
        with patch("install.os.fsync", side_effect=OSError("synthetic disk failure")):
            with self.assertRaises(BridgeError):
                write_once(destination, "safe", 0o755)
        self.assertFalse(destination.exists())

    def test_relative_destination_refused(self):
        with self.assertRaises(BridgeError):
            write_once(Path("rustworld.desktop"), "safe", 0o755)


if __name__ == "__main__":
    unittest.main()
