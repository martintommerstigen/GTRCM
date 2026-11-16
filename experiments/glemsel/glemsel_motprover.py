#!/usr/bin/env python3
"""Exact finite countertests on forgetting / available memory, 2026-11-16.
No world-model is claimed generated from GTRCM. Python standard library only.
"""
from fractions import Fraction
from itertools import product

HISTORIES = tuple(product((0,1), repeat=2))
ENCODERS = tuple(product((0,1), repeat=4))

def bit_a(h): return h[0]
def bit_b(h): return h[1]
def parity(h): return h[0]^h[1]

def best_accuracy(encoder, query):
    # Decode after a query; let decoder choose MAP prediction under uniform histories.
    correct = 0
    for memory in (0,1):
        vals = [query(h) for i,h in enumerate(HISTORIES) if encoder[i] == memory]
        if vals:
            correct += max(vals.count(0), vals.count(1))
    return Fraction(correct, len(HISTORIES))

def brute_decoder_accuracy(encoder, query):
    return max(
        Fraction(sum(decoder[encoder[i]] == query(h)
                     for i,h in enumerate(HISTORIES)),len(HISTORIES))
        for decoder in product((0,1),repeat=2)
    )

def task_distribution_accuracy(encoder, tasks):
    return sum((best_accuracy(encoder,q)*weight for q,weight in tasks),Fraction(0))

if __name__ == '__main__':
    query_a, query_b, query_p = bit_a, bit_b, parity
    env_ab = [(query_a, Fraction(1,2)), (query_b, Fraction(1,2))]
    env_ap = [(query_a, Fraction(1,2)), (query_p, Fraction(1,2))]
    # Distinct future interrogations with identical pre-compression observations.
    top_ab = max(task_distribution_accuracy(c,env_ab) for c in ENCODERS)
    top_ap = max(task_distribution_accuracy(c,env_ap) for c in ENCODERS)
    copy_a=tuple(h[0] for h in HISTORIES)
    copy_b=tuple(h[1] for h in HISTORIES)
    copy_p=tuple(h[0]^h[1] for h in HISTORIES)
    enc_or=tuple(h[0] | h[1] for h in HISTORIES)
    for e in (copy_a,copy_b,copy_p,enc_or):
        print('encoder', ''.join(map(str,e)),
              'a',best_accuracy(e,query_a),
              'b',best_accuracy(e,query_b),
              'parity',best_accuracy(e,query_p),
              'AB',task_distribution_accuracy(e,env_ab),
              'AP',task_distribution_accuracy(e,env_ap))
    print('max exact AB',top_ab,'AP',top_ap,'encoders',len(ENCODERS))
    assert top_ab == Fraction(3,4)
    assert top_ap == Fraction(3,4)
    assert best_accuracy(copy_a,query_a)==1
    assert best_accuracy(copy_a,query_b)==Fraction(1,2)
    assert best_accuracy(copy_a,query_p)==Fraction(1,2)
    assert best_accuracy(copy_p,query_p)==1
    assert best_accuracy(copy_p,query_a)==Fraction(1,2)
    assert best_accuracy(enc_or,query_a)==Fraction(3,4)
    assert best_accuracy(enc_or,query_b)==Fraction(3,4)
    assert best_accuracy(enc_or,query_p)==Fraction(3,4)
    # For history (0,0) and (1,0), retained second bit and all future constant
    # observations are identical until an independent probe of first bit exists.
    h0,h1=(0,0),(1,0)
    retained=lambda h:h[1]
    future=lambda h: (0,0,0,0,0)  # intentionally identical sensor outputs
    assert retained(h0)==retained(h1)
    assert future(h0)==future(h1)
    assert bit_a(h0)!=bit_a(h1)
    # If a fresh query can physically read bit a from a surviving source:
    probe=lambda h: h[0]
    assert probe(h0)!=probe(h1)
    print('alias after forgetting: identical retained + future sensor transcript:',
          (retained(h0),future(h0)) == (retained(h1),future(h1)))
    print('independent source probe distinguishes:',probe(h0),probe(h1))
    # Independent exact enumeration of all four 1-bit decoders per query,
    # for every possible 1-bit encoder, cross-checks the MAP shortcut.
    for e in ENCODERS:
        for q in (query_a, query_b, query_p):
            assert brute_decoder_accuracy(e,q)==best_accuracy(e,q)
    print('independent decoder checks', len(ENCODERS)*3, 'PASS')
    # Query-blind retention for three different balanced probes.
    env_three=[(query_a,Fraction(1,3)),(query_b,Fraction(1,3)),(query_p,Fraction(1,3))]
    best_three=max(task_distribution_accuracy(c,env_three) for c in ENCODERS)
    assert best_three==Fraction(3,4)
    assert task_distribution_accuracy(enc_or,env_three)==Fraction(3,4)
    print('three-probe max',best_three,'OR score',task_distribution_accuracy(enc_or,env_three))
    # A sentinel that randomly contacts one of eight suppressed sources per trial
    # does not know the importance of any source. It *assumes* a physical probe.
    # Persistent change, independent trials:
    m,t=8,8
    hit=1-Fraction(m-1,m)**t
    assert hit==Fraction(1)-Fraction(7,8)**8
    print('persistent one-of-eight source discovered in eight probes',float(hit), 'exact',hit)
    print('transient one-round change hit fraction',Fraction(1,m))
    print('ALL EXACT CHECKS PASSED')
