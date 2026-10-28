#!/usr/bin/env python3
"""Exact audit of a physically represented first-event witness protocol.

Every labelled outcome changes an actual finite register in the full model.
The intervention is a selected, one-step absorbing protocol, NOT a closed
reversible, energy-accounted physical law or a model of consciousness.
"""
from fractions import Fraction as F
from itertools import product

STATES = tuple(product((0, 1), repeat=2))
LABELS = ('source', 'clock_A', 'clock_B', 'loss', 'reference')
CODES = {event: i+1 for i, event in enumerate(LABELS)}

def rates(x, m, scale=F(1), reference=F(0)):
    return {
        'source': scale * F(1+2*m+x),
        'clock_A': scale * F(1+2*x+m),
        'clock_B': scale * F(2+x+2*m),
        'loss': scale * F(1+x+2*m),
        'reference': reference,
    }

def physical_event(state, event):
    """A physically preparable one-event output state (alive,x,m,loss,witness).

    witness=0 is blank; witness=1..5 records WHICH event actually occurred.
    The source and meter BOTH appear in the actual resulting physical state.
    loss marks the separate participant's current loss bit, not absolute death.
    """
    alive,x,m,loss,witness = state
    assert alive == 1 and loss == 0 and witness == 0
    if event == 'source':
        x = 1-x
    elif event == 'clock_A':
        m = 1-m
    elif event == 'clock_B':
        x,m = 1-x,1-m
    elif event == 'loss':
        alive,loss = 0,1
    elif event == 'reference':
        pass
    else:
        raise ValueError(event)
    return (alive,x,m,loss,CODES[event])

def physical_distribution(x, m, c, beta):
    """Exact distribution over actual prepared outcome states; no external clock."""
    initial = (1,x,m,0,0)
    h = rates(x,m,c,beta)
    total = sum(h.values(),F(0))
    assert total>0
    return {physical_event(initial, event):value/total
            for event,value in h.items() if value>0}

# First, all labels INCLUDING physical loss and the actual changed observer
# register are indistinguishable by current-state/event-order observations
# if the full local event menu co-scales.
for x,m in STATES:
    c = F(3+2*x+4*m,2)
    assert physical_distribution(x,m,F(1),F(0)) == physical_distribution(x,m,c,F(0))
    # A reference whose physical hazard ALSO scales is not independent.
    assert physical_distribution(x,m,F(1),F(1)) == physical_distribution(x,m,c,c)
    # One fixed relative-hazard reference CAN discriminate the alternatives.
    assert physical_distribution(x,m,F(1),F(1)) != physical_distribution(x,m,c,F(1))
    assert sum(physical_distribution(x,m,c,F(1)).values(),F(0)) == 1

p1=physical_distribution(0,0,F(1),F(1))
p2=physical_distribution(0,0,F(3,2),F(1))
reference_state=physical_event((1,0,0,0,0),'reference')
loss_state=physical_event((1,0,0,0,0),'loss')
assert reference_state==(1,0,0,0,5)
assert loss_state==(0,0,0,1,4)
assert p1[reference_state]==F(1,6)
assert p2[reference_state]==F(2,17)
# Full physically written result distinguishes death of local source from
# no recorded event; no external oracle inserts loss in the witness state.
assert loss_state in p1 and loss_state in p2
assert (1,0,0,0,0) not in p1
assert len(p1)==5 and len(p2)==5
print('PASS: 4 prepared source/meter states, all five physically written outcome channels')
print('PASS: loss marks alive=0 and loss_register=1 in the same selected transition')
print('PASS: no-reference and co-scaled-reference distributions exactly match')
print('PASS: independently coupled physical reference distinguishes all 4 preparations')
print('PASS: at (x,m)=(0,0) registered-reference frequencies 1/6 vs 2/17')
print('WARNING: finite register, preparation, halting and erasure costs are ASSUMED REP')