"""Regression for omitted external reservation evidence (fixture only)."""
import unittest
from project_lane_model import ProjectLanes
from test_target_lease_integration import P,C,U,row

class ExternalEvidence(unittest.TestCase):
 def setUp(self):
  self.s=ProjectLanes([P]);self.s.activate('project-0',P,C,U(P,C))
  self.rows=[row('c1')]
  self.t=self.s.begin_target_observation('project-0',self.rows,target_id='c1')
  self.s.inspect_target(self.t,self.rows,target_id='c1',composer_count=1,
      composer_empty=True,model_busy=False,reserved=False,source_title_ok=True)
 def test_omitted_reserve_must_refuse(self):
  with self.assertRaises((ValueError,TypeError)):
   self.s.reserve_target_park(self.t,self.rows,target_id='c1',owner='op')
 def test_omitted_commit_must_refuse(self):
  lease=self.s.reserve_target_park(self.t,self.rows,target_id='c1',owner='op',external_reservation=False)
  with self.assertRaises((ValueError,TypeError)):
   self.s.commit_target_park(self.t,lease,self.rows,target_id='c1')
  self.assertNotEqual(self.s.slots['project-0'].state,'parked')
 def test_explicit_fixture_result(self):
  lease=self.s.reserve_target_park(self.t,self.rows,target_id='c1',owner='op',external_reservation=False)
  self.assertEqual(self.s.commit_target_park(self.t,lease,self.rows,target_id='c1',external_reservation=False),'parked')
