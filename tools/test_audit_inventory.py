#!/usr/bin/env python3
"""Offline regression checks for inventory resume and duplicate-candidate format.

Run: python3 -m unittest discover -s tools -p 'test_audit_inventory.py'
No GitHub token or network required.
"""
import importlib.util
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

HERE = pathlib.Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("audit_inventory", HERE / "audit_test_inventory.py")
INV = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(INV)

class InventoryTests(unittest.TestCase):
    def test_classification(self):
        self.assertIn("quantum", INV.classify("experiments/eik/born_from_refinement.py"))
        self.assertIn("gravity", INV.classify("experiments/kime/mass_source.py"))

    def test_incomplete_snapshot_retried(self):
        with tempfile.TemporaryDirectory() as td:
            out = pathlib.Path(td)
            manifest = out / "files.jsonl"
            manifest.write_text(json.dumps({"branch":"b","commit":"abc","complete":False,"error":"transient","files":[]})+"\n")
            branch = {"name":"b","commit":{"sha":"abc"}}
            tree = {"truncated":False,"tree":[{"type":"blob","path":"experiments/eik/clock.py","sha":"blob1","size":12}]}
            with patch.object(INV, "pages", return_value=iter([branch])), patch.object(INV, "request", return_value=tree), patch.dict("os.environ", {"GITHUB_TOKEN":"offline"}), patch.object(sys, "argv", ["inventory","--out",str(out)]):
                INV.main()
            rows=[json.loads(x) for x in manifest.read_text().splitlines()]
            self.assertEqual([x["complete"] for x in rows],[False,True])
            self.assertEqual(json.loads((out/"summary.json").read_text())["complete_snapshots"],1)

    def test_duplicate_reader_accepts_snapshot_schema(self):
        with tempfile.TemporaryDirectory() as td:
            d=pathlib.Path(td)
            manifest=d/"files.jsonl"
            entries=[
                {"branch":"a","commit":"1","complete":True,"files":[{"path":"experiments/a/clock_rate.py","blob_sha":"same"}]},
                {"branch":"b","commit":"2","complete":True,"files":[{"path":"experiments/a/clock_rate.py","blob_sha":"same"}]},
            ]
            manifest.write_text("\n".join(map(json.dumps,entries))+"\n")
            (d/"branches.json").write_text(json.dumps([{"name":"a","commit":{"sha":"1"}},{"name":"b","commit":{"sha":"2"}}]))
            subprocess.run([sys.executable,str(HERE/"audit_duplicate_candidates.py"),str(manifest),"--out",str(d)],check=True,capture_output=True)
            groups=json.loads((d/"identical_blobs.json").read_text())
            self.assertEqual(len(groups),1)
            self.assertEqual(groups[0]["occurrences"],2)

if __name__=="__main__":
    unittest.main()
