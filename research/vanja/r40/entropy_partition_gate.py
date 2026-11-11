#!/usr/bin/env python3
"""R40: a synthetic estimator-level negative control, NOT cold-atom raw data.

The two snapshots have identical physical input bytes for both analysis
pipelines. Bright-sector N/centroid/width always use the native bright pixels.
Only the predeclared whole-cloud Shannon macropixel partition changes.

For one monotone, linearly interpolated segment, the publisher's Eq. (3)
reduces (with k_B=entropic_unit=1) to sign(delta_phi)*delta_S.
No claim is made about the author's actual numerical integration scheme.
"""
import json
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Snapshot:
    bright: tuple[int, ...]
    dark: tuple[int, ...]

    @property
    def full(self):
        return self.bright + self.dark


BEFORE = Snapshot((1, 1, 1, 1), (1, 1, 1, 1))
AFTER = Snapshot((2, 0, 2, 0), (1, 1, 1, 1))


def shannon(counts):
    if not counts or any(not isinstance(n, int) or n < 0 for n in counts):
        raise ValueError("counts must be a nonempty sequence of nonnegative integers")
    total = sum(counts)
    if total <= 0:
        raise ValueError("nonzero total required")
    return -sum((n / total) * math.log(n / total) for n in counts if n)


def adjacent_pairs(counts):
    if len(counts) % 2:
        raise ValueError("even number of pixels required")
    return tuple(counts[i] + counts[i + 1] for i in range(0, len(counts), 2))


def bright_statistics(snapshot):
    n = sum(snapshot.bright)
    if n <= 0:
        raise ValueError("positive bright N required")
    mean = sum(i * x for i, x in enumerate(snapshot.bright)) / n
    var = sum(x * (i - mean) ** 2 for i, x in enumerate(snapshot.bright)) / n
    return n, mean, math.sqrt(var)


def one_segment_clock(before, after, whole_cloud_partition):
    n0, phi0, width0 = bright_statistics(before)
    n1, phi1, width1 = bright_statistics(after)
    if phi0 == phi1:
        raise ValueError("monotone phi segment required")
    s0 = shannon(whole_cloud_partition(before.full))
    s1 = shannon(whole_cloud_partition(after.full))
    # S=N_bright*s. Entropy uses whole cloud; N uses bright crop.
    delta_s = n1 * s1 - n0 * s0
    delta_tau = math.copysign(1.0, phi1 - phi0) * delta_s
    return {"n_before": n0, "n_after": n1, "phi_before": phi0,
            "phi_after": phi1, "width_before": width0,
            "width_after": width1, "entropy_before": s0,
            "entropy_after": s1, "delta_S": delta_s,
            "delta_tau": delta_tau}


def run():
    fine = one_segment_clock(BEFORE, AFTER, tuple)
    coarse = one_segment_clock(BEFORE, AFTER, adjacent_pairs)
    return {"status": "PASS", "evidence_class": "synthetic estimator counterexample",
            "source_images": "two chosen 8-pixel toy arrays; not Barontini shots",
            "assumptions": "fixed native bright crop, N=4, whole-cloud Shannon, two fixed macropixel partitions, one monotone linear phi/S segment, k_B=entropic_unit=1",
            "fine": fine, "coarse": coarse,
            "interpretation": "same input image counts and bright statistics; distinct computed tau under predeclared Shannon partitions; not a GTRCM natural-law prediction"}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
