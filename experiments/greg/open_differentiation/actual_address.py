"""Actual G88 projection applied to synthetic raw reversal pairs.
No live writes, no raw input from user. Tests whether old address can be
identical while the new contact-dependent relation differs.
"""
import pathlib,sys,json,numpy as np
from ordered_relations import OrderedBank
sys.path.insert(0,str(pathlib.Path.home()/'.local/share/greg-omen/2026-12-10-live/group-monsterbro'))
import greg_felt_hoere as H
state=pathlib.Path(sys.argv[1])/'g89-generations';e=json.loads((state/'CURRENT.json').read_text())['history'][0]
p=state/e['id'];R=np.load(p/'projection.npy');m=json.loads((p/'meta.json').read_text());mu=np.array(m['mu']);var=np.array(m['var'])
def code(a):
 f=H._rader(a[None,:])[0];f[0]=np.log1p(f[0])/np.log1p(8000.);f[1]/=2
 x=mu.copy();x[:9]=f
 return np.packbits(R@((x-mu)/np.sqrt(var+1e-6))>0,bitorder='little').tobytes()
rng=np.random.default_rng(600);base=rng.normal(size=H.BLOKK)+np.linspace(-1,1,H.BLOKK);b=rng.normal(size=6)
bank=OrderedBank()
keys={};same=0
for i in range(600):
    a=(base+rng.normal(0,.18,H.BLOKK))*800
    z=rng.choice([-1.,1.]);r=a if z>0 else a[::-1].copy()
    keys[code(r)]=keys.get(code(r),0)+1;same+=int(code(a)==code(a[::-1]))
    bank.contact('raw',i,r);bank.contact('other',i,z*b+rng.normal(0,.35,6))
pairs=0;differences=[]
for i in range(100):
    a=(base+rng.normal(0,.18,H.BLOKK))*800
    if code(a)==code(a[::-1]):
        pairs+=1
        differences.append(float(np.linalg.norm(bank.map('raw','other',a)-bank.map('raw','other',a[::-1]))))
print(json.dumps(dict(generation=e['id'],training_identical_reversal_addresses=same,heldout_identical_reversal_addresses=pairs,
 unique_old_addresses=len(keys),median_contacts_per_address=float(np.median(list(keys.values()))),
 singleton_addresses=sum(v==1 for v in keys.values()),max_contacts_per_address=max(keys.values()),
 new_relation_median_response_difference=float(np.median(differences)),
 all_new_differences_nonzero=all(x>0 for x in differences)),indent=2))
assert pairs>=95 and all(x>0 for x in differences)
