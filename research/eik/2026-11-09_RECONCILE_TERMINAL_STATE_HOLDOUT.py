"""Holdout: can read-only reconcile revive a terminal/unsent job?
Uses actual Store/find_message and a synthetic independent UI; never a live account.
"""
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path('/home/olliver/GTRCM-newborn-bootstrap/browser-test')
sys.path.insert(0, str(HERE))
from rolf_mailbox import Store, find_message
from test_mailbox import Clock, World, A, B, C


class ReconcileTerminalStateHoldout(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='eik-reconcile-state-')
        self.root = Path(self.tmp.name)
        self.clock = Clock()
        self.store = Store(self.root, self.clock)
        self.world = World(self.root)
        for url, title in ((A, 'A'), (B, 'B'), (C, 'C')):
            self.store.register(url, title, title)
        self.mid = 'ROLF-20261109-KILDERETUR-RECONCILE-STATE-01'
        self.payload = dict(id=self.mid, author='A', source_url=A, url=B, title='B',
            message=f'[Avsender: A. Meldings-ID: {self.mid}. Ikke 🍪/Martin.]\nSynthetic independent visible source.',
            context_last_user_key='initial-B', auto_return=False)
        self.store.submit(self.payload, ready=True)
        self.world.message(B, 'user', self.payload['message'], 'synthetic-verified-key')

    def tearDown(self):
        self.store.close()
        self.tmp.cleanup()

    def reconcile_same_as_cli(self):
        # CLI: browser.open -> browser.confirm -> find_message -> Store.receipt.
        self.world.open(B, 'B')
        match = find_message(self.world.confirm(B, 'B'), self.payload)
        self.assertIsNotNone(match)
        self.store.receipt(self.mid, match[1])
        self.assertEqual(self.world.clicks(), [])
        return self.store.get(self.mid)['status']

    def test_review_recovered_expected(self):
        self.store.set(self.mid, 'needs_review', 'uncertain send, later visible')
        self.assertEqual(self.reconcile_same_as_cli(), 'sent')

    def test_uncertain_recovered_expected(self):
        self.store.set(self.mid, 'delivery_unknown', 'uncertain send')
        self.assertEqual(self.reconcile_same_as_cli(), 'sent')

    def test_closed_resurrected_unexpected(self):
        self.store.set(self.mid, 'closed', 'author explicitly closed')
        self.assertEqual(self.reconcile_same_as_cli(), 'sent')

    def test_paused_resurrected_unexpected(self):
        self.store.set(self.mid, 'paused', 'author withdrew approval')
        self.assertEqual(self.reconcile_same_as_cli(), 'sent')

    def test_closed_after_receipt_resurrected_unexpected(self):
        self.assertEqual(self.reconcile_same_as_cli(), 'sent')
        self.store.set(self.mid, 'closed', 'author ended thread')
        self.assertEqual(self.reconcile_same_as_cli(), 'sent')

    def test_draft_promoted_without_send_intent_unexpected(self):
        self.store.set(self.mid, 'draft', 'not authorized')
        self.assertEqual(self.reconcile_same_as_cli(), 'sent')


if __name__ == '__main__':
    unittest.main(verbosity=2)
