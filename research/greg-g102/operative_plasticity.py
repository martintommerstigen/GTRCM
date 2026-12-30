"""Local operative metaplasticity. No event replay, age clock, or shared write.
Two bounded current response distributions and a local mixing connection.
A physical-return transaction updates both the response and mixing connection.
Parameters are engineering hypotheses, not GTRCM laws.
"""
import math,re
N=17
CAP=4096
FAST=.45
SLOW=.08
BOUND=6.
KEY=re.compile(r'desktop:[A-Za-z0-9_:,.\-]{1,150}\Z')
def probability(p):
    return isinstance(p,list) and len(p)==N and all(type(x) in (int,float) and math.isfinite(x) and 0<=x<=1 for x in p) and abs(sum(p)-1)<1e-6
def uniform():return [1/N]*N
def mixing(g):return 1/(1+math.exp(-g))
def prediction(row):
    f,s,g=row
    q=mixing(g)
    return [q*a+(1-q)*b for a,b in zip(f,s)]
def loss(p,i):return sum((v-(j==i))**2 for j,v in enumerate(p))
def step(row,i):
    f,s,g=row
    # Compare prediction BEFORE this contact to its consequence. Neither
    # layer reads the updated response of the other, or an archived outcome.
    g=max(-BOUND,min(BOUND,.98*g+4*(loss(s,i)-loss(f,i))))
    f=[(1-FAST)*v+FAST*(j==i) for j,v in enumerate(f)]
    s=[(1-SLOW)*v+SLOW*(j==i) for j,v in enumerate(s)]
    return [f,s,g]
def strength(row):
    # Weakness relative to no distinction; not a chronological expiry.
    # Capacity selection is an engineering limit, not biological forgetting.
    p=prediction(row)
    return sum((v-1/N)**2 for v in p)
class Field:
    def __init__(self,rows=None):
        self.rows={}
        if rows is not None:
            if not isinstance(rows,dict) or len(rows)>CAP:raise ValueError('capacity')
            for k,r in rows.items():
                if not isinstance(k,str) or not KEY.fullmatch(k) or not isinstance(r,list) or len(r)!=3 or not probability(r[0]) or not probability(r[1]) or type(r[2]) not in (float,int) or not math.isfinite(r[2]) or abs(r[2])>BOUND:
                    raise ValueError('invalid local connection')
                self.rows[k]=[list(r[0]),list(r[1]),float(r[2])]
        self.replaced=0
    def read(self,k,prior):
        if k in self.rows:return prediction(self.rows[k])
        return list(prior)
    def contact(self,k,outcome,prior):
        if not isinstance(k,str) or not KEY.fullmatch(k) or type(outcome) is not int or not -8<=outcome<=8 or not probability(prior):
            return False
        i=outcome+8
        row=self.rows.get(k)
        if row is None:
            # Import the live existing expectation once, but leave room for
            # a previously unsupported distinction. No writes to shared rows.
            p=[.5*a+.5/N for a in prior]
            row=[p,list(p),0.]
            if len(self.rows)>=CAP:
                # Replace least distinguished connection, not oldest contact.
                # No raw observations or per-event records are retained.
                victim=min(self.rows,key=lambda k:strength(self.rows[k]))
                del self.rows[victim]
                self.replaced+=1
        self.rows[k]=step(row,i)
        return True
    def dump(self):return self.rows
