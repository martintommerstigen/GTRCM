#!/usr/bin/env python3
"""Official authoritative summary, no CUDA block-shared sorting.
Input: four raw uint32 files from async_raw_four_tours_signatures_cuda.cu.
Rows: 65536 physical preparations x 256 local rules.
"""
from pathlib import Path
import numpy as np
import csv
from collections import Counter
d=Path(__file__).parent
hist=[]
values=[]
for tour in range(1,5):
    raw=np.memmap(d/f'async_raw_tour_{tour}_signatures.u32',
                  dtype=np.uint32,mode='r',shape=(65536,256))
    sorted_rows=np.sort(raw,axis=1)
    unique=(1+np.count_nonzero(sorted_rows[:,1:]!=sorted_rows[:,:-1],axis=1)).astype(np.int16)
    hist.append(Counter(int(v) for v in unique))
    values.append(unique)
    v=int(unique.max())
    winners=np.flatnonzero(unique==v)
    print(f'TOUR={tour} MAX={v} PERFECT={int((unique==256).sum())} MEAN={float(unique.mean()):.9f} WINNERS_FIRST={[ (int(i//256),int(i%256)) for i in winners[:6]]}')
assert [int(max(v)) for v in values]==[90,226,253,256]
perfect=[(int(i//256),int(i%256)) for i in np.flatnonzero(values[3]==256)]
assert perfect==[(53,143),(86,147)]
with (d/'async_authoritative_unique_counts.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['a','b','unique_1','unique_2','unique_3','unique_4'])
    for i in range(65536):w.writerow([i//256,i%256]+[int(v[i]) for v in values])
with (d/'async_unique_count_distribution.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['tours','distinct_laws','preparations'])
    for lap,counts in enumerate(hist,1):
        for dist,n in sorted(counts.items()):w.writerow([lap,dist,n])
raw=np.memmap(d/'async_raw_tour_4_signatures.u32',dtype=np.uint32,mode='r',shape=(65536,256))
with (d/'async_best_prep_codewords.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['rule','prep_53_143_hex32','prep_86_147_hex32','combined_hex64'])
    a=raw[53*256+143];b=raw[86*256+147]
    for r in range(256):
        x=int(a[r]);y=int(b[r])
        w.writerow([r,f'{x:08x}',f'{y:08x}',f'{(x | (y<<32)):016x}'])
print('PASS official authoritative signature data, histograms and 256-codeword manifest')
