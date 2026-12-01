#!/usr/bin/env python3
"""Exact rational, standard-library audit of an embedded event-clock/loss gauge.

Status: REP/DER/DEM/NEG; not a derivation of fundamental physics.
All numbers are exact Fraction objects. No randomness or external time series.
"""
from fractions import Fraction as F
from itertools import product

N = 4
STATES = tuple((x, m) for x in (0, 1) for m in (0, 1))
LOOKUP = {s: i for i, s in enumerate(STATES)}

def zero():
    return [[F(0) for _ in range(N)] for _ in range(N)]

def eye():
    return [[F(int(i == j)) for j in range(N)] for i in range(N)]

def diag(vals):
    return [[F(vals[i]) if i == j else F(0) for j in range(N)] for i in range(N)]

def matmul(A, B):
    return [[sum((A[i][k] * B[k][j] for k in range(N)), F(0))
             for j in range(N)] for i in range(N)]

def matvec(A, v):
    return [sum((A[i][j] * v[j] for j in range(N)), F(0)) for i in range(N)]

def inv(A):
    aug = [row[:] + idrow[:] for row, idrow in zip(A, eye())]
    for k in range(N):
        pivot = next(i for i in range(k, N) if aug[i][k] != 0)
        aug[k], aug[pivot] = aug[pivot], aug[k]
        p = aug[k][k]
        aug[k] = [v / p for v in aug[k]]
        for i in range(N):
            if i == k:
                continue
            q = aug[i][k]
            aug[i] = [a - q * b for a, b in zip(aug[i], aug[k])]
    return [row[N:] for row in aug]

def perm(fn):
    R = zero()
    for i, (x, m) in enumerate(STATES):
        R[i][LOOKUP[fn(x, m)]] = F(1)
    return R

# Physical representation: source flips x, two distinguishable clock contacts
# update m and (x,m), and genuine loss terminates the local continuation.
source = [F(1 + 2*m + x) for x, m in STATES]
clock_a = [F(1 + 2*x + m) for x, m in STATES]
clock_b = [F(2 + x + 2*m) for x, m in STATES]
loss = [F(1 + x + 2*m) for x, m in STATES]
scale = [F(3 + 2*x + 4*m, 2) for x, m in STATES]
Q = zero()
for i, (x, m) in enumerate(STATES):
    Q[i][LOOKUP[1-x, m]] = source[i]
    Q[i][i] = -source[i]
RA = perm(lambda x, m: (x, 1-m))
RB = perm(lambda x, m: (1-x, 1-m))

def row_scaled_matrix(A, c):
    return [[c[i] * A[i][j] for j in range(N)] for i in range(N)]

def marked_kernel(Q, la, lb, killed):
    # Integrate over any number of unreported source events before next clock
    # or death. The integration parameter is only a selected CTMC REP.
    M = [[-Q[i][j] + (la[i] + lb[i] + killed[i] if i == j else 0)
          for j in range(N)] for i in range(N)]
    Mi = inv(M)
    return (matmul(Mi, matmul(diag(la), RA)),
            matmul(Mi, matmul(diag(lb), RB)),
            matvec(Mi, killed))

H = marked_kernel(Q, clock_a, clock_b, loss)
Hs = marked_kernel(row_scaled_matrix(Q, scale),
                   [scale[i]*clock_a[i] for i in range(N)],
                   [scale[i]*clock_b[i] for i in range(N)],
                   [scale[i]*loss[i] for i in range(N)])
assert H == Hs, 'row-scaled laws should share clock/death kernel'
for i in range(N):
    assert sum(H[0][i]) + sum(H[1][i]) + H[2][i] == 1

# Exact equality of ALL finite clock-labelled words follows by multiplication;
# verify 2^0+...+2^5=63 words at each of four initial physical states.
verified_words = 0
for length in range(6):
    for word in product((0, 1), repeat=length):
        P = eye()
        Pscaled = eye()
        for e in word:
            P = matmul(P, H[e])
            Pscaled = matmul(Pscaled, Hs[e])
        assert P == Pscaled
        assert matvec(P, H[2]) == matvec(Pscaled, Hs[2])
        verified_words += 1
assert verified_words == 63

# The stronger FULL-event observer directly sees each local event class,
# its destination and death; normalizing hazards cancels one scale per state.
for i in range(N):
    hazards = (source[i], clock_a[i], clock_b[i], loss[i])
    total = sum(hazards, F(0))
    hazards_prime = tuple(scale[i] * h for h in hazards)
    total_prime = sum(hazards_prime, F(0))
    assert tuple(h/total for h in hazards) == tuple(h/total_prime for h in hazards_prime)
    assert total_prime == scale[i]*total
    assert scale[i] != 1

# A local third reference clock with fixed positive hazard beta=1 that does
# NOT share the scaling gives a physically recordable competing outcome.
# All four alternatives are actual local-event channels in the selected REP.
beta = F(1)
initial = LOOKUP[(0,0)]
Htotal = source[initial] + clock_a[initial] + clock_b[initial] + loss[initial]
p_ref = beta/(beta+Htotal)
p_ref_scaled = beta/(beta+scale[initial]*Htotal)
assert Htotal == 5
assert scale[initial] == F(3,2)
assert p_ref == F(1,6)
assert p_ref_scaled == F(2,17)
assert p_ref != p_ref_scaled
# If beta also shared the same physical scaling, the gauge remains.
assert scale[initial]*beta/(scale[initial]*(beta+Htotal)) == p_ref

# Negative control: scaling only source hazards (not clocks and death)
# cannot preserve full marked outcome probabilities at the initial state.
source_scaled_only = scale[initial]*source[initial]
total_partial = source_scaled_only + clock_a[initial] + clock_b[initial] + loss[initial]
assert clock_a[initial]/total_partial != clock_a[initial]/Htotal

print('PASS: four fully coupled physical-register states')
print('PASS: all 4x4 exact rational first-clock A/B kernels and death vectors')
print('PASS: 63 finite clock words and terminal loss from 4 initial states')
print('PASS: four full-event menus each have a free positive row-rate scale')
print('PASS: independent third clock breaks gauge: 1/6 vs 2/17')
print('PASS: co-scaled third clock does not break gauge')
print('PASS: source-only scaling fails negative control')
print('statewise scales:', ', '.join(map(str, scale)))
print('initial physical event hazards:', tuple(map(str,(source[initial],clock_a[initial],clock_b[initial],loss[initial]))))