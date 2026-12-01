from itertools import product
from fractions import Fraction as F
# All 3-outcome probability laws on the quarter grid, all common
# 3-to-2 stochastic kernels on that grid. Exact integer numerators.
laws=[x for x in product(range(5),repeat=3) if sum(x)==4]
counts={"equal_input":0,"preserved_nonzero":0,"partially_lost":0,"fully_lost":0}
for p,q,k in product(laws,laws,product(range(5),repeat=3)):
 d=[a-b for a,b in zip(p,q)]
 input_tv=4*sum(map(abs,d))
 cols=[k,tuple(4-x for x in k)]
 output_tv=sum(abs(sum(x*y for x,y in zip(d,c))) for c in cols)
 loss=sum(min(sum(x*max(y,0) for x,y in zip(c,d)),sum(x*max(-y,0) for x,y in zip(c,d))) for c in cols)
 assert input_tv-output_tv==2*loss
 assert input_tv>=output_tv
 key="equal_input" if input_tv==0 else "preserved_nonzero" if input_tv==output_tv else "fully_lost" if output_tv==0 else "partially_lost"
 counts[key]+=1
print(len(laws),"laws;",5**3,"kernels;",sum(counts.values()),"exact checks")
print(counts)
