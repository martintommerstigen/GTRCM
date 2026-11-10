"""G2/G4: signed gateway attempt ledger cannot attest upstream event completeness.
Exact two-world Bernoulli gate counterexample. Toy HMAC key is a test fixture.
"""
from fractions import Fraction as F
from itertools import product
from hashlib import sha256
from hmac import new as hmac_new
import unittest

A=(F(1,4),F(1))
B=(F(1,2),F(1,2))
TEST_KEY=b'fixed-public-fixture-not-a-secret'

def joint_sz(p,g):
    return {(0,0):1-p,(0,1):F(0),(1,0):p*(1-g),(1,1):p*g}

def visible_law(p,g,n):
    rate=p*g
    return {z:rate**sum(z)*(1-rate)**(n-sum(z))
            for z in product((0,1),repeat=n)}

def signed_gateway_log(z):
    previous=b'genesis'
    result=[]
    for tick,flag in enumerate(z):
        record=f'tick={tick};gateway_event={flag}'.encode()
        digest=sha256(previous+record).digest()
        signature=hmac_new(TEST_KEY,digest,'sha256').hexdigest()
        result.append((tick,flag,digest.hex(),signature))
        previous=digest
    return tuple(result)

def joint_zw(p,g,sensitivity,false_positive):
    result={(z,w):F(0) for z in (0,1) for w in (0,1)}
    for (s,z),mass in joint_sz(p,g).items():
        wp=sensitivity if s else false_positive
        result[(z,1)]+=mass*wp
        result[(z,0)]+=mass*(1-wp)
    return result

def tv(left,right):
    return sum((abs(left[k]-right[k]) for k in left),F(0))/2

class SignedAttemptSourceAlias(unittest.TestCase):
    def test_visible_rate_is_identical(self):
        self.assertEqual(A[0]*A[1],B[0]*B[1])
        self.assertEqual(A[0]*A[1],F(1,4))

    def test_complete_visible_histories_match_exactly(self):
        for n in range(1,9):
            self.assertEqual(visible_law(*A,n),visible_law(*B,n))

    def test_signed_heartbeat_chain_is_identical_on_every_visible_history(self):
        for n in range(1,7):
            for z in product((0,1),repeat=n):
                source_A=z
                gate_A=(1,)*n
                source_B=tuple(1 if (flag or i%2==0) else 0
                               for i,flag in enumerate(z))
                gate_B=tuple(1 if flag else 0 for flag in z)
                emitted_A=tuple(s*g for s,g in zip(source_A,gate_A))
                emitted_B=tuple(s*g for s,g in zip(source_B,gate_B))
                self.assertEqual(emitted_A,z)
                self.assertEqual(emitted_B,z)
                self.assertEqual(signed_gateway_log(emitted_A),
                                 signed_gateway_log(emitted_B))
                self.assertEqual(len(signed_gateway_log(z)),n)

    def test_hidden_event_counts_differ(self):
        for n in (1,2,8,100):
            self.assertEqual(n*A[0],F(n,4))
            self.assertEqual(n*B[0],F(n,2))
            self.assertEqual(n*(B[0]-A[0]),F(n,4))

    def test_hidden_source_conditional_on_silent_gateway(self):
        ja=joint_sz(*A);jb=joint_sz(*B)
        self.assertEqual(ja[(1,0)],0)
        self.assertEqual(jb[(1,0)],F(1,4))
        self.assertEqual(jb[(1,0)]/(jb[(1,0)]+jb[(0,0)]),F(1,3))

    def test_upstream_witness_breaks_alias_if_natural_calibration_transports(self):
        s,f=F(3,4),F(1,4)
        ja=joint_zw(*A,s,f)
        jb=joint_zw(*B,s,f)
        self.assertEqual(tv(ja,jb),F(1,8))
        self.assertEqual(ja[(0,1)],F(3,16))
        self.assertEqual(jb[(0,1)],F(5,16))

    def test_downstream_witness_cannot_break_alias(self):
        s,f=F(3,4),F(1,4)
        def downstream(p,g):
            rate=p*g
            return {(z,w):(rate if z else 1-rate)*
                    ((s if z else f) if w else (1-(s if z else f)))
                    for z in (0,1) for w in (0,1)}
        self.assertEqual(downstream(*A),downstream(*B))

    def test_natural_calibration_shift_restores_upstream_alias(self):
        ja=joint_zw(*A,F(3,4),F(1,4))
        jb=joint_zw(*B,F(3,4),F(0))
        self.assertEqual(ja,jb)
        self.assertEqual(tv(ja,jb),0)

    def test_fixed_forced_state_calibration_is_not_natural_calibration(self):
        nominal=(F(3,4),F(1,4))
        natural_B=(F(3,4),F(0))
        self.assertNotEqual(nominal,natural_B)
        self.assertEqual(nominal[0],natural_B[0])

    def test_source_complete_cannot_be_inferred_from_valid_gateway_mac(self):
        z=(0,1,0,0,1,0)
        ledger=signed_gateway_log(z)
        self.assertEqual(len(ledger),6)
        for tick,flag,digest,signature in ledger:
            self.assertEqual(len(digest),64)
            self.assertEqual(len(signature),64)
        self.assertEqual(visible_law(*A,6)[z],visible_law(*B,6)[z])

if __name__=='__main__':
    unittest.main(verbosity=2)
