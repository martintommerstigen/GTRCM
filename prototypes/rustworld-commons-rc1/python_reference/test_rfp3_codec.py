import unittest
from dataclasses import replace
from rfp3_codec import parse_rfp3, pack_for_test, UntrustedRFP3, RFP3_SIZE
# RFP3 deliberately independent of the authenticated gateway.

class WireTests(unittest.TestCase):
    def test_48_byte_wire_format(self):
        data=UntrustedRFP3(2**100+1234,.65,.31,(.2,.3,-.1,.4,.5,.6))
        raw=pack_for_test(data)
        self.assertEqual(len(raw),48)
        recovered=parse_rfp3(raw)
        self.assertEqual(recovered.node_id, data.node_id)
        self.assertAlmostEqual(recovered.coherence,.65,places=6)
        self.assertEqual(len(recovered.vector),6)

    def test_rejects_nan(self):
        obj=UntrustedRFP3(10,float('nan'),0,(0.,)*6)
        with self.assertRaises(ValueError): pack_for_test(obj)
        raw=bytearray(pack_for_test(UntrustedRFP3(10,.2,.2,(.1,)*6)))
        raw[16:20] = bytes.fromhex('0000c07f')  # IEEE-754 quiet NaN
        with self.assertRaises(ValueError): parse_rfp3(bytes(raw))

    def test_rejects_partial(self):
        for n in (0,47,49,512):
            with self.assertRaises(ValueError):parse_rfp3(b'\x00'*n)

    def test_correlation_label_not_credentials(self):
        # Changing node_id is trivially possible; this cannot authorize rooms.
        base=UntrustedRFP3(1,.5,.5,(0.,)*6)
        altered=replace(base,node_id=2)
        self.assertNotEqual(pack_for_test(base),pack_for_test(altered))
        self.assertNotIn('session',vars(parse_rfp3(pack_for_test(altered))))

if __name__=='__main__':unittest.main()
