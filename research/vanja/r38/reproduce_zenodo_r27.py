#!/usr/bin/env python3
"""R38: original-byte source gate for the pre-existing Egil R27/R37 analysis.

No novel physical law or blind prediction is inferred from this retrospective replay.
Network execution must fail closed if source bytes, code blob or witness disagree.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.request import Request, urlopen
import importlib.util

DATA_DOI = "10.5281/zenodo.19651064"
R27_COMMIT = "d59639a42fec3738885b7429877505e9ee7c7538"
R27_BLOB = "88e7abe0d6f8edefca8bc7bb3abe197e2febb276"
R27_PATH = "experiments/egil/egil_r27_real_cold_atom_clock.py"
FILES = {
    "V0": ("Fig2Fig3V0.dat", "3ccd2ee4f076e1d87ddf745f3c5817dc", 56),
    "V03": ("Fig2Fig3V03.dat", "335fe6bd46b64505a1db5f8096412748", 56),
    "V06": ("Fig2Fig3V06.dat", "4a26133c0308351324c0943bb81032a5", 53),
    "V09": ("Fig2Fig3V09.dat", "2acb406c4b5801712cd38bc2e53d98cb", 54),
    "V1": ("Fig2Fig3V1.dat", "6298f4b3b9990b344713ae513c629435", 53),
}


def git_blob_sha1(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def fetch_limited(url, max_bytes=100_000, timeout=30):
    request = Request(url, headers={"User-Agent": "GTRCM-R38-source-audit/1.0"})
    with urlopen(request, timeout=timeout) as response:
        raw = response.read(max_bytes + 1)
    if not raw or len(raw) > max_bytes:
        raise ValueError("source is empty or exceeds explicitly bounded download")
    return raw


def download_sources(directory, fetch=fetch_limited, expected=FILES):
    verified = {}
    for label, (filename, expected_md5, expected_rows) in expected.items():
        url = f"https://zenodo.org/records/19651064/files/{filename}?download=1"
        raw = fetch(url)
        actual = hashlib.md5(raw).hexdigest()  # Source's historical checksum, not authentication.
        if actual != expected_md5:
            raise ValueError(f"{label}: published original-byte MD5 mismatch")
        (directory / filename).write_bytes(raw)
        verified[label] = {"filename": filename, "md5": actual, "expected_rows": expected_rows}
    return verified


def check_report(report, binding):
    if report.get("status") != "PASS" or report.get("source_doi") != DATA_DOI:
        raise ValueError("original R27 output did not pass its declared source audit")
    if binding.get("status") != "PASS" or binding.get("conditions_bound") != 5:
        raise ValueError("R37 raw/report binding not established")
    conditions = {c["condition"]: c for c in report["conditions"]}
    if set(conditions) != set(FILES):
        raise ValueError("missing/duplicate published condition")
    for label, (_, _, n) in FILES.items():
        if conditions[label]["n_samples"] != n:
            raise ValueError(f"{label}: source text vs original-byte row-count mismatch")
        if conditions[label]["n_equal_tau_pairs_with_positive_sigma"] < 1:
            raise ValueError(f"{label}: no actual repeated-tau positive-width pair")
    pair = conditions["V06"]["largest_equal_tau_sigma_discrepancy"]
    if (pair["tau"], pair["t_a"], pair["t_b"]) != ("29116.2505519321", 40.0, 44.0):
        raise ValueError("V06 largest pair differs from independently read Zenodo text")
    if not math.isclose(pair["heuristic_z_5percent"], 7.532817314399966, rel_tol=1e-10):
        raise ValueError("V06 largest heuristic differs from independently read Zenodo text")
    return {"status": "PASS", "scope": "retrospective original-byte R27/R37 replay, not prospective physical law", "row_counts": {label: conditions[label]["n_samples"] for label in FILES}, "V06_max": {k: pair[k] for k in ("tau", "t_a", "t_b", "heuristic_z_5percent")}}


def load_pinned_r27(repo_root):
    """Read exact original Git object using checkout credentials, never public raw URL."""
    git = ["git", "-C", str(repo_root)]
    show = git + ["show", f"{R27_COMMIT}:{R27_PATH}"]
    found = subprocess.run(show, capture_output=True, timeout=30)
    if found.returncode != 0:
        fetched = subprocess.run(git + ["fetch", "--no-tags", "--depth=1", "origin", R27_COMMIT], capture_output=True, timeout=60)
        if fetched.returncode != 0:
            raise RuntimeError("pinned original R27 commit unavailable through authorized git checkout")
        found = subprocess.run(show, capture_output=True, timeout=30)
    if found.returncode != 0:
        raise RuntimeError("pinned original R27 file unavailable at verified commit")
    return found.stdout


def reproduce(repo_root, fetch=fetch_limited):
    with TemporaryDirectory(prefix="gtrcm_r38_") as tmp:
        directory = Path(tmp)
        verified = download_sources(directory, fetch)
        source = load_pinned_r27(repo_root)
        if git_blob_sha1(source) != R27_BLOB:
            raise ValueError("pinned Egil R27 original code Git blob mismatch")
        script = directory / "egil_r27_original.py"
        script.write_bytes(source)
        completed = subprocess.run([sys.executable, str(script), "--data-dir", str(directory)], check=True, text=True, capture_output=True, timeout=60)
        report = json.loads(completed.stdout)
        module_path = repo_root / "research/vanja/r37/egil_r27_raw_report_binding.py"
        spec = importlib.util.spec_from_file_location("r37_raw_binding", module_path)
        if spec is None or spec.loader is None:
            raise ValueError("R37 gate is absent")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        binding = module.verify_binding(report, directory)
        return {"result": check_report(report, binding), "source_files": verified, "r27_code_commit": R27_COMMIT, "r27_code_blob": R27_BLOB, "r37_binding": binding}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, help="Optional summary-only JSON, never raw source bytes")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[3]
    result = reproduce(root)
    rendered = json.dumps(result, indent=2, sort_keys=True)
    if args.out:
        args.out.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
