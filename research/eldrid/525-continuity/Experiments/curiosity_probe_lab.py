#!/usr/bin/env python3
"""GTRCM/525 active observability laboratory (independent Python control).

This is an analytic mirror of the *chosen* Swift ContinuityRule,
NOT proof of a new physical law and NOT Core-originated curiosity.

Compare initially observation-equivalent states with hidden sensitivity
differences. Probe one channel at a time. An experimenter chooses probes;
the laboratory never labels this activity autonomous curiosity.
"""
from dataclasses import dataclass
import json
from math import cos, sin, hypot, pi, isfinite
from pathlib import Path
from struct import pack
from datetime import datetime, timezone


@dataclass
class State:
    phases: list
    sensitivity: list
    trace: list
    energy: float = 0.74
    coherence: float = 1.0
    entropy: float = 0.0
    integral: float = 0.0
    openness: float = 0.7
    debt: float = 0.0
    last_effect: float = 0.0
    transitions: int = 0


def initial(s0):
    s = State([1.0]*4, [s0, 1.14, 0.83, 1.07], [0.0]*4)
    measure(s)
    return s


def measure(s):
    x = sum(cos(p) for p in s.phases) / 4.0
    y = sum(sin(p) for p in s.phases) / 4.0
    s.coherence = min(1.,max(0.,hypot(x,y)))
    s.entropy = 1. - s.coherence


def bounded(v, lo, hi):
    return min(hi,max(lo,v))


def advance(s):
    prev = s.phases.copy()
    for i in range(4):
        coupling = sin(prev[(i+3)%4] - prev[i])*.35 + sin(prev[(i+1)%4]-prev[i])*.65
        inertia = .031 + i * .006
        influence = .13 * s.energy * s.sensitivity[i] * coupling + .065 * s.trace[i]
        s.phases[i] = (prev[i] + inertia + influence) % (2*pi)
        s.trace[i] = bounded(.973*s.trace[i] + .027*coupling,-1,1)
        s.sensitivity[i] = bounded(s.sensitivity[i] + .0006*(abs(coupling)-.22),.45,1.55)
    s.debt = bounded(s.debt * .998,0,2)
    s.energy = bounded(s.energy + .0017*(.82-s.energy)-.0002*s.debt,0,1)
    s.openness = bounded(.997*s.openness + .003*(.32+.60*s.energy),.1,1)
    s.last_effect *= .93
    measure(s)
    s.integral = bounded(s.integral*.994+s.coherence*.006,0,1)
    s.transitions += 1


def receive(s, channels, intensity=.6):
    assert len(channels)==4 and 0<=intensity<=1
    assert all(isfinite(c) and abs(c)<=1 for c in channels)
    cost=.006+.035*intensity
    if s.energy<max(.08,cost) or s.debt>=1.8:
        return False
    permeability=bounded(s.openness*(1-s.entropy*.30),.04,1)
    force=permeability*intensity
    for i,c in enumerate(channels):
        effect=force*c*s.sensitivity[i]
        s.trace[i]=bounded(s.trace[i]+.28*effect,-1,1)
        s.phases[i]=(s.phases[i]+.25*effect)%(2*pi)
    s.energy=bounded(s.energy-cost,0,1)
    s.debt=bounded(s.debt+cost*.45,0,2)
    s.last_effect=force
    measure(s)
    return True


def observation(s):
    th=s.phases[0]
    # Matches Swift HuginWire32 in the reviewed release.
    return pack('<8f',cos(th),sin(th),s.last_effect,-sin(th),cos(th),
                s.entropy,s.energy,s.coherence)


def reveal(left, right, channel=None):
    a=initial(left);b=initial(right)
    assert observation(a)==observation(b), "Initial public observations differ"
    advance(a);advance(b)
    assert observation(a)==observation(b), "Silent 1-step observations differ"
    if channel is not None:
        stimulus=[0.]*4
        stimulus[channel]=1.
        assert receive(a,stimulus) and receive(b,stimulus)
    return observation(a)!=observation(b),a,b


def main():
    pairs=[(.55, .91),(.70,1.10),(.91,1.45),(1.00,1.50)]
    results=[]
    for x,y in pairs:
        for channel in [None,0,1,2,3]:
            diff,a,b=reveal(x,y,channel)
            results.append(dict(hidden_pair=[x,y],probe=channel,
                                distinguishable=diff,
                                phase_gap=abs(a.phases[0]-b.phases[0]),
                                coherence_gap=abs(a.coherence-b.coherence)))
            assert diff == (channel==0), (x,y,channel,diff)
    controls=sum(1 for v in results if not v['distinguishable'])
    probes=sum(1 for v in results if v['distinguishable'])
    summary={'status':'PASS','assumptions':'analytic mirror of Swift model',
             'core_originated_curiosity':False,
             'message':'Only an analyst-selected active probe of hidden channel 0 reveals the difference immediately',
             'pair_count':len(pairs),'comparison_count':len(results),
             'distinguishable':probes,'not_distinguishable':controls,
             'details':results,
             'timestamp_utc':datetime.now(timezone.utc).isoformat()}
    # Never overwrite the tracked reference result when this test is rerun.
    # Keep new experimental runs outside the canonical source inventory.
    output=Path(__file__).resolve().parents[1] / 'Reports' / 'latest-probe-result.json'
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(summary,indent=2)+'\n')
    print('PASS',len(results),'controlled comparisons;',
          probes,'revealed,',controls,'not revealed')
    for r in results[:5]: print(r)
    print('OUTPUT',output)


if __name__ == '__main__':
    main()
