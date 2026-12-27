import sys, pathlib, unittest
sys.path.insert(0,str(pathlib.Path.home()/'.local/share/greg-omen/2026-12-10-live/group-monsterbro'))
from greg_ink_source import mark,describe
from greg_stryk_contact import visual
def rows(points,actor=None):
    return [{'born':i+1,'worker':actor,'plane':0,'x':x,'y':y,'form':0,'link':list(points[i-1]) if i else None} for i,(x,y) in enumerate(points)]
def form(r):
    d=describe([mark(q,10) for q in r])
    return d['aspect'],d['ink']
class Test(unittest.TestCase):
    def setUp(self):
        self.p=[(.125,.25),(.375,.25),(.625,.25)]
        self.a=rows(self.p)
    def test_translation(self):
        b=rows([(x+.125,y+.25) for x,y in self.p])
        self.assertEqual(form(self.a),form(b))
        self.assertNotEqual(visual(self.a)[0],visual(b)[0])
    def test_direction(self):
        b=rows(self.p[::-1])
        self.assertEqual(form(self.a),form(b))
        self.assertEqual(visual(self.a)[0],visual(b)[0])
        self.assertNotEqual([z[1:] for z in visual(self.a)[1]],[z[1:] for z in visual(b)[1]])
    def test_actor(self):
        b=rows(self.p,actor=17)
        self.assertTrue(all(mark(q,10) is None for q in b))
        self.assertEqual(visual(self.a),visual(b))
if __name__=='__main__':unittest.main(verbosity=2)
