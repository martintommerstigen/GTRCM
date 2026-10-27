from selection_exact import start, born,elig,dgs,pred_drift
from fractions import Fraction as F
seq=[(1,2),(2,3),(3,4),(0,1),(0,1),(0,2),(3,5),(4,5),(4,5)]
S=start;pr=F(1)
for i,e in enumerate(seq):
 a=elig(S)
 assert e in a, (i,e,a)
 pr/=len(a)
 print(i, 'n',3+i,'e_before',len(a),'choice',e,'p_accum',str(pr),'drift',str(pred_drift(S)))
 S=born(S,e)
print('FINAL n',max(max(x) for x in S)+1,'e',len(elig(S)),'degrees',sorted(dgs(S).items()),'final paths',len(seq),'p_seq',pr)
assert not elig(S)
