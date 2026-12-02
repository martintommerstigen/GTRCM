from fractions import Fraction as F
from math import sqrt
from itertools import product
from pathlib import Path
import csv
rows=list(csv.DictReader((Path(__file__).parent/'data.csv').open()))
for r in rows:
    for k in ('delta_ug','u_ug'):r[k]=F(r[k])
for year in ('2019','2021','2024'):
    rs=[r for r in rows if r['round']==year]
    pairs=list(product([r for r in rs if r['method']!='XRCD'],[r for r in rs if r['method']=='XRCD']))
    exc=[];robust=[]
    for a,b in pairs:
        d=a['delta_ug']-b['delta_ug'];u=a['u_ug'];v=b['u_ug']
        if d*d>4*(u*u+v*v):exc.append((a['lab'],b['lab']))
        if abs(d)>2*(u+v):robust.append((a['lab'],b['lab']))
        if a['lab']=='NRC' and b['lab']=='PTB':
            print(year,'NRC-PTB delta',float(d),'independent standardized',float(d)/sqrt(float(u*u+v*v)),'min absolute standardized',float(abs(d)/(u+v)))
    print(year,'cross-method pairs',len(pairs),'above 2 if zero covariance',exc,'above 2 all admissible covariance',robust)
print('Arithmetic mean KCRV offsets',sum(map(F,['-18.8','-15.2','-10.7']))/3)
assert len(rows)==26
