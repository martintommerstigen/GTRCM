import sys
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import sympy as sp
sys.path.insert(0,str(Path('originals').resolve()))
from selje_mori import generator
def mat(rows):return sp.Matrix(rows)
def agg(labels):
    return mat([[int(l==j) for l in labels] for j in range(max(labels)+1)])
def lift(P):
    return P.T*sp.diag(*[1/s for s in P*sp.ones(P.cols,1)])
P=agg([(x%2)+2*m for m in range(2) for x in range(4)])
Q=agg([0,0,1,1])
L=lift(P);R=lift(Q);V=Q*P
assert P*L==sp.eye(4) and Q*R==sp.eye(2) and lift(V)==L*R
def compare(T,U):
    L=lift(U);A=U*T*L;J=sp.eye(T.rows)-L*U
    B=U*T;C=J*T*L;D=J*T
    assert U*J==sp.zeros(U.rows,T.rows)
    ys=[U*T**n for n in range(10)]
    kernel=[B*D**n*C for n in range(8)]
    for n in range(9):
        assert ys[n+1]==A*ys[n]+B*D**n*J+sum((kernel[n-1-k]*ys[k] for k in range(n)),sp.zeros(U.rows,T.rows))
    diffs=[]
    for i,j in combinations(range(T.rows),2):
        if U[:,i]!=U[:,j]:continue
        delays=[n for n in range(1,10) if ys[n][:,i]!=ys[n][:,j]]
        diffs.append((i,j,delays[0] if delays else None))
    projected=[ys[n]*L for n in range(10)]
    first=next((n for n in range(10) if projected[n]!=A**n),None)
    return diffs,first,kernel
for z in (F(1),F(2),F(3)):
    T=sp.eye(8)+mat(generator(z))/10
    G=P*T*L;H=Q*G*R
    E=P*T-G*P;J=Q*G-H*Q;U=V*T-H*V
    assert U==Q*E+J*P
    masked=[i for i in range(8) if E[:,i]!=sp.zeros(4,1) and Q*E[:,i]==sp.zeros(2,1)]
    cancel=[i for i in range(8) if Q*E[:,i]!=sp.zeros(2,1) and U[:,i]==sp.zeros(2,1)]
    a,na,ka=compare(T,P);b,nb,kb=compare(T,V)
    print('z',z,'intermediate defects masked',masked,'cancel',cancel)
    print('intermediate same-preparation first-separation',a,'first fresh-lift error',na)
    print('coarse same-preparation first-separation',b,'first fresh-lift error',nb)
    print('coarse kernel norms (sum abs)',[sum(abs(x) for x in K) for K in kb[:3]])
# Concrete negative: reversible 4-cycle has nonautonomous intermediate
# partition (0,0,1,2), yet autonomous coarser projection all states equal.
# Stronger nonconstant example: independent toggling bit and 4-cycle.
T=sp.zeros(8)
for i in range(8):T[(i//4^1)*4+(i%4+1)%4,i]=1
P2=agg([0,0,1,2,3,3,4,5]);Q2=agg([0,0,0,1,1,1]);V2=Q2*P2
G=P2*T*lift(P2);H=Q2*G*lift(Q2)
assert P2*T!=G*P2 and V2*T==H*V2
assert H==mat([[0,1],[1,0]])
print('reversible nonconstant coarse exact despite intermediate defect: PASS')
print('PASS all exact nested identities and memory recurrences')
