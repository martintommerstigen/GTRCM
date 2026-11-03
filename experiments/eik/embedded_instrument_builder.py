#!/usr/bin/env python3
"""Eik R15 — embedded instrument builder.

R13/R14 used an external search loop to find a persistent configuration whose
fixed pulse makes a source difference operative at a sensor.

R15 moves that search policy into the represented world/controller state.

The embedded controller:
- cycles through a Gray-code sequence of physical configurations;
- probes source preparation 0 and source preparation 1 in alternating phases;
- stores the first response;
- compares the second response;
- locks the current configuration only if the responses differ;
- otherwise changes ONE physical edge and repeats.

The controller is not told that 111 is the target configuration and has no
catalogue of named instruments.

Important limitation:
- the Gray-code exploration policy, the two source preparations, comparator,
  and the fixed microscopic pulse law are still REP inputs;
- therefore this is endogenous *execution of instrument search* inside the
  model, not generation of curiosity or of the micro-law itself.

Status: REP / exact DER / DEM / NEG.
"""

from __future__ import annotations
from dataclasses import dataclass
from itertools import product
import json

Config = tuple[int,int,int]

GRAY: tuple[Config,...] = (
    (0,0,0),
    (0,0,1),
    (0,1,1),
    (0,1,0),
    (1,1,0),
    (1,1,1),
    (1,0,1),
    (1,0,0),
)

assert len(set(GRAY)) == 8
assert all(sum(a != b for a,b in zip(GRAY[i],GRAY[(i+1)%8])) == 1
           for i in range(8))


def swap4(x: tuple[int,int,int,int], i:int, j:int):
    b=list(x); b[i],b[j]=b[j],b[i]
    return tuple(b)


def sensor_response(config:Config, source:int)->int:
    x=(source,0,0,0)
    e01,e12,e23=config
    if e01: x=swap4(x,0,1)
    if e12: x=swap4(x,1,2)
    if e23: x=swap4(x,2,3)
    return x[3]


@dataclass
class Controller:
    config_index:int=0
    phase:int=0          # 0 -> probe source 0, 1 -> probe source 1
    first_response:int=0
    locked:bool=False
    physical_edge_toggles:int=0
    probe_pulses:int=0
    comparisons:int=0
    events:int=0

    @property
    def config(self)->Config:
        return GRAY[self.config_index]

    def step(self, comparator_enabled:bool=True)->dict:
        before=self.config

        if self.locked:
            self.events += 1
            return {
                "event":"REST_LOCKED",
                "config":"".join(map(str,self.config)),
            }

        source=self.phase
        response=sensor_response(self.config,source)
        self.probe_pulses += 1
        self.events += 1

        if self.phase == 0:
            self.first_response=response
            self.phase=1
            return {
                "event":"PROBE_FIRST",
                "source":0,
                "response":response,
                "config":"".join(map(str,before)),
            }

        # phase 1: compare source-1 response with stored source-0 response.
        self.comparisons += 1
        different = comparator_enabled and (response != self.first_response)

        if different:
            self.locked=True
            self.phase=0
            return {
                "event":"LOCK_INSTRUMENT",
                "source":1,
                "response":response,
                "first_response":self.first_response,
                "config":"".join(map(str,before)),
            }

        # No discrimination: physically move to next Gray configuration.
        old=self.config
        self.config_index=(self.config_index+1)%len(GRAY)
        new=self.config
        changed=sum(a!=b for a,b in zip(old,new))
        assert changed==1
        self.physical_edge_toggles += changed
        self.phase=0

        return {
            "event":"RECONFIGURE",
            "source":1,
            "response":response,
            "first_response":self.first_response,
            "from":"".join(map(str,old)),
            "to":"".join(map(str,new)),
            "physical_edge_toggles":changed,
        }


def run(comparator_enabled:bool, max_steps:int=40)->tuple[Controller,list[dict]]:
    c=Controller()
    journal=[]
    for _ in range(max_steps):
        event=c.step(comparator_enabled=comparator_enabled)
        journal.append(event)
        if c.locked:
            break
    return c,journal


def verify():
    positive,journal=run(True)

    assert positive.locked
    assert positive.config == (1,1,1)
    # Gray path: 000->001->011->010->110->111 = five edge toggles.
    assert positive.physical_edge_toggles == 5
    # Two source probes per rejected configuration, then two at successful one.
    assert positive.probe_pulses == 12
    assert positive.comparisons == 6
    assert journal[-1]["event"]=="LOCK_INSTRUMENT"
    assert journal[-1]["config"]=="111"

    # The locked instrument really exposes the source.
    assert sensor_response(positive.config,0)==0
    assert sensor_response(positive.config,1)==1

    # Negative control: without internal comparison, exact same physical
    # configurations are explored but no instrument can be recognized/locked.
    negative,neg_journal=run(False,max_steps=32)
    assert not negative.locked
    assert negative.probe_pulses == 32
    assert negative.comparisons == 16
    assert all(e["event"]!="LOCK_INSTRUMENT" for e in neg_journal)

    result={
        "status":"PASS",
        "positive":{
            "locked":positive.locked,
            "locked_configuration":"".join(map(str,positive.config)),
            "probe_pulses":positive.probe_pulses,
            "comparisons":positive.comparisons,
            "physical_edge_toggles":positive.physical_edge_toggles,
            "events":positive.events,
            "journal":journal,
        },
        "negative_control_no_comparator":{
            "locked":negative.locked,
            "probe_pulses":negative.probe_pulses,
            "comparisons":negative.comparisons,
            "edge_toggles":negative.physical_edge_toggles,
        },
        "claim":(
            "In this finite representation the search for a useful persistent "
            "instrument can be executed by a controller represented inside the "
            "world dynamics. The successful macro access is recognized from "
            "differential response, not from a supplied instrument name or "
            "target configuration."
        ),
        "not_claimed":[
            "the controller policy was generated from GTRCM ontology",
            "source preparations are assumption-free counterfactuals",
            "spontaneous curiosity",
            "new fundamental interaction law",
            "phenomenal agency",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
