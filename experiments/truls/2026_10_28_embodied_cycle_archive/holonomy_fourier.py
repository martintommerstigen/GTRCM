#!/usr/bin/env python3
"""Operational cycle records -> finite Z2 holonomy Fourier sectors.
Four physical vertices, 6 edge records (cycle rank 3), one energy token.
All nodes/edges remain physical. Fourier signs are NOT quantum Born phases;
edge-memory cycle shifts are symmetries only if memory doesn't feed back.
Proof: global generator 32x32, 8 signed K4 operators 4x4.
"""
import sympy as sp,itertools,numpy as np,json
from cycle_archive_feedback import states,E,edge_index,signal_gen,cycles,idx

tree={(0,1),(0,2),(0,3)}
chords=tuple(e for e in E if e not in tree)
assert len(chords)==3
def blocks(a,b):
 a,b=(sp.Rational(z) for z in (a,b))
 out=[]
 for sign in itertools.product((-1,1),repeat=3):
  A=sp.zeros(4,4)
  for e in E:
   u,v=e
   w=b if v-u==2 else a
   if e in chords:w*=sign[chords.index(e)]
   A[u,v]=A[v,u]=w
  Q=A-(2*a+b)*sp.eye(4)
  eig=Q.charpoly().as_expr()
  out.append(dict(sign=sign,mat=A,symbolic_characteristic=sp.factor(eig),eigen=[float(x) for x in np.linalg.eigvalsh(np.array(Q,dtype=float))]))
 return out

def commutes_with_cycles(Q):
 max_diff=0;witness=None
 for mask in cycles:
  if mask==0:continue
  P=sp.zeros(len(states))
  for i,(p,m) in enumerate(states):
   j=idx[(p,m^mask)]
   P[i,j]=1
  d=Q*P-P*Q
  nonzero=sum(1 for x in d if x)
  if nonzero and not witness:witness=dict(mask=mask,nonzero_entries=nonzero,max_abs=max(abs(x) for x in d))
  max_diff=max(max_diff,nonzero)
 return witness

def main():
 res=[]
 for name,a,b in [('equal',1,1),('suppress',sp.Rational(5,4),sp.Rational(1,2)),('enhance',sp.Rational(1,2),2)]:
  Q,mean=signal_gen(a,b,0)
  sect=blocks(a,b)
  evQ=np.linalg.eigvalsh(np.array(Q,dtype=float))
  evB=np.sort(np.array([v for sector in sect for v in sector['eigen']],dtype=float))
  assert len(evB)==32 and np.max(np.abs(evQ-evB))<1e-10
  assert commutes_with_cycles(Q) is None
  unique={}
  for x in sect:
   s=str(x['symbolic_characteristic'])
   unique[s]=unique.get(s,0)+1
  charpolys=list(unique.items())
  nontrivial_max=max(float(ev[-1].real) for sec in sect for ev in [sec['eigen']] if sec['sign']!=(1,1,1))
  original_gap=-evQ[-2]
  row=dict(name=name,a=str(a),b=str(b),mean_activity=str(mean),
           physical_full_32_eigen_gap=float(original_gap),
           holonomy_sector_multiplicities=unique,
           eigen_reconstruction_max_error=float(np.max(np.abs(evQ-evB))))
  res.append(row)
  print('PASS',name,'gap',original_gap,'unique_4x4_charpolys',unique,'exact_32_sector_match',flush=True)
  if name=="equal":
   print('EQUAL CHARPOLYS',unique,flush=True)
 F,mean=signal_gen(1,1,1)
 witness=commutes_with_cycles(F)
 assert witness is not None
 print('PASS physical feedback breaks global archive-cycle translation symmetry:',witness,flush=True)
 data=dict(sector_result=res,feedback_commutator_witness=witness,
           conceptual_status="Physical cycle registers, Fourier Z2 signs are structural harmonics not quantum amplitudes and not pure gauge")
 path="/home/martin/Dokumenter/GTRCM_Truls_2026_10_28/holonomy_fourier_results.json"
 with open(path,"w") as f:json.dump(data,f,indent=2,default=str)
 print("SAVED",path,flush=True)
if __name__=="__main__":main()
