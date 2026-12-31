"""Receiver-owned peer contrast. No commands, source writes, reward or archive.
The peer can change the order of already offered contacts, not the result or
the receiver's learned field. An actual own return is the only teacher here.
"""
import math,hashlib
from native_transfer import components,loss,prominent
from operative_plasticity import prediction,uniform
ACTIONS=('create','remove','write','drain')
RETENTION=.97
def signature(key):return hashlib.sha256(key.encode()).hexdigest()[:16]
class Relation:
    def __init__(self,state=None):
        self.state={}
        if state is None:return
        if not isinstance(state,dict) or set(state)-set(ACTIONS):raise ValueError('peer state')
        for a,r in state.items():
            if not isinstance(r,list) or len(r)!=4:raise ValueError('peer row')
            g,d,w,v=r
            if type(g) not in (float,int) or type(d) not in (float,int) or not math.isfinite(g) or not math.isfinite(d) or not -67<=g<=67 or not 0<=d<=67 or not isinstance(w,str) or len(w)!=16 or set(w)-set('0123456789abcdef') or type(v) is not bool:raise ValueError('peer fields')
            self.state[a]=[float(g),float(d),w,v]
    def preview(self,own,peer,key):
        a,_=components(key)
        base=prediction(own[key]) if key in own else uniform()
        other=prediction(peer[key]) if key in peer else None
        if other is not None and prominent(other) is None:other=None
        e=self.state.get(a)
        authority=max(0.,min(1.,e[0]/max(1.,e[1]))) if e and e[3] else 0.
        # A trusted source provides a reason to look only where the response
        # is not currently resolved in the same way by the receiver.
        contrast=other is not None and prominent(base)!=prominent(other)
        return base,other,authority if contrast else 0.
    def encounter(self,key,preview,outcome):
        if type(outcome) is not int or outcome not in (-1,1):return False
        base,other,_=preview
        if other is None:return False
        a,_=components(key);w=signature(key);g,d,first,varied=self.state.get(a,[0.,0.,w,False])
        own_loss=loss(base,outcome)
        self.state[a]=[RETENTION*g+own_loss-loss(other,outcome),RETENTION*d+own_loss,first,varied or w!=first]
        return True
    def order(self,offered,own,peer):
        # Only reorders accessible offers. Existing Cell owns its inquiries
        # and may ignore this ordering (open question or less-known contact).
        previews={k:self.preview(own,peer,k) for k in offered}
        keys=sorted(offered,key=lambda k:-previews[k][2])
        return keys,previews
    def dump(self):return self.state
