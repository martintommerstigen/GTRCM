"""Small constructed receipt-edge cases: not a simulation of Greg."""
import unittest
from world_receipts import observations
def look(gen,texture,at=1):return dict(kind='look',generation=gen,x=5,z=5,dx=1,dz=0,texture=texture,at=at)
def press(gen,changed=True,dx=1):return dict(kind='press',generation=gen,x=5,z=5,dx=dx,dz=0,changed=changed)
class Cases(unittest.TestCase):
    def test_raw_look_distinct_with_same_slope(self):
        # Both actual look values = next minus center = 1.
        n,p=observations([look(3,[1,2,3]),look(3,[4,5,6])])
        self.assertEqual(n['pairs_0'],3);self.assertEqual(n['no_touch_changed'],3)
    def test_gen_gap_refuses_pair(self):
        n,p=observations([look(3,[1,2,3]),look(5,[1,3,4])])
        self.assertEqual(n['generation_gap'],1);self.assertFalse(p);self.assertEqual(n['paired'],0)
    def test_unique_changed_press(self):
        n,p=observations([look(3,[0,0,0]),press(4),look(4,[1,5,1])])
        self.assertEqual(n['pairs_1'],3);self.assertEqual(len(p),3);self.assertEqual(sum(x[2][1] for x in p),1)
    def test_two_presses_not_one(self):
        n,p=observations([look(3,[0,0,0]),press(4),press(5),look(5,[2,10,2])])
        self.assertEqual(n['pairs_2'],3);self.assertFalse(p)
    def test_unknown_not_zero(self):
        n,p=observations([look(3,[None,0,0]),press(4),look(4,[1,5,1])])
        self.assertEqual(n['unknown_texture'],1);self.assertEqual(len(p),2)
    def test_unchanged_not_new_touch(self):
        n,p=observations([look(3,[0,0,0]),press(3,False),look(3,[0,0,0])])
        self.assertEqual(n['pairs_0'],3);self.assertFalse(p)
if __name__=='__main__':unittest.main()
