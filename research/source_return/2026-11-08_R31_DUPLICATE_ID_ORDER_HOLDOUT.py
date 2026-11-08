import importlib.util, json, tempfile
from pathlib import Path
spec=importlib.util.spec_from_file_location('idx','/home/olliver/GTRCM-newborn-bootstrap/browser-test/rolf_continuity_index.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
MID='ROLF-TEST-R31'; A='https://chatgpt.com/c/alpha'; B='https://chatgpt.com/c/beta'
with tempfile.TemporaryDirectory(prefix='eik_r31_') as td:
 root=Path(td); data=root/'browser-test';data.mkdir(); m.ROOT=root
 objects={
 'one_job.json':dict(id=MID,url=A,title='target',message='[Avsender: Test. Meldings-ID: ROLF-TEST-R31. Mottaker: Test.]'),
 'one_sent.json':dict(id=MID,url=A,verified=True,at='2026-11-08T12:00:00Z'),
 'two_sent.json':dict(id=MID,url=B,verified=True,at='2026-11-08T12:00:01Z'),
 'one_response.json':dict(id=MID,url=A,completed=True,response='Response from correct conversation',at='2026-11-08T12:01:00Z'),
 'two_response.json':dict(id=MID,url=A,completed=True,response='UNRELATED RESPONSE',at='2026-11-08T12:02:00Z')}
 for name,obj in objects.items(): (data/name).write_text(json.dumps(obj))
 class OrderedData:
  def __init__(self,names):self.names=names
  def glob(self,pattern):return [data/n for n in self.names]
 def check(names):
  m.DATA=OrderedData(names);rows,errors=m.scan();row=rows[0];return dict(sent=row['sent'],reply=row['reply'],sent_file=Path(row['sent_file']).name if row['sent_file'] else None,reply_file=Path(row['reply_file']).name if row['reply_file'] else None,reply_opening=row['reply_opening'],errors=errors)
 base=['one_job.json','one_sent.json','one_response.json']
 cases={
 'baseline':check(base),
 'reply_correct_last':check(base+['two_response.json','one_response.json']),
 'reply_unrelated_last':check(base+['one_response.json','two_response.json']),
 'receipt_good_last':check(['one_job.json','two_sent.json','one_sent.json','one_response.json']),
 'receipt_bad_last':check(['one_job.json','one_sent.json','two_sent.json','one_response.json'])}
 assert cases['reply_correct_last']['reply'] and cases['reply_unrelated_last']['reply']
 assert cases['reply_correct_last']['reply_opening'] != cases['reply_unrelated_last']['reply_opening']
 assert cases['receipt_good_last']['sent'] and not cases['receipt_bad_last']['sent']
 assert cases['reply_correct_last']['errors']==cases['reply_unrelated_last']['errors']==[]
 print(json.dumps({'test':'R31 duplicate ID order dependency','source':'rolf_continuity_index.py scan()','cases':cases,'assertions_passed':4},indent=2))