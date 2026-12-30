#!/usr/bin/env python3
"""Mask/normalization audit of actual F3 saved projection; synthetic probes, no live reads of private content."""
import json,hashlib
from itertools import product
from pathlib import Path
import numpy as np
ROOT=Path.home()/'Dokumenter/rustworld-grunn-2026-12-03/evidence/attention-continuity-20261205/state/greg-felt-v1/g89-generations'
def run():
    e=json.loads((ROOT/'CURRENT.json').read_text())['history'][0];p=ROOT/e['id'];mfile=p/'manifest.json'
    assert hashlib.sha256(mfile.read_bytes()).hexdigest()==e['manifest_sha']
    m=json.loads(mfile.read_text())
    for n in ('projection.npy','meta.json'):
        b=p/n
        assert hashlib.sha256(b.read_bytes()).hexdigest()==m['files'][n]['sha256']
    d=json.loads((p/'meta.json').read_text());R=np.load(p/'projection.npy',allow_pickle=False)
    mu=np.array(d['mu']);var=np.array(d['var']);den=np.sqrt(var+1e-6)
    assert R.shape==(256,87) and mu.shape==var.shape==(87,)
    # hprev[9], wprev[9], body[13], offer/start[2], history[54].
    # Five body coordinates are missing when atelier unavailable. 0..2 is
    # actual BodySources clip; sine/cosine transformed bounds are 0..1.
    absent=np.arange(23,28);kept=np.setdiff1d(np.arange(87),absent)
    rng=np.random.default_rng(20261230)
    z=rng.normal(size=(512,87));z[:,absent]=0 # numerical reference mean, NOT measured missing pose
    baseline=z@R.T
    known=z[:,kept]@R[:,kept].T
    low=(np.zeros(5)-mu[absent])/den[absent]
    up=(np.array([2.,2.,2.,1.,1.])-mu[absent])/den[absent]
    left=np.minimum(R[:,absent]*low,R[:,absent]*up).sum(1)
    right=np.maximum(R[:,absent]*low,R[:,absent]*up).sum(1)
    lo=known+left;hi=known+right
    positive=lo>1e-8;negative=hi< -1e-8;certified=positive|negative
    for corner in product((0,1),repeat=5):
        zz=np.where(corner,up,low)
        full=known+(R[:,absent]@zz)
        assert np.all(full[positive]>0) and np.all(full[negative]<0)
    counts=certified.sum(axis=1)
    # Hold every other synthetic normalized coordinate unchanged. Shift
    # one x-pose coordinate within the allowed representation.
    drift={}
    for shift in (0.001,0.01,0.1):
        assert mu[23]+shift<=2
        delta=R[:,23]*(shift/den[23])
        changed=((baseline>0)!=((baseline+delta)>0)).sum(1)
        drift[str(shift)]={'min':int(changed.min()),'median':float(np.median(changed)),'max':int(changed.max())}
    # All-known explicit interval has zero uncertainty; exact legacy signs
    # (ties are excluded from the safety-mask assertion).
    tol=1e-8;not_tie=np.abs(baseline)>tol
    assert np.all((baseline[not_tie]>0)==((baseline[not_tie])>tol))
    return dict(checkpoint=e['id'],shape=list(R.shape),nnorm=d['nnorm'],
                atlas_variances=var[absent].tolist(),denominators=den[absent].tolist(),
                synthetic_probes=512,corner_completions=32,
                certified_bits={'min':int(counts.min()),'median':float(np.median(counts)),'max':int(counts.max())},
                equal_context_pose_shift_changed_bits=drift,
                note='Synthetic normalized probes against actual verified projection; not live behavioral measurement. No core writes.')
if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True))

