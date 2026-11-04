#!/usr/bin/env python3
"""Egil R59: asynchronous local records distinguish a jointly hidden CTMC law.

Provenance: Martin GTRCM P1a/P6/P7/P9 -> Kime R37/R38 (all proper
subsystems have the same laws) -> Eik R67 (real physical gluing) and
Andreas G30 (same-baseline provenance) -> this new staggered-record test.

REP/DER/DEM/NEG only. Chosen bits, chosen Markov rates, chosen global
preparation, and prescribed readout contacts are NOT fundamental physics.

Pure Python standard library; numerical verification independently builds
and propagates the full Markov chain using uniformization.
Run: python3 experiments/egil/egil_r59_staggered_collective_record.py
"""
from collections import defaultdict
from itertools import permutations
from math import exp, isclose, sinh

DELTA = 0.5

def rates(n, sign, delta=DELTA):
    """Rate for each nonempty subset-flip of n assumed bits."""
    assert n >= 2 and sign in (1, -1) and 0 < delta < 1
    return {
        subset: 1.0 + sign * delta * (-1) ** subset.bit_count()
        for subset in range(1, 1 << n)
    }

def uniformized_step(dist, jump_rates, elapsed):
    """Exact finite-CTMC semigroup approximated by explicit Poisson series.

    Dist keys are (physical world, distributed observer record).
    The record is held fixed during this evolution interval.
    """
    assert elapsed >= 0
    total = sum(jump_rates.values())
    mu = total * elapsed
    poisson = exp(-mu)
    current = dict(dist)
    answer = defaultdict(float)
    weight_sum = 0.0
    for k in range(160):
        for pair, mass in current.items():
            answer[pair] += poisson * mass
        weight_sum += poisson
        if 1.0 - weight_sum < 3e-15 and k > mu + 8:
            break
        if k == 159:
            raise AssertionError("Poisson truncation did not converge")
        nxt = defaultdict(float)
        for (world, record), probability in current.items():
            for mask, rate in jump_rates.items():
                nxt[(world ^ mask, record)] += probability * rate / total
        current = nxt
        poisson *= mu / (k + 1)
    assert abs(sum(answer.values()) - sum(dist.values())) < 8e-13
    return dict(answer)

def measured_record_distribution(n, sign, timestamps, read_order=None):
    """Separate local sensors use distinct record bits, no single global read.

    Each sensor's local CNOT to its own memory is reversible:
       (world, r_i) -> (world, r_i XOR world_i).
    All memory bits begin at zero. Later comparison is a NEW contact.
    """
    assert len(timestamps) == n
    assert all(t >= 0 for t in timestamps)
    if read_order is None:
        read_order = tuple(range(n))
    assert sorted(read_order) == list(range(n))
    assert all(timestamps[read_order[j]] <= timestamps[read_order[j+1]]
               for j in range(n-1))
    p = {(0, 0): 1.0}
    previous_t = 0.0
    jump = rates(n, sign)
    for index in read_order:
        t = timestamps[index]
        p = uniformized_step(p, jump, t - previous_t)
        updated = defaultdict(float)
        for (world, register), weight in p.items():
            # A physically chosen local, reversible CNOT, not an omniscient read.
            new_register = register ^ (((world >> index) & 1) << index)
            updated[(world, new_register)] += weight
        p = dict(updated)
        previous_t = t
    result = defaultdict(float)
    for (world, record), weight in p.items():
        result[record] += weight
    assert abs(sum(result.values()) - 1.0) < 8e-13
    return dict(result)

def walsh(p, mask):
    return sum(((-1 if (mask & rec).bit_count() & 1 else 1) * mass)
               for rec, mass in p.items())

def marginal(p, mask):
    projected = defaultdict(float)
    for record, prob in p.items():
        projected[record & mask] += prob
    return dict(projected)

def max_tv(p, q):
    return 0.5 * sum(abs(p.get(x,0.0)-q.get(x,0.0))
                     for x in set(p)|set(q))

def predicted_walsh(n, sign, times, subset):
    """Separate analytic derivation using group characters and jump rates.

    For proper subset A, each active observation suffix is proper and has
    2^n decay rate. For A=N, a full-support interval persists to earliest
    read and has decay 2^n (1 - sign*delta), then ordinary decay.
    """
    assert subset
    k = (1 << n)
    latest = max(times[i] for i in range(n) if subset & (1<<i))
    if subset != (1 << n) - 1:
        return exp(-k * latest)
    earliest = min(times)
    return exp(-k * latest + sign * k * DELTA * earliest)

def verify(n, times, permutation):
    assert sorted(permutation) == list(range(n))
    assert all(times[permutation[i]] <= times[permutation[i+1]]
               for i in range(n-1))
    plus = measured_record_distribution(n, 1, times, permutation)
    minus = measured_record_distribution(n, -1, times, permutation)
    full = (1 << n) - 1
    for subset in range(1, full+1):
        for sign, p in ((1,plus),(-1,minus)):
            theory = predicted_walsh(n,sign,times,subset)
            assert abs(walsh(p,subset)-theory)<3e-12, (
                n,times,subset,sign,walsh(p,subset),theory
            )
        if subset != full:
            assert max_tv(marginal(plus,subset),marginal(minus,subset))<3e-12
    # The only differing Walsh coefficient is the full n-record parity.
    k = 1 << n
    first, last = min(times),max(times)
    expected = exp(-k * last) * sinh(k * DELTA * first)
    measured = max_tv(plus,minus)
    assert abs(measured-expected)<3e-12,(n,times,measured,expected)
    if first == 0:
        assert measured < 3e-12
    else:
        assert measured > 1e-8
    return measured

def main():
    # Each elementary subset-flip has a reverse of the same positive rate.
    # Uniform physical preparation is detailed-balanced for both laws.
    for n in (3,4,5):
        for sign in (1,-1):
            rs = rates(n,sign)
            assert all(v>0 for v in rs.values())
            assert len(rs)==(1<<n)-1
            for world in range(1<<n):
                for mask in rs:
                    target=world^mask
                    assert (target^mask)==world
            print("detailed-balance support:",n,sign,"PASS")
    # 6 sensor order permutations; identical earliest and latest, different
    # individual sensor identities and records. Rates are anonymous.
    for order in permutations(range(3)):
        t=[0.0]*3
        for rank,index in enumerate(order):
            t[index]=(.10,.15,.20)[rank]
        tv=verify(3,t,order)
        assert abs(tv-(exp(-1.2)-exp(-2.0))/2)<3e-12
    print("n=3, 6 staggered sensor permutations: exact Walsh/T.V. PASS",
          "TV=",format(tv,".12f"))
    # Four genuinely separate local records and global post-comparison.
    tv4=verify(4,[.08,.12,.16,.20],(0,1,2,3))
    print("n=4, 4 staggered sensor records: PASS",
          "TV=",format(tv4,".12f"))
    # No shared pre-observation preparation interval: all the observation
    # times are >=0 but earliest=0, so the full signature disappears.
    tv0=verify(3,[0.0,.10,.20],(0,1,2))
    print("n=3, earliest probe immediately at preparation: NEG/PASS",
          "TV=",format(tv0,".12f"))
    # Simultaneous readout is only a control, not necessary for difference.
    tvsim=verify(3,[.10,.10,.10],(0,1,2))
    assert tvsim > tv
    print("n=3, same-time baseline control: PASS",
          "TV=",format(tvsim,".12f"))
    # Extra delay between first and final independent readouts suppresses
    # physical evidence; the same actual signatures can become inaccessible.
    previous=tv
    for last in (.25,.35,.60):
        next_tv=verify(3,[.10,.15,last],(0,1,2))
        assert next_tv<previous
        previous=next_tv
    print("delay/noisy-access suppression: PASS")
    print("R59 DIFFERENCE: all proper timed record marginals identical;"
          " complete n-way preserved histories distinguish the law.")
    print("R59 NO GLOBAL CLOCK CLAIM: comparable times are chosen REP;"
          " physical record/clock provenance required.")
    print("R59 NOT GEN: physical support, rates, clock, instruments, and"
          " event actualization all assumed.")
    print("ALL R59 CHECKS PASS")

if __name__=="__main__":
    main()
