"""Check rollback export on isolated completed G89 main state and actual old CUDA reader."""
import pathlib,sys,json
import numpy as np
import greg_checkpoint_g89 as G89
import G87 as G
p=pathlib.Path(sys.argv[1]);st=G89.Store(p)
e=st.pointer()['history'][0];m=G89.loadjson(st.root/e['id']/'manifest.json');cfg=m['config']
s,_=st.load(cfg);n=s['meta']['n'];sn=s['spor']['n'];R=s['R'].copy()
wanted=G89.digest(st.root/e['id']/'weights.npy')
n2,sn2,ret=G89.rollback_to_legacy(p,cfg,R,p/'test.jsonl')
assert (n,sn)==(n2,sn2) and not (p/'g89-generations').exists()
assert G89.digest(p/'oeyeblikk_oy5.npy')==wanted and (ret/'CURRENT.json').exists()
G.STATE=p
f=G.Felt('oy5',87,26122080,dout=35,ny_inn=(29,2),ny_ut=(29,2))
assert f.les_inn()==1 and f.n==n and np.array_equal(f.R,R)
z=G.Spor();z.les_inn();assert z.n==sn
f.lib.felt_free.argtypes=[];f.lib.felt_free.restype=None;f.lib.felt_free()
print(json.dumps(dict(rollback_n=n,spor_n=sn,legacy_reader_pass=True,weights_hash_exact=True,old_current_retired=True)))
