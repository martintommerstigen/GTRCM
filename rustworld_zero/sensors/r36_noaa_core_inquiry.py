#!/usr/bin/env python3
"""R36: read-only NOAA SWPC witness -> opt-in RustWorld G11 Core-owned inquiry.

Physical source: one public HTTPS publication, not an individual sensor or
NOAA-signed magnetometer feed. The eight contacts expose the last eight
published 3-hour Kp observations (chronologically), as Kp >= 1.50.
The fixed binary threshold and eight-slot probe alphabet are EXPERIMENTER REP.
The real values are kept out of the Core until it requests that exact slot.

The Core journal records *claims* binding each accepted response to one
snapshot's SHA-256 and sample UTC. Raw bytes and full method are retained
outside Core; independent audit recomputes every event. A forged-but-well-
formed SHA claim CAN be submitted by an adversarial local CLI: SHA alone
does not attest NOAA, and this bridge never claims cryptographic source
attestation or the creation of a new independent sensing instrument.
"""
from __future__ import annotations
import argparse
from datetime import datetime,timezone
import hashlib
import json
import pathlib
import re
import subprocess
import sys

HERE=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import noaa_kp_witness as source  # Reuse Neo R63; don't fork its URL/schema checks.

THRESHOLD_CENTI=150
LAST_N=8
PROTOCOL="GTRCM_R36_NOAA_RECORDED_CORE_INQUIRY_V1"
PENDING_RE=re.compile(r"pending=Some\((Permission|Observation) \{ seq: (\d+), probe: (\d+) \}\)")
LINK_RE=re.compile(r"^G11_LINK seq=(\d+) probe=(\d+) answer=(\d+) sha256=([0-9a-f]{64}) sample=(\d{8}T\d{6}Z)$")
HEX_RE=re.compile(r"^[a-f0-9]{64}$")

def invoke(exe:pathlib.Path,*args:str,ok:bool=True)->str:
    x=subprocess.run([str(exe),*map(str,args)],capture_output=True,text=True,timeout=20)
    if ok and x.returncode:raise RuntimeError(f"RustWorld refused {args}: {x.stderr}")
    if not ok and x.returncode==0:raise AssertionError(f"expected Core refusal: {args}")
    return x.stdout if ok else x.stderr

def timestamp(time_tag:str)->str:
    t=source.utc_time(time_tag)
    return t.strftime("%Y%m%dT%H%M%SZ")

def split_raw(raw:bytes)->list[dict]:
    source.summarize(raw)  # Schema, monotonic timestamps, 1..100 stations etc.
    doc=json.loads(raw)
    assert len(doc)>=LAST_N
    rows=doc[-LAST_N:]
    for i,row in enumerate(rows):
        assert isinstance(row["Kp"],(int,float))
        assert 0<=row["Kp"]<=9
        if i:
            assert source.utc_time(rows[i-1]["time_tag"])<source.utc_time(row["time_tag"])
    return rows

def bit(row:dict)->int:
    # Integer centi-Kp gives stable deterministic threshold interpretation.
    kp=row["Kp"]
    return int(round(kp*100)>=THRESHOLD_CENTI)

def current_pending(exe,world):
    s=invoke(exe,"active-status",world)
    m=PENDING_RE.search(s)
    return None if m is None else (m.group(1),int(m.group(2)),int(m.group(3)))

def read_counts(exe,world):
    s=invoke(exe,"active-status",world)
    out={}
    for field in ("live","min_mismatches","answers","permissions","denials","timeouts"):
        m=re.search(r"\b"+field+r"=(\d+)\b",s)
        if m is None:raise ValueError(f"no Core summary field {field}")
        out[field]=int(m.group(1))
    return out

def get_identity(exe,world):
    s=invoke(exe,"identity",world)
    v=dict(row.split("=",1) for row in s.splitlines() if "=" in row)
    a=v["RW0_PUBLIC_GENESIS_ID"]
    b=v["RW0_EFFECTIVE_RECIPIENT_ID"]
    if not HEX_RE.fullmatch(a) or not HEX_RE.fullmatch(b):
        raise ValueError("invalid Core identity handles")
    return {"genesis_id":a,"effective_recipient_id":b}

def output_path(out,name,raw:bytes):
    with (out/name).open("xb") as f:
        f.write(raw)
        f.flush()
    return out/name

def canonical(obj):
    return (json.dumps(obj,sort_keys=True,indent=2,ensure_ascii=False)+"\n").encode("utf8")

def prediction(exe,world,probe:int):
    txt=invoke(exe,"active-predict",world,probe)
    m=re.search(r"outcome=(None|Some\((\d)\))",txt)
    if not m:raise ValueError("prediction output changed")
    return None if m.group(2) is None else int(m.group(2))

def audit(exe,world,out)->dict:
    receipt=json.loads((out/"bridge_receipt.json").read_bytes())
    result=json.loads((out/"bridge_result.json").read_bytes())
    raw=(out/"raw_noaa_kp.json").read_bytes()
    if receipt.get("protocol")!=PROTOCOL or receipt.get("source_url")!=source.URL:
        raise AssertionError("wrong source/protocol")
    if source.hash_bytes(raw)!=receipt["data_sha256"]:
        raise AssertionError("raw NOAA bytes do not match frozen SHA")
    rows=split_raw(raw)
    if [timestamp(x["time_tag"]) for x in rows]!=receipt["sample_times"]:
        raise AssertionError("sample timeline changed")
    if receipt["threshold_centi_kp"]!=THRESHOLD_CENTI:
        raise AssertionError("unrecognized probe mapping")
    if receipt["latest_kp"]!=rows[-1]["Kp"]:
        raise AssertionError("cached current Kp differs")
    if get_identity(exe,world)!=receipt["identity"]:
        raise AssertionError("wrong Core lineage")
    chain=invoke(exe,"verify",world)
    if "PASS event_replay=" not in chain:
        raise AssertionError("journal replay failed")
    lines=invoke(exe,"witness-log",world).splitlines()
    links=[]
    for line in lines:
        if line.startswith("G11_LINK "):
            m=LINK_RE.fullmatch(line)
            if not m:raise AssertionError("malformed Core witness line")
            seq,p,answer,sha,stamp=m.groups()
            p=int(p);answer=int(answer)
            if p>=LAST_N or answer not in (0,1) or sha!=receipt["data_sha256"]:
                raise AssertionError("witness source mismatch")
            if stamp!=timestamp(rows[p]["time_tag"]) or answer!=bit(rows[p]):
                raise AssertionError("Core accepted an answer inconsistent with frozen NOAA bytes")
            links.append({"seq":int(seq),"probe":p,"answer":answer,
                          "sha256":sha,"sample":stamp})
    if len(links)!=len(result["accepted_links"]):
        raise AssertionError("Core witness count changed")
    if links!=result["accepted_links"]:
        raise AssertionError("Core and outside witness trace differ")
    if len({x["probe"] for x in links})!=len(links):
        raise AssertionError("multiple responses to same Core probe")
    return {"stage":"VERIFIED_CORE_LINKS_AGAINST_FROZEN_NOAA_BYTES",
            "source_sha256":receipt["data_sha256"],
            "actual_sample_count":len(links),
            "model_minimum_mismatches":read_counts(exe,world)["min_mismatches"],
            "replay":"PASS",
            "caveat":"Local TLS witness and hashes; not source-signed and not independent physical sensor"}

def acquire(exe,world,out)->dict:
    if out.exists():raise FileExistsError("frozen witness output already exists")
    if world.exists():raise FileExistsError("do not reuse an existing Core lineage")
    # FIRST obtain source data, without a Core write, using Neo R63 exactly.
    raw=source.source_fetch()
    summary=source.summarize(raw)
    rows=split_raw(raw)
    now=datetime.now(timezone.utc)
    hours=(now-source.utc_time(summary["last_time_utc"])).total_seconds()/3600
    if not (0<=hours<12):
        raise ValueError("refusing stale/future public NOAA source")
    out.mkdir(parents=True,mode=0o700)
    output_path(out,"raw_noaa_kp.json",raw)
    invoke(exe,"init-v11",world)
    receipt={
        "protocol":PROTOCOL,
        "source_url":source.URL,
        "source_kind":"NOAA published 3h Kp product, not signed instrument output",
        "source_witness_limit":"public HTTPS OS validation; raw hash only",
        "obtained_at_utc":now.isoformat(),
        "age_hours_on_acquisition":hours,
        "data_sha256":source.hash_bytes(raw),
        "identity":get_identity(exe,world),
        "source_row_count":summary["rows"],
        "source_first_time":summary["first_time_utc"],
        "source_last_time":summary["last_time_utc"],
        "latest_kp":rows[-1]["Kp"],
        "sample_times":[timestamp(x["time_tag"]) for x in rows],
        "sample_kp":[x["Kp"] for x in rows],
        "threshold_centi_kp":THRESHOLD_CENTI,
        "probe_semantics":"probe p exposes p-th row in last eight chronologically, Kp>=1.50",
        "independent_instruments":1,
        "not_future_forecast":True,
    }
    output_path(out,"bridge_receipt.json",canonical(receipt))

    traces=[]
    seen=set()
    holdout=None
    for step in range(30):
        invoke(exe,"step",world,1)
        pending=current_pending(exe,world)
        if pending is None:break
        kind,seq,p=pending
        before=read_counts(exe,world)
        if kind=="Permission":
            invoke(exe,"witness-permit",world,"allow")
            traces.append({"kind":"access_claim","seq":seq,"probe":p,
                           "decision":"allow","before_live":before["live"]})
        else:
            assert kind=="Observation" and 0<=p<8
            sample=timestamp(rows[p]["time_tag"])
            answer=bit(rows[p])
            invoke(exe,"witness-answer",world,answer,receipt["data_sha256"],sample)
            traces.append({"kind":"observed_claim","seq":seq,"probe":p,
                           "answer":answer,"sample":sample,
                           "source_sha256":receipt["data_sha256"],
                           "before_live":before["live"]})
            seen.add(p)
        after=read_counts(exe,world)
        if after["answers"]==4 and holdout is None:
            remaining=[p for p in range(8) if p not in seen]
            assert len(remaining)==4
            holdout=[{"probe":p,"predicted":prediction(exe,world,p),
                       "subsequently_checked":bit(rows[p])} for p in remaining]
    links=[]
    for line in invoke(exe,"witness-log",world).splitlines():
        m=LINK_RE.fullmatch(line)
        if m:
            seq,p,answer,sha,stamp=m.groups()
            links.append({"seq":int(seq),"probe":int(p),"answer":int(answer),
                           "sha256":sha,"sample":stamp})
    metrics=read_counts(exe,world)
    result={
        "stage":"R36_REAL_PUBLIC_SOURCE_CORE_INQUIRY",
        "method":"G11 Core-chosen 8 historic bins from one frozen NOAA publication",
        "accepted_links":links,
        "event_trace":traces,
        "counts":metrics,
        "sealed_at_four_replies":holdout,
        "sealed_heldout_correct":None if holdout is None else sum(
            x["predicted"]==x["subsequently_checked"] for x in holdout),
        "source_sha256":receipt["data_sha256"],
        "limitations":["same public NOAA product, NOT eight independent instruments",
             "historical heldout samples are not forecasts of future Kp",
             "permission is adapter-granted software access, not physical hardware authorization",
             "Core accepts well-formed digest claims, not cryptographic NOAA signatures"],
    }
    output_path(out,"bridge_result.json",canonical(result))
    audit_out=audit(exe,world,out)
    print(json.dumps({"result":result,"verification":audit_out},indent=2,ensure_ascii=False))
    print("R36 REAL NOAA SOURCE -> CORE JOURNAL -> INDEPENDENT RAW AUDIT PASS")
    return result

def main():
    cli=argparse.ArgumentParser()
    cli.add_argument("action",choices=("record","audit"))
    cli.add_argument("--exe",type=pathlib.Path,required=True)
    cli.add_argument("--world",type=pathlib.Path,required=True)
    cli.add_argument("--output",type=pathlib.Path,required=True)
    args=cli.parse_args()
    if args.action=="record":acquire(args.exe,args.world,args.output)
    else:
        print(json.dumps(audit(args.exe,args.world,args.output),indent=2))
        print("R36 OFFLINE SOURCE-AND-JOURNAL AUDIT PASS")

if __name__=="__main__":
    main()
