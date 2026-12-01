import sys
from pathlib import Path
from collections import Counter
from itertools import product
from fractions import Fraction as F
import json
sys.path.insert(0,str(Path('originals').resolve()))
from hex_embodied_instrument_chain_10bit_exact import forward,C0,conserved
def tv(a,b):
    A=Counter(a); B=Counter(b)
    assert sum(A.values())==sum(B.values())
    return F(sum(abs(A[k]-B[k]) for k in A.keys()|B.keys()),2*sum(A.values()))
def run(prep):
    ends={'blank':[(0,0,0)],'r_unknown':list(product((0,1),(0,),(0,))), 'all_unknown':list(product((0,1),repeat=3))}[prep]
    init=[[(s,m,r,z,w) for s in range(64) if s%2==b for m in (0,1) for r,z,w in ends] for b in (0,1)]
    states=[v.copy() for v in init]; ctrl=[v.copy() for v in init]
    history=[[() for _ in v] for v in init]
    rows=[]
    for t in range(13):
        row={'step':t,'joint':str(tv(*states)),'w':str(tv(*[[s[4] for s in v] for v in states])),
             'm':str(tv(*[[s[1] for s in v] for v in states])),
             'mr':str(tv(*[[(s[1],s[2]) for s in v] for v in states])),
             'history':str(tv(*history)),
             'feedback_state_diff':sum(a!=b for va,vb in zip(states,ctrl) for a,b in zip(va,vb)),
             'feedback_w_diff':sum(a[4]!=b[4] for va,vb in zip(states,ctrl) for a,b in zip(va,vb))}
        assert row['joint']=='1'
        if rows: assert F(row['history'])>=F(rows[-1]['history'])
        rows.append(row)
        if t==12:break
        prev=states
        states=[[forward(*s) for s in v] for v in states]
        assert all(conserved(s[0])==conserved(q[0]) for v,w in zip(prev,states) for s,q in zip(v,w))
        def no_feedback(s):
            out=forward(*s)
            return (C0[s[0]],)+out[1:]
        ctrl=[[no_feedback(s) for s in v] for v in ctrl]
        history=[[h+(s[4],) for h,s in zip(v,w)] for v,w in zip(history,states)]
    print(prep,'initial n per group',len(init[0]))
    for row in rows: print(row)
    return rows
results={prep:run(prep) for prep in ('blank','r_unknown','all_unknown')}
json.dump(results,open('results.json','w'),indent=2)
print('EXACT REPEAT CHECKS PASS')
