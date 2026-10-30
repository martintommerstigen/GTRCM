#!/usr/bin/env python3
"""GTRCM inquiry membrane: experimental Core -> request -> Skin -> observation.

Separation is enforced by API shape, not by an assertion of consciousness:
* InquiryCore holds candidate beliefs and selects/declines a probe itself.
* SkinWorld holds the actual simulator state and decides which requests to grant.
* InquiryCore gets only a bounded observable vector, grant/refusal and tick.
* No function grants InquiryCore a mutable alias to SkinWorld.state.

The only question vocabulary (four channels), goal and selection criterion
are human-coded. This is endogenous *runtime selection* within a given
repertoire, NOT endogenous creation of new kinds of questions or true
autonomous curiosity. All experimental conclusions are conditional on
our chosen micro-law simulator.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from math import log, isfinite
from pathlib import Path
from itertools import product
import argparse
import json
import random
import statistics
import unittest

from active_inquiry_lab import (
    BASE_SENS, CANDIDATE_AMPS, HELDOUT_AMPS, BUDGET,
    OBS_SIGMA, PHASE_PROFILES, SENSOR_CHANNELS,
    Candidate, choose, expected_information_proxy,
    make_state, normalize, posterior_update, score, step, visible
)
import active_inquiry_lab as lab


@dataclass(frozen=True)
class Request:
    sequence: int
    channel: int
    intensity: float = lab.INTENSITY


@dataclass(frozen=True)
class Reply:
    sequence: int
    requested: int | None
    granted: bool
    applied: int | None
    values: tuple[float, ...]
    capability_epoch: int = 0


class InquiryCore:
    """Private beliefs and inquiry decisions. Never receives true world state."""
    def __init__(self, policy: str, seed: int, *, blind: bool = False):
        assert policy in ("info", "variance", "random", "silent")
        self.policy = policy
        self.blind = blind
        self.candidates = [
            Candidate(channel, amp, make_state(channel, amp),
                      1.0/(4*len(CANDIDATE_AMPS)), -log(4*len(CANDIDATE_AMPS)))
            for channel,amp in product(range(SENSOR_CHANNELS), CANDIDATE_AMPS)
        ]
        self.rng = random.Random(seed)
        self.step_number = 0
        self.pending: Request | None = None
        self.awaiting_reply: bool = False
        self.closed_channels: set[int] = set()
        self.capability_epoch = -1
        self.granted = 0
        self.refused = 0
        self.self_declined = 0
        self.records: list[dict] = []

    def propose(self) -> Request | None:
        if self.awaiting_reply:
            raise RuntimeError("Cannot start another inquiry before reply")
        self.awaiting_reply = True
        if self.policy == "silent":
            self.self_declined += 1
            return None

        if self.policy == "random":
            allowed = [x for x in range(4) if x not in self.closed_channels]
            action = self.rng.choice(allowed) if allowed else None
        elif self.policy == "variance":
            allowed = [x for x in range(4) if x not in self.closed_channels]
            action = (max(allowed, key=lambda k: lab.weighted_predictive_variance(
                self.candidates, k, self.blind)) if allowed else None)
        else:
            baseline = expected_information_proxy(self.candidates, None, self.blind)
            allowed = [x for x in range(4) if x not in self.closed_channels]
            if not allowed:
                action = None
            else:
                action = max(allowed, key=lambda k: expected_information_proxy(
                    self.candidates, k, self.blind))
                gain = expected_information_proxy(self.candidates, action, self.blind) - baseline
                if gain <= 0.02:
                    action = None
        if action is None:
            self.self_declined += 1
            return None
        self.pending = Request(self.step_number, action)
        return self.pending

    def assimilate(self, reply: Reply) -> None:
        if not self.awaiting_reply:
            raise ValueError("Unsolicited observation; no matching Core request cycle")
        if len(reply.values) != (1 if self.blind else 3) or not all(
                isfinite(v) for v in reply.values):
            raise ValueError("Malformed/nonfinite bounded observation")
        if reply.sequence != self.step_number:
            raise ValueError("Stale or future observation")
        if reply.capability_epoch < self.capability_epoch:
            raise ValueError("Stale capability state")
        requested = self.pending.channel if self.pending else None
        if reply.requested != requested:
            raise ValueError("Reply does not match pending proposal")
        if reply.granted != (reply.applied is not None):
            raise ValueError("Invalid grant/applied pairing")
        if reply.applied is not None and reply.applied != requested:
            raise ValueError("Skin cannot silently substitute a different probe")
        if self.pending is None and (reply.granted or reply.applied is not None):
            raise ValueError("Skin cannot invent an unrequested probe")
        if reply.capability_epoch > self.capability_epoch:
            # A new sensor might have appeared. Do not treat an earlier
            # refusal as a permanent truth about the world.
            self.closed_channels.clear()
            self.capability_epoch = reply.capability_epoch
        if self.pending is not None and not reply.granted:
            self.refused += 1
            self.closed_channels.add(self.pending.channel)
        if reply.granted:
            self.granted += 1
        # Because we know whether an impulse actually occurred, a refusal
        # must use the SILENT transition likelihood, not the proposed one.
        posterior_update(self.candidates, reply.applied, reply.values, self.blind)
        self.records.append({
            "sequence": reply.sequence,
            "requested": requested,
            "granted": reply.granted,
            "applied": reply.applied,
        })
        self.pending = None
        self.awaiting_reply = False
        self.step_number += 1

    def posterior_channel(self) -> tuple[float, ...]:
        return tuple(sum(c.weight for c in self.candidates if c.channel == k)
                     for k in range(SENSOR_CHANNELS))


class SkinWorld:
    """Only Skin may actuate the simulator; Core only requests and observes."""
    def __init__(self, hidden_channel: int, hidden_amp: float, *,
                 available: frozenset[int], blind: bool,
                 seed: int):
        self._state = make_state(hidden_channel, hidden_amp)
        self._available = available
        self.capability_epoch = 0
        self.blind = blind
        rng = random.Random(seed)
        self._noise = [
            tuple(rng.gauss(0, OBS_SIGMA) for _ in range(3))
            for _ in range(BUDGET)
        ]
        self.step_number = 0
        self.applied_history: list[int | None] = []

    def update_available(self, available: frozenset[int]) -> None:
        if not available.issubset(set(range(SENSOR_CHANNELS))):
            raise ValueError("Invalid sensor capability")
        if available != self._available:
            self._available = available
            self.capability_epoch += 1

    def exchange(self, requested: Request | None) -> Reply:
        if requested is not None:
            if requested.sequence != self.step_number:
                raise ValueError("Request has wrong sequence")
            if requested.channel not in range(SENSOR_CHANNELS):
                raise ValueError("Invalid channel")
            if requested.intensity != lab.INTENSITY:
                raise ValueError("Unapproved intensity")
        applied = (requested.channel if requested is not None
                   and requested.channel in self._available else None)
        self._state = step(self._state, applied)
        y = visible(self._state, self.blind)
        noise = self._noise[self.step_number]
        result = Reply(
            sequence=self.step_number,
            requested=requested.channel if requested else None,
            granted=applied is not None, applied=applied,
            values=tuple(value+noise[i] for i, value in enumerate(y)),
            capability_epoch=self.capability_epoch,
        )
        self.applied_history.append(applied)
        self.step_number += 1
        return result

    def final_score(self, core: InquiryCore, channel: int) -> dict:
        # This private world inspection is only for THE ANALYST'S
        # scoring function, never returned in a normal Reply.
        return score(core.candidates, self._state, channel, self.blind)

    def audit_state(self) -> tuple:
        # Test-only readout: not exposed to InquiryCore methods.
        return (tuple(self._state.phases), tuple(self._state.trace),
                self._state.energy, self._state.debt,
                self._state.transitions)


def run_one(policy: str, hidden_channel: int, amp: float, seed: int,
            denied: frozenset[int], blind: bool) -> dict:
    core = InquiryCore(policy, seed + 50003 * hidden_channel, blind=blind)
    skin = SkinWorld(hidden_channel, amp,
                     available=frozenset(range(4)) - denied,
                     blind=blind, seed=seed + hidden_channel*11 + 100000)
    for _ in range(BUDGET):
        request = core.propose()
        reply = skin.exchange(request)
        core.assimilate(reply)
    result = skin.final_score(core, hidden_channel)
    result.update({
        "policy":policy, "channel":hidden_channel,"amp":amp,
        "seed":seed, "blind":blind, "denied_channels":sorted(denied),
        "requested_count":core.granted+core.refused,
        "granted_count":core.granted,"refused_count":core.refused,
        "self_declined_count":core.self_declined,
        "energy":skin.audit_state()[2],
        "records":core.records
    })
    return result


class InquiryBoundaryTests(unittest.TestCase):
    def setUp(self):
        lab.INITIAL_PHASES = PHASE_PROFILES["symmetric"]

    def test_refused_probe_is_silent_physical_transition(self):
        denied = SkinWorld(0, .24, available=frozenset(),
                           blind=False, seed=42)
        silent = SkinWorld(0, .24, available=frozenset(range(4)),
                           blind=False, seed=42)
        a = denied.exchange(Request(0,0))
        b = silent.exchange(None)
        self.assertFalse(a.granted)
        self.assertIsNone(a.applied)
        self.assertEqual(a.values, b.values)
        self.assertEqual(denied.audit_state(),silent.audit_state())

    def test_core_declines_without_sensory_data(self):
        core = InquiryCore("info", seed=4, blind=True)
        for step_index in range(BUDGET):
            req=core.propose()
            self.assertIsNone(req)
            core.assimilate(Reply(step_index,None,False,None,(.75,)))
        self.assertEqual(core.granted,0)
        self.assertEqual(core.self_declined,BUDGET)
        self.assertEqual(core.posterior_channel(),(.25,)*4)

    def test_denial_does_not_produce_spurious_learning(self):
        core=InquiryCore("random",seed=4)
        skin=SkinWorld(0,.24,available=frozenset(),blind=False,seed=14)
        for _ in range(BUDGET):
            req=core.propose()
            reply=skin.exchange(req)
            core.assimilate(reply)
        self.assertEqual(core.granted,0)
        self.assertEqual(skin.applied_history,[None]*BUDGET)
        self.assertTrue(core.refused>0)

    def test_replay_stale_reply_rejected_without_update(self):
        core=InquiryCore("random",seed=2)
        skin=SkinWorld(0,.24,available=frozenset(range(4)),blind=False,seed=2)
        req=core.propose()
        reply=skin.exchange(req)
        core.assimilate(reply)
        prior=core.posterior_channel()
        with self.assertRaises(ValueError):
            core.assimilate(reply)
        self.assertEqual(core.posterior_channel(),prior)

    def test_skin_cannot_change_requested_channel(self):
        core=InquiryCore("random",seed=2)
        request=core.propose()
        with self.assertRaises(ValueError):
            core.assimilate(Reply(0,request.channel,True,
                                  (request.channel+1)%4,(0.,0.,0.)))
        self.assertIsNotNone(core.pending)

    def test_no_unsolicited_probe_or_nonfinite_sensor_payload(self):
        core=InquiryCore("silent",seed=4)
        self.assertIsNone(core.propose())
        with self.assertRaises(ValueError):
            core.assimilate(Reply(0,None,True,0,(0.,0.,0.)))
        self.assertTrue(core.awaiting_reply)
        with self.assertRaises(ValueError):
            core.assimilate(Reply(0,None,False,None,(float("nan"),0.,0.)))
        self.assertTrue(core.awaiting_reply)
        # Repeating a proposal cannot bypass the pending silent cycle.
        with self.assertRaises(RuntimeError):
            core.propose()
        core.assimilate(Reply(0,None,False,None,(1.,0.,1.)))
        self.assertFalse(core.awaiting_reply)
        self.assertEqual(core.granted,0)

    def test_unsupported_sensor_dimensions_are_rejected(self):
        core=InquiryCore("silent",seed=5,blind=True)
        core.propose()
        with self.assertRaises(ValueError):
            core.assimilate(Reply(0,None,False,None,(0.,1.)))
        self.assertTrue(core.awaiting_reply)

    def test_new_sensor_epoch_reopens_a_previously_refused_channel(self):
        core=InquiryCore("random",seed=11)
        skin=SkinWorld(0,.24,available=frozenset(),blind=False,seed=11)
        first=core.propose()
        self.assertIsNotNone(first)
        core.assimilate(skin.exchange(first))
        self.assertIn(first.channel,core.closed_channels)
        skin.update_available(frozenset(range(4)))
        # The epoch change itself is a bounded Skin reply; it must
        # not reveal the world's hidden sensitivity.
        request=core.propose()
        reply=skin.exchange(request)
        self.assertEqual(reply.capability_epoch,1)
        core.assimilate(reply)
        self.assertEqual(core.closed_channels,set())
        self.assertEqual(core.capability_epoch,1)
        self.assertEqual(core.refused,1)
        self.assertEqual(core.granted,1)

    def test_stale_sensor_epoch_cannot_undo_reopened_capability(self):
        core=InquiryCore("silent",seed=11)
        core.propose()
        core.assimilate(Reply(0,None,False,None,(1.,0.,1.),2))
        core.propose()
        with self.assertRaises(ValueError):
            core.assimilate(Reply(1,None,False,None,(1.,0.,1.),1))
        self.assertTrue(core.awaiting_reply)
        core.assimilate(Reply(1,None,False,None,(1.,0.,1.),2))

    def test_no_world_state_returned_to_core(self):
        reply=SkinWorld(0,.24,available=frozenset(),blind=False,
                        seed=7).exchange(None)
        self.assertEqual(
            tuple(reply.__dataclass_fields__),
            ("sequence","requested","granted","applied","values","capability_epoch")
        )
        self.assertFalse(any(hasattr(reply, name) for name in
                             ("state","phases","sensitivity","truth")))


def benchmark(seeds: int) -> dict:
    results={}
    for profile in PHASE_PROFILES:
        lab.INITIAL_PHASES = PHASE_PROFILES[profile]
        runs=[]
        for ch,amp,seed,policy,denied,blind in product(
                range(4),HELDOUT_AMPS,range(seeds),
                ("info","random","silent"),
                (frozenset(),frozenset({0})),
                (False,True)):
            runs.append(run_one(policy,ch,amp,seed,denied,blind))
        summary={}
        for policy,denied,blind in product(
                ("info","random","silent"),
                (frozenset(),frozenset({0})),
                (False,True)):
            group=[r for r in runs if r["policy"]==policy
                   and r["denied_channels"]==sorted(denied)
                   and r["blind"]==blind]
            name=f"{policy}|denied={'0' if denied else 'none'}|blind={blind}"
            summary[name]={
                "n":len(group),
                "accuracy":statistics.mean(x["correct"] for x in group),
                "future_rmse":statistics.mean(x["future_rmse"] for x in group),
                "avg_granted":statistics.mean(x["granted_count"] for x in group),
                "avg_refused":statistics.mean(x["refused_count"] for x in group),
                "avg_energy":statistics.mean(x["energy"] for x in group),
                "avg_true_channel_probability":statistics.mean(x["posterior_true"] for x in group),
            }
        for key,value in summary.items():
            if "blind=True" in key:
                assert abs(value["avg_true_channel_probability"]-.25)<1e-10,key
        results[profile]={"summary":summary,"total_episodes":len(runs)}
    return {
        "status":"PASS",
        "scope":"programmed endogenous runtime choice, Skin gate and rejection; not autonomous creation of questions",
        "unit_tests":"ten boundary controls must pass",
        "seed_count":seeds,"results":results
    }


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--seeds",type=int,default=8)
    parser.add_argument("--test-only",action="store_true")
    parser.add_argument("--out",default=None)
    args=parser.parse_args()
    assert 1<=args.seeds<=50
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(InquiryBoundaryTests)
    test_result=unittest.TextTestRunner(verbosity=1).run(suite)
    if not test_result.wasSuccessful():
        raise SystemExit(1)
    if args.test_only:
        return
    output=benchmark(args.seeds)
    out=Path(args.out) if args.out else Path(__file__).resolve().parents[1]/"Reports"/"core_skin_inquiry.json"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(output,indent=2)+"\n")
    print("PASS",sum(v["total_episodes"] for v in output["results"].values()),"episodes")
    for profile,grp in output["results"].items():
        print("\n",profile)
        for k,v in grp["summary"].items():
            if "blind=False" in k:
                print(k,"acc",round(v["accuracy"],3),"rmse",round(v["future_rmse"],5),
                      "grant",round(v["avg_granted"],2),"refused",round(v["avg_refused"],2))
    print("OUTPUT",out)


if __name__=="__main__":
    main()
