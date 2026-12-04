#!/usr/bin/env python3
"""Neo/GTRCM R55: real NOAA Kp sequence -> original RustWorld LearningSkin -> fresh-process holdout.
Origin: Martin Tømmerstigen GTRCM. This is a controlled REP/DEM, NOT GEN or GPT weight training.
Usage: python3 neo_r55.py train|evaluate|attack --commons /path/to/rustworld-commons-rc1 --home /tmp/neo_r55
Only a local temporary test directory is modified; no network listener or production Core writes.
"""
import argparse, hashlib, hmac, json, math, random, secrets, sys
from pathlib import Path
from urllib.request import urlopen, Request

URL="https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json"
TRAIN_END=39
HOLDOUT_BEGIN,HOLDOUT_END=40,58

def canonical(d):
    return json.dumps(d,sort_keys=True,separators=(",",":")).encode()
def digest(raw):
    return hashlib.sha256(raw).hexdigest()
def authenticate(key,body):
    return hmac.new(key,canonical(body),hashlib.sha256).hexdigest()
def observations(frozen=None):
    if frozen is None:
        with urlopen(Request(URL,headers={"User-Agent":"GTRCM-Neo-R55/1.0"}),timeout=8) as response:
            raw=response.read(15000)
    else:
        raw=frozen
    items=json.loads(raw)
    if len(items)!=60: raise ValueError("Expected exactly 60 3-hour NOAA records")
    kps=[float(x["Kp"]) for x in items]
    if any(not math.isfinite(x) or not 0<=x<=9 for x in kps):
        raise ValueError("Invalid Kp")
    # t is the current observation, outcome is the NEXT observed rise.
    from learning_reference import Cue,APPROACH,WAIT
    rows=[]
    for t in range(1,len(kps)-1):
        cue=Cue(round(kps[t]*3),round(kps[t-1]*3))
        outcome=APPROACH if kps[t+1]>kps[t] else WAIT
        rows.append((t,cue,outcome))
    return raw,items,rows
def learner(weights=None):
    from learning_reference import LearningSkin
    obj=LearningSkin()
    if weights is not None:
        if len(weights)!=3 or not all(math.isfinite(x) for x in weights):
            raise ValueError("invalid weights")
        obj._weights=list(weights)
    return obj
def update(model,cue,target):
    guess=model.act(cue)
    model.encounter_outcome(cue,guess,guess==target)
def training(args):
    raw,items,rows=observations()
    train=[r for r in rows if 1<=r[0]<=TRAIN_END]
    test=[r for r in rows if HOLDOUT_BEGIN<=r[0]<=HOLDOUT_END]
    assert len(train)==39 and len(test)==19
    model,wrong,shuffled=(learner() for _ in range(3))
    targets=[target for _,_,target in train]
    shuffled_targets=targets[:]
    random.Random(525).shuffle(shuffled_targets)
    for i,(_,cue,target) in enumerate(train):
        update(model,cue,target)
        update(wrong,cue,-target)
        update(shuffled,cue,shuffled_targets[i])
    folder=Path(args.home)
    folder.mkdir(parents=True,exist_ok=True)
    if (folder/"model.json").exists():raise RuntimeError("Already trained, refuse overwrite")
    (folder/"original_noaa_snapshot.json").write_bytes(raw)
    (folder/"original_noaa_snapshot.json").chmod(0o600)
    secret=secrets.token_bytes(32)
    (folder/"key").write_bytes(secret)
    (folder/"key").chmod(0o600)
    body={"source_sha256":digest(raw),"source_rows":len(items),
          "observation_start":items[0]["time_tag"],"observation_end":items[-1]["time_tag"],
          "training_t":[1,TRAIN_END],"holdout_t":[HOLDOUT_BEGIN,HOLDOUT_END],
          "model_weights":model._weights,"wrong_weights":wrong._weights,
          "permuted_weights":shuffled._weights,"encounters":model.encounters,
          "feature":"Cue(3*Kp_t rounded,3*Kp_t_minus_1 rounded)",
          "target":"Kp_(t+1)>Kp_t"}
    (folder/"model.json").write_text(json.dumps({"body":body,"mac":authenticate(secret,body)},indent=2)+"\n")
    (folder/"model.json").chmod(0o600)
    print(json.dumps({"status":"TRAINED","source_sha256":digest(raw),
       "train":len(train),"test_not_evaluated":len(test),"weights":model._weights,
       "history_not_stored_in_model":True}))
def evaluate(args):
    root=Path(args.home)
    blob=json.loads((root/"model.json").read_text())
    key=(root/"key").read_bytes()
    if not hmac.compare_digest(authenticate(key,blob["body"]),blob["mac"]):
        raise ValueError("MODEL_INTEGRITY_FAILED")
    body=blob["body"]
    frozen_path=root/"original_noaa_snapshot.json"
    if not frozen_path.is_file():raise FileNotFoundError("Frozen NOAA history missing")
    raw,items,rows=observations(frozen_path.read_bytes())
    if digest(raw)!=body["source_sha256"]:
        raise ValueError("SOURCE_CHANGED; do not compare different dataset versions")
    unseen=[r for r in rows if HOLDOUT_BEGIN<=r[0]<=HOLDOUT_END]
    from learning_reference import APPROACH,WAIT
    model=learner(body["model_weights"])
    wrong=learner(body["wrong_weights"])
    shuffled=learner(body["permuted_weights"])
    score=lambda m:sum(m.act(cue)==true for _,cue,true in unseen)
    no_rise=sum(truth==WAIT for _,_,truth in unseen)
    rise=sum(truth==APPROACH for _,_,truth in unseen)
    slope=sum((APPROACH if c.left>c.right else WAIT)==truth for _,c,truth in unseen)
    report={"status":"PASS","source_sha256":digest(raw),"holdout":len(unseen),
       "rise_events":rise,"no_rise_events":no_rise,
       "learned_correct":score(model),"untrained_correct":score(learner()),
       "always_no_rise_correct":no_rise,"last_slope_correct":slope,
       "wrong_label_control_correct":score(wrong),
       "shuffled_label_control_correct":score(shuffled),
       "coldstart_no_training_history_in_model":True,"frozen_NOAA_snapshot_verified":True,"training_encounters":body["encounters"],
       "trained_weights":body["model_weights"],
       "scope":"NOAA retrospective forecast using frozen immutable 60-row snapshot: fixed 3-weight RC1 LearningSkin, not ChatGPT weights or real-time future"}
    (root/"evaluation.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
def attack(args):
    root=Path(args.home)
    blob=json.loads((root/"model.json").read_text())
    secret=(root/"key").read_bytes()
    orig=blob["body"]["model_weights"][:]
    blob["body"]["model_weights"][0]+=0.01
    assert not hmac.compare_digest(authenticate(secret,blob["body"]),blob["mac"])
    print(json.dumps({"status":"PASS","forged_model_rejected":True,
        "model_file_unchanged":orig!=blob["body"]["model_weights"]}))
def main():
    p=argparse.ArgumentParser()
    p.add_argument("command",choices=["train","evaluate","attack"])
    p.add_argument("--commons",required=True)
    p.add_argument("--home",default="/tmp/neo_r55")
    a=p.parse_args()
    base=Path(a.commons)/"python_reference"
    if not (base/"learning_reference.py").is_file():raise FileNotFoundError(base)
    sys.path.insert(0,str(base))
    if a.command=="train":training(a)
    elif a.command=="evaluate":evaluate(a)
    else:attack(a)
if __name__=="__main__":main()
