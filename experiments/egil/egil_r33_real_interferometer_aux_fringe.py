#!/usr/bin/env python3
"""Egil R33: independently auditable real interferometric phase-dependent records.

Public experimental raw source:
  Haocun Yu et al., Phys. Rev. Lett. 136, 110803 (2026)
  DOI 10.1103/yvlk-t1j9
  Zenodo DOI 10.5281/zenodo.17449096
  Aux_18.2h.zip md5 de79fa7822ba8e7cffb10bba8c543d1e

Inspects ONLY Aux_18.2h_fringescan.csv, an auxiliary fringe scan from
the published dataset, NOT the original gravitational-phase main traces.

Two independent output channels CH3/CH4 and two coincidence channels
CC37/CC47 (they share underlying detector signals, not independent
physical systems) should move oppositely as contact phase varies.
A first-half fitted linear relation between their normalized fractions
is tested only on the held-out second half.

No claim about the scan parameter's physical units; no derivation of
Born probabilities or the reported 6.18e-5 rad gravity-signature signal.
"""
import argparse
import csv
import hashlib
import io
import json
import math
import random
import urllib.request
import zipfile
from pathlib import Path

FILENAME="Aux_18.2h.zip"
MD5="de79fa7822ba8e7cffb10bba8c543d1e"
URL="https://zenodo.org/records/17449096/files/Aux_18.2h.zip?download=1"
INNER="Aux_18.2h/Aux_18.2h_fringescan.csv"

def download(folder):
    p=folder/FILENAME
    if not p.exists():
        with urllib.request.urlopen(URL,timeout=75) as r,open(p,"wb") as f:
            while chunk:=r.read(65536):
                f.write(chunk)
    return p

def load(path):
    actual=hashlib.md5(path.read_bytes()).hexdigest()
    assert actual==MD5,(actual,MD5)
    with zipfile.ZipFile(path) as z:
        lines=z.read(INNER).decode("utf-8-sig").replace("\r\r\n","\n").splitlines()
    # Source file has a quoted one-cell header, an empty line and 15 data columns.
    rows=[]
    for cells in csv.reader(lines):
        if len(cells)!=15: continue
        try: rows.append(tuple(float(s) for s in cells))
        except ValueError: continue
    assert len(rows)==1630,len(rows)
    assert abs(rows[0][0])<1e-12
    assert abs(rows[-1][0]-162.9)<1e-10
    assert rows[0][1]==116770.0 and rows[0][2]==513930.0
    return rows,actual

def avg(x):return sum(x)/len(x)
def cov(x,y):
    mx,my=avg(x),avg(y)
    return sum((a-mx)*(b-my) for a,b in zip(x,y))/len(x)
def pearson(x,y): return cov(x,y)/math.sqrt(cov(x,x)*cov(y,y))
def std(x):return math.sqrt(cov(x,x))
def cv(x):return std(x)/avg(x)

def run(path):
    data,checksum=load(path)
    x=[r[0] for r in data]
    singles3=[r[1] for r in data]
    singles4=[r[2] for r in data]
    coinc37=[r[7] for r in data]
    coinc47=[r[11] for r in data]
    for values in (singles3,singles4,coinc37,coinc47):
        assert all(y>0 for y in values)
    sum_single=[a+b for a,b in zip(singles3,singles4)]
    sum_coinc=[a+b for a,b in zip(coinc37,coinc47)]
    f=[a/(a+b) for a,b in zip(singles3,singles4)]
    g=[a/(a+b) for a,b in zip(coinc37,coinc47)]
    n=len(f); split=n//2
    f_train,g_train=f[:split],g[:split]
    slope=cov(f_train,g_train)/cov(f_train,f_train)
    intercept=avg(g_train)-slope*avg(f_train)
    target=g[split:]
    prediction=[intercept+slope*q for q in f[split:]]
    mse=sum((a-b)**2 for a,b in zip(prediction,target))/len(target)
    var=sum((a-avg(target))**2 for a in target)/len(target)
    r2=1-mse/var
    mae=sum(abs(a-b) for a,b in zip(prediction,target))/len(target)
    # Intentionally broken channel pairing (negative control)
    shuffled=singles4.copy()
    random.Random(20261104).shuffle(shuffled)
    shuffled_total=[a+b for a,b in zip(singles3,shuffled)]
    assert cv(shuffled_total)>cv(sum_single)*5
    assert pearson(singles3,singles4)<-0.99
    assert pearson(coinc37,coinc47)<-0.99
    assert pearson(f,g)>0.99
    assert r2>0.99
    return {
      "status":"PASS","source":"Yu et al. 2026, auxiliary 18.2-hour fringe scan",
      "source_archive_md5":checksum,"scan_points":n,
      "scan_coordinate_min_max":[x[0],x[-1]],
      "single_channels_r":pearson(singles3,singles4),
      "coincidence_channels_r":pearson(coinc37,coinc47),
      "normalized_fractions_r":pearson(f,g),
      "singles_CV_percent":[100*cv(singles3),100*cv(singles4),100*cv(sum_single)],
      "coinc_CV_percent":[100*cv(coinc37),100*cv(coinc47),100*cv(sum_coinc)],
      "shuffled_anti_control_total_CV_percent":100*cv(shuffled_total),
      "heldout":{"fit_first_n":split,"test_n":n-split,
                 "intercept":intercept,"slope":slope,"R2":r2,
                 "mean_absolute_error_percentage_points":100*mae},
      "interpretation":"Two-port phase-sensitive redistribution with a comparatively stable sum, crosschecked by detector-coincidence records.",
      "limitations":"Posthoc audit, no blind preregistration. Shared detector streams. These are auxiliary fringe scans, not a gravitational-phase detection, no independently measured phase or Born/holonomy derivation."}

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--data-dir",default="/tmp/gtrcm_egil_R32_geo")
    parser.add_argument("--download",action="store_true")
    a=parser.parse_args()
    folder=Path(a.data_dir);folder.mkdir(parents=True,exist_ok=True)
    p=download(folder) if a.download else folder/FILENAME
    print(json.dumps(run(p),indent=2,ensure_ascii=False))
