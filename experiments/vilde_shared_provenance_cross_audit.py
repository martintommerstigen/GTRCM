#!/usr/bin/env python3
"""Independent tiny witnesses for shared-provenance information loss.
NOT a replication of Eira B203's 1793 cases or Tuva's Rook/Shrikhande graphs.
"""
from itertools import combinations, product
from collections import Counter
from pathlib import Path
import json

result=[]
for n in range(2,9):
    even=[v for v in product((0,1),repeat=n) if sum(v)%2==0]
    odd =[v for v in product((0,1),repeat=n) if sum(v)%2==1]
    count=0
    for k in range(n):
        for index in combinations(range(n),k):
            a=Counter(tuple(v[i] for i in index) for v in even)
            b=Counter(tuple(v[i] for i in index) for v in odd)
            assert a==b
            count+=1
    assert count==2**n-1
    assert {sum(v)%2 for v in even}=={0}
    assert {sum(v)%2 for v in odd}=={1}
    result.append({'n':n,'proper_marginals_equal':count})

caps=[(cap,min(4,cap),min(6,cap)) for cap in range(1,8)]
assert all(a==b for cap,a,b in caps if cap<=4)
assert all(a!=b for cap,a,b in caps if cap>=5)

O={0:0,1:0,2:1}
F={0:2,1:1,2:0}
assert O[0]==O[1] and O[F[0]]!=O[F[1]]

report={
 'warning':'Toy demonstrations, NOT original Eira/Tuva experiment reproduction',
 'parity_tests':result,
 'capped_count_4_vs_6':caps,
 'dynamic_observation_counterexample':{'initial':[O[0],O[1]],'successors':[O[F[0]],O[F[1]]]},
 'status':'PASS'
}
print(json.dumps(report,ensure_ascii=False,indent=2))
Path(__file__).with_name('vilde_provenance_toy_report.json').write_text(
    json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
