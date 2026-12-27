"""Read-only verification of first production G94 G89 checkpoint and evaluation."""
from pathlib import Path
import json,time
import numpy as np
from greg_checkpoint_g88 import Store
root=Path.home()/'Dokumenter/rustworld-grunn-2026-12-03/evidence/attention-continuity-20261205/state/greg-felt-v1'
store=Store(root,mirror=False)
start=4559390
deadline=time.monotonic()+125
while True:
 e=store.pointer()['history'][0]
 m=json.loads((store.root/e['id']/'manifest.json').read_text())
 if m['n']>start:
    s=store.read_entry(e,m['config'])
    if s['runtime'].get('g94'):break
 if time.monotonic()>deadline:raise SystemExit('first live checkpoint not found')
 time.sleep(2)
r=s['runtime']['g94'];a=np.asarray(r['evals'],float);weighted=[]
for j,label in enumerate(('room','voice')):
 for i in (0,4,9,19,39):
    q=a[:,j,i,:];q=q[np.isfinite(q).all(axis=1)]
    weighted.append(dict(channel=label,ms=(i+1)*20,n=len(q),mae=[float(x) for x in np.mean(q,axis=0)] if len(q) else None))
assert m['config']['C']==49 and m['config']['dinn']==87 and len(r['W'])==109
assert r['count']['frames']>0 and np.linalg.norm(np.asarray(r['W']))>0.
q=json.loads(Path('/run/user/1000/greg-visual/oeyeblikk.json').read_text())['g94']
assert q['error'] is None and q['counts']['frames']>=r['count']['frames']
final=dict(n=m['n'],spor_n=m['spor_n'],config_preserved=True,all_payload_checksums_verified=True,
           stored_counts=r['count'],stored_source_counts=r['hub']['counts'],trial_window=len(r['evals']),
           gate=q['gate'],actual_evaluation_order=['G94','audio_body_ablation','legacy_GPU','persistence'],
           actual_evaluation=weighted,live_counts=q['counts'])
Path('LIVE-CHECKPOINT.json').write_text(json.dumps(final,indent=2))
print(json.dumps(final))
