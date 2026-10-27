"""Exact local-hazard edge race probabilities, three distinct laws.
Same admissibility, different law; never identified as fundamental GTRCM.
"""
from fractions import Fraction as F
from math import prod
from collections import Counter
K=5

def rate(form,a,b):
 if form=='uniform':return F(1)
 if form=='product':return F(a*b)
 if form=='inverse_product':return F(1,a*b)
 raise ValueError(form)

def earliest_freeze_probability(K,form):
 if K<=2:return F(1)
 p=F(3)
 factors=[]
 for j in range(K-2):
  d=2+j
  center=rate(form,d,d)
  outer=rate(form,d,2)
  p_event=center/(center+2*(j+1)*outer)
  p*=p_event
  factors.append(p_event)
 return p,factors
for k in range(3,9):
 print('CAP',k)
 for f in ['uniform','product','inverse_product']:
  p,fac=earliest_freeze_probability(k,f)
  print(f,'P_first_freeze',str(p),'float',float(p),'factors',list(map(str,fac)))
assert earliest_freeze_probability(5,'uniform')[0]==F(1,35)
assert earliest_freeze_probability(5,'product')[0]==F(3,44)
assert earliest_freeze_probability(5,'inverse_product')[0]==F(1,91)
print('PASS')
