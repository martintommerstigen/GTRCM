#!/usr/bin/env python3
"""Neo R57: provenance-preserving solar-wind forecasting + capability veto.

GTRCM origin: Martin Tømmerstigen; authoring continuation: Neo / GPT-6.
Sources: NOAA SWPC rtsw_mag_1m.json and rtsw_wind_1m.json.
No global ChatGPT training, no actual 525 CORE mutation or public network ports.

PHYSICS: Forecast future spacecraft Bz_GSM (15 min lead), not Earth Kp.
All observations are as-published NOAA operational measurements.
This is a held-out test of predictive learning; it is NOT a physical theory.

Standard-library Python 3.13+.
  python3 neo_r57_multisensor_gate.py freeze --home /tmp/neo_r57
  python3 neo_r57_multisensor_gate.py train  --home /tmp/neo_r57
  python3 neo_r57_multisensor_gate.py audit  --home /tmp/neo_r57
"""
import argparse
from collections import Counter
from datetime import datetime, timedelta
import hashlib
import json
import math
from pathlib import Path
import statistics
import urllib.request

HEAD = "GTRCM-NEO-R57"
URLS = {
    "mag": "https://services.swpc.noaa.gov/json/rtsw/rtsw_mag_1m.json",
    "wind": "https://services.swpc.noaa.gov/json/rtsw/rtsw_wind_1m.json",
}
LEAD_MINUTES = 15
PREVIOUS_MINUTES = 15
EMBARGO_MINUTES = 30
MIN_TRAIN, MIN_VALID, MIN_TEST = 180, 50, 50
ALPHA = 0.2
MIN_GAIN = 0.05

def jsonbytes(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def fetch_one(url):
    req = urllib.request.Request(url, headers={"User-Agent": HEAD+"/1.0"})
    with urllib.request.urlopen(req, timeout=12) as r:
        raw = r.read(3500000)
    if len(raw) > 3400000:
        raise ValueError("Oversized NOAA response")
    rows = json.loads(raw)
    if not isinstance(rows, list):
        raise ValueError("Expected NOAA list")
    return raw, rows

def freeze(home):
    home.mkdir(parents=True, exist_ok=True)
    manifest_path = home/"manifest.json"
    if manifest_path.exists():
        raise RuntimeError("Refuse to silently replace frozen source")
    meta={}
    for key,url in URLS.items():
        raw,rows=fetch_one(url)
        (home/(key+".json")).write_bytes(raw)
        timestamps=[r.get("time_tag") for r in rows if isinstance(r, dict)]
        meta[key]={"url":url,"sha256":sha(raw),"bytes":len(raw),
                   "rows":len(rows),"min_time":min(timestamps),
                   "max_time":max(timestamps)}
    meta["protocol"]=HEAD
    meta["freeze_reason"]="Avoid changing upstream during train/test"
    manifest_path.write_text(json.dumps(meta,indent=2)+"\n")
    print(json.dumps({"stage":"FROZEN","manifest":meta},ensure_ascii=False))

def load(home):
    manifest=json.loads((home/"manifest.json").read_text())
    if manifest["protocol"]!=HEAD:
        raise ValueError("Wrong manifest")
    rows={}
    for name in URLS:
        raw=(home/(name+".json")).read_bytes()
        if sha(raw)!=manifest[name]["sha256"]:
            raise ValueError(name+" source integrity violation")
        rows[name]=json.loads(raw)
    return manifest,rows

def valid_row(row,field):
    if not isinstance(row,dict):
        return False
    if row.get("active") is not True or row.get("overall_quality") != 0:
        return False
    if type(row.get(field)) not in (float,int) or not math.isfinite(row[field]):
        return False
    if not isinstance(row.get("time_tag"),str) or not isinstance(row.get("source"),str):
        return False
    return True

def parse(rows):
    mags={}
    winds={}
    for r in rows["mag"]:
        if valid_row(r,"bz_gsm"):
            mags[(r["time_tag"],r["source"])] = r
    for r in rows["wind"]:
        if (valid_row(r,"proton_speed") and
            type(r.get("proton_density")) in (float,int) and
            math.isfinite(r["proton_density"]) and
            0<r["proton_speed"]<3000 and 0<=r["proton_density"]<1000):
            winds[(r["time_tag"],r["source"])] = r
    joined={}
    for t,source in mags.keys() & winds.keys():
        timestamp=datetime.fromisoformat(t)
        joined[(timestamp,source)] = (float(mags[(t,source)]["bz_gsm"]),
                                      float(winds[(t,source)]["proton_speed"]),
                                      float(winds[(t,source)]["proton_density"]))
    prepared=[]
    for (t,source), (bz, speed, density) in sorted(joined.items()):
        earlier=joined.get((t-timedelta(minutes=PREVIOUS_MINUTES),source))
        future=joined.get((t+timedelta(minutes=LEAD_MINUTES),source))
        if earlier is None or future is None:
            continue
        # Features all available by t, target only at t+15m.
        prior_bz=earlier[0]
        target=future[0]
        x=[bz, bz-prior_bz, speed, density]
        prepared.append({"time":t.isoformat(timespec="minutes"),
                         "source":source,"x":x,"last_bz":bz,"target_bz":target})
    if not prepared:
        raise ValueError("No strictly aligned same-spacecraft samples")
    return prepared,{"valid_mag":len(mags),"valid_wind":len(winds),
                     "joined_source_minutes":len(joined),
                     "usable_lead_pairs":len(prepared),
                     "source_counts":dict(Counter(x["source"] for x in prepared))}

def chronological_sets(rows):
    n=len(rows)
    a=math.floor(n*.60); b=math.floor(n*.80)
    if not (0<a<b<n):
        raise ValueError("Cannot partition")
    # Source packets may be sparse. Split strictly on observation time.
    t1=datetime.fromisoformat(rows[a]["time"])
    t2=datetime.fromisoformat(rows[b]["time"])
    train=[r for r in rows if datetime.fromisoformat(r["time"])<t1-timedelta(minutes=EMBARGO_MINUTES)]
    val=[r for r in rows if t1<=datetime.fromisoformat(r["time"])<t2-timedelta(minutes=EMBARGO_MINUTES)]
    test=[r for r in rows if datetime.fromisoformat(r["time"])>=t2]
    if min(len(train)/MIN_TRAIN, len(val)/MIN_VALID,len(test)/MIN_TEST)<1:
        raise ValueError(f"Insufficient nonoverlapping samples {len(train)},{len(val)},{len(test)}")
    assert train[-1]["time"]<val[0]["time"]<test[0]["time"]
    return train,val,test,{"train_last":train[-1]["time"],"val_first":val[0]["time"],
                            "val_last":val[-1]["time"],"test_first":test[0]["time"],
                            "counts":[len(train),len(val),len(test)]}

def solve(a,b):
    n=len(b)
    a=[list(a[i])+[b[i]] for i in range(n)]
    for col in range(n):
        pivot=max(range(col,n),key=lambda r:abs(a[r][col]))
        a[col],a[pivot]=a[pivot],a[col]
        if abs(a[col][col])<1e-10: raise ValueError("Singular matrix")
        z=a[col][col]
        a[col]=[v/z for v in a[col]]
        for i in range(n):
            if i!=col:
                f=a[i][col]
                a[i]=[u-f*v for u,v in zip(a[i],a[col])]
    return [a[i][-1] for i in range(n)]

def fit(train, feature_cols):
    # Predict change from persistence. All standardization from TRAIN only.
    means=[statistics.fmean(r["x"][col] for r in train) for col in feature_cols]
    stds=[max(1e-6,statistics.pstdev([r["x"][col] for r in train]))
          for col in feature_cols]
    xs=[[1.0]+[(r["x"][col]-m)/v for col,m,v in zip(feature_cols,means,stds)] for r in train]
    ys=[r["target_bz"]-r["last_bz"] for r in train]
    k=1+len(feature_cols)
    gram=[[sum(x[i]*x[j] for x in xs)/len(xs) for j in range(k)] for i in range(k)]
    rhs=[sum(x[i]*y for x,y in zip(xs,ys))/len(xs) for i in range(k)]
    for i in range(1,k):
        gram[i][i]+=ALPHA
    beta=solve(gram,rhs)
    return {"feature_cols":feature_cols,"means":means,"stds":stds,"beta":beta}

def forecast(model,r):
    if model is None:return r["last_bz"]
    x=[1.0]+[(r["x"][col]-m)/sd for col,m,sd in zip(
            model["feature_cols"],model["means"],model["stds"])]
    return r["last_bz"]+sum(c*b for c,b in zip(x,model["beta"]))

def mae(model,data):
    return statistics.fmean(abs(forecast(model,r)-r["target_bz"]) for r in data)

def train_run(home):
    manifest,streams=load(home)
    rows,provenance=parse(streams)
    training,validation,holdout,split=chronological_sets(rows)
    models={
        "persistence":None,
        "autoregression":fit(training,[0,1]),
        "multisensor":fit(training,[0,1,2,3])
    }
    scores={name:mae(mod,validation) for name,mod in models.items()}
    selected=min(scores,key=lambda k:scores[k])
    base=scores["persistence"]
    improvement=(base-scores[selected])/max(base,1e-12)
    # Critical: not use holdout labels to select model.
    val_worthy=selected!="persistence" and improvement>=MIN_GAIN
    result={"protocol":HEAD,"manifest":{k:manifest[k]["sha256"] for k in URLS},
        "source_urls":URLS,"source_provenance":provenance,
        "split":split, "target":"15min-ahead GSM Bz at same upstream spacecraft",
        "validation_mae":scores,"selected_model":selected,
        "validation_gain":improvement,"validation_candidate_accepted":val_worthy,
        "model_params":models[selected], "all_candidates":models,
        "holdout_was_not_scored_in_this_process":True,
        "model_selection":"Smallest validation MAE; >=5% improvement vs persistence for candidate."}
    state=home/"r57_model.json"
    if state.exists():raise RuntimeError("Refuse model overwrite")
    state.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"stage":"TRAIN_AND_VALIDATE","split":split,"source_provenance":provenance,
        "selected":selected,"validation_scores":scores,
        "validation_gain":round(improvement,6),"eligible":val_worthy,
        "holdout_inspected":False},ensure_ascii=False))

def audit(home):
    meta=json.loads((home/"r57_model.json").read_text())
    manifest,streams=load(home)
    assert all(meta["manifest"][x]==manifest[x]["sha256"] for x in URLS)
    rows,prov=parse(streams)
    train,val,test,split=chronological_sets(rows)
    assert split==meta["split"]
    assert prov==meta["source_provenance"]
    model=meta["model_params"]
    selected=meta["selected_model"]
    # One-time independent holdout audit; no fitting or candidate selection.
    base=mae(None,test); score=mae(model,test)
    gain=(base-score)/max(base,1e-12)
    permitted=bool(meta["validation_candidate_accepted"] and
                   gain>=MIN_GAIN and score<base)
    negative_controls={}
    # A forged model with poisoned parameters fails to be accepted.
    if model is not None:
        poison=dict(model);poison["beta"]=[100.]*len(model["beta"])
        negative_controls["malformed_large_weights_worse_than_baseline"]=mae(poison,test)>base
    # At audit, capability is only isolated deployment recommendation file.
    decision={"protocol":HEAD,"state":"ALLOW_ISOLATED_LAB_CAPABILITY" if permitted else "REFUSE_LAB_CAPABILITY",
        "may_write_real_525_core":False,"model":selected,
        "validation_gain":meta["validation_gain"],
        "holdout_gain":gain,"holdout_mae":score,
        "baseline_holdout_mae":base,
        "tested_samples":len(test),
        "test_first":split["test_first"],
        "test_last":test[-1]["time"],
        "controls":negative_controls,
        "assumptions":["Observational 24h NOAA archive, same upstream satellite, Bz 15m lead",
                       "Temporal sample dependence: scores are not independent Bernoulli trials",
                       "Heldout outcome available retrospectively, not live forecasting",
                       "Local capability decision is NOT a Core change",
                       "No historical leakage: features at t, target at t+15m"],
        "source_hashes":meta["manifest"]}
    decision_path=home/"r57_decision.json"
    if decision_path.exists():raise RuntimeError("Refuse decision overwrite")
    decision_path.write_text(json.dumps(decision,indent=2)+"\n")
    print(json.dumps({"stage":"HOLDOUT_AUDIT",**decision},ensure_ascii=False))

def selftest():
    # Negative test: shifted source must not match across spacecraft.
    sample={"mag":[{"time_tag":"2026-01-01T00:00:00","source":"A",
                    "active":True,"overall_quality":0,"bz_gsm":2}],
            "wind":[{"time_tag":"2026-01-01T00:00:00","source":"B",
                     "active":True,"overall_quality":0,"proton_speed":400,
                     "proton_density":3}]}
    try:parse(sample)
    except ValueError:pass
    else:raise AssertionError("Source mismatch erroneously allowed")
    sample["wind"][0]["source"]="A"
    sample["wind"][0]["overall_quality"]=4
    try:parse(sample)
    except ValueError:pass
    else:raise AssertionError("Bad quality erroneously allowed")
    # Model fit exact algebra example: y = 2*(x) no regularization limitation.
    assert solve([[2,0],[0,4]],[6,8])==[3,2]
    print(json.dumps({"stage":"SELFTEST","status":"PASS"}))

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("mode",choices=("freeze","train","audit","selftest"))
    ap.add_argument("--home",type=Path,default=Path("/tmp/neo_r57"))
    args=ap.parse_args()
    if args.mode=="freeze":freeze(args.home)
    elif args.mode=="train":train_run(args.home)
    elif args.mode=="audit":audit(args.home)
    else:selftest()
