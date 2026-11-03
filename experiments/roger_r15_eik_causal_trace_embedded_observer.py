#!/usr/bin/env python3
"""Roger R15 — causal order is relative to ALL physically participating contacts.

Independently reimplements Eik's selected conditional reversible three-bit gate.
Tests source-only independent-event traces versus FULL world with an internal
shared witness/recorder. Complete exact finite enumeration, no random data.
Status: REP/DER/DEM/NEG. Trace theory is known mathematics, not new GEN.
"""
from itertools import product
import json

def gate(bits, i, j, mediator):
    """Eik forward candidate F, no privileged global clock or external log."""
    x=list(bits)
    d=x[i]^x[j]
    flip=x[mediator]&d
    x[i]^=flip
    x[j]^=flip
    x[mediator]^=d
    return tuple(x)

def source_disjoint(bits,edge):
    return gate(bits,*( (0,1,4) if edge=="A" else (2,3,5)))

def source_adjacent(bits,edge):
    return gate(bits,*((0,1,3) if edge=="A" else (1,2,4)))

def witness_flip(r,which):
    # Distinct physical reversible contacts with ONE three-level recorder.
    if which=="A":
        return (1,0,2)[r]          # (0 1)
    if which=="C":
        return (0,2,1)[r]          # (1 2)
    raise ValueError(which)

def witness_commuting(r,which):
    # Negative control: two identical 0<->1 flips commute.
    return (1,0,2)[r]

def full_event(state,which,recorder=witness_flip):
    bits,r=state
    return source_disjoint(bits,which),recorder(r,which)

def apply_word(initial,word,event_fn):
    cur=initial
    for letter in word:
        cur=event_fn(cur,letter)
    return cur

def no_exogenous_log_test():
    # 3-site path: both edge mediators are part of source state. Operator
    # products differ on 14 of the 32 complete configurations.
    path_states=tuple(product((0,1),repeat=5))
    failures=[]
    for s in path_states:
        AB=apply_word(s,"AB",source_adjacent)
        BA=apply_word(s,"BA",source_adjacent)
        if AB!=BA:
            failures.append((s,AB,BA))
    assert len(failures)==14
    # Disjoint 2-edge source: physical operations commute on ALL 64 states.
    src_states=tuple(product((0,1),repeat=6))
    for s in src_states:
        assert apply_word(s,"AC",source_disjoint)==apply_word(s,"CA",source_disjoint)
    # A genuine physical shared register, unlike an outside ideal log,
    # changes the whole-world commutation relations:
    witnesses=[]
    for s in src_states:
        for r in range(3):
            AC=apply_word((s,r),"AC",full_event)
            CA=apply_word((s,r),"CA",full_event)
            assert AC[0]==CA[0]
            if AC!=CA:
                witnesses.append(((s,r),AC,CA))
    assert len(witnesses)==64*3  # Every recorder state differs by order.
    for s in src_states:
        for r in range(3):
            initial=(s,r)
            AC=apply_word(initial,"AC",
                          lambda state,which: full_event(state,which,witness_commuting))
            CA=apply_word(initial,"CA",
                          lambda state,which: full_event(state,which,witness_commuting))
            assert AC==CA

    # The source's forward-event F is order four on active d=1. Thus physical
    # present state cannot always recover distinct event counts or histories.
    for s in src_states:
        after4=apply_word(s,"AAAA",source_disjoint)
        assert after4==s
    for s in path_states:
        assert apply_word(s,"AAAA",source_adjacent)==s

    # A physical witness can indicate order but costs world degrees of freedom,
    # and finite cycles still cause recurrence. These are actual contacts.
    ex=tuple(product((0,1),repeat=6))[11]
    start=(ex,0)
    AC=apply_word(start,"AC",full_event)
    CA=apply_word(start,"CA",full_event)
    assert AC!=CA and AC[0]==CA[0]

    return {
        "status":"REP/DER/DEM/NEG; not fundamental spacetime, observer, metric or law GEN",
        "source_disjoint_6_bit_states":len(src_states),
        "source_disjoint_all_AC_CA_commute":True,
        "source_adjacent_5_bit_states":len(path_states),
        "source_adjacent_noncommuting_states":len(failures),
        "source_adjacent_noncommuting_example":[
            list(failures[0][0]),list(failures[0][1]),list(failures[0][2])],
        "source_with_three_level_recorder_total_states":64*3,
        "source_shared_recorder_AC_CA_noncommuting_states":len(witnesses),
        "source_only_equal_when_full_recorder_differs":True,
        "negative_control_shared_commuting_recorder_all_AC_CA_commute":True,
        "F_four_repetitions_restore_full_source_for_every_state":True,
        "example_same_source_different_shared_physical_history":[
            {"initial":str(start),"AC":str(AC),"CA":str(CA)}],
        "conclusion":"Causal trace/independence is a property of the fully selected contact+instrument architecture. An external log is not a free physical observer; a common internal witness can create a dependency between previously disjoint source events.",
        "not_generated":"why the bits, gates, shared pointer, logging resources or universe's actual synchronization law exist"
    }

def main():
    result=no_exogenous_log_test()
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R15 ALL EXACT CAUSAL TRACE CHECKS PASS")

if __name__=="__main__":
    main()
