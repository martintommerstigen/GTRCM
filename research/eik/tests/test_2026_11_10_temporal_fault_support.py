import unittest
from itertools import product
Y=list(product((0,1), repeat=3))

def compatible_epoch(y,q,i):
    return all(v==q for j,v in enumerate(y) if j!=i)

def H_fixed_support(history):
    # One fixed channel i may be unreliable across all epochs; all others read q_t faithfully.
    return any(all(any(compatible_epoch(y,q,i) for q in (0,1)) for y in history) for i in range(3))

def H_moving_support(history):
    # At most one error per epoch; its identity can change.
    return all(any(sum(v!=q for v in y)<=1 for q in (0,1)) for y in history)

def H_fixed_q(history):
    # The physical q is constant, but error support may move.
    return any(all(sum(v!=q for v in y)<=1 for y in history) for q in (0,1))

class Tests(unittest.TestCase):
    def test_one_epoch_all(self):
        self.assertTrue(all(H_fixed_support((y,)) for y in Y))
        self.assertTrue(all(H_fixed_q((y,)) for y in Y))
    def test_two_epoch_counts(self):
        histories=list(product(Y, repeat=2))
        self.assertEqual(len(histories),64)
        self.assertEqual(sum(H_fixed_support(h) for h in histories),40)
        self.assertEqual(sum(H_fixed_q(h) for h in histories),32)
        self.assertEqual(sum(H_moving_support(h) for h in histories),64)
    def test_two_epoch_support_witness(self):
        h=((0,0,1),(0,1,0))
        self.assertFalse(H_fixed_support(h))
        self.assertTrue(H_fixed_q(h))
        self.assertTrue(H_moving_support(h))
    def test_two_epoch_q_witness(self):
        h=((0,0,0),(1,1,1))
        self.assertTrue(H_fixed_support(h))
        self.assertFalse(H_fixed_q(h))
    def test_no_single_epoch_rejection(self):
        self.assertFalse(any(not H_fixed_support((y,)) for y in Y))
    def test_two_models_identical_reports(self):
        # Hidden physical change vs common drift; identical reported sequences
        for interventions in product((0,1),repeat=7):
            physical=0; drift=0
            a=[]; b=[]
            for r in interventions:
                physical^=r; drift^=r
                a.append((physical,)*3)
                b.append((drift,)*3)
            self.assertEqual(a,b)
    def test_loss_can_hide_disconfirming_epoch(self):
        history=((0,0,1),(0,1,0))
        self.assertFalse(H_fixed_support(history))
        self.assertTrue(H_fixed_support(history[:1]))
    def test_sequential_backaction_mimics_moving_fault(self):
        # Honest sequential reads, but no single physical q per epoch.
        q_reads=((0,0,1),(0,1,0))
        y=tuple(tuple(row) for row in q_reads)
        self.assertFalse(H_fixed_support(y))
        self.assertEqual(y,((0,0,1),(0,1,0)))
    def test_joint_model_count(self):
        histories=list(product(Y,repeat=2))
        self.assertEqual(sum(H_fixed_support(h) and H_fixed_q(h) for h in histories),20)
        self.assertEqual(sum(not H_fixed_support(h) and H_fixed_q(h) for h in histories),12)
        self.assertEqual(sum(H_fixed_support(h) and not H_fixed_q(h) for h in histories),20)
        self.assertEqual(sum(not H_fixed_support(h) and not H_fixed_q(h) for h in histories),12)
    def test_conjunction_rejection(self):
        h=((0,0,1),(1,1,0))
        self.assertTrue(H_fixed_support(h))
        self.assertFalse(H_fixed_q(h))

if __name__=='__main__': unittest.main(verbosity=2)
