"""Late visibility after uncertain send: isolated tests of real Store/Engine.
No live browser, production mailbox or real messages are touched.
"""
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path('/home/olliver/GTRCM-newborn-bootstrap/browser-test')
sys.path.insert(0, str(HERE))
from rolf_mailbox import Store, Engine, find_message, Review
from test_mailbox import Clock, World, A, B, C


class LateVisibilityContract(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='eik-late-visibility-')
        self.root = Path(self.tmp.name)
        self.clock = Clock()
        self.store = Store(self.root, self.clock)
        self.world = World(self.root)
        for url, title in [(A, 'A'), (B, 'B'), (C, 'C')]:
            self.store.register(url, title, title)
        self.engine = Engine(self.store, self.world)
        self.mid = 'ROLF-20261109-KILDERETUR-LATE-VISIBILITY-01'
        self.payload = dict(id=self.mid, author='A', source_url=A, url=B, title='B',
            message=f'[Avsender: A. Meldings-ID: {self.mid}. Ikke 🍪/Martin.]\nTest.',
            context_last_user_key='initial-B', auto_return=False)
        self.store.submit(self.payload, ready=True)
        self.store.set(self.mid, 'delivery_unknown', 'simulated crash after durable intent')

    def tearDown(self):
        self.store.close()
        self.tmp.cleanup()

    def test_absence_moves_to_review_without_click(self):
        self.assertEqual(self.engine.tick()['event'], 'needs_review')
        self.assertEqual(self.store.get(self.mid)['status'], 'needs_review')
        self.assertEqual(self.world.clicks(), [])

    def test_late_visibility_not_automatically_revisited(self):
        self.assertEqual(self.engine.tick()['event'], 'needs_review')
        self.world.message(B, 'user', self.payload['message'], 'late-ui-key')
        self.assertEqual(self.engine.tick()['event'], 'idle')
        self.assertIsNone(self.store.get(self.mid)['receipt'])
        self.assertEqual(self.world.clicks(), [])

    def test_explicit_reconciliation_recovers_late_visibility(self):
        self.assertEqual(self.engine.tick()['event'], 'needs_review')
        self.world.message(B, 'user', self.payload['message'], 'late-ui-key')
        independent = self.world.confirm(B, 'B')
        match = find_message(independent, self.payload)
        self.assertIsNotNone(match)
        self.store.receipt(self.mid, match[1])
        self.assertEqual(self.store.get(self.mid)['status'], 'sent')
        self.assertEqual(self.world.clicks(), [])
        self.assertEqual(self.store.get(self.mid)['receipt'] is not None, True)

    def test_negative_wrong_text_cannot_reconcile(self):
        self.assertEqual(self.engine.tick()['event'], 'needs_review')
        self.world.message(B, 'user', self.payload['message'] + ' TAMPERED', 'late-bad')
        with self.assertRaises(Review):
            find_message(self.world.confirm(B, 'B'), self.payload)
        self.assertIsNone(self.store.get(self.mid)['receipt'])
        self.assertEqual(self.world.clicks(), [])

    def test_negative_assistant_quote_is_not_delivery(self):
        self.assertEqual(self.engine.tick()['event'], 'needs_review')
        self.world.message(B, 'assistant', self.payload['message'], 'assistant-quote', True)
        self.assertIsNone(find_message(self.world.confirm(B, 'B'), self.payload))
        self.assertIsNone(self.store.get(self.mid)['receipt'])
        self.assertEqual(self.world.clicks(), [])


if __name__ == '__main__':
    unittest.main(verbosity=2)

[executed on device: Greg (59e04d52-5731-4d40-979f-9ab0df034684)]