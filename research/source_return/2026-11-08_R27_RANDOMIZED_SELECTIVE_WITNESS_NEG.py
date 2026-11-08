#!/usr/bin/env python3
"""Eik kilde-retur 2026-11-08: randomized interventions + selective witness loss.
Isolated test using real R27 CoreCandidate/AffordanceSkin SQLite journals.
No UI, messages, physical sensors, production DB or network writes.
"""
from __future__ import annotations
import hashlib, hmac, json, random, sqlite3, sys, tempfile, time
from pathlib import Path
from collections import Counter

BASE=Path("/home/olliver/GTRCM-newborn-bootstrap/core-questions")
sys.path[:0]=[str(BASE),str(BASE/"r27_local_play")]
from r27_core_candidate import CoreCandidate, Refused, SITES, canonical, sha, confirm_core_action, confirm_core_receipt
from nursery_affordances import AffordanceSkin, digest

KEY=b"eik-r27-isolated-selection-witness-v1"
LAYOUT_SHA=sha(AffordanceSkin.CONTACT_REGIONS)
BLOCKS=8
N=BLOCKS*2

class ProbeCore(CoreCandidate):
    def __init__(self,path,seed):
        super().__init__(path)
        rng=random.Random(seed)
        self.assignments=[]
        for block in range(BLOCKS):
            flip=rng.getrandbits(1)
            self.assignments.extend((SITES[flip],SITES[1-flip]))
        with self.con:
            self.con.execute("""CREATE TABLE IF NOT EXISTS refusals(
                event_id TEXT PRIMARY KEY, reason TEXT NOT NULL, action_sha TEXT NOT NULL)""")
            self.con.execute("INSERT INTO log(event,detail) VALUES(?,?)",
                             ("Core_precommitted_randomized_schedule",
                              canonical({"seed":seed,"assignments":self.assignments})))
    def pending(self):
        return self.con.execute("""SELECT id FROM actions WHERE effect_json IS NULL
            AND id NOT IN (SELECT event_id FROM refusals) LIMIT 1""").fetchone()
    def next_probe(self):
        if self.pending() or len(self.events())>=N:
            raise Refused("pending action or bounded probe budget exhausted")
        idx=len(self.events())
        a={"event_id":f"CORE-R27SEL-{idx+1:04d}",
           "source":"r27_eik_core_randomized_witness_selection_holdout",
           "action":"reach","motor":{"x":self.assignments[idx],"y":0.5},
           "sequence":idx+1,"block":idx//2,"slot":idx%2,
           "mode":"core_precommitted_randomized_probe"}
        with self.con:
            self.con.execute("INSERT INTO actions(id,action_json,action_sha,created) VALUES(?,?,?,?)",
                             (a["event_id"],canonical(a),sha(a),time.time()))
            self.con.execute("INSERT INTO log(event,detail) VALUES(?,?)",
                             ("Core_authored_reach",canonical({"event_id":a["event_id"],"sha":sha(a)})))
        return a
    def receive_or_abstain(self,action,effect,skin_db,witness):
        if not valid_witness(witness,action,effect):
            with self.con:
                self.con.execute("INSERT INTO refusals VALUES(?,?,?)",
                                 (action["event_id"],"missing_or_invalid_effect_witness",sha(action)))
                self.con.execute("INSERT INTO log(event,detail) VALUES(?,?)",
                                 ("Core_abstained_unwitnessed",canonical({"event_id":action["event_id"]})))
            return None
        return self.observe(action["event_id"],effect,skin_db)
    def audited_ready(self):
        # Conservative gate: every randomized pair must have two witnessed
        # observations under the same attested block context.
        if self.pending() or len(self.events())!=N: return False
        if self.con.execute("SELECT COUNT(*) FROM refusals").fetchone()[0]: return False
        rows=self.events()
        for block in range(BLOCKS):
            pair=rows[2*block:2*block+2]
            if {json.loads(r["action_json"])["motor"]["x"] for r in pair}!=set(SITES):
                return False
            if any(not r["effect_json"] for r in pair): return False
            types={json.loads(r["action_json"])["motor"]["x"]:json.loads(r["effect_json"])["type"] for r in pair}
            if types[0.5]!="simulated_light_state" or types[1.5]!="simulated_tone_pulse":
                return False
        return self.ready_for_play()

def signed_witness(action,effect):
    p={"event_id":action["event_id"],"action_sha":sha(action),
       "effect_sha":sha(effect),"layout_sha":LAYOUT_SHA,
       "block":action["block"],"stage":"at_effect"}
    return {"payload":p,"mac":hmac.new(KEY,canonical(p).encode(),hashlib.sha256).hexdigest()}

def valid_witness(w,a,e):
    if not isinstance(w,dict) or not isinstance(w.get("payload"),dict):return False
    expected=signed_witness(a,e)
    return (w["payload"]==expected["payload"] and
            hmac.compare_digest(str(w.get("mac","")),expected["mac"]))

class ClockNullSkin(AffordanceSkin):
    """Null: both motors yield the same exogenous effect within each block."""
    def touch(self,a,verify_journal):
        if not verify_journal(a): raise Refused("not a Core action")
        button=self.hit(a)
        effect=({"type":"simulated_light_state","state":1}
                if a["block"]%2==0 else {"type":"simulated_tone_pulse","pulse":1})
        with self.db:
            self.db.execute("""INSERT INTO touches(event_id,button,core_hash,effect_json,effect_sha,created)
                 VALUES(?,?,?,?,?,?)""",
                 (a["event_id"],button,digest(a),canonical(effect),digest(effect),time.time()))
            self._log(a["event_id"],"Skin_effect_produced",
                      {"button":button,"skin_layout":self.LAYOUT_REV,"effect_sha":digest(effect)})
        return effect

def run(world,seed,selective=False):
    with tempfile.TemporaryDirectory(prefix="eik_r27_sel_") as td:
        cp,sp=Path(td)/"core.sqlite3",Path(td)/"skin.sqlite3"
        core=ProbeCore(cp,seed)
        skin=(AffordanceSkin if world=="causal" else ClockNullSkin)(sp,enabled=("light","sound"))
        accepted=refused=0
        try:
            for i in range(N):
                a=core.next_probe()
                assert confirm_core_action(cp,a)
                e=skin.touch(a,lambda x:confirm_core_action(cp,x))
                w=signed_witness(a,e)
                if i==0:
                    assert valid_witness(w,a,e)
                    assert not valid_witness(None,a,e)
                    bad=json.loads(json.dumps(w))
                    bad["payload"]["effect_sha"]="0"*64
                    assert not valid_witness(bad,a,e)
                    bad2=json.loads(json.dumps(w))
                    bad2["mac"]="0"*64
                    assert not valid_witness(bad2,a,e)
                should_keep=(not selective or
                    (a["motor"]["x"]==0.5 and e["type"]=="simulated_light_state") or
                    (a["motor"]["x"]==1.5 and e["type"]=="simulated_tone_pulse"))
                receipt=core.receive_or_abstain(a,e,sp,w if should_keep else None)
                if receipt:
                    assert confirm_core_receipt(cp,receipt)
                    assert skin.acknowledge_local(a["event_id"],receipt,
                           lambda r:confirm_core_receipt(cp,r))=="acknowledged"
                    accepted+=1
                else:
                    assert not should_keep
                    assert core.events()[-1]["effect_json"] is None
                    refused+=1
            assert not core.pending()
            assert accepted+refused==N
            return {"ready_r27_complete_case":core.ready_for_play(),
                    "ready_audited":core.audited_ready(),
                    "observed":accepted,"abstained":refused,
                    "samples":{str(k):v for k,v in core.samples().items()},
                    "predicted_light":{str(k):v for k,v in core.predict("simulated_light_state")["probs_by_motor"].items()},
                    "schedule":core.assignments,
                    "observed_effects":[json.loads(r["effect_json"])["type"] if r["effect_json"] else None
                                        for r in core.events()]}
        finally:
            skin.close();core.close()

def main():
    records=[]
    for seed in range(16):
        causal=run("causal",seed)
        null_full=run("clock_null",seed)
        null_selected=run("clock_null",seed,selective=True)
        assert causal["schedule"]==null_full["schedule"]==null_selected["schedule"]
        assert (causal["ready_r27_complete_case"],causal["ready_audited"])==(True,True)
        assert (null_full["ready_r27_complete_case"],null_full["ready_audited"])==(False,False)
        assert (null_selected["ready_r27_complete_case"],null_selected["ready_audited"])==(True,False)
        assert (null_selected["observed"],null_selected["abstained"])==(8,8)
        assert causal["observed"]==null_full["observed"]==16
        assert causal["abstained"]==null_full["abstained"]==0
        records.append((causal,null_full,null_selected))
    a,b,c=records[0]
    print(json.dumps({"date":"2026-11-08","seeds":len(records),
        "contacts_per_case":16,"cases_per_seed":3,
        "causal_full":{"r27_ready_count":16,"audited_ready_count":16,"example":{k:a[k] for k in ("observed","abstained","samples","predicted_light")}},
        "clock_null_full":{"r27_ready_count":0,"audited_ready_count":0,"example":{k:b[k] for k in ("observed","abstained","samples","predicted_light")}},
        "clock_null_selectively_unwitnessed":{"r27_ready_count":16,"audited_ready_count":0,
             "example":{k:c[k] for k in ("observed","abstained","samples","predicted_light")}},
        "negative_witness_controls":{"missing":True,"tampered_effect_sha":True,"invalid_mac":True},
        "result":"randomization and valid signed witnesses do not prevent selection bias when the witness mechanism hides action/outcome-discordant events; R27 complete-case readiness is false positive; conservative complete-pair audit abstains",
        "limitations":"constructed outcome-dependent witness availability; auditor uses full planned schedule and refuses all missing; deterministic PRNG within Core subclass; synthetic Skin, not physical sensor; original R27 and production Core unchanged",
        "passed":True},ensure_ascii=False,indent=2))
if __name__=="__main__":main()

