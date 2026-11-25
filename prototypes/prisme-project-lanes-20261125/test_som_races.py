"""Søm's negative cases against actual Prisme model. No browser/network."""
import unittest,tempfile,subprocess,sys
from pathlib import Path
from project_lane_model import ProjectLanes,ProfileOwner
P1='g-p-6af9d26ee88081918759733a915d1000-hjernen'
P2='g-p-6af879e6db50819182626efb21df9566-hjertet'
A='6afeb360-fd50-83ed-9d4d-14ec68ab93ce'
B='6af879ec-f2f0-83ed-9760-5a080b00e9c4'
def url(p,c):return f'https://chatgpt.com/g/{p}/c/{c}'
class Races(unittest.TestCase):
 def setUp(self):
  self.s=ProjectLanes([P1,P2]);self.g=self.s.activate('project-0',P1,A,url(P1,A))
 def observe(self,slot,project,chat,*,busy=False):
  t=self.s.begin_observation(slot)
  self.finish(t,project,chat,busy=busy)
  return t
 def finish(self,t,project,chat,*,busy=False):
  return self.s.inspect(t.slot,url(project,chat),project,chat,composer_count=1,composer_empty=True,model_busy=busy,reserved=False,source_title_ok=True,ticket=t)
 def test_som_out_of_order_busy_then_idle(self):
  older=self.s.begin_observation('project-0')
  newer=self.s.begin_observation('project-0')
  self.finish(newer,P1,A,busy=True)
  with self.assertRaisesRegex(ValueError,'stale'):self.finish(older,P1,A,busy=False)
  with self.assertRaises(ValueError):self.s.reserve_park('project-0',owner='first',ticket=older,external_reservation=False)
  with self.assertRaisesRegex(ValueError,'composer_or_model_busy'):self.s.reserve_park('project-0',owner='first',ticket=newer,external_reservation=False)
 def test_old_idle_after_new_busy_after_reserve(self):
  t=self.observe('project-0',P1,A)
  lease=self.s.reserve_park('project-0',owner='first',ticket=t,external_reservation=False)
  busy=self.observe('project-0',P1,A,busy=True)
  with self.assertRaisesRegex(ValueError,'lost_lease'):self.s.commit_park('project-0',lease,external_reservation=False)
  with self.assertRaisesRegex(ValueError,'composer_or_model_busy'):self.s.reserve_park('project-0',owner='first',ticket=busy,external_reservation=False)
 def test_two_owners_compete_across_profile_slots(self):
  self.s.activate('project-1',P2,B,url(P2,B))
  t=self.observe('project-0',P1,A)
  other=self.observe('project-1',P2,B)
  a=self.s.reserve_park('project-0',owner='alice',ticket=t,external_reservation=False)
  with self.assertRaisesRegex(ValueError,'profile_lease_active'):self.s.reserve_park('project-1',owner='bob',ticket=other,external_reservation=False)
  self.assertEqual(self.s.commit_park('project-0',a,external_reservation=False),'parked')
 def test_old_callback_after_reopen(self):
  t=self.observe('project-0',P1,A)
  lease=self.s.reserve_park('project-0',owner='alice',ticket=t,external_reservation=False)
  self.s.commit_park('project-0',lease,external_reservation=False)
  self.s.activate('project-0',P1,B,url(P1,B))
  with self.assertRaisesRegex(ValueError,'stale'):self.finish(t,P1,A)
 def test_duplicate_callback(self):
  t=self.observe('project-0',P1,A)
  with self.assertRaisesRegex(ValueError,'duplicate'):self.finish(t,P1,A)
 def test_duplicate_owner_lease(self):
  t=self.observe('project-0',P1,A)
  self.s.reserve_park('project-0',owner='alice',ticket=t,external_reservation=False)
  with self.assertRaisesRegex(ValueError,'profile_lease_active'):self.s.reserve_park('project-0',owner='alice',ticket=t,external_reservation=False)
 def test_new_probe_dispatched_before_old_callback(self):
  older=self.s.begin_observation('project-0')
  newer=self.s.begin_observation('project-0')
  with self.assertRaisesRegex(ValueError,'stale'):self.finish(older,P1,A)
  self.finish(newer,P1,A)
  lease=self.s.reserve_park('project-0',owner='alice',ticket=newer,external_reservation=False)
  self.assertEqual(self.s.commit_park('project-0',lease,external_reservation=False),'parked')
 def test_missing_identity_blocks_park(self):
  t=self.s.begin_observation('project-0')
  self.assertEqual(self.s.inspect('project-0',url(P1,A),P1,'00000000-0000-0000-0000-000000000000',composer_count=1,composer_empty=True,model_busy=False,reserved=False,source_title_ok=True,ticket=t),'blocked')
  with self.assertRaisesRegex(ValueError,'identity_unverified'):self.s.reserve_park('project-0',owner='alice',ticket=t,external_reservation=False)
 def test_release_lease(self):
  t=self.observe('project-0',P1,A)
  a=self.s.reserve_park('project-0',owner='alice',ticket=t,external_reservation=False)
  self.s.cancel_park(a)
  b=self.s.reserve_park('project-0',owner='bob',ticket=t,external_reservation=False)
  self.assertEqual(self.s.commit_park('project-0',b,external_reservation=False),'parked')
 def test_external_reservation_between_reserve_commit(self):
  t=self.observe('project-0',P1,A)
  lease=self.s.reserve_park('project-0',owner='alice',ticket=t,external_reservation=False)
  with self.assertRaisesRegex(ValueError,'recipient_reserved_at_commit'):self.s.commit_park('project-0',lease,external_reservation=True)
 def test_two_processes_same_profile_lock(self):
  with tempfile.TemporaryDirectory() as d:
   lock=Path(d)/'profile.lock'
   with ProfileOwner(lock):
    code='from project_lane_model import ProfileOwner; import sys; ProfileOwner(sys.argv[1]).__enter__()'
    r=subprocess.run([sys.executable,'-c',code,str(lock)],capture_output=True,text=True,timeout=4)
    self.assertNotEqual(r.returncode,0)
   with ProfileOwner(lock):pass
 def test_free_slot_change_after_park(self):
  g=self.s.activate('free-0',P2,B,url(P2,B),allow_free=True)
  t=self.observe('free-0',P2,B)
  self.s.commit_park('free-0',self.s.reserve_park('free-0',owner='alice',ticket=t,external_reservation=False),external_reservation=False)
  self.assertIsNone(self.s.slots['free-0'].project)
  self.s.activate('free-0',P1,B,url(P1,B),allow_free=True)
  self.assertEqual(self.s.slots['free-0'].project,P1)
if __name__=='__main__':unittest.main()
