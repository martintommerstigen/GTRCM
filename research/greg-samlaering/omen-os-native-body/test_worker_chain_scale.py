"""Stress test of repeated renewal/transfer, not live worker creation.
A new local Field is exposed to one real contact, then its own separate
holdout contact. Three alternatives compare the same physical outcomes.
Prior teachers are overwritten as active roles; only summaries retained."""
import json,tempfile
from pathlib import Path
from test_worker_cycles import Field,uniform,read,learn,p_error,actual
from test_worker_inheritance import fresh

def run():
    with tempfile.TemporaryDirectory() as td:
        root=Path(td);i=0
        def get(cap):
            nonlocal i
            i+=1;return actual(root/str(i),cap)
        regimes=[]
        for block in (1,8,64,1024):
            unguarded=Field();gated=Field()
            for _ in range(20):
                y=get(65536);learn(unguarded,y);learn(gated,y)
            n=1024;tot={k:0. for k in ('unguarded','gated','blank')};switch={k:0. for k in tot};sw=0
            for t in range(n):
                cap=65536 if (t//block)%2==0 else 4096
                y=get(cap);truth=get(cap)
                # Each policy processes the one actual local contact once.
                u=Field();learn(u,y,read(unguarded));g,_=fresh(gated,y);b=Field();learn(b,y)
                for key,f in [('unguarded',u),('gated',g),('blank',b)]:
                    e=p_error(read(f),truth);tot[key]+=e
                    if t%block==0 and t: switch[key]+=e
                if t%block==0 and t:sw+=1
                unguarded,gated=u,g
            regimes.append({'block_contacts':block,'depth':n,'switches':sw,
                            'mean_brier':{k:v/n for k,v in tot.items()},
                            'at_switch_brier':{k:v/sw if sw else None for k,v in switch.items()}})
        return {'real_contacts':i,'regimes':regimes}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True))
