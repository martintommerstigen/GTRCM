"""Candidate only: workers' predictions may seed a new local connection;
each receiver must meet its own actual material resistance.
Compare renewal/retention, single adaptive field, and frozen source.
No production state, no time clock, no lifetime deletion."""
import os,fcntl,tempfile,json,sys,copy
from pathlib import Path
H=Path.home();sys.path.insert(0,str(H/'claude/hel-greg/omen-os-v0/src'))
from contact import Contact
sys.path.insert(0,str(H/'.local/share/greg-programrom/code'))
from operative_plasticity import Field,uniform,mixing,loss
K='desktop:cycle:write'
def q(p):return p[9]/(p[7]+p[9])
def actual(root,cap):
    c=Contact(root)
    try:
        c.capacity=fcntl.fcntl(c.w,fcntl.F_SETPIPE_SZ,cap)
        left=c.capacity//2
        while left:left-=os.write(c.w,b'\0'*min(4096,left))
        assert c.measure()['pipe_fill']==.5
        r=c.operate('write')
        return 1 if r['accepted'] else -1
    finally:c.close()
def read(a):return a.read(K,uniform())
def learn(a,y,prior=None):
    assert a.contact(K,y,uniform() if prior is None else prior)
def p_error(p,y):return (q(p)-(y==1))**2
def choose(a,b,g):
    z=mixing(g)
    return [(1-z)*x+z*y for x,y in zip(a,b)]
def go():
    with tempfile.TemporaryDirectory() as td:
        root=Path(td);i=0
        def get(cap):
            nonlocal i
            i+=1;return actual(root/str(i),cap)
        source=Field()
        for _ in range(100):learn(source,get(65536))
        frozen=Field(copy.deepcopy(source.dump()))
        # independent physical contact for each receiver, including C's
        # source which is B's own updated response, never B's raw outcome.
        def chain(cap):
            b=Field();c=Field();u=Field();v=Field()
            for f,prior in ((b,read(source)),(u,uniform())):
                learn(f,get(cap),prior)
            for f,prior in ((c,read(b)),(v,uniform())):
                learn(f,get(cap),prior)
            truth=get(cap)
            return {'truth':truth,'B_q':q(read(b)),'C_q':q(read(c)),
                    'B_uniform_q':q(read(u)),'C_uniform_q':q(read(v)),
                    'C_loss':p_error(read(c),truth),'C_uniform_loss':p_error(read(v),truth)}
        shared=chain(65536);wrong=chain(4096)
        # Preserve older organization while a new worker has a real opportunity.
        # Existing Field's comparison/retention form, applied to the two responses.
        single=Field(copy.deepcopy(source.dump()));new=Field();g=0.;scores={}
        for tag,cap in [('same',65536),('changed',4096),('returned',65536),('changed_again',4096)]:
            errs={'frozen':0.,'single':0.,'renewal':0.};choices=[]
            for _ in range(24):
                a,b=read(frozen),read(new);s=read(single);p=choose(a,b,g)
                y=get(cap)
                for k,val in [('frozen',a),('single',s),('renewal',p)]:errs[k]+=p_error(val,y)
                # Same local meta update as operative_plasticity.step, no elapsed time.
                g=max(-6.,min(6.,.98*g+4*(loss(a,y+8)-loss(b,y+8))))
                learn(new,y,a);learn(single,y)
                choices.append(mixing(g))
            scores[tag]={'brier':{k:v/24 for k,v in errs.items()},'plastic_weight_first':choices[0],'plastic_weight_last':choices[-1]}
        assert frozen.dump()==source.dump()
        return {'chain_same':shared,'chain_wrong':wrong,'cycle':scores,'real_contacts':i,'old_retained':True}
if __name__=='__main__':print(json.dumps(go(),sort_keys=True))
