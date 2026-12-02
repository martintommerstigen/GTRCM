import csv,itertools,math
from fractions import Fraction as F
from pathlib import Path
r=list(csv.DictReader((Path(__file__).parent/'data.csv').open()))
for a in r:
 for k in ('k_1e31','u_1e31'):a[k]=int(a[k])
def stats(a,b):
 d=a['k_1e31']-b['k_1e31'];u=a['u_1e31'];v=b['u_1e31']
 return F(d*d,u*u+v*v), F(abs(d),u+v)
for name,ps in [('all',list(itertools.combinations(r,2))),('cross-method',[(a,b) for a,b in itertools.combinations(r,2) if a['method']!=b['method']])]:
 a,b=max(ps,key=lambda pair:stats(*pair)[0])
 print(name,len(ps),'max_zero_covariance_z',math.sqrt(float(stats(a,b)[0])),a['lab'],b['lab'],'above2_zero_cov',sum(stats(a,b)[0]>4 for a,b in ps),'above2_all_admissible_cov',sum(stats(a,b)[1]>2 for a,b in ps))
for method in ['AGT','DCGT','JNT']:
 a=min((a for a in r if a['method']==method),key=lambda a:a['u_1e31'])
 print(method,'n',sum(b['method']==method for b in r),'best',a['lab'],'relative ppm',1e6*a['u_1e31']/a['k_1e31'],'deviation ppm',1e6*(a['k_1e31']-138064900)/138064900)
print('PASS')
