"""Isolated two-process contract for Rolf mailbox intent/revocation.
No live mailbox, browser, token, or production code is touched.
"""
import multiprocessing as mp
import os
import sqlite3
import tempfile
import unittest
from pathlib import Path


def init(path, deadline=1000.0):
    with sqlite3.connect(path) as db:
        db.execute('CREATE TABLE jobs(id TEXT PRIMARY KEY,status TEXT NOT NULL,deadline REAL NOT NULL)')
        db.execute('CREATE TABLE events(seq INTEGER PRIMARY KEY AUTOINCREMENT, action TEXT NOT NULL)')
        db.execute("INSERT INTO jobs VALUES('J','ready',?)", (deadline,))


def transition(path, action, now=100.0):
    db = sqlite3.connect(path, timeout=4, isolation_level=None)
    try:
        db.execute('BEGIN IMMEDIATE')
        status, deadline = db.execute("SELECT status,deadline FROM jobs WHERE id='J'").fetchone()
        if action == 'claim':
            result = 'intent' if status == 'ready' and now < deadline else 'rejected'
            if result == 'intent':
                db.execute("UPDATE jobs SET status='delivery_unknown' WHERE id='J'")
        elif action == 'revoke':
            result = 'cancelled' if status == 'ready' else 'in_flight_uncertain' if status == 'delivery_unknown' else 'already_stopped'
            if result == 'cancelled':
                db.execute("UPDATE jobs SET status='paused' WHERE id='J'")
        else:
            raise ValueError(action)
        db.execute('INSERT INTO events(action) VALUES(?)', (action + ':' + result,))
        db.execute('COMMIT')
        return result
    except BaseException:
        db.execute('ROLLBACK')
        raise
    finally:
        db.close()


def naive_worker(path, go, output, preflight):
    db = sqlite3.connect(path)
    try:
        observed = db.execute("SELECT status FROM jobs WHERE id='J'").fetchone()[0]
        preflight.put(observed)
        if not go.wait(4):
            output.put("barrier_timeout")
            return
        if observed == "ready":
            db.execute("UPDATE jobs SET status='delivery_unknown' WHERE id='J'")
            db.commit()
            output.put("naive_intent_after_revoke")
    finally:
        db.close()


def process_worker(path, action, go, output, now=100.0, preflight=None):
    if preflight is not None:
        with sqlite3.connect(path) as db:
            observed = db.execute("SELECT status FROM jobs WHERE id='J'").fetchone()[0]
        preflight.put(observed)
    if not go.wait(4):
        output.put('barrier_timeout')
        return
    try:
        output.put(transition(path, action, now))
    except Exception as e:
        output.put(type(e).__name__ + ':' + str(e))


class CrossProcessIntentContract(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='eik-cas-holdout-')
        self.path = str(Path(self.tmp.name) / 'isolated.sqlite3')
        init(self.path)
        self.ctx = mp.get_context('spawn')

    def tearDown(self):
        self.tmp.cleanup()

    def state(self):
        with sqlite3.connect(self.path) as db:
            return (db.execute("SELECT status FROM jobs WHERE id='J'").fetchone()[0],
                    [r[0] for r in db.execute('SELECT action FROM events ORDER BY seq')])

    def start(self, action, go, output, preflight=None, now=100.0):
        p = self.ctx.Process(target=process_worker,
                             args=(self.path, action, go, output, now, preflight))
        p.start()
        return p

    def finish(self, proc):
        proc.join(5)
        self.assertFalse(proc.is_alive(), 'worker hung')
        self.assertEqual(proc.exitcode, 0)

    def test_negative_control_naive_stale_read_overwrites_revocation(self):
        go = self.ctx.Event(); out = self.ctx.Queue(); observed = self.ctx.Queue()
        worker = self.ctx.Process(target=naive_worker, args=(self.path, go, out, observed))
        worker.start()
        try:
            self.assertEqual(observed.get(timeout=4), "ready")
            self.assertEqual(transition(self.path, "revoke"), "cancelled")
            go.set(); self.assertEqual(out.get(timeout=4), "naive_intent_after_revoke")
        finally:
            go.set(); self.finish(worker)
        self.assertEqual(self.state()[0], "delivery_unknown")

    def test_revoke_between_preflight_and_claim(self):
        go = self.ctx.Event(); out = self.ctx.Queue(); observed = self.ctx.Queue()
        worker = self.start('claim', go, out, observed)
        try:
            self.assertEqual(observed.get(timeout=4), 'ready')
            self.assertEqual(transition(self.path, 'revoke'), 'cancelled')
            go.set(); self.assertEqual(out.get(timeout=4), 'rejected')
        finally:
            go.set(); self.finish(worker)
        self.assertEqual(self.state(), ('paused', ['revoke:cancelled','claim:rejected']))

    def test_claim_before_revoke_is_not_false_cancellation(self):
        go = self.ctx.Event(); out = self.ctx.Queue()
        worker = self.start('claim', go, out)
        try:
            go.set(); self.assertEqual(out.get(timeout=4), 'intent')
        finally:
            self.finish(worker)
        self.assertEqual(transition(self.path, 'revoke'), 'in_flight_uncertain')
        self.assertEqual(self.state(), ('delivery_unknown', ['claim:intent','revoke:in_flight_uncertain']))

    def test_two_processes_compete_for_single_intent(self):
        go = self.ctx.Event(); out = self.ctx.Queue()
        workers = [self.start('claim', go, out) for _ in range(2)]
        try:
            go.set(); results = sorted([out.get(timeout=4),out.get(timeout=4)])
        finally:
            for worker in workers:self.finish(worker)
        self.assertEqual(results, ['intent','rejected'])
        self.assertEqual(self.state()[0], 'delivery_unknown')

    def test_expiry_after_preflight_blocks_claim(self):
        go = self.ctx.Event(); out = self.ctx.Queue(); observed = self.ctx.Queue()
        worker = self.start('claim', go, out, observed, now=1100.0)
        try:
            self.assertEqual(observed.get(timeout=4), 'ready')
            go.set(); self.assertEqual(out.get(timeout=4), 'rejected')
        finally:
            go.set(); self.finish(worker)
        self.assertEqual(self.state()[0], 'ready')

    def test_external_click_remains_unproven_after_intent(self):
        self.assertEqual(transition(self.path, 'claim'), 'intent')
        # A browser failure after the database commit has no reliable outcome.
        self.assertEqual(self.state()[0], 'delivery_unknown')
        self.assertEqual(transition(self.path, 'claim'), 'rejected')
        self.assertEqual(transition(self.path, 'revoke'), 'in_flight_uncertain')


if __name__ == '__main__':
    unittest.main(verbosity=2)
