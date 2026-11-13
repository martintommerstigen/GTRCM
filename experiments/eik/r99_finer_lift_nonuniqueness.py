#!/usr/bin/env python3
"""Eik R103 — R99 is not a unique full law once one finer distinction is allowed.

Coarse event-first law
----------------------
R99 conditionally selected the four-cycle on q=(c,o):
    00 -> 10 -> 11 -> 01 -> 00.

Add one present hidden/finer binary distinction h.

Consider the COMPLETE family of deterministic lifts with no change to the
coarse law:
    q' = F(q)
    h' = h XOR f(q)
where f:{four coarse states}->{0,1}.

There are exactly 2^4=16 such fiber-bijective lifts. Every one is reversible
and projects EXACTLY to R99 at every step.

Extend time reversal without privileging h:
    R(c,o,h) = (c,1-o,h).

Exact exhaustive result:
- 16 reversible lifts total;
- 8 satisfy R U R = U^{-1};
- among those 8:
    * 4 have even XOR of f around the coarse cycle -> two disjoint 4-cycles;
    * 4 have odd XOR -> one full 8-cycle.
All eight have IDENTICAL coarse R99 dynamics forever.

Thus R99's uniqueness is uniqueness of a chosen two-distinction regime, not a
unique finer/full law.

Status: exhaustive finite DER / DEM / NEG against fundamental overclaim.
"""

from __future__ import annotations

from itertools import product
import json

COARSE=((0,0),(0,1),(1,0),(1,1))
FULL=tuple(product((0,1),repeat=3))

F={
    (0,0):(1,0),
    (1,0):(1,1),
    (1,1):(0,1),
    (0,1):(0,0),
}
FINV={v:k for k,v in F.items()}


def R(s):
    c,o,h=s
    return (c,1-o,h)


def lift(f,s):
    c,o,h=s
    q=(c,o)
    qp=F[q]
    return (qp[0],qp[1],h^f[q])


def lift_inv(f,s):
    c,o,h=s
    q=(c,o)
    pre=FINV[q]
    return (pre[0],pre[1],h^f[pre])


def project(s):
    return s[:2]


def cycle_lengths(f):
    seen=set()
    lens=[]
    for s in FULL:
        if s in seen:
            continue
        x=s
        n=0
        while x not in seen:
            seen.add(x)
            n+=1
            x=lift(f,x)
        lens.append(n)
    return tuple(sorted(lens))


def verify():
    lifts=[]
    tr_lifts=[]

    for values in product((0,1),repeat=4):
        f=dict(zip(COARSE,values))

        # Full bijection / exact inverse.
        images={lift(f,s) for s in FULL}
        assert images==set(FULL)
        assert all(lift_inv(f,lift(f,s))==s for s in FULL)
        assert all(lift(f,lift_inv(f,s))==s for s in FULL)

        # Projection commutes with coarse law at EVERY step.
        assert all(project(lift(f,s))==F[project(s)] for s in FULL)

        info={
            "f_values":{
                "".join(map(str,q)):f[q] for q in COARSE
            },
            "cycle_lengths":list(cycle_lengths(f)),
            "xor_around_coarse_cycle":sum(values)%2,
        }
        lifts.append(info)

        tr=all(
            R(lift(f,R(s)))==lift_inv(f,s)
            for s in FULL
        )
        if tr:
            tr_lifts.append(info)

    assert len(lifts)==16
    assert len(tr_lifts)==8

    even=[x for x in tr_lifts if x["xor_around_coarse_cycle"]==0]
    odd=[x for x in tr_lifts if x["xor_around_coarse_cycle"]==1]
    assert len(even)==4
    assert len(odd)==4
    assert all(x["cycle_lengths"]==[4,4] for x in even)
    assert all(x["cycle_lengths"]==[8] for x in odd)

    # Every time-reversal-compatible lift gives the same coarse transcript
    # from the same coarse initial state, for arbitrary audited depth.
    for start_q in COARSE:
        expected=[]
        q=start_q
        for _ in range(32):
            expected.append(q)
            q=F[q]

        for info in tr_lifts:
            vals=tuple(info["f_values"]["".join(map(str,q))] for q in COARSE)
            f=dict(zip(COARSE,vals))
            for h0 in (0,1):
                s=(start_q[0],start_q[1],h0)
                got=[]
                for _ in range(32):
                    got.append(project(s))
                    s=lift(f,s)
                assert got==expected

    result={
        "status":"PASS",
        "coarse_R99_cycle":"00 -> 10 -> 11 -> 01 -> 00",
        "all_binary_fiber_lifts":len(lifts),
        "time_reversal_compatible_lifts":len(tr_lifts),
        "TR_lifts_with_two_4_cycles":len(even),
        "TR_lifts_with_one_8_cycle":len(odd),
        "all_project_exactly_to_R99_forever":True,
        "time_reversal_lifts":tr_lifts,
        "claim":(
            "The R99 four-cycle is not a unique full law once one finer present "
            "distinction is admitted. Eight inequivalent reversible lifts remain "
            "compatible with the same extended time reversal and identical "
            "coarse dynamics; half have a different fine orbit topology."
        ),
        "gtrcm_consequence":(
            "R99 can be a selected regime law without being a terminal micro-law. "
            "If GTRCM does not establish a finest operative scale, uniqueness must "
            "be demanded projectively/across refinements, not inside one finite "
            "grammar."
        ),
        "critical_note":(
            "Applying R99's one-distinction-per-event condition to the FULL "
            "three-bit state would reject every lift that changes h on the same "
            "step. But doing so assumes the chosen coarse event is already "
            "fundamental and cannot contain finer subevents—the very issue under "
            "test."
        ),
        "not_claimed":[
            "nature has a hidden binary variable",
            "R99 is physically false",
            "fine dynamics must be deterministic",
            "an infinite refinement tower exists",
        ],
    }

    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
