#!/usr/bin/env python3
"""Eik source-return: effect-time witness does not identify action causality.
Isolated R27 CoreCandidate fork, two Skin worlds; no UI/network/production writes.
"""
from __future__ import annotations
import hashlib, hmac, json, sqlite3, sys, tempfile, time
from pathlib import Path
BASE=Path("/home/olliver/GTRCM-newborn-bootstrap/core-questions")
sys.path[:0]=[str(BASE),str(BASE/"r27_local_play")]
from r27_core_candidate import CoreCandidate, Refused, SITES, canonical, sha, confirm_core_action, confirm_core_receipt
from nursery_affordances import AffordanceSkin, digest
KEY=b"eik-isolated-event-witness-demo-key"
LAYOUT=(("light",0.,1.),("sound",1.,2.),("chat",2.,3.))
LAYOUT_HASH=sha(LAYOUT)

class WitnessCore(CoreCandidate):
    def next_probe(self,x):
        if self.pending() or len(self.events())>=12 or x not in SITES:
            raise Refused("invalid experimental probe")
        n=len(self.events())+1
        a={"event_id":f"CORE-R27W-{n:04d}","source":"r27_event_witness_holdout",
           "action":"reach","motor":{"x":x,"y":0.5},"sequence":n,
           "mode":"witnessed_experimental_probe"}
        with self.con:
            self.con.execute("INSERT INTO actions(id,action_json,action_sha,created) VALUES(?,?,?,?)",
                             (a["event_id"],canonical(a),sha(a),time.time()))
        return a
    def request_witness(self,action):
        req={"event_id":action["event_id"],"action_sha":sha(action),"stage":"at_effect",
             "layout_sha":LAYOUT_HASH}
        with self.con:
            self.con.execute("INSERT INTO log(event,detail) VALUES(?,?)",("Core_requested_effect_witness",canonical(req)))
        return req
    def observe_witnessed(self,action,effect,skin_path,witness):
        if not valid_witness(witness,action,effect):
            raise Refused("no valid effect-time witness")
        return self.observe(action["event_id"],effect,skin_path)

def signed_witness(req, effect):
    p={**req,"effect_sha":sha(effect)}
    return {"payload":p,"mac":hmac.new(KEY,canonical(p).encode(),hashlib.sha256).hexdigest()}

def valid_witness(w,a,e):
    if not isinstance(w,dict) or not isinstance(w.get("payload"),dict):return False
    p=w["payload"]
    if p!={"event_id":a["event_id"],"action_sha":sha(a),"stage":"at_effect",
           "layout_sha":LAYOUT_HASH,"effect_sha":sha(e)}:return False
    return hmac.compare_digest(str(w.get("mac","")),
        hmac.new(KEY,canonical(p).encode(),hashlib.sha256).hexdigest())

class ClockSkin(AffordanceSkin):
    """Null: time index, not motor, selects effect; still authentic Skin journal."""
    def touch(self,a,verify_journal):
        if not verify_journal(a):raise Refused("not a Core action")
        n=a["sequence"]
        button=self.hit(a)
        effect=({"type":"simulated_light_state","state":((n+1)//2)%2} if n%2==1
                else {"type":"simulated_tone_pulse","pulse":1})
        # n=1->1, n=3->0, n=5->1, etc. No dependence on motor.
        with self.db:
            self.db.execute("""INSERT INTO touches(event_id,button,core_hash,effect_json,effect_sha,created)
                            VALUES(?,?,?,?,?,?)""",
                (a["event_id"],button,digest(a),canonical(effect),digest(effect),time.time()))
            self._log(a["event_id"],"Skin_effect_produced",
                      {"button":button,"skin_layout":self.LAYOUT_REV,"effect_sha":digest(effect)})
        return effect

def normalized_core(core):
    return [tuple(r[k] for k in ("id","action_json","action_sha","effect_json","effect_sha","receipt_sha"))
            for r in core.events()]
def normalized_skin(skin):
    return [tuple(r) for r in skin.db.execute(
        "SELECT event_id,button,core_hash,effect_json,effect_sha,local_receipt_sha FROM touches ORDER BY rowid")]

def run(world):
    with tempfile.TemporaryDirectory(prefix="eik_r27_effect_witness_") as td:
        cp,sp=Path(td)/"core.db",Path(td)/"skin.db"
        core=WitnessCore(cp)
        skin=(AffordanceSkin if world=="causal" else ClockSkin)(sp,enabled=("light","sound"))
        witnesses=[];controls=None
        try:
            # The causal world's layout is fixed for the full experiment.
            assert skin.CONTACT_REGIONS==LAYOUT
            for i in range(12):
                x=SITES[i%2]
                action=core.next_probe(x)
                assert confirm_core_action(cp,action)
                req=core.request_witness(action)
                effect=skin.touch(action,lambda a:confirm_core_action(cp,a))
                witness=signed_witness(req,effect)
                if i==0:
                    stale={"payload":dict(witness["payload"]),"mac":witness["mac"]}
                    stale["payload"]["stage"]="pre_touch"
                    contrad={"payload":dict(witness["payload"]),"mac":witness["mac"]}
                    contrad["payload"]["effect_sha"]="0"*64
                    bad_sig={"payload":dict(witness["payload"]),"mac":"0"*64}
                    controls={"missing":not valid_witness(None,action,effect),
                              "stale":not valid_witness(stale,action,effect),
                              "contradictory":not valid_witness(contrad,action,effect),
                              "bad_signature":not valid_witness(bad_sig,action,effect)}
                    assert all(controls.values())
                    for bad in (None,stale,contrad,bad_sig):
                        try:core.observe_witnessed(action,effect,sp,bad)
                        except Refused:pass
                        else:raise AssertionError("invalid witness accepted")
                    assert core.pending() and core.events()[0]["effect_json"] is None
                receipt=core.observe_witnessed(action,effect,sp,witness)
                assert confirm_core_receipt(cp,receipt)
                assert skin.acknowledge_local(action["event_id"],receipt,
                    lambda r:confirm_core_receipt(cp,r))=="acknowledged"
                witnesses.append(witness)
            assert not core.pending() and core.ready_for_play()
            return {"core_rows":normalized_core(core),"skin_rows":normalized_skin(skin),
                    "witnesses":witnesses,"controls":controls,
                    "ready":core.ready_for_play(),
                    "predicted_light":core.predict("simulated_light_state")["probs_by_motor"]}
        finally:skin.close();core.close()

def forced_first_effect(world,x):
    # Genuine alternate contact under the same initial state and sequence.
    with tempfile.TemporaryDirectory(prefix="eik_r27_forced_contact_") as td:
        cp,sp=Path(td)/"core.db",Path(td)/"skin.db"
        core=WitnessCore(cp)
        skin=(AffordanceSkin if world=="causal" else ClockSkin)(sp,enabled=("light","sound"))
        try:
            action=core.next_probe(x)
            req=core.request_witness(action)
            effect=skin.touch(action,lambda a:confirm_core_action(cp,a))
            witness=signed_witness(req,effect)
            core.observe_witnessed(action,effect,sp,witness)
            return effect["type"]
        finally:skin.close();core.close()

def main():
    causal,null=run("causal"),run("clock_null")
    for key in ("core_rows","skin_rows","witnesses","ready","predicted_light"):
        assert causal[key]==null[key],f"observed difference: {key}"
    assert all(causal["controls"].values()) and all(null["controls"].values())
    # Intervene on the first motor action, holding the sequence number fixed.
    cf={"causal":forced_first_effect("causal",1.5),
        "clock_null":forced_first_effect("clock_null",1.5)}
    assert cf=={"causal":"simulated_tone_pulse","clock_null":"simulated_light_state"}
    print(json.dumps({
        "date":"2026-11-08","worlds":["causal_motor","clock_null"],
        "events_per_world":12,
        "identical_semantic_core_journal":True,
        "identical_semantic_skin_journal":True,
        "identical_signed_at_effect_witnesses":True,
        "both_r27_ready":causal["ready"],
        "predicted_light":causal["predicted_light"],
        "negative_witness_controls":causal["controls"],
        "counterfactual_first_event_forced_motor_1_5":cf,
        "limits":"synthetic correlated action schedule; effect-time witness generated by toy attestor, not independent physical sensor; R27 subclass, not production Core",
        "passed":True},indent=2,ensure_ascii=False))
if __name__=="__main__":main()
