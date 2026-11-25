"""Fyr Rolf: original negative witness from PR #182 comment 7172051459.
Preserved verbatim as a standalone counterexample, not a repair or live test.
Run beside the frozen review files. Successful exit demonstrates the unsafe
interleaving in the original fixture, NOT safety of the closure protocol.
"""
import contextlib, json, time
from test_uncertain_resolution import Tests, S,T,M,N,snapshot
case=Tests()
case.setUp()
try:
    r,f=case.r,case.f
    external={'owner_epoch':1,'pending':False,'dispatched':False}
    assert case.p.fenced and case.p.no_dispatch and not external['pending']
    r.proofs['test']=case.p
    original_db=f._db
    # External change after evidence issuance; SQLite claim unchanged.
    external.update(owner_epoch=2,pending=True)
    assert f.snapshot()==case.before
    @contextlib.contextmanager
    def interleaved_db():
        with original_db() as c:
            def trace(sql):
                if 'INSERT INTO events' in sql and 'closed_not_sent' in sql:
                    # Simulated external effect, not an actual browser action.
                    external.update(pending=False,dispatched=True)
            c.set_trace_callback(trace)
            yield c
    f._db=interleaved_db
    case.close()
    f._db=original_db
    after=f.snapshot()
    new=f.claim(N,S,T,'coordination',snapshot(T),T.url)
    assert external['dispatched'] and after['events'][-1]['state']=='closed_not_sent' and not after['claims']
    assert new['status']=='claimed'
    print(json.dumps({'proof_unexpired':time.monotonic_ns()<case.p.expires_ns,'external':external,'closure':after['events'][-1]['state'],'old_claims_after_close':len(after['claims']),'new_claim':new['status'],'new_generation':new['generation']}))
finally:
    case.doCleanups()
