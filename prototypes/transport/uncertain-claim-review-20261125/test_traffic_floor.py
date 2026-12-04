"""Four lanes and waker: temporary DB and synthetic snapshots ONLY."""
import tempfile,unittest,multiprocessing as mp,concurrent.futures,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from traffic_floor import Recipient,Floor,inspect_idle,exact

H=Recipient('6af879ec-f2f0-83ed-9760-5a080b00e9c4','g-p-6af879e6db50819182626efb21df9566-hjertet','heart','Hjertet 01')
H2=Recipient('6af8b69a-92e0-83ed-a00b-f58781130dda',H.scope,'heart','Diastole 07')
T=Recipient('6af72083-9524-83ed-b041-955ef2f0c4b0','g-p-6af6fdcc8fbc8191843dc7316107af42-forste-laerergenerasjon','teacher','Lysning')
N=Recipient('6af878ea-d5b8-83ed-ab7a-e8dd529ca459','g-p-6af6ef88e240819196ef77d479adddb5-barnehagen','nursery','Undersøkende møte')
P=Recipient('6af87bcf-ff14-83eb-b192-d938c1ce62ee','g-p-6af888c713848191bce46a744880e6dd-forskolen','preschool','Mellom')
B=Recipient('6af9e2b6-3b60-83ed-8ade-40721aff18b9','g-p-6af9d26ee88081918759733a915d1000-hjernen','brain','Forstå Aurora bedre')
B2=Recipient('6afabd23-2f60-83eb-8ff2-3c5be5576083',B.scope,'brain','Undersøk GitHub funn')
ALL=[H,H2,T,N,P,B,B2]

def s(r):
 return {'url':r.url,'title':r.label,'source_bound':True,'schema_ok':True,'busy':False,'draft':'',
         'composer_count':2,'visible_chat_composers':1,'load_error':False,'limit_signals':[],
         'messages':[{'role':'assistant','key':'fictional-final-assistant-msg'}]}

def worker(db,barrier,q,mid,source,target,kind):
 try:
  barrier.wait(timeout=8)
  f=Floor(db)
  q.put((mid,f.claim(mid,source,target,kind,s(target),target.url)))
 except BaseException as ex:q.put((mid,{'status':'error','error':repr(ex)}))

class FloorTests(unittest.TestCase):
 def setUp(self):
  t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup)
  self.db=Path(t.name)/'floor.sqlite';self.f=Floor(self.db)
  for endpoint in ALL:self.f.register(endpoint,enabled=True)
 def test_four_lanes_at_once_different_chat_fences(self):
  # Heart 01 -> Heart 07, teacher->nursery, teacher->preschool, Brain A->B:
  jobs=[('WAKE-TEST-HEART-00001',H,H2,'relay'),
        ('WAKE-TEST-NURSERY-0001',T,N,'teaching'),
        ('WAKE-TEST-PRESCHOOL-001',T,P,'teaching'),
        ('WAKE-TEST-BRAIN-000001',B,B2,'research')]
  ctx=mp.get_context('fork');q=ctx.Queue();bar=ctx.Barrier(4)
  ps=[ctx.Process(target=worker,args=(self.db,bar,q,*j)) for j in jobs]
  for p in ps:p.start()
  out=[q.get(timeout=10) for _ in ps]
  for p in ps:p.join(timeout=10)
  self.assertTrue(all(p.exitcode==0 for p in ps))
  self.assertEqual([x['status'] for _,x in out].count('claimed'),4,out)
  self.assertEqual(len(self.f.snapshot()['claims']),4)
 def test_two_competing_child_claims_only_one_winner(self):
  mids=['WAKE-TEST-DUPLICATE-01','WAKE-TEST-DUPLICATE-02']
  def go(mid):return self.f.claim(mid,T,N,'teaching',s(N),N.url)
  with concurrent.futures.ThreadPoolExecutor(max_workers=2) as e:
   result=list(e.map(go,mids))
  self.assertEqual(sorted(x['status'] for x in result),['blocked','claimed'])
  self.assertEqual(len(self.f.snapshot()['claims']),1)
 def test_busy_waker_does_not_stop_or_take_over(self):
  before=self.f.snapshot()
  x=s(N);x['busy']=True
  self.assertEqual(inspect_idle(N,x,N.url),'busy')
  res=self.f.claim('WAKE-TEST-BUSY-000001',T,N,'teaching',x,N.url)
  self.assertEqual(res['status'],'blocked');self.assertEqual(res['reason'],'busy')
  self.assertEqual(self.f.snapshot(),before)
 def test_existing_draft_unmodified(self):
  x=s(P);x['draft']='Original text in composer'
  self.assertEqual(self.f.claim('WAKE-TEST-DRAFT-00001',T,P,'teaching',x,P.url)['reason'],'draft_present')
  self.assertFalse(self.f.snapshot()['claims'])
 def test_writing_block_editor_allowed_but_two_chat_composers_denied(self):
  self.assertEqual(inspect_idle(B2,s(B2),B2.url),'available')
  x=s(B2);x['visible_chat_composers']=2
  self.assertEqual(inspect_idle(B2,x,B2.url),'multiple_composers')
 def test_wrong_project_and_wrong_port_scope(self):
  x=s(P)
  self.assertFalse(exact(P.url.replace('forskolen','barnehagen'),P))
  self.assertEqual(inspect_idle(P,x,P.url.replace('forskolen','barnehagen')),'wrong_window')
  self.assertEqual(inspect_idle(P,x,P.url,owner_ok=False),'wrong_window')
  self.assertFalse(exact(P.url+'-fake',P))
  self.assertFalse(exact(P.url.replace('chatgpt.com','fakechatgpt.com'),P))
 def test_no_unauthorized_routes(self):
  for src,dst,kind in [(B,H,'research'),(T,H,'teaching'),(H,N,'wake'),(N,P,'teaching'),(B,N,'research'),(N,B,'research')]:
   with self.assertRaisesRegex(ValueError,'route forbidden'):
    self.f.claim('WAKE-TEST-BAD-0000001',src,dst,kind,s(dst),dst.url)
 def test_preclick_mutation_blocks_and_maintains_claim(self):
  mid='WAKE-TEST-PRECLICK-0001';got=self.f.claim(mid,T,N,'teaching',s(N),N.url)
  self.assertEqual(got['status'],'claimed')
  x=s(N);x['busy']=True
  with self.assertRaisesRegex(ValueError,'changed or busy'):
   self.f.advance(mid,got['generation'],N,'attempted','Unsafe test send intent',x,N.url)
  self.assertEqual(self.f.snapshot()['claims'][0]['state'],'claimed')
 def test_source_binding_lost_after_discovery_does_not_advance_attempt(self):
  # Regress Diastole 07's real design objection: live identity may become
  # unbound AFTER finding the target but BEFORE effect boundary.
  before=s(T)
  got=self.f.claim('BPL-DIASTOLE-LOSS-00001',B,T,'education_request',before,T.url)
  self.assertEqual(got['status'],'claimed')
  moved=s(T);moved['source_bound']=False
  self.assertEqual(inspect_idle(T,moved,T.url),'wrong_chat')
  with self.assertRaisesRegex(ValueError,'recipient changed or busy'):
   self.f.advance('BPL-DIASTOLE-LOSS-00001',got['generation'],T,'attempted',
                  'Must fail before composer touch',moved,T.url)
  self.assertEqual([e['state'] for e in self.f.snapshot()['events'][-1:]],['claimed'])
  self.assertEqual(self.f.snapshot()['claims'][-1]['state'],'claimed')
 def test_write_ahead_unknown_is_terminal_no_replay(self):
  mid='WAKE-TEST-UNKNOWN-0001';g=self.f.claim(mid,T,P,'teaching',s(P),P.url)
  self.f.advance(mid,g['generation'],P,'attempted','Write-ahead one click',s(P),P.url)
  self.f.advance(mid,g['generation'],P,'uncertain','Click result unknown; do not retry')
  with self.assertRaisesRegex(ValueError,'invalid transition'):
   self.f.advance(mid,g['generation'],P,'attempted','Second click illegally repeated',s(P),P.url)
  self.assertEqual(self.f.claim('WAKE-TEST-NEW-00000001',T,P,'teaching',s(P),P.url)['reason'],'recipient_reserved')
 def test_stale_generation_after_close(self):
  m='WAKE-TEST-OLD-GEN-0001';a=self.f.claim(m,T,N,'teaching',s(N),N.url)
  self.f.advance(m,a['generation'],N,'cancelled','No click occurred; release target')
  new=self.f.claim('WAKE-TEST-FRESH-GEN-01',T,N,'teaching',s(N),N.url)
  self.assertEqual(new['generation'],a['generation']+1)
  with self.assertRaisesRegex(ValueError,'stale writer'):
   self.f.advance(m,a['generation'],N,'attempted','Old caller attempted after release',s(N),N.url)
 def test_disabled_target_no_claim(self):
  self.f.enable(P.chat,False)
  with self.assertRaisesRegex(ValueError,'disabled'):
   self.f.claim('WAKE-TEST-DISABLED-001',T,P,'teaching',s(P),P.url)
 def test_new_role_not_core_required(self):
  self.assertFalse(hasattr(self.f,'wake_model'))
  self.assertFalse(hasattr(self.f,'send_click'))
  self.assertEqual(self.f.snapshot()['events'],[])

if __name__=='__main__':unittest.main(verbosity=2)
