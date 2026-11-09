#!/usr/bin/env python3
"""Isolated holdout against existing Engine; no browser or live mailbox writes."""
import json,sys,tempfile
from pathlib import Path
sys.path.insert(0,'/home/olliver/GTRCM-newborn-bootstrap/browser-test')
from rolf_mailbox import Store,Engine,Review,last_user_key
from test_mailbox import World,Clock,A,B

class TransitionWorld(World):
    def __init__(self,root,callback=None):
        super().__init__(root);self.callback=callback
    def open(self,url,title):
        s=super().open(url,title)
        if self.callback:self.callback()
        return s
    def send(self,p,before):
        current=super().open(p["url"],p["title"])
        if last_user_key(current)!=last_user_key(before) or current["busy"] or current["draft"].strip():
            raise Review("UI changed after preflight; no click")
        return super().send(p,before)

def run(case):
    with tempfile.TemporaryDirectory(prefix='eik_holdout_') as td:
        root=Path(td);clock=Clock();s=Store(root,clock)
        try:
            s.register(A,'A','A');s.register(B,'B','B')
            mid='ROLF-20261109-EIK-'+case.upper().replace('_','-')
            p={'id':mid,'author':'A','url':B,'title':'B','message':f'[Avsender: A. Meldings-ID: {mid}. Ikke 🍪/Martin.]\nHoldout.', 'context_last_user_key':'initial-B','auto_return':False,'valid_until':1005}
            s.submit(p,ready=True)
            callback=None
            if case=='expire_during_open':callback=lambda:clock.advance(6)
            if case=='revoke_during_open':callback=lambda:s.set(mid,'paused','source revoked during independent open')
            if case=='changed_context':callback=lambda:world.message(B,'user','new user context','human-later')
            world=TransitionWorld(root)
            world.callback=callback
            if case=='expired_before_tick':clock.advance(6)
            result=Engine(s,world).tick()
            return {'case':case,'result':result['event'],'clicks':len(world.clicks()),'final_status':s.get(mid)['status'],'clock':clock.now}
        finally:s.close()

if __name__=='__main__':
    rows=[run(c) for c in ['baseline','expired_before_tick','expire_during_open','revoke_during_open','changed_context']]
    for r in rows:print(json.dumps(r))
    assert rows[0]['clicks']==1 and rows[0]['result']=='sent'
    assert rows[1]['clicks']==0 and rows[1]['result']=='mandate_expired'
    assert rows[2]['clicks']==1 and rows[2]['clock']>1005
    assert rows[3]['clicks']==1 and rows[3]['final_status']=='sent'
    assert rows[4]['clicks']==0 and rows[4]['result']=='needs_review'
    print('PASS: 5 isolated deterministic controls; 2 demonstrated stale-authorization sends')
