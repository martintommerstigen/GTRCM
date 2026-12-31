"""Detached growth preflight; source is an asynchronous collection of atomic
files, NOT a global quiescent checkpoint. Never publish back into the source.
Copies only operative state needed by the candidate, no raw audio or event log.
"""
import argparse, hashlib, json, os, shutil, struct
from pathlib import Path
from types import SimpleNamespace
from greg_population import Layout, MANIFEST, partition, make_partition, preflight
from greg_contact_device import geometry_prefix
from greg_relation_checkpoint import read,save,Order,STRIDE
P,Q,D=2500,5000,10
HDR=struct.Struct('<QIIII')
def sha(data):return hashlib.sha256(data).hexdigest()
def get(path):
    # Writers use atomic replacement; reading old inode is allowed here.
    # Do not confuse individually consistent files with a common cut.
    with path.open('rb') as f:
        a=os.fstat(f.fileno());raw=f.read();b=os.fstat(f.fileno())
    if (a.st_size,a.st_mtime_ns)!=(b.st_size,b.st_mtime_ns) or len(raw)!=a.st_size:
        raise ValueError('unstable '+path.name)
    return raw
def write(path,raw):
    with path.open('xb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
def stage(source,live_limits,dest):
    source=source.resolve();dest=dest.resolve()
    if dest==source or source in dest.parents or dest in source.parents:
        raise ValueError('destination overlaps source')
    dest.mkdir(mode=0o700,parents=False,exist_ok=False)
    root=dest/'state'/'greg-learned-v1';root.mkdir(mode=0o700,parents=True)
    metric=root.parent/'greg-skilnad-v1';metric.mkdir(mode=0o700)
    limits=dest/'limits';limits.mkdir(mode=0o700)
    layout=Layout.balanced(P).grow(Q)
    info={'classification':'detached asynchronous preflight, not installable cut','old':P,'new':Q,'retained_workers':0,'individual_files':{}}
    def copy(src,out):
        raw=get(src)
        if src.suffix=='.json':json.loads(raw)
        write(out,raw)
        info['individual_files'][str(out.relative_to(dest))]=sha(raw)
    for i,m in enumerate(layout.groups):
        src=source/f'group-{i}.json';obj=partition(src,Layout.balanced(P).groups[i])
        obj2=make_partition(m,obj['workers'])
        out=root/src.name
        write(out,json.dumps(obj2,separators=(',',':'),allow_nan=False).encode())
        assert partition(out,m)['workers']==obj['workers']
        info['retained_workers']+=len(obj['workers'])
        copy(source/f'g50-stemmeminne-{i}.json',root/f'g50-stemmeminne-{i}.json')
        copy(source.parent/'greg-skilnad-v1'/f'group-{i}.json',metric/f'group-{i}.json')
    assert info['retained_workers']==P
    for name in ('voice-motor-v1.json','initiative-air-arm.json','initiative-worker-0.json','initiative-worker-1.json'):
        copy(source/name,root/name)
    for role in ['kjerne']+['arbeider-'+str(i) for i in range(7)]:
        name=f'tilstand-{role}.json';copy(live_limits/name,limits/name)
    write(root/MANIFEST,json.dumps(layout.record(),separators=(',',':')).encode())
    assert preflight(root,Q)==layout
    f='contact-gpu-field-v2.bin';raw=get(source/f)
    assert sha(raw[32:])==raw[:32].hex()
    magic,ver,n,stride,res=HDR.unpack_from(raw,32)
    assert (magic,ver,n,res)==(0x47524547434f4e54,2,P,0)
    old=raw[32+HDR.size:];assert len(old)==P*D*stride
    body=HDR.pack(magic,ver,Q,stride,0)+old+bytes((Q-P)*D*stride)
    prefix=geometry_prefix(SimpleNamespace(generations=layout.generations))
    write(root/f,hashlib.sha256(prefix+body).digest()+prefix+body)
    info['contact_old_sha']=sha(old);info['contact_old_bytes']=len(old)
    f='relation-gpu-bank-v1.bin';old,order,pn,pg=read(source/f,P)
    data=old+bytes((Q-P)*STRIDE)
    save(root/f,SimpleNamespace(initial=Q,capture=lambda:data),Order(Q,order.last+[0]*(Q-P)),pn,pg)
    result,order2,pn2,pg2=read(root/f,Q)
    assert result==data and order2.last==order.last+[0]*(Q-P) and (pn,pg)==(pn2,pg2)
    info['relation_old_sha']=sha(old);info['relation_old_bytes']=len(old)
    # No pending body inbox is copied/invented: the actual switch must reconcile
    # its live writers and receipts. Deliberately a blocking condition for install.
    info['not_migrated']=['body-inbox (live producers)','in-flight IPC','external organ states (untouched)']
    write(dest/'stage-report.json',json.dumps(info,indent=2).encode())
    print(json.dumps({k:v for k,v in info.items() if k!='individual_files'}),flush=True)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('source',type=Path);a.add_argument('limits',type=Path);a.add_argument('destination',type=Path)
    x=a.parse_args();stage(x.source,x.limits,x.destination)
