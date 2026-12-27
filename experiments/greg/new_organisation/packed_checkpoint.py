"""Single-generation checkpoint for the isolated A4 numeric representation."""
import hashlib,json,os,tempfile
from pathlib import Path
import numpy as np
from packed_plastic import Plastic

SCHEMA='a4.1/sparse8-local2-rate12-06-02'
def digest(a):
    return hashlib.sha256(memoryview(np.ascontiguousarray(a)).cast('B')).hexdigest()
def write(f,path):
    path=Path(path)
    fields={k:v for k,v in vars(f).items() if isinstance(v,np.ndarray)}
    manifest=dict(schema=SCHEMA,n=f.n,fan=f.fan,edges_updated=f.edges_updated,
        fields={k:dict(shape=list(v.shape),dtype=v.dtype.str,sha256=digest(v)) for k,v in fields.items()})
    payload=np.frombuffer(json.dumps(manifest,sort_keys=True,separators=(',',':')).encode(),np.uint8)
    fd,tm=tempfile.mkstemp(prefix='.a41-',dir=path.parent)
    try:
        with os.fdopen(fd,'wb') as h:
            np.savez(h,manifest=payload,**fields);h.flush();os.fsync(h.fileno())
        os.replace(tm,path)
        fd=os.open(path.parent,os.O_RDONLY)
        try:os.fsync(fd)
        finally:os.close(fd)
    finally:
        if os.path.exists(tm):os.unlink(tm)
def load(path):
    with Path(path).open('rb') as stream, np.load(stream,allow_pickle=False) as data:
        raw=data['manifest']
        if raw.dtype!=np.uint8 or raw.ndim!=1 or raw.nbytes>65536:raise ValueError('manifest')
        m=json.loads(raw.tobytes())
        if m.get('schema')!=SCHEMA or type(m.get('n')) is not int or not 8<m['n']<=1_000_000 or m.get('fan')!=8 or type(m.get('edges_updated')) is not int or m['edges_updated']<0:raise ValueError('schema')
        f=Plastic(m['n'])
        targets={k:v for k,v in vars(f).items() if isinstance(v,np.ndarray)}
        if set(data.files)!=set(targets)|{'manifest'} or set(m['fields'])!=set(targets):raise ValueError('field set')
        for k,v in targets.items():
            a=data[k];d=m['fields'][k]
            if a.shape!=v.shape or a.dtype!=v.dtype or d['shape']!=list(v.shape) or d['dtype']!=v.dtype.str or d['sha256']!=digest(a):raise ValueError('payload')
            if a.dtype.kind=='f' and not np.isfinite(a).all():raise ValueError('finite')
            if k=='src' and not np.array_equal(a,v):raise ValueError('topology mismatch')
            v[:]=a
        if (f.active.sum(axis=1)>2).any() or (f.w[~f.active]!=0).any() or (np.abs(f.w)>4).any() or (f.credit>64).any():raise ValueError('state invariant')
        f.edges_updated=m['edges_updated']
        return f
