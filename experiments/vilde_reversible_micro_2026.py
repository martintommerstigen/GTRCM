#!/usr/bin/env python3
"""Vilde Rolf, 2026-10-24. Local provenance-preserving graph birth.
Representative toy-model code. Requires networkx.
Graph, binary state, probabilistic edge events and event log are explicit
representations, NOT ontology, energy conservation or Lorentz geometry.
"""
from dataclasses import dataclass
import random
import networkx as nx

@dataclass(frozen=True)
class Event:
    source: int
    target: int
    newborn: int
    witness: object
    chord: object
    old_target: int

class World:
    def __init__(self,seed=1):
        self.rng=random.Random(seed)
        self.G=nx.Graph([(0,1),(1,2),(0,2)])
        self.bits={0:0,1:1,2:0}
        self.log=[]

    def step(self,mode="wedge"):
        edges=sorted(tuple(sorted(e)) for e in self.G.edges())
        source,target=self.rng.choice(edges)
        if self.rng.randrange(2):source,target=target,source
        old=self.bits[target]
        witness=None
        chord=None
        if mode=="clique":
            choices=[z for z in nx.common_neighbors(self.G,source,target)
                     if self.bits[z]!=old]
            if choices:witness=self.rng.choice(sorted(choices))
        elif mode in ("wedge","allwedge"):
            nb=sorted(self.G[source])
            choices=[(a,b) for i,a in enumerate(nb) for b in nb[i+1:]
                     if not self.G.has_edge(a,b)
                     and (mode=="allwedge" or self.bits[a]!=self.bits[b])]
            if choices:chord=self.rng.choice(choices)
        elif mode!="base":
            raise ValueError(mode)
        newborn=len(self.G)
        self.bits[target]=self.bits[source]
        self.bits[newborn]=old
        self.G.add_edges_from(((source,newborn),(target,newborn)))
        if witness is not None:self.G.add_edge(newborn,witness)
        if chord is not None:self.G.add_edge(*chord)
        ev=Event(source,target,newborn,witness,chord,old)
        self.log.append(ev)
        return ev

    def undo(self):
        """Inverse ON REACHABLE RECORDED HISTORIES, newest event first."""
        ev=self.log.pop()
        assert ev.newborn==len(self.G)-1
        assert self.bits[ev.newborn]==ev.old_target
        assert self.bits[ev.target]==self.bits[ev.source]
        if ev.chord is not None:self.G.remove_edge(*ev.chord)
        self.bits[ev.target]=self.bits[ev.newborn]
        self.G.remove_node(ev.newborn)
        del self.bits[ev.newborn]

    def snapshot(self):
        return (frozenset(map(frozenset,self.G.edges())),
                tuple(self.bits[i] for i in range(len(self.G))))

if __name__=="__main__":
    for mode in ("base","clique","wedge","allwedge"):
        world=World(seed=20261024)
        before=world.snapshot()
        for _ in range(200):
            old=world.bits.copy()
            q=sum(world.bits.values())
            event=world.step(mode)
            assert sum(world.bits.values())-q==old[event.source]
        for _ in range(200):world.undo()
        assert world.snapshot()==before
        print(mode,": 200 events reversed exactly; charge was NOT conserved")
