"""C31 physical-software NEG: same reported Core O, different hidden pending O.

Disposable G3 journals only. This is a chosen-model counterexample, not GEN.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

from observer_export_v2 import project, validate_export


def invoke(core: Path, action: str, world: Path, *args: str) -> str:
    p = subprocess.run([str(core), action, str(world), *args],
                       text=True, capture_output=True, timeout=20, check=False)
    if p.returncode:
        raise AssertionError("Core rejected " + action + ": " + p.stderr[:1000])
    return p.stdout.strip()


def head(receipt: str) -> str:
    token = next((x for x in receipt.split() if x.startswith("head=")), None)
    if token is None:
        raise AssertionError("No verified Core head")
    return token[5:]


def test(core: Path) -> dict:
    with tempfile.TemporaryDirectory(prefix=".eik-c31-", dir=Path.home()) as folder:
        root = Path(folder)
        a, b = root / "a", root / "b"
        invoke(core, "init-v3", a)
        b.mkdir(mode=0o700)
        shutil.copyfile(a / "events.rw0", b / "events.rw0")
        # The copied genesis is a controlled shared-start comparison, NOT an
        # identity/fork claim. Both worlds are disposable and unnetworked.
        assert invoke(core, "json", a) == invoke(core, "json", b)
        invoke(core, "offer", a, "unverified", "spire_1", "geomagnetic", "17", "nonce_a")
        invoke(core, "offer", b, "unverified", "spire_2", "geomagnetic", "17", "nonce_b")
        before_a = json.loads(invoke(core, "json", a))
        before_b = json.loads(invoke(core, "json", b))
        assert before_a == before_b, "Hidden pending offer leaked into reported O"
        assert before_a["event_count"] == 2 and before_a["local_cycles"] == 0
        ha, hb = head(invoke(core, "verify", a)), head(invoke(core, "verify", b))
        assert ha != hb, "Different journals must retain different heads"
        # V2 retains all currently reported Core fields; the *reported*
        # observations are equal, but the source heads are not.
        export_a, export_b = project(before_a, ha), project(before_b, hb)
        assert validate_export(export_a) == validate_export(export_b)
        assert export_a["source"]["observer_sha256"] == export_b["source"]["observer_sha256"]
        assert export_a["source"]["journal_head"] != export_b["source"]["journal_head"]
        invoke(core, "step", a, "1")
        invoke(core, "step", b, "1")
        after_a = json.loads(invoke(core, "json", a))
        after_b = json.loads(invoke(core, "json", b))
        assert after_a != after_b, "Different pending targets must affect later responses"
        nodes_a = {n["label"]: n for n in after_a["nodes"]}
        nodes_b = {n["label"]: n for n in after_b["nodes"]}
        assert nodes_a["spire_1"]["declines"] == nodes_b["spire_1"]["declines"] + 1
        assert nodes_b["spire_2"]["declines"] == nodes_a["spire_2"]["declines"] + 1
        assert after_a["event_count"] == after_b["event_count"] == 3
        assert "PASS" in invoke(core, "verify", a)
        assert "PASS" in invoke(core, "verify", b)
        return {
            "classification": "NEG/DEM chosen G3 Core, not natural physics",
            "before_observer_equal": True,
            "before_source_heads_distinct": True,
            "before_reported_observation_digest_equal": True,
            "after_observer_diverges": True,
            "cause_in_model": "different unreported unverified pending-offer targets",
            "future_response": "spire_1 vs spire_2 decline counter",
            "same_genesis_without_F": True,
            "independent_physical_q": False,
        }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--core", type=Path, required=True)
    args = p.parse_args()
    print(json.dumps(test(args.core.resolve()), sort_keys=True))


if __name__ == "__main__":
    main()
