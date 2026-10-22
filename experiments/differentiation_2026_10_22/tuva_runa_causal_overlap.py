#!/usr/bin/env python3
"""Tuva Rolf / GTRCM: simultaneous activity is not causal exchange.

REP/DER/DEM/NEG, not fundamental physics or proof of live cross-chat contact.
Python standard library; deterministic, exact rational arithmetic.
"""
from fractions import Fraction as F
from itertools import product


def r_publish(state, amount):
    # (shared-artifact value, Tuva result); Runa only changes shared artifact.
    artifact, tuva = state
    return artifact + amount, tuva


def t_read(state, response):
    artifact, tuva = state
    return artifact, tuva + response * artifact


def one_way_tests():
    n = 0
    for artifact, tuva, amount, response in product(range(-3,4), repeat=4):
        state = F(artifact), F(tuva)
        a, b = F(amount), F(response)
        after_r_then_t = t_read(r_publish(state, a), b)
        after_t_then_r = r_publish(t_read(state, b), a)
        assert after_r_then_t[0] == after_t_then_r[0]
        assert after_r_then_t[1] - after_t_then_r[1] == a*b
        # R's part of the result does not depend on Tuva's action.
        assert after_r_then_t[0] == state[0] + a
        n += 1
    # Even though effects depend on event order, direction can be one-way.
    assert t_read(r_publish((F(0),F(0)),F(2)),F(3)) == (F(2),F(6))
    assert r_publish(t_read((F(0),F(0)),F(3)),F(2)) == (F(2),F(0))
    return n


def r_respond(state, a):
    r,t=state
    return (r+a*t, t)


def t_respond(state, b):
    r,t=state
    return (r,t+b*r)


def two_way_tests():
    n=0
    for rr, tt, aa, bb in product(range(-3,4),repeat=4):
        r,t,a,b=F(rr),F(tt),F(aa),F(bb)
        after_r_then_t=t_respond(r_respond((r,t),a),b)
        after_t_then_r=r_respond(t_respond((r,t),b),a)
        difference=(after_r_then_t[0]-after_t_then_r[0],
                    after_r_then_t[1]-after_t_then_r[1])
        assert difference==(-a*b*r, a*b*t)
        n+=1
    assert t_respond(r_respond((F(0),F(0)),F(2)),F(3)) == (F(0),F(0))
    assert r_respond(t_respond((F(0),F(0)),F(3)),F(2)) == (F(0),F(0))
    return n


def gated_access(a,b,access_probability):
    # D=1 if R's latest contribution is actually visible before T's read.
    # A shared workspace name does not set D=1.
    q=F(access_probability)
    effect=F(a)*F(b)
    mean=q*effect
    variance=q*(1-q)*effect*effect
    return mean,variance


def observational_equivalence():
    # Shared-cause model: C fair +/-1; R=C, T=C; no R->T arrow.
    observed_shared={(F(-1),F(-1)):F(1,2),(F(1),F(1)):F(1,2)}
    # Direct-copy model: R=C, T=R; SAME joint distribution.
    observed_copy=observed_shared.copy()
    assert observed_shared==observed_copy
    # Under intervention do(R=+1), T unchanged in common-cause model,
    # while the direct-copy model sets T=+1.
    t_after_do_shared={F(-1):F(1,2),F(1):F(1,2)}
    t_after_do_copy={F(-1):F(0),F(1):F(1)}
    assert t_after_do_shared!=t_after_do_copy
    # Observational mean E[RT] is identical and maximal in both.
    assert sum(r*t*p for (r,t),p in observed_shared.items())==1
    return observed_shared, t_after_do_shared, t_after_do_copy


def cause_event_graph():
    # Event DAG can be acyclic even when process-type coupling is bidirectional.
    events=['R_write_0','T_read_1','T_write_1','R_read_2',
            'R_write_2','T_read_3']
    edges=list(zip(events[:-1],events[1:]))
    # Exactly one topological ordering in this toy, no event cycle.
    assert len(set(events))==len(events)
    assert len(edges)==5
    return edges


def main():
    n1=one_way_tests()
    n2=two_way_tests()
    q=F(1,4)
    mean,var=gated_access(F(2),F(3),q)
    assert (mean,var)==(F(3,2),F(27,4))
    obs,do_shared,do_copy=observational_equivalence()
    graph=cause_event_graph()
    print('One-way noncommuting test states:',n1,'PASS')
    print('Two-way state-dependent commutators:',n2,'PASS')
    print('With a=2,b=3 and actual read probability=1/4:',
          'E[effect]=',float(mean),'Var=',float(var))
    print('Observationally identical pairs:',obs)
    print('T|do(R=+1), shared cause:',do_shared,'direct copy:',do_copy)
    print('Round-trip causal event chain is acyclic:',graph)
    print('PASS')


if __name__=='__main__':
    main()
