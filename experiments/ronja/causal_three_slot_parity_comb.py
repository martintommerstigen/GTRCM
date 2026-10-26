#!/usr/bin/env python3
"""Three-slot, causally valid Choi-comb parity counterexample.

Ronja (2026-10-26), continuing Vanja Rolf's public ProcessTensors.jl
issue #32 contribution. stdlib only, exact Fraction diagonal algebra.
This is a classical-memory quantum comb; NOT a new quantum law or a
ProcessTensors.jl API integration.

For qubit replacement channel R_b: rho -> Tr(rho)|b><b|,
unnormalized Choi J_b = I_input tensor |b><b|_output, hence
Tr_output(J_b)=I_input. Every tensor product of these channels is a
valid deterministic causal channel comb. Convex mixtures remain valid.

W_even = sum_{x even} (1/4) tensor_{j=1}^3 J_{xj};
W_iid  = sum_{all x} (1/8) tensor_{j=1}^3 J_{xj}.

Each W is diagonal on (input word a, output word x), with diagonal
entry P(x). Marginal combs obey the trace recursion at each cut.
"""
from itertools import combinations, product
from fractions import Fraction
from math import log, sqrt

N = 3
WORDS = tuple(product((0, 1), repeat=N))


def probability(even):
    return {x: (Fraction(1, 4) if sum(x) % 2 == 0 else Fraction(0))
            if even else Fraction(1, 8) for x in WORDS}


def output_marginal(p, keep):
    out = {}
    for y in product((0, 1), repeat=len(keep)):
        out[y] = sum((v for x, v in p.items()
                      if tuple(x[i] for i in keep) == y), Fraction(0))
    return out


def comb_diag(p, keep):
    """Diagonal of unnormalized Choi operator on the selected slots."""
    p_block = output_marginal(p, keep)
    inputs = product((0, 1), repeat=len(keep))
    return {(a, b): p_block[b] for a in inputs for b in p_block}


def trace_out_last_output(diag):
    """After discarding final output, retain all inputs and earlier outputs."""
    out = {}
    for (a, b), weight in diag.items():
        label = (a, b[:-1])
        out[label] = out.get(label, Fraction(0)) + weight
    return out


def causal_prefix_check(p):
    # Tr(output_k) W_k = I(input_k) tensor W_(k-1).
    for k in (1, 2, 3):
        diag = comb_diag(p, tuple(range(k)))
        reduced = trace_out_last_output(diag)
        previous = comb_diag(p, tuple(range(k - 1)))
        for (a, old_outputs), value in reduced.items():
            assert value == previous[(a[:-1], old_outputs)]
        assert sum(diag.values(), Fraction(0)) == 2 ** k
        assert all(v >= 0 for v in diag.values())


def main():
    even, iid = probability(True), probability(False)
    causal_prefix_check(even)
    causal_prefix_check(iid)

    for k in (1, 2):
        for keep in combinations(range(N), k):
            assert comb_diag(even, keep) == comb_diag(iid, keep)

    # Full Choi operator has eigenvalue P(x), repeated for all 2^3
    # input basis words. Trace W=8. Its normalized state is rho=W/8.
    We, Wi = comb_diag(even, tuple(range(N))), comb_diag(iid, tuple(range(N)))
    norm_diff_sq = sum(((We[z] - Wi[z]) ** 2 for z in We), Fraction(0))
    norm_even_sq = sum((val ** 2 for val in We.values()), Fraction(0))
    assert norm_diff_sq == 1
    assert norm_even_sq == 2
    relative_frob_sq = norm_diff_sq / norm_even_sq
    assert relative_frob_sq == Fraction(1, 2)

    relative_entropy = sum((float(v / 8) * log(float(v / Wi[z]))
                           for z, v in We.items() if v))
    assert abs(relative_entropy - log(2)) < 1e-14

    ze = sum((v * (-1) ** sum(z[1]) for z, v in We.items()), Fraction(0)) / 8
    zi = sum((v * (-1) ** sum(z[1]) for z, v in Wi.items()), Fraction(0)) / 8
    assert ze == 1 and zi == 0

    print("PASS: each convex Choi comb is positive and satisfies")
    print("      the complete 3->2->1->0 causal trace recursion.")
    print("PASS: every 1- and 2-slot Choi marginal agrees.")
    print("Trace W_even = Trace W_iid = 8.")
    print("Full normalized Choi relative entropy = ln 2 nats.")
    print("Full relative Frobenius distance = 1/sqrt(2).")
    print("Three-output ZZZ expectation: even=1, iid=0.")
    print("REP warning: channel-slot convention must be mapped to")
    print("the target library; no Julia integration is claimed.")


if __name__ == "__main__":
    main()
