"""Review-only experiment. Creates its own temporary DB; no live path accepted.
Evidence authority is a TEST DOUBLE, not a production authenticator.
Run beside the frozen traffic_floor.py: python -m unittest -v test_uncertain_resolution
"""
from dataclasses import dataclass, replace
import json, tempfile, time, unittest, concurrent.futures, sqlite3
from pathlib import Path
from traffic_floor import Floor, Recipient

@dataclass(frozen=True)
class Evidence:
    chat: str
    scope: str
    message_id: str
    generation: int
    event_seq: int
    expires_ns: int
    no_dispatch: bool
    fenced: bool
    history_checked: bool
    message_absent: bool
    approved: bool
    reference: str = 'fixture-only-evidence'

class ReviewFixture:
    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.floor = Floor(Path(self.tmp.name)/'fixture.sqlite')
        self.proofs = {}  # test-double authority, never a real trust boundary

    def close_not_sent(self, target, mid, generation, event_seq, token):
        with self.floor._db() as c:
            c.execute('BEGIN IMMEDIATE')
            try:
                row = c.execute('SELECT * FROM claims WHERE chat=? AND message_id=?', (target.chat,mid)).fetchone()
                endpoint = c.execute('SELECT * FROM recipients WHERE chat=?', (target.chat,)).fetchone()
                clock = c.execute('SELECT generation FROM clock WHERE chat=?', (target.chat,)).fetchone()
                events = c.execute('SELECT * FROM events WHERE message_id=? ORDER BY seq', (mid,)).fetchall()
                if (not row or row['state'] != 'uncertain' or row['generation'] != generation
                    or not clock or clock['generation'] != generation or not endpoint
                    or (endpoint['scope'],endpoint['lane'],endpoint['label']) != (target.scope,target.lane,target.label)
                    or [e['state'] for e in events] != ['claimed','attempted','uncertain']
                    or any(e['chat'] != target.chat for e in events) or events[-1]['seq'] != event_seq):
                    raise ValueError('stale or mismatched claim')
                p = self.proofs.get(token)
                if (not isinstance(p,Evidence) or (p.chat,p.scope,p.message_id,p.generation,p.event_seq)
                    != (target.chat,target.scope,mid,generation,event_seq) or p.expires_ns <= time.monotonic_ns()
                    or not all(x is True for x in (p.no_dispatch,p.fenced,p.history_checked,p.message_absent,p.approved))):
                    raise ValueError('unverified evidence')
                c.execute('INSERT INTO events(message_id,chat,state,at_ns,evidence) VALUES(?,?,?,?,?)',
                          (mid,target.chat,'closed_not_sent',time.time_ns(),json.dumps({'reference':p.reference,'generation':generation,'uncertain_seq':event_seq})))
                if c.execute("DELETE FROM claims WHERE chat=? AND message_id=? AND generation=? AND state='uncertain'",(target.chat,mid,generation)).rowcount != 1:
                    raise ValueError('claim changed')
                c.commit()
            except BaseException:
                c.rollback(); raise

S=Recipient('11111111-1111-1111-1111-111111111111','g-p-fixture','teacher','Sender')
T=Recipient('22222222-2222-2222-2222-222222222222','g-p-fixture','teacher','Target')
M='FIXTURE-UNCERTAIN-001'
N='FIXTURE-NEW-0000001'
def snapshot(r):
    return dict(url=r.url,title=r.label,source_bound=True,schema_ok=True,busy=False,draft='',visible_chat_composers=1,load_error=False,limit_signals=[],messages=[{'role':'assistant'}])

class Tests(unittest.TestCase):
    def setUp(self):
        self.r=ReviewFixture(); self.addCleanup(self.r.tmp.cleanup); self.f=self.r.floor
        for x in (S,T): self.f.register(x,enabled=True)
        self.g=self.f.claim(M,S,T,'coordination',snapshot(T),T.url)['generation']
        self.f.advance(M,self.g,T,'attempted','write ahead fixture',snapshot(T),T.url)
        self.f.advance(M,self.g,T,'uncertain','no click (untrusted text)')
        self.before=self.f.snapshot(); self.seq=self.before['events'][-1]['seq']
        self.p=Evidence(T.chat,T.scope,M,self.g,self.seq,time.monotonic_ns()+60_000_000_000,True,True,True,True,True)
    def close(self,p=None,**kw):
        if p is not None:self.r.proofs['test']=p
        args=dict(target=T,mid=M,generation=self.g,event_seq=self.seq,token='test');args.update(kw)
        self.r.close_not_sent(**args)
    def reject(self,p=None,**kw):
        with self.assertRaises(ValueError):self.close(p,**kw)
        self.assertEqual(self.f.snapshot(),self.before)
    def test_no_click_text_only(self): self.reject()
    def test_unknown_dispatch(self): self.reject(replace(self.p,no_dispatch=None))
    def test_pending_callback(self): self.reject(replace(self.p,fenced=False))
    def test_message_observed(self): self.reject(replace(self.p,message_absent=False))
    def test_history_missing(self): self.reject(replace(self.p,history_checked=False))
    def test_no_approval(self): self.reject(replace(self.p,approved=False))
    def test_stale_evidence(self): self.reject(replace(self.p,expires_ns=0))
    def test_wrong_generation(self): self.reject(self.p,generation=self.g+1)
    def test_wrong_chat(self): self.reject(replace(self.p,chat=S.chat))
    def test_wrong_scope(self): self.reject(self.p,target=replace(T,scope='g-p-moved'))
    def test_wrong_event(self): self.reject(self.p,event_seq=self.seq-1)
    def test_new_claim_before_resolution(self):
        self.assertEqual(self.f.claim(N,S,T,'coordination',snapshot(T),T.url)['reason'],'recipient_reserved')
        self.assertEqual(self.f.snapshot(),self.before)
    def test_atomic_rollback(self):
        with self.f._db() as c:c.execute("CREATE TRIGGER reject_delete BEFORE DELETE ON claims BEGIN SELECT RAISE(ABORT,'fixture failure'); END")
        with self.assertRaises(sqlite3.IntegrityError):self.close(self.p)
        self.assertEqual(self.f.snapshot(),self.before)
    def test_success_no_replay_and_generation(self):
        self.close(self.p); after=self.f.snapshot()
        self.assertEqual(after['events'][:-1],self.before['events'])
        self.assertEqual(after['events'][-1]['state'],'closed_not_sent');self.assertEqual(after['claims'],[])
        with self.assertRaisesRegex(ValueError,'already used'):self.f.claim(M,S,T,'coordination',snapshot(T),T.url)
        new=self.f.claim(N,S,T,'coordination',snapshot(T),T.url)
        self.assertEqual(new['generation'],self.g+1)
        with self.assertRaises(ValueError):self.close(self.p)
        self.assertEqual(self.f.snapshot()['claims'][0]['message_id'],N)
    def test_competing_close(self):
        self.r.proofs['test']=self.p
        def go(_):
            try:self.close();return 'closed'
            except ValueError:return 'rejected'
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:out=list(pool.map(go,range(2)))
        self.assertEqual(sorted(out),['closed','rejected'])
        self.assertEqual(len(self.f.snapshot()['events']),4)

if __name__=='__main__':unittest.main(verbosity=2)
