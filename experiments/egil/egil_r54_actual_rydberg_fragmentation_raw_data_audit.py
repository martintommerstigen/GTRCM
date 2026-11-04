#!/usr/bin/env python3
"""Egil R54 — audit ACTUAL 2026 Rydberg gauge-simulator observations.

Physical source:
Prithvi Raj Datla, Luheng Zhao, Wen Wei Ho, Natalie Klco, Huanqian Loh,
'Statistical localization of U(1) lattice gauge theory in a Rydberg
simulator', Nature Physics 22, 355–361 (2026),
DOI 10.1038/s41567-026-03183-w (published 18 February 2026).

Public data, verified:
Zenodo DOI 10.5281/zenodo.18012627, Data.zip,
MD5 ba2e952d6a35e79306f90e34d88eac92.

Uses Figure4c_q{1..5}_{Expt,Theory}.csv (37 bins each) in the
authors' actual exported distributions. Computes:
- normalization, spatial mean, standard deviation and peak for each q;
- comparison to AUTHOR-SUPPLIED theory via TV distance;
- pairwise accessibility/overlap of the q-labelled distributions.

The theoretical arrays are not fitted by this program. Experimental
points are normalized published figure data (NOT raw single-shot
detector clicks); per-bin errors are provided but correlated, so do
NOT convert these metrics to p-values or physics discovery confidence.

The q-conditions are physical nonlocal conserved quantities/SLIOM
labels of a Rydberg constrained gauge model, NOT fundamental GTRCM
individuals, and labels alone are not an actual law selector.
"""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

MD5="ba2e952d6a35e79306f90e34d88eac92"
URL="https://zenodo.org/records/18012627/files/Data.zip?download=1"

def load_archive(folder,download=False):
    folder.mkdir(parents=True,exist_ok=True)
    archive=folder/"Data.zip"
    if download and not archive.exists():
        with urlopen(URL,timeout=30) as remote,open(archive,"wb") as local:
            while True:
                chunk=remote.read(1<<16)
                if not chunk:break
                local.write(chunk)
    digest=hashlib.md5(archive.read_bytes()).hexdigest()
    assert digest==MD5,(digest,MD5)
    return ZipFile(archive),digest

def parse(z,path,width):
    data=list(csv.reader(io.StringIO(z.read(path).decode("utf-8-sig"))))
    rows=[]
    for c in data:
        if not c or not any(v.strip() for v in c):continue
        rows.append(tuple(float(a) for a in c))
    assert len(rows)==37
    assert all(len(row)==width for row in rows)
    assert all(math.isfinite(v) for row in rows for v in row)
    assert [row[0] for row in rows]==[1+k/2 for k in range(37)]
    return rows

def TV(a,b):return sum(abs(x-y) for x,y in zip(a,b))/2

def moment(x,p):
    return sum(a*b for a,b in zip(x,p))

def summary(x,p):
    mu=moment(x,p)
    var=sum(v*(loc-mu)**2 for loc,v in zip(x,p))
    ix=max(range(len(x)),key=lambda i:p[i])
    support=[x[i] for i,pv in enumerate(p) if pv>0]
    return {"mean_position":mu,"sigma_position":math.sqrt(var),
            "peak_position":x[ix],"peak_probability":p[ix],
            "support_min_max":[min(support),max(support)]}

def run(folder,download=False):
    z,checksum=load_archive(folder,download)
    rows=[]
    all_expt=[]
    all_theory=[]
    for q in range(1,6):
        exp=parse(z,f"Data/Figure4c_q{q}_Expt.csv",3)
        theory=parse(z,f"Data/Figure4c_q{q}_Theory.csv",2)
        assert [a[0] for a in exp]==[a[0] for a in theory]
        xs=[a[0] for a in exp]
        pe=[a[1] for a in exp]
        pt=[a[1] for a in theory]
        se=[a[2] for a in exp]
        assert all(x>=0 for x in pe+pt+se)
        assert abs(sum(pe)-1)<3e-8,(q,sum(pe))
        assert abs(sum(pt)-1)<3e-8,(q,sum(pt))
        all_expt.append(pe);all_theory.append(pt)
        se_stats=[abs(a-b)/err for a,b,err in zip(pe,pt,se) if err>0]
        rows.append({
            "q":q,
            "experimental":summary(xs,pe),
            "published_theory":summary(xs,pt),
            "measured_vs_published_theory_TV":TV(pe,pt),
            "mean_position_expt_minus_theory":moment(xs,pe)-moment(xs,pt),
            "sum_experimental":sum(pe),
            "sum_theory":sum(pt),
            "nonzero_bin_count":sum(x>0 for x in pe),
            "errors_nonzero_count":len(se_stats),
            "median_abs_deviation_over_listed_bin_error":
                sorted(se_stats)[len(se_stats)//2] if se_stats else None,
        })
    overlaps=[]
    for i in range(5):
        for j in range(i+1,5):
            overlap=sum(min(x,y) for x,y in zip(all_expt[i],all_expt[j]))
            tv=TV(all_expt[i],all_expt[j])
            assert abs(overlap+tv-1)<1e-7
            overlaps.append({"pair":[i+1,j+1],
                 "measured_support_overlap_mass":overlap,
                 "measured_TV":tv})
    assert all(rows[i]["experimental"]["mean_position"] <
               rows[i+1]["experimental"]["mean_position"]
               for i in range(4))
    assert next(x for x in overlaps if x["pair"]==[1,5])["measured_support_overlap_mass"]==0
    assert len(overlaps)==10
    return {
       "status":"PASS","source_paper":"Nature Physics 22,355-361 (2026)",
       "paper_doi":"10.1038/s41567-026-03183-w",
       "dataset_doi":"10.5281/zenodo.18012627",
       "archive_md5":checksum,
       "five_q_conditions":len(rows),
       "bins_each":37,"total_five_distributions_points":185,
       "experimental_and_published_theory":rows,
       "pairwise_local_readout_distinguishability":overlaps,
       "interpretation":"Genuine published experiment distinguishes q-labelled spatial distributions: nonlocal conserved structure has observable local constraints under a given physical Hamiltonian.",
       "negative_control":"Do not claim the five q labels are new GTRCM individuations, raw shot histories, independent probability experiments, or a derivation of the U(1) dynamics. The authors supplied both experimental and theory curves.",
       "methodological_limitation":"Normalized figure bins; no raw detector clicks or full covariance. TV is descriptive, not a statistical p-value. q group separation is part of the prepared/postselected physical sector.",
    }
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data-dir",default="/tmp/gtrcm_egil_R54_rydberg")
    p.add_argument("--download",action="store_true")
    a=p.parse_args()
    print(json.dumps(run(Path(a.data_dir),a.download),indent=2,ensure_ascii=False))
