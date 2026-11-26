"""Prisme/Søm: minimal structural counterexample to output-only learning inference.

NOT a model of RustWorld, Gaia's ecology, humans or ChatGPT consciousness.
Two agents receive identical data and give identical first observable replies,
but only one retains a change that affects a later independent probe.
"""
from fractions import Fraction as F
import unittest

def episode(message, *, update, contact=True):
    state=F(0)
    delivered=message if contact else None
    # Both systems intentionally return the same immediate receipt.
    receipt='ACK' if delivered is not None else 'NO_CONTACT'
    if delivered is not None and update:
        state=F(delivered)
    # Independent subsequent readout, not part of receipt.
    return receipt,state

class DistinctConsequences(unittest.TestCase):
    def test_same_input_same_immediate_observable(self):
        for signal in (0,F(1,4),F(1,2),1):
            a=episode(signal,update=True)
            b=episode(signal,update=False)
            self.assertEqual(a[0],b[0])
            self.assertEqual(a[0],'ACK')
    def test_same_immediate_observable_different_later_response(self):
        a=episode(F(1,2),update=True)
        b=episode(F(1,2),update=False)
        self.assertEqual(a[0],b[0])
        self.assertEqual(a[1],F(1,2))
        self.assertEqual(b[1],F(0))
    def test_remove_contact_arrow_removes_delta(self):
        observed=episode(F(1,2),update=True,contact=True)
        disconnected=episode(F(1,2),update=True,contact=False)
        self.assertEqual(observed[1]-disconnected[1],F(1,2))
        self.assertEqual(disconnected[0],'NO_CONTACT')
    def test_empty_message_no_identification(self):
        a=episode(0,update=True)
        b=episode(0,update=False)
        self.assertEqual(a,b)
    def test_no_observer_equivalence_from_acked_transcript(self):
        # Neither the fact of delivery nor the matching receipt identifies the
        # hidden state-update rule; an intervention/probe is necessary.
        transcript=[episode(F(1,2),update=k)[0] for k in (False,True)]
        self.assertEqual(transcript,['ACK','ACK'])
if __name__=='__main__':
    unittest.main(verbosity=2)
