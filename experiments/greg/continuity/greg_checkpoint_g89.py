"""G89: immutable generation + verified atomic publication.
No live side effects at import. Only caller supplies a consistent field snapshot.
One writer, no global lock on Greg, no raw audio. All paths explicit.
"""
from pathlib import Path
import os,json,hashlib,tempfile,uuid,shutil,re,time,fcntl
import numpy as np

SCHEMA=1
FILES=("weights.npy","meta.json","projection.npy","spor.json","runtime.json","runtime.npz")
def digest(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def syncdir(p):
    fd=os.open(p,os.O_RDONLY|os.O_DIRECTORY)
    try:os.fsync(fd)
    finally:os.close(fd)
def jsonbytes(obj):return json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def writefile(p,fn):
    with Path(p).open("wb") as f:fn(f);f.flush();os.fsync(f.fileno())
def atomic_json(p,obj):
    p=Path(p);tmp=p.with_name("."+p.name+"."+uuid.uuid4().hex+".tmp")
    try:
        writefile(tmp,lambda f:f.write(jsonbytes(obj)));os.replace(tmp,p);syncdir(p.parent)
    finally:
        if tmp.exists():tmp.unlink()
def loadjson(p):
    return json.loads(Path(p).read_text())

def validate(s,c):
    m=s["meta"];z=s["spor"];a=s["weights"];r=s["R"]
    if a.dtype!=np.float32 or a.shape!=(c["M"]*c["C"],) or not np.isfinite(a).all():
        raise ValueError("invalid field weights")
    if r.shape!=(256,c["dinn"]) or r.dtype!=np.float64 or not np.isfinite(r).all():
        raise ValueError("invalid projection")
    mu=np.asarray(m["mu"]);var=np.asarray(m["var"])
    if mu.shape!=(c["dinn"],) or var.shape!=mu.shape or not np.isfinite(mu).all() or not np.isfinite(var).all() or (var<0).any():
        raise ValueError("normalization")
    for n in (m["n"],m["nnorm"],z["n"]):
        if type(n) is not int or n<0:raise ValueError("counter")
    if m["nnorm"]>15000 or m["nnorm"]>m["n"] or z["n"]<m["n"]:
        raise ValueError("counter relation")
    zz=np.asarray(z["z"]);liv=np.asarray(z["liv"])
    if zz.shape!=(len(c["tau"]),18) or liv.shape!=(18,) or not np.isfinite(zz).all() or not np.isfinite(liv).all():
        raise ValueError("spor")
    if not isinstance(s["runtime"],dict) or not isinstance(s["arrays"],dict):
        raise ValueError("runtime")
    for k,v in s["arrays"].items():
        if not isinstance(k,str) or not isinstance(v,np.ndarray) or v.dtype.kind not in "fbiu":
            raise ValueError("runtime array")
    return s

class Store:
    def __init__(self,state,mirror=True):
        self.state=Path(state);self.root=self.state/"g89-generations";self.root.mkdir(parents=True,exist_ok=True)
        self.current=self.root/"CURRENT.json";self.pending=self.root/"STOP_PENDING.json";self.mirror=mirror
    def pointer(self):
        if not self.current.exists():return None
        p=loadjson(self.current)
        if p.get("schema")!=SCHEMA or not isinstance(p.get("history"),list) or not 1<=len(p["history"])<=3:
            raise ValueError("invalid CURRENT")
        for e in p["history"]:
            if not re.fullmatch(r"g-[0-9]+-[0-9a-f]{32}",e["id"]) or not re.fullmatch(r"[0-9a-f]{64}",e["manifest_sha"]):
                raise ValueError("invalid generation reference")
        return p
    def entry_manifest(self,e,c):
        base=self.root/e["id"];path=base/"manifest.json"
        if digest(path)!=e["manifest_sha"]:raise ValueError("manifest checksum")
        m=loadjson(path)
        if m.get("schema")!=SCHEMA or m.get("id")!=e["id"] or m.get("config")!=c or set(m.get("files",{}))!=set(FILES):
            raise ValueError("generation schema/config")
        return base,m
    def read_entry(self,e,c):
        base,m=self.entry_manifest(e,c)
        for name,witness in m["files"].items():
            p=base/name
            if p.stat().st_size!=witness["size"] or digest(p)!=witness["sha256"]:
                raise ValueError("payload checksum: "+name)
        with np.load(base/"runtime.npz",allow_pickle=False) as f:arrays={k:f[k].copy() for k in f.files}
        s=dict(weights=np.load(base/"weights.npy",allow_pickle=False),R=np.load(base/"projection.npy",allow_pickle=False),
               meta=loadjson(base/"meta.json"),spor=loadjson(base/"spor.json"),runtime=loadjson(base/"runtime.json"),arrays=arrays)
        validate(s,c)
        if s["meta"]["n"]!=m["n"] or s["spor"]["n"]!=m["spor_n"]:raise ValueError("generation counter witness")
        return s
    def load(self,c):
        p=self.pointer()
        if p is None:
            if self.pending.exists():raise ValueError("shutdown pending without generation")
            return None,None
        e=p["history"][0];s=self.read_entry(e,c)
        if self.pending.exists():
            w=loadjson(self.pending)
            if s["meta"]["n"]<w["n"] or s["spor"]["n"]<w["spor_n"]:
                raise ValueError("last controlled stop did not commit; no silent rewind")
            self.pending.unlink();syncdir(self.root)
        return s,e
    def mark_stop(self,n,spor_n):
        atomic_json(self.pending,dict(n=int(n),spor_n=int(spor_n),at=time.time_ns()))
    def clear_stop(self):
        if self.pending.exists():self.pending.unlink();syncdir(self.root)
    def export_mirror(self,e,c,verify=True):
        if verify:self.read_entry(e,c)
        base,_=self.entry_manifest(e,c)
        for src,dst in (("weights.npy","oeyeblikk_oy5.npy"),("meta.json","oeyeblikk_oy5.json"),("spor.json","oeyeblikk_spor.json")):
            tmp=self.state/("."+dst+"."+uuid.uuid4().hex+".tmp")
            try:os.link(base/src,tmp);os.replace(tmp,self.state/dst)
            finally:
                if tmp.exists():tmp.unlink()
        syncdir(self.state)
    def save(self,s,c,failpoint=None):
        validate(s,c)
        with (self.root/"writer.lock").open("a") as lock:
            fcntl.flock(lock,fcntl.LOCK_EX)
            p=self.pointer();history=[] if p is None else p["history"]
            if history:
                _,old=self.entry_manifest(history[0],c)
                if s["meta"]["n"]<old["n"] or s["spor"]["n"]<old["spor_n"]:raise ValueError("rewind")
            ident=f"g-{s['meta']['n']}-{uuid.uuid4().hex}"
            tmp=Path(tempfile.mkdtemp(prefix=".partial-",dir=self.root))
            try:
                writefile(tmp/"weights.npy",lambda f:np.save(f,s["weights"],allow_pickle=False))
                if failpoint=="after_weights":raise RuntimeError("injected after weights")
                for name,obj in (("meta.json",s["meta"]),("spor.json",s["spor"]),("runtime.json",s["runtime"])):
                    writefile(tmp/name,lambda f,o=obj:f.write(jsonbytes(o)))
                writefile(tmp/"projection.npy",lambda f:np.save(f,s["R"],allow_pickle=False))
                writefile(tmp/"runtime.npz",lambda f:np.savez(f,**s["arrays"]))
                m=dict(schema=SCHEMA,id=ident,config=c,n=s["meta"]["n"],spor_n=s["spor"]["n"],at=time.time_ns(),
                       files={name:dict(size=(tmp/name).stat().st_size,sha256=digest(tmp/name)) for name in FILES})
                writefile(tmp/"manifest.json",lambda f:f.write(jsonbytes(m)))
                entry=dict(id=ident,manifest_sha=digest(tmp/"manifest.json"))
                syncdir(tmp);os.rename(tmp,self.root/ident);syncdir(self.root)
                if failpoint=="before_current":raise RuntimeError("injected before CURRENT")
                new_history=([entry]+history)[:3]
                atomic_json(self.current,dict(schema=SCHEMA,history=new_history))
                # Commit is complete BEFORE legacy mirror. Mirror never drives restore.
                if self.mirror:self.export_mirror(entry,c,verify=False)
                # Bounded storage: only generations created by this implementation.
                keep={e["id"] for e in new_history}
                for path in self.root.iterdir():
                    if path.is_dir() and re.fullmatch(r"g-[0-9]+-[0-9a-f]{32}",path.name) and path.name not in keep:
                        shutil.rmtree(path)
                syncdir(self.root)
                return entry
            finally:
                if tmp.exists():shutil.rmtree(tmp)

def legacy(state,c,R,log=None):
    """Strict first migration; only legacy data actually exported. No zero reset."""
    p=Path(state)
    m=loadjson(p/"oeyeblikk_oy5.json");z=loadjson(p/"oeyeblikk_spor.json")
    a=np.load(p/"oeyeblikk_oy5.npy",allow_pickle=False)
    if abs(int(m["at"])-int(z["at"]))>10_000_000_000:
        raise ValueError("legacy files not same save interval")
    if log is not None:
        # Current G87 SIGTERM writes stopp after saving. Verify BOTH counters.
        with Path(log).open("rb") as f:
            f.seek(max(0,f.seek(0,2)-65536));lines=f.read().splitlines()
        last=json.loads(lines[-1])
        if last.get("hendelse")!="stopp" or last.get("felt_n")!=[m["n"]] or last.get("spor_n")!=z["n"]:
            raise ValueError("G87 final save did not match stopp; refusing silent history loss")
    return validate(dict(weights=a,R=R.copy(),meta=m,spor=z,runtime={"legacy_import":True},arrays={}),c)

def grab(F,S,runtime,arrays):
    import ctypes as C
    w=np.empty(F.c*F._g89_M,dtype=np.float32)
    if F.lib.felt_get(w.ctypes.data_as(C.POINTER(C.c_float)))<0:raise RuntimeError("felt_get")
    at=time.time_ns()
    return dict(weights=w,R=F.R.copy(),
      meta=dict(mu=F.mu.tolist(),var=F.var.tolist(),nnorm=int(F.nnorm),n=int(F.n),at=at),
      spor=dict(z=S.z.tolist(),liv=S.liv.tolist(),n=int(S.n),at=at),
      runtime=runtime,arrays=arrays)
def apply(F,S,s):
    import ctypes as C
    if F.lib.felt_set(np.ascontiguousarray(s["weights"],dtype=np.float32).ctypes.data_as(C.POINTER(C.c_float)))<0:raise RuntimeError("felt_set")
    m=s["meta"];z=s["spor"]
    F.R=s["R"].copy();F.mu=np.array(m["mu"]);F.var=np.array(m["var"]);F.n=int(m["n"]);F.nnorm=int(m["nnorm"])
    S.z=np.array(z["z"]);S.liv=np.array(z["liv"]);S.n=int(z["n"])

def rollback_to_legacy(state,c,R,log=None):
    """Only after current writer stopped. Validate latest, export legacy, retire
    CURRENT namespace so later G89 cannot silently replace newer G87 history."""
    st=Store(state)
    s,e=st.load(c)
    if s is None:
        s=legacy(state,c,R,log)
    else:
        st.export_mirror(e,c,verify=False)
    n=s["meta"]["n"];sn=s["spor"]["n"]
    retired=st.root.with_name("g89-generations.rolledback-"+uuid.uuid4().hex)
    os.rename(st.root,retired);syncdir(st.state)
    return n,sn,retired
