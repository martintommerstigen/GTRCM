from sweep_fast import State
from local_hazards import earliest_freeze_probability
from fractions import Fraction as F
import random,math
T=40000
for theta,law in [(-1,'inverse_product'),(0,'uniform'),(1,'product')]:
 count=0
 for i in range(T):
  rng=random.Random(1000000+1703*i+theta*7000000)
  g=State()
  for j in range(3):
   if not g.e():break
   g.birth(rng,theta);g.verify()
  count+=(g.e()==0)
 expected=float(earliest_freeze_probability(5,law)[0])
 z=(count/T-expected)/math.sqrt(expected*(1-expected)/T)
 print(law,'observed',count,T, count/T,'exact',expected,'zscore',z,flush=True)
 assert abs(z)<4
print('PASS')
