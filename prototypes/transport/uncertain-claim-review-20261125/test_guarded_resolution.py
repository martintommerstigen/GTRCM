"""Offline contract model only. No live adapter or database accepted."""
from dataclasses import replace
from threading import RLock
import unittest
from test_uncertain_resolution import ReviewFixture, Tests as OldTests, S,T,M,N,snapshot

class EffectModel:
    """All synthetic producers MUST use this object; not a browser fence."""
    def __init__(self):
        self.lock=RLock()
        self.epoch=1
        self.pending=False
        self.outcome='not_dispatched'
        self.coverage=True
        self.retired=False
    def dispatch(self,epoch):
        with self.lock:
            if self.retired or epoch!=self.epoch: return False
            self.outcome='dispatched'
            return True

class GuardedReview(ReviewFixture):
    def __init__(self):
        super().__init__()
        self.effects=EffectModel()
    def close_guarded(self,target,mid,generation,event_seq,token,epoch):
        e=self.effects
        with e.lock:
            if (e.coverage is not True or e.pending is not False
                or e.outcome!='not_dispatched' or e.retired or e.epoch!=epoch):
                raise ValueError('effect evidence unavailable')
            # Model retirement before DB commit; on failure remain fenced.
            e.retired=True
            super().close_not_sent(target,mid,generation,event_seq,token)
    def close_not_sent(self,*a,**kw):
        raise ValueError('unguarded closure denied')

class GuardTests(unittest.TestCase):
    def setUp(self):
        self.old=OldTests()
        self.old.setUp()
        self.addCleanup(self.old.doCleanups)
        self.r=GuardedReview()
        self.addCleanup(self.r.tmp.cleanup)
        # Copy only the synthetic fixture database, never a user DB.
        with self.old.f._db() as source, self.r.floor._db() as dest:
            source.backup(dest)
        self.f=self.r.floor
        self.before=self.f.snapshot()
        self.r.proofs['test']=self.old.p
    def close(self,**kw):
        a=dict(target=T,mid=M,generation=self.old.g,event_seq=self.old.seq,token='test',epoch=1)
        a.update(kw);self.r.close_guarded(**a)
    def reject(self,**kw):
        with self.assertRaises(ValueError):self.close(**kw)
        self.assertEqual(self.f.snapshot(),self.before)
    def test_pending(self):
        self.r.effects.pending=True;self.reject()
    def test_delayed_already_dispatched(self):
        self.assertTrue(self.r.effects.dispatch(1));self.reject()
    def test_unknown_dispatch(self):
        self.r.effects.outcome=None;self.reject()
    def test_owner_changed(self):
        self.r.effects.epoch=2;self.reject()
    def test_missing_coverage(self):
        self.r.effects.coverage=None;self.reject()
    def test_wrong_target(self):
        self.reject(target=S)
    def test_wrong_scope(self):
        self.reject(target=replace(T,scope='g-p-moved'))
    def test_missing_proof(self):
        self.reject(token='absent')
    def test_no_approval(self):
        self.r.proofs['test']=replace(self.old.p,approved=False);self.reject()
    def test_retire_then_close(self):
        self.close()
        self.assertFalse(self.r.effects.dispatch(1))
        self.assertEqual(self.f.snapshot()['claims'],[])
        self.assertEqual(self.f.snapshot()['events'][-1]['state'],'closed_not_sent')
    def test_old_entry_denied(self):
        with self.assertRaises(ValueError):self.r.close_not_sent(T,M,self.old.g,self.old.seq,'test')
        self.assertEqual(self.f.snapshot(),self.before)
    def test_late_callback_at_commit(self):
        # Reentrant trace callback models a producer at the commit boundary.
        import contextlib
        original=self.f._db
        observed=[]
        @contextlib.contextmanager
        def interleaved():
            with original() as c:
                c.set_trace_callback(lambda sql: observed.append(self.r.effects.dispatch(1)) if 'INSERT INTO events' in sql and 'closed_not_sent' in sql else None)
                yield c
        self.f._db=interleaved
        self.close()
        self.assertEqual(observed,[False])
        self.assertEqual(self.f.snapshot()['claims'],[])
