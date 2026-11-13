#!/usr/bin/env python3
"""Eik R10 — effective probe growth versus physical access growth.

Three distinct notions are separated.

1. PHYSICAL ALPHABET Γ_phys:
   elementary interactions the world currently permits.

2. CONSTRUCTED / DISCOVERED INSTRUMENTS I:
   finite compositions of Γ_phys found because they split an operational class.

3. COMPILED MACROS Γ_call:
   a discovered composition can be made callable as one control unit.
   This changes control depth, not underlying physical contact cost.

A genuinely new physical channel expands Γ_phys and can split distinctions
that no composition of the old alphabet can ever expose.

Status: REP / exact DER / DEM / NEG. Standard finite-automata mathematics.
Not a model of ChatGPT internals and not a fundamental ontology.
"""

from collections import deque
from dataclasses import dataclass

@dataclass(frozen=True)
class Machine:
    output: tuple[int, ...]
    trans: dict[str, tuple[int, ...]]

    def run(self, s: int, word: str) -> int:
        for a in word:
            s = self.trans[a][s]
        return self.output[s]

def shortest_witness(m: Machine, s: int, t: int, alphabet: tuple[str,...]):
    """Exact BFS in the product automaton. None means operational equivalence."""
    q=deque([(s,t,"")])
    seen={(s,t)}
    while q:
        a,b,w=q.popleft()
        if m.output[a] != m.output[b]:
            return w
        for letter in alphabet:
            nxt=(m.trans[letter][a],m.trans[letter][b])
            if nxt not in seen:
                seen.add(nxt)
                q.append((nxt[0],nxt[1],w+letter))
    return None

def gate(k: int) -> tuple[Machine,int,int]:
    """Two hidden preparations require a^k b before their difference is exposed."""
    n=2*(k+1)+2
    sink0,sink1=n-2,n-1
    out=[0]*n
    out[sink1]=1
    a=list(range(n))
    b=list(range(n))
    for z in (0,1):
        for phase in range(k+1):
            idx=z*(k+1)+phase
            a[idx]=z*(k+1)+min(k,phase+1)
            b[idx]=sink1 if z==1 and phase==k else sink0
    a[sink0]=a[sink1]=sink0 if False else a[sink0]
    b[sink0]=sink0
    b[sink1]=sink1
    return Machine(tuple(out),{"a":tuple(a),"b":tuple(b)}),0,k+1

def sealed_with_new_channel() -> tuple[Machine,int,int]:
    """Old a,b alphabet can never expose z; new c channel can."""
    # states 0,1 are hidden preparations; 2/3 are output sinks.
    out=(0,0,0,1)
    a=(0,1,2,3)
    b=(0,1,2,3)
    c=(2,3,2,3)
    return Machine(out,{"a":a,"b":b,"c":c}),0,1

def verify():
    k=5
    m,s,t=gate(k)
    w=shortest_witness(m,s,t,("a","b"))
    assert w=="a"*k+"b"

    # Compile the discovered word as a macro P.
    primitive_cost=len(w)
    call_depth_before=len(w)
    call_depth_after=1
    assert m.run(s,w) != m.run(t,w)

    # Compilation cannot magically reduce physical contacts.
    compiled_physical_cost=primitive_cost

    sealed,u,v=sealed_with_new_channel()
    old=shortest_witness(sealed,u,v,("a","b"))
    new=shortest_witness(sealed,u,v,("a","b","c"))
    assert old is None
    assert new=="c"

    print("PASS")
    print("constructed_probe =", w)
    print("primitive_physical_contacts =", primitive_cost)
    print("high_level_call_depth_before_compile =", call_depth_before)
    print("high_level_call_depth_after_compile =", call_depth_after)
    print("physical_contacts_after_compile =", compiled_physical_cost)
    print("sealed_old_alphabet_witness =", old)
    print("after_new_physical_channel_witness =", new)
    print("claim: composition/compilation can grow effective control repertoire")
    print("without growing physical access; a new physical channel can refine")
    print("operational equivalence beyond the closure of the old alphabet.")

if __name__=="__main__":
    verify()
