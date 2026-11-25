import unittest
from project_lane_model import ProjectLanes
P='g-p-'+'1'*32
C='00000000-0000-0000-0000-000000000001'
U=f'https://chatgpt.com/g/{P}/c/{C}'
ROWS=[{'id':'fixture-1','type':'page','url':U}]
class UnknownObservation(unittest.TestCase):
 def fresh(self,**overrides):
  m=ProjectLanes([P]);m.activate('project-0',P,C,U)
  t=m.begin_target_observation('project-0',ROWS,target_id='fixture-1')
  kw=dict(composer_count=1,composer_empty=True,model_busy=False,reserved=False,source_title_ok=True)
  kw.update(overrides)
  m.inspect_target(t,ROWS,target_id='fixture-1',**kw)
  return m,t
 def reserve(self,m,t,**kw):
  return m.reserve_target_park(t,ROWS,target_id='fixture-1',owner='review',external_reservation=kw.pop('external_reservation',False),**kw)
 def test_unknown_busy(self):
  m,t=self.fresh(model_busy=None)
  with self.assertRaises(ValueError):self.reserve(m,t)
 def test_unknown_reserved(self):
  m,t=self.fresh(reserved=None)
  with self.assertRaises(ValueError):self.reserve(m,t)
 def test_boolean_count(self):
  m,t=self.fresh(composer_count=True)
  with self.assertRaises(ValueError):self.reserve(m,t)
 def test_unknown_empty(self):
  m,t=self.fresh(composer_empty=None)
  with self.assertRaises(ValueError):self.reserve(m,t)
 def test_unknown_title(self):
  m,t=self.fresh(source_title_ok=None)
  with self.assertRaises(ValueError):self.reserve(m,t)
 def test_unknown_external_reserve(self):
  m,t=self.fresh()
  with self.assertRaises(ValueError):self.reserve(m,t,external_reservation=None)
 def test_unknown_external_commit(self):
  m,t=self.fresh()
  lease=self.reserve(m,t)
  with self.assertRaises(ValueError):
   m.commit_target_park(t,lease,ROWS,target_id='fixture-1',external_reservation=None)
