"""G106: transient verified output receipts and local, prospective voice evidence."""
from collections import deque, Counter
import json, os
from pathlib import Path
import numpy as np

RATE=8000
NS=10**9
SAMPLES=5120
def fingerprint(raw):
    h=14695981039346656037
    for b in raw:h=((h^b)*1099511628211)&((1<<64)-1)
    return f'{h:016x}'

class Receipts:
    """Exact digital snapshot identity; mtime-derived coordinate remains approximate.
    No raw bytes kept on disk and no modulo 'ever seen' flag."""
    def __init__(self,path):
        self.path=Path(path);self.last=None;self.samples=deque(maxlen=16);self.count=Counter()
    def admit(self,raw,meta,stamp,identity):
        if identity==self.last:return False
        if len(raw)!=2*SAMPLES or not isinstance(meta,dict) or meta.get('fp')!=fingerprint(raw):
            self.count['unmatched']+=1;return False
        if self.last is not None and stamp<=self.last[0]:
            self.count['old']+=1;return False
        L=stamp*RATE//NS
        windows=[]
        contact=meta.get('contact')
        if isinstance(contact,str) and contact and isinstance(meta.get('windows'),list):
            for w in meta['windows']:
                if not isinstance(w,dict):continue
                k,i,o=w.get('key'),w.get('index'),w.get('offset')
                if isinstance(k,list) and len(k)==3 and all(type(v) is int and v>=0 for v in k) and k[1]<7 and k[2]<10000 and type(i) is int and 0<=i<=SAMPLES-1024 and type(o) is int and 0<=o<=16:
                    windows.append((i,i+1024))
        self.samples.append((L-SAMPLES+1,L+1,np.frombuffer(raw,dtype='<i2').astype(float),tuple(windows)))
        self.last=identity;self.count['verified']+=1;self.count['vocal_windows']+=len(windows)
        return True
    def poll(self):
        try:
            with self.path.open('rb') as f:
                st=os.fstat(f.fileno());ident=(st.st_mtime_ns,st.st_ino,st.st_size)
                if ident==self.last:return
                raw=f.read(2*SAMPLES+1)
            with self.path.with_suffix('.spoken-id.json').open('rb') as f:
                meta=json.loads(f.read(32769))
            self.admit(raw,meta,st.st_mtime_ns,ident)
        except (OSError,ValueError,TypeError):self.count['unavailable']+=1
    def window(self,start,n):
        # One exact snapshot contains the full frame; don't assemble a gap from older data.
        for a,b,x,v in reversed(self.samples):
            if a<=start and start+n<=b:
                j=start-a;self.count['known_frames']+=1
                vocal=any(i<=j and j+n<=k for i,k in v)
                self.count['vocal_frames']+=int(vocal)
                return x[j:j+n],vocal
        self.count['unknown_frames']+=1
        return None,False

class VoiceAuthority:
    """New witnesses only. Two local comparisons: actual mix vs prior field and persistence."""
    def __init__(self,s=None):
        self.a=np.zeros((40,2,3),np.float64) if s is None else np.asarray(s['evidence'],float)
        if s is not None and s.get('version')!=1:raise ValueError('G106 voice evidence version')
        if self.a.shape!=(40,2,3) or not np.isfinite(self.a).all() or (self.a[:,:,[0,2]]<0).any():raise ValueError('G106 evidence')
    def observe(self,err,mix,vocal):
        base=np.asarray(err,float)[1,:,[2,3]].T
        m=np.asarray(mix,float)[1,:,None]
        ok=np.asarray(vocal,bool)[:,None]&np.isfinite(base)&np.isfinite(m)&(base>=0)&(m>=0)
        d=np.where(ok,base-m,0.)
        self.a[:,:,0]+=ok;self.a[:,:,1]+=d;self.a[:,:,2]+=d*d
    def support(self):
        return np.all(self.a[:,:,1]>np.sqrt(self.a[:,:,2])+1e-12,axis=1)
    def prefix(self,old,weight,known):
        old=max(0,min(40,int(old)))
        if not known:return old
        ok=self.support() & (np.asarray(weight)>0)
        for i in range(old,40):
            if not ok[i]:return i
        return 40
    def state(self):
        return dict(version=1,evidence=self.a.tolist())
    def status(self):
        return dict(witness_rows=int(self.a[:,0,0].sum()),supported_rows=int(self.support().sum()),prefix=self.prefix(0,np.ones(40),True),first_n=int(self.a[0,0,0]))
