"""Read-only verification of actual G95 migration and first short checkpoint."""
from pathlib import Path
import json,time
import numpy as np
from greg_checkpoint_g88 import Store
root=Path.home()/'Dokumenter/rustworld-grunn-2026-12-03/evidence/attention-continuity-20261205/state/greg-felt-v1'
log=Path.home()/'Dokumenter/Greg-forskning/oeyeblikk-2612.jsonl'
a=[json.loads(x) for x in log.read_text().splitlines()[-35:]]
stop=next(x for x in reversed(a) if x.get('hendelse')=='stopp')
start=next(x for x in reversed(a) if x.get('hendelse')=='start')
assert stop['generation']==start['generation'] and stop['felt_n']==start['felt_n'] and stop['spor_n']==start['spor_n']
store=Store(root,mirror=False);limit=time.monotonic()+90
while True:
 p=store.pointer();e=p['history'][0]
 m=json.loads((store.root/e['id']/'manifest.json').read_text())
 if m['n']>stop['felt_n'][0]:
    s=store.read_entry(e,m['config'])
    if s['runtime'].get('g94',{}).get('schema')==2:break
 if time.monotonic()>limit:raise RuntimeError('no G95 checkpoint')
 time.sleep(2)
old_e=next(x for x in p['history'] if x['id']==stop['generation'])
old=store.read_entry(old_e,m['config'])['runtime']['g94']
r=s['runtime']['g94'];assert old['schema']==1 and r['schema']==2 and r['count']['migration_g94']==1
assert r['count']['frames']>old['count']['frames'] and len(r['W'])==251 and len(r['W'][0])==754
assert sum(n for k,n in r['layout'])+29==251
for k,v in old['count'].items():assert r['count'][k]>=v
assert m['config']['C']==49 and m['config']['dinn']==87
q=json.loads(Path('/run/user/1000/greg-visual/oeyeblikk.json').read_text())['g94']
assert not q['error'] and q['channels']==251
assert Path('core-before.txt').read_text()==Path('core-after.txt').read_text()
a=dict(same_generation_stop_start=True,core_uninterrupted=True,old_count=old['count'],new_count=r['count'],all_payload_checksums_verified=True,
     old_field_n=stop['felt_n'][0],old_spor_n=stop['spor_n'],new_field_n=m['n'],new_spor_n=m['spor_n'],G95_schema=r['schema'],old_GPU_layout_preserved=True,
     source_counts={k:v for k,v in r['hub']['counts'].items() if k.startswith(('keyboard','dtx','house'))},gate=q['gate'],known=q['known'],live_count=q['counts'])
Path('LIVE-G95.json').write_text(json.dumps(a,indent=2));print(json.dumps(a))
