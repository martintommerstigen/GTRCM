#!/usr/bin/env python3
"""GTRCM / Eik source-return: three-sensor cyclic/common-mode identifiability.
Isolated mathematical counterexample, not a physical sensor validation.
Author: ⌁ Kilde-retur (2026-11-08), separate from Eik/Riss/Varde/Søm/Spire.
"""
import hashlib
import itertools
import json
from pathlib import Path

OUT = Path(__file__).with_name("2026-11-08_R27_THREE_SENSOR_IDENTIFIABILITY_RESULT.json")

def matrix_product(mask, bit):
    """M*(bit,bit,bit) over GF(2), with 3x3 M encoded in nine bits."""
    return tuple((sum((mask >> (3*i+j)) & 1 for j in range(3)) * bit) % 2
                 for i in range(3))

def sensor_reading(mask, source, flips):
    v = matrix_product(mask, source)
    return tuple(v[i] ^ ((flips >> i) & 1) for i in range(3))

def worlds(a, d, external, mask, flips):
    """P: motor affects plant; X: motor affects common pickup, not plant.
    X_mimic: pickup also tracks the external intervention (unrestricted leakage).
    """
    command_at_driver = a & d
    physical_effect_p = command_at_driver ^ external
    physical_effect_x = external
    source_p = physical_effect_p
    source_x = command_at_driver
    source_mimic = command_at_driver ^ external
    return (sensor_reading(mask, source_p, flips),
            sensor_reading(mask, source_x, flips),
            sensor_reading(mask, source_mimic, flips),
            physical_effect_p, physical_effect_x)

def main():
    counts = {
        "baseline_conditions": 0,
        "baseline_observationally_equal": 0,
        "baseline_different_plant_effect": 0,
        "external_conditions": 0,
        "external_distinguishes_pickup": 0,
        "external_fails_to_distinguish_pickup": 0,
        "external_fails_to_distinguish_mimic": 0,
        "matrices_total": 512,
        "matrices_annihilating_common_mode": 0,
        "identity_matrix_external_distinguishes": 0,
    }
    identity = sum(1 << (3*i+i) for i in range(3))
    for mask in range(512):
        annihilates = matrix_product(mask, 1) == (0, 0, 0)
        counts["matrices_annihilating_common_mode"] += annihilates
        for flips, a, d in itertools.product(range(8), (0, 1), (0, 1)):
            p, x, mimic, ep, ex = worlds(a, d, 0, mask, flips)
            counts["baseline_conditions"] += 1
            counts["baseline_observationally_equal"] += (p == x == mimic)
            counts["baseline_different_plant_effect"] += (ep != ex)
            p, x, mimic, ep, ex = worlds(a, d, 1, mask, flips)
            counts["external_conditions"] += 1
            counts["external_distinguishes_pickup"] += (p != x)
            counts["external_fails_to_distinguish_pickup"] += (p == x)
            counts["external_fails_to_distinguish_mimic"] += (p == mimic)
            if mask == identity:
                counts["identity_matrix_external_distinguishes"] += (p != x)
    assert counts == {
        "baseline_conditions": 16384,
        "baseline_observationally_equal": 16384,
        "baseline_different_plant_effect": 4096,
        "external_conditions": 16384,
        "external_distinguishes_pickup": 14336,
        "external_fails_to_distinguish_pickup": 2048,
        "external_fails_to_distinguish_mimic": 16384,
        "matrices_total": 512,
        "matrices_annihilating_common_mode": 64,
        "identity_matrix_external_distinguishes": 32,
    }, counts
    result = {
        "date": "2026-11-08",
        "author": "⌁ Kilde-retur",
        "classification": "REP/DER/DEM/NEG; no physical measurements",
        "question": "Can 3 cross-coupled sensors establish an independent effect witness without a final oracle?",
        "model": "3 binary sensors; all 512 GF(2) 3x3 coupling matrices; 8 flip interventions; 4 (a,d) pairs; external plant perturbation l=0/1.",
        "null_model": "Motor has no plant effect, all sensors read a common command pickup.",
        "positive_model": "Motor affects plant, all sensors read plant effect.",
        "mimic_model": "Motor has no plant effect, but common pickup also follows external perturbation.",
        "counts": counts,
        "interpretation": "Under all allowed command, disconnect and sensor-network interventions, P and X are observationally equivalent. External plant perturbation separates P from X only when sensor network transmits common mode; unrestricted common-mode mimicry restores equivalence. Identification is relative to an explicit exclusion restriction, not established by sensor count.",
        "next_question": "Which independently auditable physical intervention and witness-path exclusions can RustWorld implement without a privileged oracle?",
    }
    OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
