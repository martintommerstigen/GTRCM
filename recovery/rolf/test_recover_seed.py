"""Adversarial stdlib-only tests for a non-sending historical knowledge capsule."""
import base64
import gzip
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import recover_seed as s


class RecoveryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dest = Path(self.tmp.name)

    def package(self):
        return s.ARCHIVE.read_bytes()

    def test_checked_in_archive_verifies(self):
        raw, result = s.check()
        self.assertEqual(len(raw), 54803)
        self.assertEqual(result["raw_sha256"], s.RAW_SHA256)

    def test_topic_and_source_cards(self):
        _, result = s.check()
        self.assertEqual((result["topic_count"], result["source_card_count"]),
                         (8, 10))

    def test_never_grants_authority_or_full_restore(self):
        _, result = s.check()
        self.assertFalse(result["message_sending_authorized"])
        self.assertFalse(result["chatgpt_model_continuity_proven"])
        self.assertFalse(result["complete_original_sources_included"])
        self.assertTrue(result["historical_only"])

    def test_duplicate_key_rejected(self):
        with self.assertRaisesRegex(ValueError, "repeated"):
            s.parse_package(self.package() +
                b"SHA256_RAW=" + s.RAW_SHA256.encode() + b"\n")

    def test_missing_capsule_field_rejected(self):
        lines = self.package().splitlines()
        with self.assertRaisesRegex(ValueError, "missing or reordered"):
            s.parse_package(b"\n".join(lines[:-1]) + b"\n")

    def test_reordered_capsule_keys_rejected(self):
        lines = self.package().splitlines()
        lines[0], lines[1] = lines[1], lines[0]
        with self.assertRaisesRegex(ValueError, "reordered"):
            s.parse_package(b"\n".join(lines) + b"\n")

    def test_wrong_raw_anchor_rejected(self):
        t = self.package().replace(s.RAW_SHA256.encode(), b"0"*64)
        with self.assertRaisesRegex(ValueError, "source anchor"):
            s.parse_package(t)

    def test_wrong_compressed_anchor_rejected(self):
        t = self.package().replace(s.GZIP_SHA256.encode(), b"0"*64)
        with self.assertRaisesRegex(ValueError, "compressed source anchor"):
            s.parse_package(t)

    def test_corrupt_compressed_payload_rejected(self):
        lines = self.package().decode().splitlines()
        line = lines[3]
        lines[3] = line[:24] + ("A" if line[24] != "A" else "B") + line[25:]
        with self.assertRaisesRegex(ValueError, "checksum mismatch"):
            s.parse_package(("\n".join(lines) + "\n").encode())

    def test_oversized_capsule_rejected(self):
        with self.assertRaisesRegex(ValueError, "size"):
            s.parse_package(b"x"*(s.MAX_PACKAGE_BYTES+1))

    def test_truncated_gzip_rejected(self):
        _, result = s.check()
        compressed = s.parse_package(self.package())
        self.assertTrue(result["historical_only"])
        with self.assertRaisesRegex(ValueError, "incomplete"):
            s.bounded_gzip_decompress(compressed[:-2])

    def test_concatenated_gzip_rejected(self):
        compressed = s.parse_package(self.package())
        with self.assertRaisesRegex(ValueError, "concatenated"):
            s.bounded_gzip_decompress(compressed + gzip.compress(b"another"))

    def test_decompression_bomb_rejected(self):
        huge = gzip.compress(b"x"*(s.MAX_UNCOMPRESSED_BYTES+1))
        with self.assertRaisesRegex(ValueError, "size cap"):
            s.bounded_gzip_decompress(huge)

    def test_raw_digest_mismatch_rejected(self):
        raw, _ = s.check()
        with self.assertRaisesRegex(ValueError, "raw digest mismatch"):
            s.inspect_data(raw + b"\n")

    def test_restore_is_exclusive_and_private(self):
        out = self.dest/"seed.json"
        info = s.restore(out)
        self.assertEqual(info["raw_sha256"], s.RAW_SHA256)
        self.assertEqual(os.stat(out).st_mode & 0o777, 0o600)
        with self.assertRaises(FileExistsError):
            s.restore(out)

    def test_restore_symlink_refused(self):
        target = self.dest/"target.json"
        target.write_text("do not change")
        link = self.dest/"link.json"
        link.symlink_to(target)
        with self.assertRaisesRegex(ValueError, "symlink"):
            s.restore(link)
        self.assertEqual(target.read_text(), "do not change")

    def test_second_python_process_restores_without_producer(self):
        out = self.dest/"cold-start.json"
        result = subprocess.run(
            [sys.executable, str(s.Path(s.__file__).resolve()), "restore",
             "--output", str(out)],
            capture_output=True, text=True, timeout=20, check=True)
        self.assertEqual(json.loads(result.stdout)["raw_sha256"], s.RAW_SHA256)
        self.assertEqual(s.sha(out.read_bytes()), s.RAW_SHA256)
        self.assertFalse(json.loads(result.stdout)["message_sending_authorized"])


if __name__ == "__main__":
    unittest.main()
