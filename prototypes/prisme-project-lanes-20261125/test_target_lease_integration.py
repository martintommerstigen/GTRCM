"""Selector integrated with the same slot/profile/recipient park lease."""
import unittest
from project_lane_model import ProjectLanes
P='g-p-'+'a'*32
Q='g-p-'+'b'*32
C='11111111-1111-1111-1111-111111111111'
D='22222222-2222-2222-2222-222222222222'
U=lambda p,c:f'https://chatgpt.com/g/{p}/c/{c}'
def row(id,project=P,chat=C):
 return {'type':'page','id':id,'url':U(project,chat)}
class Integration(unittest.TestCase):
 def setUp(self):
  self.s=ProjectLanes([P,Q]);self.s.activate('project-0',P,C,U(P,C))
  self.rows=[row('c1'),row('other',Q,D)]
 def dispatch(self):
  return self.s.begin_target_observation('project-0',self.rows,target_id='c1')
 def inspect(self,t,rows=None,**k):
  return self.s.inspect_target(t,self.rows if rows is None else rows,target_id='c1',
      composer_count=1,composer_empty=True,model_busy=k.get('busy',False),
      reserved=False,source_title_ok=True)
 def reserve(self,t,rows=None):
  return self.s.reserve_target_park(t,self.rows if rows is None else rows,target_id='c1',owner='op',external_reservation=False)
 def commit(self,t,l,rows=None,**k):
  return self.s.commit_target_park(t,l,self.rows if rows is None else rows,
      target_id='c1',external_reservation=k.get('reserved',False))
 def test_bound_dispatch_readback_commit(self):
  t=self.dispatch();self.inspect(t);lease=self.reserve(t)
  self.assertEqual(self.commit(t,lease),'parked')
 def test_moved_at_readback(self):
  t=self.dispatch()
  with self.assertRaises(ValueError):self.inspect(t,[row('c1',Q,C)])
 def test_target_swapped_at_commit(self):
  t=self.dispatch();self.inspect(t);lease=self.reserve(t)
  with self.assertRaises(ValueError):self.commit(t,lease,[row('different')])
 def test_duplicate_url_at_commit(self):
  t=self.dispatch();self.inspect(t);lease=self.reserve(t)
  with self.assertRaises(ValueError):self.commit(t,lease,[row('c1'),row('clone')])
 def test_fresh_busy_invalidates_target_lease(self):
  t=self.dispatch();self.inspect(t);lease=self.reserve(t)
  newer=self.dispatch();self.inspect(newer,busy=True)
  with self.assertRaisesRegex(ValueError,'lost_lease'):self.commit(t,lease)
 def test_target_changed_generation_after_reopen(self):
  t=self.dispatch();self.inspect(t);lease=self.reserve(t);self.commit(t,lease)
  self.s.activate('project-0',P,D,U(P,D))
  with self.assertRaises(ValueError):self.inspect(t)
 def test_two_slots_share_single_profile_lease(self):
  self.s.activate('project-1',Q,D,U(Q,D))
  t=self.dispatch();self.inspect(t);lease=self.reserve(t)
  targets=[row('q1',Q,D)]
  t2=self.s.begin_target_observation('project-1',targets,target_id='q1')
  self.s.inspect_target(t2,targets,target_id='q1',composer_count=1,
    composer_empty=True,model_busy=False,reserved=False,source_title_ok=True)
  # a new observation (on another slot) invalidates the previous *profile*
  # reservation. Old commit must fail, not silently park.
  with self.assertRaises(ValueError):self.commit(t,lease)
 def test_bare_chat_url_denied_at_dispatch(self):
  with self.assertRaises(ValueError):self.s.begin_target_observation('project-0',
    [{'type':'page','id':'c1','url':'https://chatgpt.com/c/'+C}],target_id='c1')
 def test_external_reservation_at_commit(self):
  t=self.dispatch();self.inspect(t);lease=self.reserve(t)
  with self.assertRaisesRegex(ValueError,'recipient_reserved_at_commit'):self.commit(t,lease,reserved=True)
if __name__=='__main__':unittest.main()

class FailClosedMismatch(unittest.TestCase):
 def test_failed_target_readback_revokes_prior_lease(self):
  s=ProjectLanes([P,Q]);s.activate('project-0',P,C,U(P,C))
  t=s.begin_target_observation('project-0',[row('c1')],target_id='c1')
  s.inspect_target(t,[row('c1')],target_id='c1',composer_count=1,composer_empty=True,
                   model_busy=False,reserved=False,source_title_ok=True)
  lease=s.reserve_target_park(t,[row('c1')],target_id='c1',owner='op',external_reservation=False)
  with self.assertRaises(ValueError):
   s.commit_target_park(t,lease,[row('c1',Q,C)],target_id='c1',external_reservation=False)
  with self.assertRaisesRegex(ValueError,'lost_lease'):
   s.commit_park('project-0',lease,external_reservation=False)
 def test_failed_selector_dispatch_revokes_prior_lease(self):
  s=ProjectLanes([P,Q]);s.activate('project-0',P,C,U(P,C))
  good=[row('c1')]
  t=s.begin_target_observation('project-0',good,target_id='c1')
  s.inspect_target(t,good,target_id='c1',composer_count=1,composer_empty=True,
                   model_busy=False,reserved=False,source_title_ok=True)
  lease=s.reserve_target_park(t,good,target_id='c1',owner='op',external_reservation=False)
  with self.assertRaises(ValueError):
   s.begin_target_observation('project-0',[row('different')],target_id='c1')
  with self.assertRaisesRegex(ValueError,'lost_lease'):
   s.commit_park('project-0',lease,external_reservation=False)
