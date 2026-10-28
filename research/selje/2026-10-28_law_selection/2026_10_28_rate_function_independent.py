#!/usr/bin/env python3
"""Independent Fraction check of physical internal C4-meter observability p(z).
Different implementation from original 8-state CTMC; no JAX and no symbolic
fitting. Includes 127 parameter points, plus monotonicity.
"""
from fractions import Fraction as F
from pathlib import Path
import json
D=(1,2,4,5)
def prob(z):
 mat=[]
 for x in range(4):
  up,down=(z,4-z) if x%2==0 else (4-z,z)
  row=[F(int(i==x)*(5+D[x])) for i in range(4)]
  row[(x+1)%4]-=up
  row[(x-1)%4]-=down
  mat.append(row+[F(D[x])])
 for c in range(4):
  ip=next(i for i in range(c,4) if mat[i][c]!=0)
  mat[ip],mat[c]=mat[c],mat[ip]
  pivot=mat[c][c]
  mat[c]=[s/pivot for s in mat[c]]
  for rowidx in range(4):
   if rowidx!=c:
    coef=mat[rowidx][c]
    mat[rowidx]=[v-coef*w for v,w in zip(mat[rowidx],mat[c])]
 return mat[0][-1]
def f(z):return 3*(47*z*z-163*z-470)/(191*z*z-728*z-2068)
def der(z):return -3*(3083*z*z+14852*z+5076)/(191*z*z-728*z-2068)**2
def main():
 out=[]
 for k in range(1,128):
  z=F(k,32)
  v=prob(z);w=f(z)
  assert v==w,(z,v,w)
  assert 0<v<1
  assert der(z)<0
  out.append(dict(z=str(z),prob=str(v),derivative_negative=True))
 assert all(F(out[i]["prob"])>F(out[i+1]["prob"]) for i in range(126))
 assert prob(F(1))==F(1758,2605)
 assert prob(F(3))==F(1608,2533)
 path=Path(__file__).with_name("2026_10_28_rate_function_independent_results.json")
 path.write_text(json.dumps({"checks":len(out),"all_exact_matches":True,
  "selection":"strictly monotone accessible response, but the value of z remains physically unfixed",
  "status":["REP","DER","DEM","NEG","OPEN"],
  "grid":out},indent=2))
 print("PASS",len(out),"independent 4x4 rational solves against closed p(z); strictly monotone")
 print("SAVED",path)
if __name__=="__main__":main()
