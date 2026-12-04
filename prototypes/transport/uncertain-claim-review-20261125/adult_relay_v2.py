"""Isolated research fixture; only synthetic effects in SQLite. No live adapter.
Run this file directly; tests create temporary databases. Fyr's three witnesses
(PR 182 comment 7173697357) motivate the negative tests.
"""
import sqlite3, tempfile, unittest, secrets, hashlib, hmac, concurrent.futures
from pathlib import Path
from contextlib import contextmanager

class Port:
    def __init__(self, path):
        self.path = path
        with self.tx() as c:
            c.execute('CREATE TABLE IF NOT EXISTS actors(chat TEXT PRIMARY KEY, cap TEXT NOT NULL)')
            c.execute('CREATE TABLE IF NOT EXISTS attempts(id TEXT PRIMARY KEY, sender TEXT NOT NULL, target TEXT NOT NULL, state TEXT NOT NULL)')
            c.execute("CREATE UNIQUE INDEX IF NOT EXISTS active_target ON attempts(target) WHERE state != 'closed'")
            c.execute('CREATE TABLE IF NOT EXISTS effects(id TEXT PRIMARY KEY REFERENCES attempts(id))')
            c.execute('CREATE TABLE IF NOT EXISTS journal(seq INTEGER PRIMARY KEY, id TEXT NOT NULL, state TEXT NOT NULL)')
    @contextmanager
    def tx(self):
        c = sqlite3.connect(self.path, timeout=10, isolation_level=None)
        try:
            c.execute('PRAGMA foreign_keys=ON')
            c.execute('PRAGMA synchronous=FULL')
            c.execute('BEGIN IMMEDIATE')
            yield c
            c.commit()
        except BaseException:
            c.rollback(); raise
        finally: c.close()
    def register(self, chat):
        # Fixture administrator only; not an enrollment interface for callers.
        cap = secrets.token_hex(32)
        with self.tx() as c:
            c.execute('INSERT INTO actors VALUES (?,?)', (chat,self.digest(cap)))
        return cap
    @staticmethod
    def digest(cap): return hashlib.sha256(cap.encode()).hexdigest()
    def auth(self,c,chat,cap):
        row=c.execute('SELECT cap FROM actors WHERE chat=?',(chat,)).fetchone()
        if not row or not isinstance(cap,str) or not cap or not hmac.compare_digest(row[0],self.digest(cap)):
            raise ValueError('unauthorized')
    def propose(self,cap,mid,sender,target):
        with self.tx() as c:
            self.auth(c,sender,cap)
            if sender==target or not c.execute('SELECT 1 FROM actors WHERE chat=?',(target,)).fetchone(): raise ValueError('target')
            c.execute("INSERT INTO attempts VALUES (?,?,?,'claimed')",(mid,sender,target))
            c.execute("INSERT INTO journal(id,state) VALUES (?,'claimed')",(mid,))
    def send(self,cap,mid,sender,mode='normal'):
        if mode not in ('normal','timeout_before','timeout_after','crash_after_intent'): raise ValueError('mode')
        with self.tx() as c:
            self.auth(c,sender,cap)
            if c.execute("UPDATE attempts SET state='dispatch_intent' WHERE id=? AND sender=? AND state='claimed'",(mid,sender)).rowcount!=1: raise ValueError('stale or replay')
            c.execute("INSERT INTO journal(id,state) VALUES (?,'dispatch_intent')",(mid,))
        # Durable intent survives interruption; no recovery retry is provided.
        if mode=='crash_after_intent': return 'dispatch_intent'
        with self.tx() as c:
            if mode!='timeout_before': c.execute('INSERT INTO effects VALUES (?)',(mid,))
            state='visible' if mode=='normal' else 'uncertain'
            c.execute('UPDATE attempts SET state=? WHERE id=?',(state,mid))
            c.execute('INSERT INTO journal(id,state) VALUES (?,?)',(mid,state))
        return state
    def count(self):
        with self.tx() as c:return c.execute('SELECT count(*) FROM effects').fetchone()[0]

class Tests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup)
        self.path=Path(t.name)/'fixture.sqlite';self.p=Port(self.path)
        self.a=self.p.register('A');self.b=self.p.register('B');self.c=self.p.register('C')
    def test_fyr_unknown_actor(self):
        with self.assertRaises(ValueError):self.p.propose(None,'one','unknown','B')
        with self.assertRaises(ValueError):self.p.send(None,'one','unknown')
        self.assertEqual(self.p.count(),0)
    def test_missing_or_wrong_cap(self):
        for cap in (None,'',self.c):
            with self.assertRaises(ValueError):self.p.propose(cap,'one','A','B')
    def test_fyr_restart_after_effect(self):
        self.p.propose(self.a,'one','A','B');self.assertEqual(self.p.send(self.a,'one','A','timeout_after'),'uncertain')
        q=Port(self.path)
        with self.assertRaises(sqlite3.IntegrityError):q.propose(self.a,'one','A','B')
        with self.assertRaises(sqlite3.IntegrityError):q.propose(self.c,'two','C','B')
        with self.assertRaises(ValueError):q.send(self.a,'one','A')
        self.assertEqual(q.count(),1)
    def test_fyr_competing_ports(self):
        q=Port(self.path)
        def claim(args):
            p,cap,mid,actor=args
            try:p.propose(cap,mid,actor,'B');return (p,cap,mid,actor)
            except sqlite3.IntegrityError:return None
        with concurrent.futures.ThreadPoolExecutor(2) as pool:
            results=list(pool.map(claim,[(self.p,self.a,'one','A'),(q,self.c,'two','C')]))
        winners=[x for x in results if x];self.assertEqual(len(winners),1)
        p,cap,mid,actor=winners[0];self.assertEqual(p.send(cap,mid,actor),'visible');self.assertEqual(q.count(),1)
    def test_intent_survives_interruption(self):
        self.p.propose(self.a,'one','A','B');self.p.send(self.a,'one','A','crash_after_intent');q=Port(self.path)
        with self.assertRaises(ValueError):q.send(self.a,'one','A')
        with self.assertRaises(sqlite3.IntegrityError):q.propose(self.c,'two','C','B')
        self.assertEqual(q.count(),0)
    def test_timeout_before(self):
        self.p.propose(self.a,'one','A','B');self.p.send(self.a,'one','A','timeout_before')
        with self.assertRaises(ValueError):Port(self.path).send(self.a,'one','A')
        self.assertEqual(self.p.count(),0)
    def test_parallel_send(self):
        self.p.propose(self.a,'one','A','B');q=Port(self.path)
        def send(p):
            try:return p.send(self.a,'one','A')
            except ValueError:return 'blocked'
        with concurrent.futures.ThreadPoolExecutor(2) as pool:out=list(pool.map(send,[self.p,q]))
        self.assertEqual(sorted(out),['blocked','visible']);self.assertEqual(q.count(),1)
    def test_duplicate_registration(self):
        with self.assertRaises(sqlite3.IntegrityError):Port(self.path).register('A')
    def test_distinct_targets(self):
        self.p.propose(self.a,'one','A','B');self.p.propose(self.b,'two','B','C')
        self.p.send(self.a,'one','A');self.p.send(self.b,'two','B');self.assertEqual(self.p.count(),2)

if __name__=='__main__':unittest.main(verbosity=2)
