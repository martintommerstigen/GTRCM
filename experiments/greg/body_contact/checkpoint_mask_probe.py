"""Sampled checkpoint and float32 reference; no import of live python/CUDA.
Run: python3 -B checkpoint_mask_probe.py /path/to/oeyeblikk_oy5.npy
"""
import json,sys,pathlib
import numpy as np
from output_mask import G87_BODY_LAYOUT as L
p=pathlib.Path(sys.argv[1])
a=np.load(p,mmap_mode="r").reshape(-1,36)
idx=np.linspace(0,len(a)-1,2048,dtype=int)
old=a[idx].copy()
w=L.migrate_legacy(old)
assert np.array_equal(w[:,:36],old)
assert np.array_equal(w[:,36:],np.broadcast_to(old[:,35,None],(len(old),13)))
rng=np.random.default_rng(261227)
sets=[np.array([j]) for j in range(len(old))]+[rng.choice(len(old),k,replace=False) for k in (17,64,1024) for _ in range(16)]
def read(b,s):return b[s].mean(axis=0,dtype=np.float32)
def eq(x,y):return np.array_equal(x,y,equal_nan=True)
unknown=0
for ix in sets:
    o=read(old,ix)
    expected=np.full(35,np.nan,dtype=np.float32)
    if o[35]>L.eps:expected=o[:35]/o[35]
    y,k=L.decode(read(w,ix)); unknown+=int(not k[18])
    assert eq(y,expected), (ix[:3],y,expected)
body_cols=list(range(18,31))+list(range(36,49))
orig=w[:,body_cols].copy()
orig_sound=w[:,0].copy()
fresh=np.ones(35,dtype=bool);fresh[18:31]=False
for _ in range(50):
    ix=rng.choice(len(old),1024,replace=False)
    r=read(w,ix)
    v=np.zeros(35,dtype=np.float32);v[18:31]=np.nan;v[0]=.75
    t=L.make_target(r,v,fresh)
    assert np.array_equal(t[body_cols],r[body_cols])
    w[ix]+=np.float32(.1)*(t-r)
assert np.array_equal(w[:,body_cols],orig)
assert not np.array_equal(w[:,0],orig_sound)
for ix in sets:
    b=read(old,ix); expected=np.full(13,np.nan,dtype=np.float32)
    if b[35]>L.eps:expected=b[18:31]/b[35]
    assert eq(L.decode(read(w,ix))[0][18:31],expected)
# One fresh body channel, all other body channels kept; input zero is valid.
ix=rng.choice(len(old),1024,replace=False);r=read(w,ix)
v=np.zeros(35,np.float32);v[18:31]=np.nan;v[18]=0.;fresh[18]=True
t=L.make_target(r,v,fresh)
assert t[18]==0. and t[36]==1.
before=w[:,body_cols].copy()
w[ix]+=np.float32(.1)*(t-r)
assert np.array_equal(w[:,body_cols[1:13]],before[:,1:13])
assert np.array_equal(w[:,body_cols[14:]],before[:,14:])
assert not np.array_equal(w[:,18],before[:,0])
print(json.dumps(dict(rows=len(old),shape=list(a.shape),probe_groups=len(sets),
 unknown_groups_initial=unknown,signed_normalizers=int((old[:,35]<0).sum()),
 raw_migration_identical=True,decoded_migration_identical=True,
 masked_body_raw_identical_after_50_updates=True,masked_body_predictions_identical=True,
 single_fresh_body_channel_changes=True,added_MiB=(L.columns-36)*len(a)*4/2**20)))
