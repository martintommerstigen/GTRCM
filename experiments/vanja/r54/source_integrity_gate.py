#!/usr/bin/env python3
"""R54 G1-G5: source-integrity gate for existing physical bootstrap results.

Does NOT test nature or prove new GTRCM physics. Uses pinned original Git commits
and blobs; does not execute historical programs or access private files.
"""
from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys

# label, immutable commit, original repository path, expected Git blob SHA, anchors
SOURCES = [
    ("Roger scalar density NEG",
     "f85ebe3735daa6be4a3590540a166a7d5715b368",
     "experiments/roger/roger_scalar_density_schrodinger_no_go.py",
     "507cf2a7138fd144f6dacece50097d81edbc6730",
     ("density", "current")),
    ("Roger tensor defect spin NEG",
     "f85ebe3735daa6be4a3590540a166a7d5715b368",
     "experiments/roger/roger_tensor_defect_spin_no_go.py",
     "7869acd84044afa2fadb08985a59b1b0ec1e4f08",
     ("spin", "rotation")),
    ("5 October conditional source law",
     "e714a59ea490698143503ed387543517d7a18803",
     "notes/2026-10-05_source_law_from_local_transport.md",
     "4f3a80653ebb0ce8f22427c8f332f254b49c2500",
     ("local balance", "spectral dimension")),
    ("Main negative source/inertia result",
     "e714a59ea490698143503ed387543517d7a18803",
     "NEGATIVE_RESULTS.md",
     "8ea8d5896fa0bde165f78152dc21d83837719281",
     ("translational inertia", "M_trans")),
    ("Knut R10 soft consistency text",
     "db363b76dcc1dcd49f825eb51ac7901e2029a60f",
     "research/knut/2026-11-06_KNUT_R10_NATURFYSIKK_OPERATIV_BOOTSTRAP.md",
     "080e49a2510a5519fb61e99fbde36f61d673e42e",
     ("spin-2", "soft theorem")),
    ("Knut R10 symbolic DEM",
     "db363b76dcc1dcd49f825eb51ac7901e2029a60f",
     "experiments/knut/r10_soft_consistency.py",
     "6f5ed47b62f1bd157f12557c6130d1ce0ea153f4",
     ("nullspace", "NOT a derivation")),
    ("Egil R42 relative generator DEM",
     "6cd356451a3b1c8392f6ab74bda629ea51086e13",
     "experiments/egil/egil_r42_generator_is_relative_contact_rate.py",
     "f9dbd3bf3313b582700565db3eb8ef1a0850e915",
     ("nonlinear_clock_b", "Hermitian")),
    ("Egil R26 quantum rate NEG",
     "6cd356451a3b1c8392f6ab74bda629ea51086e13",
     "research/egil/2026-11-04_EGIL_R26_SELVE_LINEAER_KVANTEFYSIKK_VELGER_IKKE_RATE.md",
     "b4067b4a51ad297863d077fb1ae884e6a1e35fd6",
     ("sin(theta)", "fysisk")),
    ("Andreas G29 dependency gauge original",
     "67addc8bd3678be9d2b32f125b70bf5c78c33bd1",
     "research/gaia/2026-11-04_ANDREAS_G29_CHANNEL_DEPENDENCY_GAUGE.md",
     "1e55c08e3be59301d50dcb7052f49df08650417a",
     ("common-mode", "74 924")),
    ("Andreas G29 exact enumeration code",
     "67addc8bd3678be9d2b32f125b70bf5c78c33bd1",
     "experiments/gaia_self_influence/andreas_2026_11_04/g29_channel_dependency_gauge.py",
     "aee653adb48bbef21d9bd54753cfeaa08fc3ae6c",
     ("quotient_fault_distance", "74924")),
    ("Knut R17 calibrated rate NEG",
     "fa55e2418885d4f6d94e796a6d9d735fa47e87dd",
     "research/knut/2026-11-06_KNUT_R17_RATE_SCALE_NO_GO_OG_FERDIG_FORM.md",
     "5533833ceea86381520a0a13318c3c3b880c2586",
     ("K_gamma", "physical contact")),
    ("R53 historical source correction",
     "bda2a064055fe71fa86951b0525487163d27d338",
     "research/vanja/r53/2026-11-11_R53_C83_C85_KAJA_HEDDA_SELJE_PRIORITY_AND_PHYSICAL_GATE.md",
     "541d5d27a80811efe600798c5f85eae36a9eb7a0",
     ("C87", "11.10")),
    ("Riss R11 reaction/Wilson conditional physics",
     "d3decbd8355a3fd039efaeacc8ce37d13066470d",
     "research/riss/2026-11-06_RISS_R11_FAKTISK_PARTIKKELFYSIKK_GAUGE_OG_VIRKSOM_BEGRENSNING.md",
     "be1a01ceb4dfd0e825a4e3a44422c95ac55b5dd5",
     ("Wilson", "R11")),
    ("Riss R12 anomaly and free B-L direction",
     "6c6cf2fa3a160dd9ba77b8ac20666f9fe089e14a",
     "research/riss/2026-11-06_RISS_R12_KVARKLADNING_FRA_KVANTEKONSISTENS.md",
     "ebde0aabcf06ce4fc4c3abb5a31461239840c3fc",
     ("Majorana", "delta")),
    ("Riss R12 leptonic pre-comparison lock",
     "4f0e9584f7cfcadbfac6fa58edf1b6d4aef65df7",
     "research/riss/2026-11-07_RISS_R12_PRECOMPARISON_LOCK.md",
     "148a48a2bd24b7cfc942895165d418619c138a9b",
     ("Kriterier fastsatt", "kognitivt blind")),
    ("Riss R12 leptonic conditional code",
     "4f0e9584f7cfcadbfac6fa58edf1b6d4aef65df7",
     "experiments/riss/riss_r12_leptonic_ratio_prediction.py",
     "93474c889169b8861da697cd8fb00d72de1dad35",
     ("va_tree_ratio", "NO published experimental")),
    ("Riss R12 post-lock kaon audit",
     "4f0e9584f7cfcadbfac6fa58edf1b6d4aef65df7",
     "research/riss/2026-11-07_RISS_R12_KAON_AFTER_LOCK_AUDIT.md",
     "38d696ceea08d23a6d32a4488fdd039a85484a47",
     ("NA62", "2.488")),
]


def git(*args: str) -> bytes:
    return subprocess.run(["git", *args], check=True, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE).stdout


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") +
                        bytes([0]) + data).hexdigest()


def verify(data: bytes, sha: str, anchors: tuple[str, ...]) -> None:
    assert blob_sha(data) == sha, "source blob changed"
    txt = data.decode("utf-8")
    for anchor in anchors:
        assert anchor in txt, f"source anchor missing: {anchor!r}"


def offline_selftest() -> None:
    assert len(SOURCES) == 17
    assert len({(c, p) for _, c, p, _, _ in SOURCES}) == 17
    payload = b"source provenance must survive" + bytes([10])
    expected = blob_sha(payload)
    verify(payload, expected, ("provenance",))
    for mutated, sha, anchors in [
        (payload + b"changed", expected, ("provenance",)),
        (payload, expected, ("absent marker",)),
        (payload, "0" * 40, ("provenance",)),
    ]:
        try:
            verify(mutated, sha, anchors)
        except AssertionError:
            pass
        else:
            raise AssertionError("negative integrity control unexpectedly passed")
    print("OFFLINE SELFTEST PASS: 17 unique source paths, 3 negative integrity controls")


def verify_originals() -> None:
    git("rev-parse", "--is-inside-work-tree")
    fetched = set()
    for label, commit, path, sha, anchors in SOURCES:
        if commit not in fetched:
            try:
                git("cat-file", "-e", commit + "^{commit}")
            except subprocess.CalledProcessError:
                git("fetch", "--no-tags", "--depth=1", "origin", commit)
            fetched.add(commit)
        data = git("show", commit + ":" + path)
        verify(data, sha, anchors)
        print(f"PASS {label}: {sha}")
    print(f"SOURCE INTEGRITY PASS: {len(SOURCES)}/{len(SOURCES)} immutable originals")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline-selftest", action="store_true")
    args = parser.parse_args()
    try:
        offline_selftest()
        if not args.offline_selftest:
            verify_originals()
    except (AssertionError, subprocess.CalledProcessError, UnicodeError) as exc:
        print(f"FAIL {exc}", file=sys.stderr)
        raise SystemExit(1)
