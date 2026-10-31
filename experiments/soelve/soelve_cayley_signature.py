#!/usr/bin/env python3
"""One simultaneous event algebra; compact phase vs noncompact Lorentz boost.
Exact GF? No: rational real 2x2. Matrix signature is an extra physical assumption.
"""
import json
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
I=((Q(1),Q(0)),(Q(0),Q(1)))
Gp=I
Gm=((Q(1),Q(0)),(Q(0),Q(-1)))
def mm(A,B):
 return tuple(tuple(sum((A[i][k]*B[k][j] for k in range(2)),Q(0))
                    for j in range(2)) for i in range(2))
def tr(A):return ((A[0][0],A[1][0]),(A[0][1],A[1][1]))
def scale(A,k):return tuple(tuple(k*A[i][j] for j in range(2)) for i in range(2))
def add(A,B):return tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))
def neg(A):return scale(A,-1)
def inv(A):
 d=A[0][0]*A[1][1]-A[0][1]*A[1][0]
 if not d:return None
 return ((A[1][1]/d,-A[0][1]/d),(-A[1][0]/d,A[0][0]/d))
def cayley(J):
 m=add(I,neg(scale(J,Q(1,2))))
 x=inv(m)
 if x is None:return None
 return mm(x,add(I,scale(J,Q(1,2))))
def invariant(C,G):return mm(mm(tr(C),G),C)==G
def generator_compatible(J,G):return add(mm(tr(J),G),mm(G,J))==((Q(0),Q(0)),(Q(0),Q(0)))
def serialize(A):return [[str(e) for e in row] for row in A]
def run():
 counts={'candidates':0,'invertible':0,'positive_selected':0,'lorentz_selected':0,'both_selected':0}
 for vals in product(range(-2,3),repeat=4):
  J=((Q(vals[0]),Q(vals[1])),(Q(vals[2]),Q(vals[3])))
  counts['candidates']+=1
  C=cayley(J)
  if C is None:continue
  counts['invertible']+=1
  cp=invariant(C,Gp);cm=invariant(C,Gm)
  assert cp==generator_compatible(J,Gp)
  assert cm==generator_compatible(J,Gm)
  counts['positive_selected']+=cp
  counts['lorentz_selected']+=cm
  counts['both_selected']+=(cp and cm)
 assert counts=={'candidates':625,'invertible':528,
                 'positive_selected':5,'lorentz_selected':5,'both_selected':1}
 q=Q(1,2)
 Cphase=cayley(((Q(0),-q),(q,Q(0))))
 Cboost=cayley(((Q(0),q),(q,Q(0))))
 assert Cphase==((Q(15,17),Q(-8,17)),(Q(8,17),Q(15,17)))
 assert Cboost==((Q(17,15),Q(8,15)),(Q(8,15),Q(17,15)))
 # Two null ray directions are respected separately with positive scales.
 assert (Cboost[0][0]+Cboost[0][1])==Q(5,3)
 assert (Cboost[0][0]-Cboost[0][1])==Q(3,5)
 data={'status':'conditional algebraic DER; B signature and dimensions imported',
       'enumeration':counts,
       'shared_microevent':'(I-J/2) v_new=(I+J/2) v_old',
       'necessary_sufficient':'C^T B C=B iff J^T B + B J=0',
       'positive_metric':{'B':serialize(Gp),'C':serialize(Cphase),'group':'SO(2) rotation; equivalently U(1) phase'},
       'indefinite_metric':{'B':serialize(Gm),'C':serialize(Cboost),'group':'SO(1,1) boost; preserves null lines',
                            'null_ray_multipliers':['5/3','3/5']},
       'limitations':['A common quadratic law does not select a particular B or its signature',
                      '1+1 Lorentz boost is not 3+1 spacetime or Einstein equation',
                      'Complex phase is not automatically quantum Born measurement']}
 Path('cayley_signature_results.json').write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
 print('PASS: 625 exact matrices, 528 nonsingular; SO2=5, SO11=5, overlap=1')
 print('PASS: same simultaneous event preserves positive phase or indefinite boost form')
 print('PASS: null ray rescalings 5/3 and 3/5, product unity')
if __name__=='__main__':run()
