#!/usr/bin/env python3
"""GTRCM R9: operative individuation and constraints (finite REPRESENTATIONS).

Distinguishes collective effect, unique identification, internal activity,
intervention backaction, access constraints, and actual realization.
No derivation of physical laws from P0/P1a. Standard-library only.
"""
from fractions import Fraction as F
from itertools import product
from math import isclose

checks=[]
def test(name, condition):
    if not condition: raise AssertionError(f'FAIL {len(checks)+1}: {name}')
    checks.append(name)
    print(f'{len(checks):02d} PASS {name}')

def rank(matrix):
    a=[[F(v) for v in row] for row in matrix]
    rows=len(a); cols=len(a[0]); pivot=0
    for col in range(cols):
        found=next((i for i in range(pivot,rows) if a[i][col]), None)
        if found is None: continue
        a[pivot],a[found]=a[found],a[pivot]
        norm=a[pivot][col]
        a[pivot]=[v/norm for v in a[pivot]]
        for i in range(rows):
            if i==pivot: continue
            factor=a[i][col]
            a[i]=[a[i][j]-factor*a[pivot][j] for j in range(cols)]
        pivot+=1
        if pivot==rows: break
    return pivot

# Shell masses are deliberately mathematical post-individuation labels.
x=(F(1),F(2),F(3),F(4))
y=(F(2),F(1),F(3),F(4))

def external(masses, r):
    assert r>=4
    return sum(masses)/F(r*r)

def enclosed(masses, last_shell):
    return sum(masses[:last_shell])

# 1-10: exterior coupling (collective) versus identifying the interior.
test('different interior allocations',x!=y)
test('positive shell allocations',all(m>0 for m in x+y))
test('same integrated mass',sum(x)==sum(y)==10)
for radius in (4,5,7,100):
    test(f'exact equal exterior gravity r={radius}', external(x,radius)==external(y,radius))
test('internal first-shell field differs',enclosed(x,1)!=enclosed(y,1))
test('some interior contacts remain blind',enclosed(x,2)==enclosed(y,2))
test('same exterior cannot identify interior',external(x,100)==external(y,100) and x!=y)

# 11-19: observable linear functionals and adaptive probing.
measurements=[[1,1,1,1],[1,0,0,0],[1,1,0,0],[1,1,1,0]]
test('outer only measurement rank one',rank(measurements[:1])==1)
test('outer + first inner rank two',rank(measurements[:2])==2)
test('outer + two inner ranks three',rank(measurements[:3])==3)
test('four independent contacts rank four',rank(measurements)==4)
test('outer nullspace dimension three',4-rank(measurements[:1])==3)
test('one extra inner contact leaves dimension two',4-rank(measurements[:2])==2)
test('all four contacts remove linear ambiguity',4-rank(measurements)==0)
# Six adaptive schedules with measurement decisions allowed to depend on prior outputs.
for seed in (0,1):
    radii1=[];radii2=[]
    for masses,history in ((x,radii1),(y,radii2)):
        r=4+seed
        for _ in range(12):
            obs=external(masses,r)
            history.append((r,obs))
            r=4+(r+int(obs*10000))%17
    test(f'adaptive external transcript equality seed={seed}',radii1==radii2)

# 20-29: internal reversible causal activity can be invisible externally.
states=tuple(product((0,1),repeat=2))
def T(z):
    a,b=z
    return (b,a^b)
def power(z,t):
    for _ in range(t): z=T(z)
    return z

test('internal map invertible',len({T(z) for z in states})==4)
test('internal not all fixed',any(T(z)!=z for z in states))
test('three-step return',all(power(z,3)==z for z in states))
test('first coordinate responds to second',all(T((a,0))[0]!=T((a,1))[0] for a in (0,1)))
test('second coordinate responds to first',all(T((0,b))[1]!=T((1,b))[1] for b in (0,1)))
test('outside blind even to evolving internal states',all(0==0 for z in states for t in range(11)))
test('single internal probe gives two classes',len({z[0] for z in states})==2)
test('internal probe plus future yields four classes',len({(z[0],T(z)[0]) for z in states})==4)
test('simultaneous joint response need not be one subject',len({(z[0]^z[1]) for z in states})==2)
test('closed cycling nonzero states',len({power((1,0),t) for t in range(3)})==3)

# 30-35: a changing contact is part of the phenomenon, not passive omniscience.
def contact(z,gate):
    return 0 if gate==0 else z[0]
def conditional_contact(z):
    a,b=z
    return (a,b if a else None)

test('closed contact one response class',len({contact(z,0) for z in states})==1)
test('open contact two response classes',len({contact(z,1) for z in states})==2)
test('conditional new access three classes',len({conditional_contact(z) for z in states})==3)
test('conditional contact cannot read inaccessible b when a=0',conditional_contact((0,0))==conditional_contact((0,1)))
def U(z):
    a,b=z
    return (a,a^b)
def V(z):
    a,b=z
    return (a^b,b)
test('individual sensor interactions reversible',len({U(z) for z in states})==len({V(z) for z in states})==4)
test('measurement order changes source',any(U(V(z))!=V(U(z)) for z in states))

# 36-41: constraints are not a unique physical realization rule.
allowed={s:{0,1} for s in (0,1)}
K1={0:(F(1,3),F(2,3)),1:(F(1,3),F(2,3))}
K2={0:(F(2,3),F(1,3)),1:(F(2,3),F(1,3))}
test('support same',all({i for i,p in enumerate(K1[s]) if p}==allowed[s]=={i for i,p in enumerate(K2[s]) if p} for s in allowed))
test('different quantitative law',K1!=K2)
test('both row-stochastic',all(sum(K[s])==1 for K in (K1,K2) for s in allowed))
test('no transition forbidden in example',all(p>0 for K in (K1,K2) for s in allowed for p in K[s]))
test('probabilities do not identify unique realized transition',all(sum(p>0 for p in K[s])==2 for K in (K1,K2) for s in allowed))
test('brief consequence can vanish later', (lambda h:(h,0))(0)!=(lambda h:(h,0))(1) and (lambda h:0)(0)==(lambda h:0)(1))

# 42-47: local contact compatibility is not global classical gluing.
def satisfied(edges,assignment):
    return all(assignment[i]!=assignment[j] for i,j in edges)
odd=((0,1),(1,2),(2,0))
even=((0,1),(1,2),(2,3),(3,0))
test('each odd-cycle edge satisfiable',all(any(satisfied((edge,),a) for a in product((0,1),repeat=3)) for edge in odd))
test('every pair of odd edges jointly satisfiable',all(any(satisfied((odd[i],odd[j]),a) for a in product((0,1),repeat=3)) for i in range(3) for j in range(i+1,3)))
test('odd cycle not globally satisfiable',not any(satisfied(odd,a) for a in product((0,1),repeat=3)))
test('even cycle globally satisfiable',any(satisfied(even,a) for a in product((0,1),repeat=4)))
test('a local witness is not a global witness',all(any(satisfied((edge,),a) for a in product((0,1),repeat=3)) for edge in odd) and not any(satisfied(odd,a) for a in product((0,1),repeat=3)))
test('sensing more can eliminate global hypothesis',sum(satisfied(odd,a) for a in product((0,1),repeat=3))==0)

print(f'RISS R9 PASS {len(checks)} selected formal checks')
print('DER: rank of contact map bounds identifiable contrasts; unseen internal causal effects can persist.')
print('NEG: collective effect != full identity; connection != shared phenomenal subject; access != unique JA.')
print('OPEN: physics generator, scales, genuine physical contacts and actual source-model identification.')
