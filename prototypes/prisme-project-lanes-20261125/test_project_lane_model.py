import unittest
from project_lane_model import ProjectLanes,ProfileOwner
P1='g-p-6af9d26ee88081918759733a915d1000-hjernen'
P2='g-p-6af879e6db50819182626efb21df9566-hjertet'
P3='g-p-6af6fdcc8fbc8191843dc7316107af42-forste-laerergenerasjon'
C1='6afeb360-fd50-83ed-9d4d-14ec68ab93ce'
C2='6af879ec-f2f0-83ed-9760-5a080b00e9c4'
C3='6af72083-9524-83ed-b041-955ef2f0c4b0'
def url(p,c):return f'https://chatgpt.com/g/{p}/c/{c}'
def ok(s,slot,p,c,g,**kw):
 t=s.begin_observation(slot)
 return s.inspect(slot,url(p,c),p,c,composer_count=1,composer_empty=True,model_busy=False,reserved=False,source_title_ok=True,ticket=t,**kw)
class ProjectFixture(unittest.TestCase):
 def setUp(self):self.s=ProjectLanes([P1,P2,P3])
 def _ticket(self,slot):
  z=self.s.slots[slot]
  from project_lane_model import Ticket
  return Ticket(self.s.profile,slot,z.chat,z.generation,z.applied_sequence)
 def _park(self,slot):
  ticket=self._ticket(slot)
  lease=self.s.reserve_park(slot,owner='ownerA',ticket=ticket,external_reservation=False)
  return self.s.commit_park(slot,lease,observed_ticket=ticket,external_reservation=False)
 def test_exactly_one_project_lane_two_free(self):
  self.assertEqual(len(self.s.slots),5)
  self.assertEqual(sum(x.kind=='free' for x in self.s.slots.values()),2)
 def test_project_lane_identity(self):
  with self.assertRaises(ValueError):self.s.activate('project-0',P2,C2,url(P2,C2))
  g=self.s.activate('project-0',P1,C1,url(P1,C1))
  self.assertEqual(ok(self.s,'project-0',P1,C1,g),'verified')
 def test_no_silent_retarget(self):
  g=self.s.activate('project-0',P1,C1,url(P1,C1))
  with self.assertRaises(ValueError):self.s.activate('project-0',P1,C2,url(P1,C2))
 def test_parking_and_switch_same_project(self):
  g=self.s.activate('project-0',P1,C1,url(P1,C1))
  ok(self.s,'project-0',P1,C1,g)
  self.assertEqual(self._park('project-0'),'parked')
  self.assertEqual(self.s.activate('project-0',P1,C2,url(P1,C2)),g+1)
 def test_reservation_prevents_park(self):
  g=self.s.activate('project-0',P1,C1,url(P1,C1));ok(self.s,'project-0',P1,C1,g)
  with self.assertRaisesRegex(ValueError,'recipient_reserved'):self.s.reserve_park('project-0',owner='ownerA',ticket=self._ticket('project-0'),external_reservation=True)
 def test_draft_prevents_park(self):
  g=self.s.activate('project-0',P1,C1,url(P1,C1))
  self.s.inspect('project-0',url(P1,C1),P1,C1,composer_count=1,composer_empty=False,model_busy=False,reserved=False,source_title_ok=True,ticket=self.s.begin_observation('project-0'))
  with self.assertRaisesRegex(ValueError,'composer_or_model_busy'):self.s.reserve_park('project-0',owner='ownerA',ticket=self._ticket('project-0'),external_reservation=False)
 def test_busy_prevents_park(self):
  g=self.s.activate('project-0',P1,C1,url(P1,C1))
  self.s.inspect('project-0',url(P1,C1),P1,C1,composer_count=1,composer_empty=True,model_busy=True,reserved=False,source_title_ok=True,ticket=self.s.begin_observation('project-0'))
  with self.assertRaisesRegex(ValueError,'composer_or_model_busy'):self.s.reserve_park('project-0',owner='ownerA',ticket=self._ticket('project-0'),external_reservation=False)
 def test_wrong_identity_quarantined(self):
  g=self.s.activate('project-0',P1,C1,url(P1,C1))
  self.assertEqual(self.s.inspect('project-0',url(P2,C2),P2,C2,composer_count=1,composer_empty=True,model_busy=False,reserved=False,source_title_ok=True,ticket=self.s.begin_observation('project-0')),'blocked')
  with self.assertRaisesRegex(ValueError,'identity_unverified'):self.s.reserve_park('project-0',owner='ownerA',ticket=self._ticket('project-0'),external_reservation=False)
 def test_multiple_composers_quarantined(self):
  g=self.s.activate('project-0',P1,C1,url(P1,C1))
  self.assertEqual(self.s.inspect('project-0',url(P1,C1),P1,C1,composer_count=2,composer_empty=True,model_busy=False,reserved=False,source_title_ok=True,ticket=self.s.begin_observation('project-0')),'blocked')
 def test_stale_generation_rejected(self):
  g=self.s.activate('project-0',P1,C1,url(P1,C1));ok(self.s,'project-0',P1,C1,g)
  with self.assertRaisesRegex(ValueError,'identity_or_generation_changed'):self.s.reserve_park('project-0',owner='ownerA',ticket=self._ticket('project-0').__class__(self.s.profile,'project-0',C1,g-1,1),external_reservation=False)
 def test_free_requires_explicit_choice(self):
  with self.assertRaises(ValueError):self.s.activate('free-0',P1,C1,url(P1,C1))
  g=self.s.activate('free-0',P1,C1,url(P1,C1),allow_free=True)
  self.assertEqual(ok(self.s,'free-0',P1,C1,g),'verified')
 def test_no_duplicate_active_conversation(self):
  self.s.activate('project-0',P1,C1,url(P1,C1))
  with self.assertRaisesRegex(ValueError,'duplicate'):self.s.activate('free-0',P1,C1,url(P1,C1),allow_free=True)
 def test_free_return_to_unassigned(self):
  g=self.s.activate('free-0',P1,C1,url(P1,C1),allow_free=True)
  ok(self.s,'free-0',P1,C1,g)
  self._park('free-0')
  self.assertIsNone(self.s.slots['free-0'].project)
 def test_no_send_permission(self):
  self.assertFalse(self.s.status()['send_capability'])
  self.assertTrue(all(x['authorisation']=='NONE' for x in self.s.status()['slots']))
 def test_bad_target(self):
  with self.assertRaises(ValueError):self.s.activate('project-0',P1,C1,'https://example.com')
 def test_no_duplicate_projects(self):
  with self.assertRaises(ValueError):ProjectLanes([P1,P1])
if __name__=='__main__':unittest.main()
