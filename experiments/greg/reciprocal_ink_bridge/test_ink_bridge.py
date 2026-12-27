import sys, tempfile, pathlib, json, unittest, time
sys.path.insert(0,str(pathlib.Path.home()/'.local/share/greg-omen/2026-12-10-live/group-monsterbro'))
from greg_ink_source import Source,ownership,atomic
from greg_ink_speech import Meeting,ink,S
class Test(unittest.TestCase):
 def fixture(self,base):
    # Actual source receives three synthetic linked points; no real user stroke.
    points=[(.2,.2),(.5,.8),(.8,.2)]
    s=Source(base);rows=[]
    for i,(x,y) in enumerate(points):
      now=base+(i+1)*100_000_000
      rows.append({'born':now,'worker':None,'plane':0,'x':x,'y':y,'form':0,'link':list(points[i-1]) if i else None})
      self.assertIsNone(s.see(rows,now))
    form=s.see(rows,base+1_400_000_000);self.assertIsNotNone(form)
    return form
 def test_actual_source_consumer(self):
    b=time.time_ns()
    with tempfile.TemporaryDirectory() as tmp:
      p=pathlib.Path(tmp)/'greg-ink-heard-view.json'; form=self.fixture(b)
      expired={k:v for k,v in form.items() if k!='source'};expired['from']-=100*S;expired['at']-=100*S
      atomic(p,expired);self.assertEqual(ownership(p),'other');self.assertIsNone(ink(expired,b+2*S))
      m=Meeting(p);self.assertIsNone(m.poll(b+2*S))
      # Quarantined rather than overwriting unknown owner.
      backup=p.with_name('quarantine.json');p.rename(backup);self.assertEqual(ownership(p),'missing')
      atomic(p,form);self.assertEqual(ownership(p),'ours')
      self.assertIsNotNone(ink(form,b+2*S))
      m.heard((b,b+500_000_000,tuple(tuple([2,3,4,5,6]) for _ in range(6))))
      self.assertIsNotNone(m.poll(b+3*S))
      self.assertEqual(m.mem.stats['cooccurrences'],1)
      m.poll(b+4*S);self.assertEqual(m.mem.stats['cooccurrences'],1)
      self.assertTrue(backup.exists())
 def test_fresh_other_is_not_ours(self):
    b=time.time_ns()
    with tempfile.TemporaryDirectory() as tmp:
      p=pathlib.Path(tmp)/'out';f=self.fixture(b);f.pop('source');atomic(p,f)
      self.assertEqual(ownership(p),'other');self.assertIsNotNone(ink(f,b+2*S))
if __name__=='__main__':unittest.main()
