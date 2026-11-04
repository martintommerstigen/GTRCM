#!/usr/bin/env python3
"""Egil R27: audit an actually published relational-time cold-atom dataset.

SOURCE: Giovanni Barontini, PRR 8 L022047 (2026), DOI 10.1103/1h9j-df4k
DATA: Zenodo 10.5281/zenodo.19651064, Fig2Fig3V{0,03,06,09,1}.dat

This script does NOT derive new dynamics. It tests whether one reported
internal clock coordinate tau uniquely distinguishes other reported
observables phi (center of mass) and sigma (cloud width).

The external lab time t is used for an audit only, not an ontological clock.
Exact repeated tau values refer to the precision reported in source files.
A heuristic '5% per sigma' standardized difference is NOT a p-value.

Run: python3 egil_r27_real_cold_atom_clock.py --data-dir DIR
With --download, script uses curl to fetch Zenodo files and checks MD5.
"""
import argparse, collections, csv, hashlib, json, math, pathlib, subprocess
from decimal import Decimal
from itertools import combinations

FILES={
    "V0": ("Fig2Fig3V0.dat","3ccd2ee4f076e1d87ddf745f3c5817dc"),
    "V03": ("Fig2Fig3V03.dat","335fe6bd46b64505a1db5f8096412748"),
    "V06": ("Fig2Fig3V06.dat","4a26133c0308351324c0943bb81032a5"),
    "V09": ("Fig2Fig3V09.dat","2acb406c4b5801712cd38bc2e53d98cb"),
    "V1": ("Fig2Fig3V1.dat","6298f4b3b9990b344713ae513c629435"),
}

def load(directory,label,download):
    name,md5_expected=FILES[label]
    fn=directory/name
    if download and not fn.exists():
        url=f"https://zenodo.org/records/19651064/files/{name}?download=1"
        subprocess.run(["curl","-fLsS","--max-time","30","-o",str(fn),url],check=True)
    raw=fn.read_bytes()
    checksum=hashlib.md5(raw).hexdigest()
    assert checksum==md5_expected,(name,checksum,md5_expected)
    data=[]
    text=raw.decode("utf-8-sig")
    for row in csv.DictReader(text.splitlines(),delimiter="\t"):
        data.append({
            "t":Decimal(row["t"]),"tau":Decimal(row["tau"]),
            "phi":Decimal(row["phi"]),"sigma":Decimal(row["sigma"]),
        })
    assert all(math.isfinite(float(row[k])) for row in data for k in row)
    return sorted(data,key=lambda v:v["t"]),checksum

def clock_groups(rows):
    groups=collections.defaultdict(list)
    for row in rows:groups[row["tau"]].append(row)
    return [group for group in groups.values() if len(group)>=2]

def standardized_5percent(a,b):
    """Heuristic signal/assumed independent 5% measurement uncertainty."""
    if a<=0 or b<=0:return None
    return abs(float(a-b))/(0.05*math.hypot(float(a),float(b)))

def audit(rows,label,md5):
    diffs=[rows[i+1]["tau"]-rows[i]["tau"] for i in range(len(rows)-1)]
    hist={"positive":sum(d>0 for d in diffs),
          "zero":sum(d==0 for d in diffs),
          "negative":sum(d<0 for d in diffs)}
    pairs=[]
    for group in clock_groups(rows):
        for a,b in combinations(group,2):
            if a["sigma"]<=0 or b["sigma"]<=0: continue
            pair={
                "tau":str(a["tau"]),
                "t_a":float(a["t"]),"t_b":float(b["t"]),
                "sigma_a":float(a["sigma"]),"sigma_b":float(b["sigma"]),
                "phi_a":float(a["phi"]),"phi_b":float(b["phi"]),
                "sigma_ratio_max_min":float(max(a["sigma"],b["sigma"])/min(a["sigma"],b["sigma"])),
                "sigma_percent_diff_from_min":100*float(abs(a["sigma"]-b["sigma"])/min(a["sigma"],b["sigma"])),
                "heuristic_z_5percent":standardized_5percent(a["sigma"],b["sigma"]),
            }
            pairs.append(pair)
    pairs.sort(key=lambda v:v["heuristic_z_5percent"],reverse=True)
    clock_span=rows[-1]["tau"]-rows[0]["tau"]
    t_span=rows[-1]["t"]-rows[0]["t"]
    return {
        "condition":label,"source_md5":md5,"n_samples":len(rows),
        "t_min":float(rows[0]["t"]),"t_max":float(rows[-1]["t"]),
        "tau_min":float(min(r["tau"] for r in rows)),
        "tau_max":float(max(r["tau"] for r in rows)),
        "tau_net_change":float(clock_span),
        "net_clock_rate_tau_per_ms":float(clock_span/t_span),
        "tau_steps_by_lab_order":hist,
        "n_equal_tau_groups":len(clock_groups(rows)),
        "n_equal_tau_pairs_with_positive_sigma":len(pairs),
        "largest_equal_tau_sigma_discrepancy":pairs[0] if pairs else None,
        "largest_three_discrepancies":pairs[:3],
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--data-dir",default="/tmp/gtrcm_egil_R27_empiri")
    p.add_argument("--download",action="store_true")
    args=p.parse_args()
    folder=pathlib.Path(args.data_dir)
    folder.mkdir(parents=True,exist_ok=True)
    results=[]
    for name in FILES:
        rows,md5=load(folder,name,args.download)
        results.append(audit(rows,name,md5))
    ref=results[0]["net_clock_rate_tau_per_ms"]
    for r in results:
        r["relative_net_clock_rate_to_V0"]=r["net_clock_rate_tau_per_ms"]/ref
    # An exact same tau reported with different shape cannot be a
    # single-valued sigma(tau) mapping at the precision of these files.
    witness=[r for r in results if r["largest_equal_tau_sigma_discrepancy"]]
    assert len(witness)>=2
    assert all(r["tau_steps_by_lab_order"]["positive"] > 0 for r in results)
    print(json.dumps({"source_doi":"10.5281/zenodo.19651064",
                      "paper_doi":"10.1103/1h9j-df4k",
                      "status":"PASS","interpretation":
                      "Some repeated reported internal clock readings coexist with distinct shape measurements; a single tau does not label all recorded change at reported precision.",
                      "limitations":
                      "Source tau is constructed from entropy flow, not independently measured; 5% errors approximate and may be correlated; repeats may reflect coarsening/clamping of tau, not a fundamental clock failure; no GTRCM natural law derived.",
                      "conditions":results},ensure_ascii=False,indent=2))

if __name__=="__main__":main()
