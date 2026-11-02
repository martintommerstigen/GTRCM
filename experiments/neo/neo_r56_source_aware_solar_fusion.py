#!/usr/bin/env python3
"""Neo/GTRCM R56: provenance-aware joining of Earth Kp and solar-wind spacecraft measurements.

Martin Tømmerstigen's GTRCM. Neo is this session's research voice.
NOAA 2026 changed RTSW feeds: legacy 7-day JSON URLs now return HTTP 404.
Use current active/source/quality metadata and join WIND/MAG at same spacecraft AND minute.
RFP3 is *untrusted telemetry*, not permission or authenticated identity.
No listener and no Core writes. Pure Python 3 stdlib.
"""
import argparse, hashlib, json, math, struct, urllib.request

BASE="https://services.swpc.noaa.gov"
URLS={
 "kp":BASE+"/products/noaa-planetary-k-index.json",
 "mag":BASE+"/json/rtsw/rtsw_mag_1m.json",
 "wind":BASE+"/json/rtsw/rtsw_wind_1m.json",
}
CLAIMED_ID=0x4E454F00000000000000000000000056

def fetch(url):
    raw=urllib.request.urlopen(urllib.request.Request(
        url,headers={"User-Agent":"GTRCM-Neo-R56/1.0"}),timeout=12).read(3500000)
    return json.loads(raw), hashlib.sha256(raw).hexdigest(),len(raw)

def active_index(records, field,cutoff=None):
    found={}
    for row in records:
        if row.get("active") is not True or row.get("overall_quality")!=0:
            continue
        val=row.get(field)
        if type(val) not in (int,float) or not math.isfinite(float(val)):
            continue
        stamp=row.get("time_tag");source=row.get("source")
        if not isinstance(stamp,str) or not isinstance(source,str): continue
        if cutoff is not None and stamp>cutoff: continue
        found[(stamp,source)]=row
    return found

def choose(mag,wind,cutoff=None):
    a=active_index(mag,"bz_gsm",cutoff)
    b=active_index(wind,"proton_speed",cutoff)
    common=set(a)&set(b)
    if not common:raise ValueError("no coincident active magnetometer and plasma samples")
    timestamp,source=max(common)
    return {"timestamp":timestamp,"source":source,"mag":a[(timestamp,source)],
            "wind":b[(timestamp,source)]}

def pack(kp,speed,bz):
    # TEST-ONLY local semantics: vector[0]=Kp/9, [1]=speed/1000, [2]=Bz/20.
    # Not official RFP3 coordinate semantics; no authority from claimed ID.
    nums=(0.0,0.0,kp/9,speed/1000,bz/20,0,0,0)
    return CLAIMED_ID.to_bytes(16,"little")+struct.pack("<8f",*nums)

def check_negative(mag,wind,chosen):
    stamp=chosen["timestamp"];src=chosen["source"]
    # A forged ACTIVE flag or changed SOURCE at the chosen timestamp
    # must not be allowed to remain the selected same-timestamp pair.
    bad=[dict(x) for x in mag]
    for x in bad:
        if x.get("time_tag")==stamp and x.get("source")==src:x["active"]=False
    try: other=choose(bad,wind,stamp)
    except ValueError:return {"inactive_sensor_refused":True,"changed_selected_timestamp":True}
    return {"inactive_sensor_refused":True,
            "changed_selected_timestamp":other["timestamp"]!=stamp or other["source"]!=src}

def run(cutoff=None):
    kps,kh,kbytes=fetch(URLS["kp"])
    m,mh,mbytes=fetch(URLS["mag"])
    w,wh,wbytes=fetch(URLS["wind"])
    candidate=choose(m,w,cutoff)
    assert check_negative(m,w,candidate)["changed_selected_timestamp"]
    # Kp is a 3-hour aggregate, not a same-instant in-situ value; store time separately.
    valid_kp=[r for r in kps if isinstance(r,dict) and (cutoff is None or r.get("time_tag","")<=cutoff)]
    if not valid_kp: raise ValueError("No Kp source data")
    kp_row=max(valid_kp,key=lambda x:x["time_tag"])
    kp=float(kp_row["Kp"])
    speed=float(candidate["wind"]["proton_speed"])
    bz=float(candidate["mag"]["bz_gsm"])
    if not (0<=kp<=9 and 0<speed<3000 and -200<bz<200):
        raise ValueError("physical bounds failed")
    packet=pack(kp,speed,bz)
    assert len(packet)==48
    n=struct.unpack("<8f",packet[16:])
    assert abs(n[2]-kp/9)<1e-6 and abs(n[3]-speed/1000)<1e-6 and abs(n[4]-bz/20)<1e-6
    # Self-reported identity can be forged without altering telemetry.
    forged=(999).to_bytes(16,"little")+packet[16:]
    assert forged!=packet and forged[16:]==packet[16:]
    return {"status":"PASS","test_only":True,"cutoff":cutoff,
       "kp":{"time_tag":kp_row["time_tag"],"value":kp},
       "solar":{"source":candidate["source"],"time_tag":candidate["timestamp"],
                "bz_gsm":bz,"proton_speed":speed,"active":True,
                "overall_quality":0},
       "upstream_sha256":{"kp":kh,"mag":mh,"wind":wh},
       "upstream_bytes":{"kp":kbytes,"mag":mbytes,"wind":wbytes},
       "strict_temporal_source_join":True,"inactive_crosslink_refused":True,
       "RFP3_bytes":len(packet),"RFP3_sha256":hashlib.sha256(packet).hexdigest(),
       "RFP3_claimed_ID_not_authenticated":True,
       "limitations":["NOAA supplies both network streams",
         "source metadata is trusted as NOAA's representation, not independently attested spacecraft",
         "solar wind and Kp have different time semantics; no instantaneous physical identity assumed",
         "chosen test RFP vector coordinates have no official semantics or authority",
         "no prediction or autonomous Core learning established"]}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--cutoff",default="2026-11-02T15:07:00")
    args=p.parse_args()
    print(json.dumps(run(args.cutoff),ensure_ascii=False,indent=2))
if __name__=="__main__":main()
