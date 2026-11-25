import itertools, unittest
from project_lane_model import select_recipient_target
P='g-p-'+'a'*32; Q='g-p-'+'b'*32; C='11111111-1111-1111-1111-111111111111'
U=f'https://chatgpt.com/g/{P}/c/{C}'
A={'type':'page','id':'target','url':U}; B={'type':'page','id':'other','url':U.replace(P,Q)}; D={'type':'page','id':'third','url':'https://chatgpt.com/'}
class Tests(unittest.TestCase):
 def select(self, rows):return select_recipient_target(rows,project=P,chat=C,target_id='target')
 def test_permutations(self):
  for rows in itertools.permutations([A,B,D]):self.assertEqual(self.select(list(rows)),'target')
 def test_moved(self):
  with self.assertRaises(ValueError):self.select([{**A,'url':B['url']}])
 def test_duplicate_url(self):
  with self.assertRaises(ValueError):self.select([A,{**A,'id':'clone'}])
 def test_duplicate_id(self):
  with self.assertRaises(ValueError):self.select([A,{**B,'id':'target'}])
 def test_replaced(self):
  with self.assertRaises(ValueError):self.select([{**A,'id':'replacement'}])
 def test_plain(self):
  with self.assertRaises(ValueError):self.select([{**A,'url':'https://chatgpt.com/c/'+C}])
 def test_bad_list(self):
  with self.assertRaises(ValueError):self.select([A,None])
 def test_query(self):
  with self.assertRaises(ValueError):self.select([{**A,'url':U+'?x=1'}])
if __name__=='__main__':unittest.main()
