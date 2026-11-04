#!/usr/bin/env python3
"""Egil R3: discover a discrimination protocol from black-box consequences.

Deliberately limited: an action alphabet, a pair of distinct source
preparations, a reset, an output comparator and the gate laws are supplied by
an experimental environment. This is instrument *protocol* learning, not
physical creation of the source, the sensor or a fundamental law.
"""
from itertools import product
from random import Random
import json


class World:
    def __init__(self, n, seed, cut=None):
        self.n=n
        self._ordered=list(range(n))
        self.labels=['q'+str(i) for i in range(n)]
        self._scrambled=self._ordered.copy()
        Random(seed).shuffle(self._scrambled)
        self._label_to_gate=dict(zip(self.labels,self._scrambled))
        self._cut=cut
        self.calls=0

    def response(self, sequence, source, hidden=0):
        self.calls+=1
        state=(source & 1) | ((hidden & ((1 << (self.n-1))-1)) << 1)
        for label in sequence:
            i=self._label_to_gate[label]
            if i != self._cut:
                state ^= (((state >> i)&1) << (i+1))
        return (state >> self.n)&1

    def pair(self, sequence, hidden=0):
        return (self.response(sequence,0,hidden), self.response(sequence,1,hidden))


def discover(labels, pair_oracle, max_length):
    """Only acts via oracle outputs, no access to world state or hidden gate mapping."""
    attempts=0
    history=[]
    for depth in range(max_length+1):
        for word in product(labels,repeat=depth):
            response=pair_oracle(word)
            attempts+=1
            history.append((word,response))
            if response[0]!=response[1]:
                return word,attempts,history
    return None,attempts,history


def audit():
    rows=[]
    for n in range(2,6):
        world=World(n,seed=2468+n)
        witness,attempts,hist=discover(world.labels,world.pair,max_length=n)
        assert witness is not None and len(witness)==n
        assert all(x==y for _,(x,y) in hist[:-1])
        assert world.calls==2*attempts
        assert world.pair(witness)==(0,1)
        assert world.pair(witness[::-1])==(0,0)
        holdout_count=0
        for hidden in range(1<<(n-1)):
            x0,x1=world.pair(witness,hidden)
            assert x0!=x1
            holdout_count+=1
        for cut in range(n):
            blocked=World(n,seed=2468+n,cut=cut)
            assert blocked.pair(witness)==(0,0)
        assert world.response(witness,0)==world.response(witness,0)
        rows.append(dict(n=n,attempts=attempts,first_witness=list(witness),
                         hidden_holdouts=holdout_count,negative_cuts=n))
    return {'status':'PASS', 'results':rows,
            'learner_input':'action labels and two outputs per attempted word',
            'learner_did_not_get':'gate order, hidden state or causal graph',
            'unsupported':'ontology-to-micro-law, generated sensor material, physical cost, quantum/Born, gravity'}


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
