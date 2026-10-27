#!/usr/bin/env python3
"""Small, GitHub-archivable reproducible summary from full Greg raw 4608
GPU holdout tables (which stay on Greg with SHA256 metadata).
"""
import numpy as np,csv
from pathlib import Path
p=Path(__file__).parent
inputs=[
 ("p034_amp008","hex_all_4608_boltzmann_holdout_errors.csv"),
 ("p025_amp006","hex_all_4608_holdout_p025.csv"),
 ("p045_amp006","hex_all_4608_holdout_p045.csv"),
 ("p034_amp002","hex_all_4608_holdout_smallamp.csv"),
]
summ=[]
for label,file in inputs:
 a=list(csv.DictReader((p/file).open()))
 assert len(a)==4608
 for status in (0,1):
  e=np.array([float(x["no_fit_prediction_RMS"]) for x in a if int(x['true_GAP'])==status])
  assert len(e)==(2258 if status else 2350)
  row=[label,status,len(e),float(np.min(e)),float(np.quantile(e,.10)),float(np.median(e)),
       float(np.quantile(e,.90)),float(np.max(e)),int((e<.03).sum())]
  summ.append(row)
  print('PREPARATION',label,'strict_gap',status,'N',len(e),'median_no_fit_RMS',row[5],
        'p90',row[6],'count_errors_lt_0.03',row[8])
with (p/'hex_4608_four_backgrounds_no_fit_compact_summary.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['preparation','strict_linear_gap','n','min_RMS','p10_RMS','median_RMS','p90_RMS','max_RMS','n_RMS_lt_0_03'])
 w.writerows(summ)
print('PASS 4x4608 holdout summary compact and independently regenerable')
