from itertools import product
S=list(product((0,1),repeat=3))
P=list(product((0,1),repeat=2))
def edge(m,s,t):
    h,x,y=s
    k,a,b=t
    return (x^a^y^b)==h and k==(x^a^m)
def nxt(m,s):return [t for t in S if edge(m,s,t)]
def obs(m,s,n,read):
    if n==0:return {()}
    return {(read(t),)+w for t in nxt(m,s) for w in obs(m,t,n-1,read)}
edges=[sum(edge(m,s,t) for s in S for t in S) for m in (0,1)]
one=two=full=identify=traces=pred=0
for s in S:
    for m in (0,1):
        assert any(edge(m,t,s) for t in S);pred+=1
        for i in range(3):
            assert {t[i] for t in nxt(m,s)}=={0,1};full+=1
    a,b=(obs(m,s,1,lambda t:t[1:]) for m in (0,1))
    assert a==b and len(a)==2;one+=1
    a,b=(obs(m,s,2,lambda t:t[1:]) for m in (0,1))
    assert not a&b and len(a)==len(b)==4;two+=1
    for m,W in enumerate((a,b)):
        for p,q in W:
            assert m==(s[1]^p[0]^p[0]^p[1]^q[0]^q[1]);identify+=1
    for i in range(3):
        for n in range(7):
            a,b=(obs(m,s,n,lambda t:t[i]) for m in (0,1))
            assert a==b==set(product((0,1),repeat=n));traces+=len(a)
print('EDGES',edges,'PREDECESSOR',pred,'FULL_ACCESS',full,'ONE_STEP',one,'TWO_STEP',two,'MODE_IDENTIFICATION',identify,'TRACE_SUPPORT_COMPARISONS',traces,'PASS')
