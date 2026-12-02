from itertools import product
n=3; U=(1<<n)-1; P=range(1<<n)
pairs=0; strict=0; unique=0; joint=0
for mask in range(1<<(n*n)):
 R=[{j for j in range(n) if mask>>(n*i+j)&1} for i in range(n)]
 def after(a):return sum(1<<j for j in range(n) if any(a>>i&1 and j in R[i] for i in range(n)))
 def before(b):return sum(1<<i for i in range(n) if any(b>>j&1 for j in R[i]))
 for a,b in product(P,repeat=2):
  assert (after(a)&b==0)==(a&before(b)==0)
  pairs+=1
  x=after(a&b);y=after(a)&after(b)
  assert x&~y==0
  strict+=x!=y;joint+=1
  for j in range(n):
   if sum(j in R[i] for i in range(n))<=1:
    assert (x>>j&1)==(y>>j&1)
    unique+=1
triple=0
for a,b,c in product(P,repeat=3):
 if a&b and a&c and b&c and not a&b&c:
  assert a and b and c
  triple+=1
# Local contact uses a free port; no read of the port is required.
def receive(s):return (True,False) if s==(False,False) else None
def release(s):return (False,False) if s==(True,False) else None
s=(False,False);t=receive(s)
assert s[1]==t[1] and receive(t) is None
assert receive(release(t))==t
print('RELATIONS',1<<(n*n),'EXCLUSION_DUALITY',pairs,'JOINT_IMAGE',joint,'STRICT',strict,'UNIQUE_PREDECESSOR',unique,'PAIRWISE_COMPATIBLE_JOINTLY_EMPTY',triple)
print('PASS')
