#!/usr/bin/env python3
"""C35: independent pinned-source audit of Teresa's 9 Oct 525 memory probes.

Reads original Git blobs, never changes them. A transplanted register is an
intervention on cloned state, NOT two naturally matched reachable histories.
Status: source-verified / finite deterministic DEM; no physical/phenomenal GEN.
"""
import copy
import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ARCHIVE = "32ad892c650235e55a0f0edcea0afe10e6e14ebf"
PINNED = {
    "Core-model.py": (ARCHIVE, "archive/Pythonscripts/Core-model.py",
                      "bce6cacaf863b1a54724cb1222bd53716a73b68f"),
    "core_model.py": (ARCHIVE, "archive/Pythonscripts/core_model.py",
                      "76af1f823daaa515ac050a97670b2b739e61823e"),
    "core_toy_model.py": (ARCHIVE, "archive/Pythonscripts/core_toy_model.py",
                          "151ab5f38d53e2412d75847a62298ad8fbcebb53"),
    "history_feedback_probe.py": (
        "c85e3811b19f8ae9e72a513597b135d7add423b6",
        "experiments/history_feedback/history_feedback_probe.py",
        "bb8867ec7cfb3a976716e6384f06dcacd0abfb3f"),
    "natural_history_probe.py": (
        "65fcc7d86dcc8d56b3f059c476a19d5e051d887b",
        "experiments/history_feedback/natural_history_probe.py",
        "8f4d7d649b06734e1e3809e222117c47b7dacc4d"),
}

def git_blob(root, commit, path, expected):
    raw = subprocess.check_output(["git", "show", commit + ":" + path], cwd=root)
    sha = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    if sha != expected:
        raise AssertionError("pinned blob mismatch: " + path + " " + sha)
    return raw

def run_original(root, script, args):
    p = subprocess.run([sys.executable, str(script), *args], cwd=root,
                       capture_output=True, text=True, check=True)
    return json.loads(p.stdout)

def main():
    root = Path(__file__).resolve()
    root = Path(subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel"], cwd=root.parent, text=True
    ).strip())
    with tempfile.TemporaryDirectory(prefix="eik-c35-") as tmp:
        td = Path(tmp)
        for name, (commit, path, sha) in PINNED.items():
            (td / name).write_bytes(git_blob(root, commit, path, sha))
        first = run_original(root, td / "history_feedback_probe.py", ["--steps", "6"])
        second = run_original(root, td / "natural_history_probe.py",
                              ["--history-steps", "24", "--probe", "0.9"])

        # Independent counterfactual audit of the original natural-history script.
        # Do not confuse a post-hoc register transplant with a naturally
        # generated matched-current-state pair.
        sys.path.insert(0, str(td))
        spec = importlib.util.spec_from_file_location(
            "c35_natural_original", td / "natural_history_probe.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = {}
        for kind in module.SOURCES:
            cls, provenance = module.load_model(kind)
            a, b = module.make_model(kind, cls), module.make_model(kind, cls)
            for _ in range(24):
                module.advance(kind, a, 0.2)
                module.advance(kind, b, 0.8)
            gap_natural = max(abs(x-y) for x, y in
                              zip(module.get_state(kind, a),
                                  module.get_state(kind, b)))
            ia, ib = module.get_register(kind, a), module.get_register(kind, b)
            control, placebo, transplant = (copy.deepcopy(a) for _ in range(3))
            module.set_register(kind, placebo, ia)
            module.set_register(kind, transplant, ib)
            assert module.get_state(kind, control) == module.get_state(kind, transplant)
            for m in (control, placebo, transplant):
                module.advance(kind, m, 0.9)
            placebo_gap = max(abs(x-y) for x, y in
                              zip(module.get_state(kind, control),
                                  module.get_state(kind, placebo)))
            transplant_gap = abs(module.get_state(kind, control)[0] -
                                 module.get_state(kind, transplant)[0])
            assert placebo_gap < 1e-12
            assert abs(transplant_gap - second[kind]["next_C_absolute_difference"]) < 1e-11
            assert abs(ia - ib) > 1e-9
            assert first[kind]["passes_expected_feedback_check"] is True
            if kind == "stored_only":
                assert transplant_gap < 1e-12
            else:
                assert transplant_gap > 1e-9
            result[kind] = {
                "original_blob_sha": provenance["sha"],
                "two_generated_histories_current_CE_gap": gap_natural,
                "two_generated_histories_integral_gap": abs(ia-ib),
                "matched_clone_placebo_next_CE_gap": placebo_gap,
                "matched_clone_register_transplant_next_C_gap": transplant_gap,
                "classification": "controlled register transplant, not natural matched pair"
            }
        print(json.dumps({
            "status": "PASS",
            "source_files_pinned": len(PINNED),
            "historical_original_runners_executed": 2,
            "independent_controls": ["same-register placebo", "register transplant",
                                     "generated histories before matching"],
            "cases": result,
            "evidence_boundary": (
                "These are chosen 525 toy classes. No naturally reachable "
                "matched full-state pair, independent nature data, SB experience "
                "or global model-weight update is demonstrated.")
        }, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
