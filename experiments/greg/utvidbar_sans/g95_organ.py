"""G94: receipt-based cross-organ learning. No actuator, reward or raw archive."""
from pathlib import Path
from collections import Counter, deque
import hashlib, json, math, os, sys, time
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent/'g94'))
from shadow6 import Observer, canonical, identity
from motion_model import Motion
from world_receipts import events
from body_host import Host
from g95_sources import Extra

DT=20_000_000
SPECS={'cpu_more':(3,3),'gpu_more':(1,3),'self':(3,12),'air':(8,15),
       'voice_return':(10,15),'ink_self':(7,3),'ink_other':(7,3),
       'music':(4,3),'radio':(3,5),'arm':(18,3),
       'memory':(3,6),'storage':(4,6),'fans':(2,6),'network':(2,6),'os':(2,6),
       'room_onset':(1,12),'after_voice':(2,12),
       'keyboard':(128,3),'keyboard_link':(1,3),'dtx_hit':(2,3),'dtx_link':(1,3),
       'house_self':(6,3),'house_relation':(4,3)}
SL={};D=29
for key,(n,ttl) in SPECS.items():
    SL[key]=slice(D,D+n);D+=n
def number(x,scale=1):
    try:
        v=float(x)/scale
        return max(-2.,min(2.,v)) if math.isfinite(v) else None
    except (ValueError,TypeError,OverflowError):return None
def ink(e):
    return [number(e.get('x')),number(e.get('y')),number(e.get('radius'),40),
            *[number(v,255) for v in e.get('rgba',[None]*4)[:3]],
            int(bool(e.get('filled')))]
def voice(e):
    if e.get('status')!='measured':return [None]*10
    a=np.asarray(e.get('features'),float)
    if a.ndim!=2 or a.shape[1]!=9 or not 0<len(a)<=500 or not np.isfinite(a).all():return None
    return [*map(number,a.mean(axis=0)),min(1.,len(a)/40)]

class Hub:
    def __init__(self, root, arm, seed, state=None):
        self.root=Path(root);self.arm=Path(arm);self.s=state or {};self.boot_ns=time.time_ns()
        self.last=dict(self.s.get('last',{}));self.pending={k:deque(maxlen=128) for k in SPECS}
        self.held={};self.count=Counter(self.s.get('counts',{}));self.frame_end=0
        self.obs=self.motion=self.artifact=None;self.tail=None;self.host=Host();self.extra=Extra(root)
        if self.s.get('observer'):
            self.obs=Observer.restore(self.s['observer']);self.artifact=self.s.get('artifact')
        elif seed and Path(seed).is_file():
            b=json.loads(Path(seed).read_text());q=b['state']
            if hashlib.sha256(canonical(q)).hexdigest()!=b['sha256']:raise ValueError('G94 seed hash')
            self.obs=Observer.restore(q['observer']);self.artifact=q['artifact']
        if self.artifact:self.motion=Motion(self.artifact)
        if self.obs and self.arm.exists():
            # Snapshot bounded by producer's two retained logs; no historical contact
            # is labelled present. Reopening from start once avoids a racing EOF.
            rows=list(events(self.arm.parent))
            if rows and (not self.obs.cursor or rows[-1]['at']>self.obs.cursor[0]):
                self.count['arm_catchup']+=self.obs.resume(rows)
            self.seek_tail()
    def seek_tail(self):
        self.tail=None
    def read(self,p):
        try:return json.loads((self.root/p).read_text())
        except (OSError,ValueError,TypeError):return None
    def put(self,k,stamp,values,now,learn=True):
        if type(stamp) is not int or stamp>now or stamp<0 or stamp<=self.last.get(k,-1):return
        self.last[k]=stamp
        if values is None or len(values)!=SPECS[k][0] or now-stamp>SPECS[k][1]*10**9:
            self.count[k+'_unknown']+=1;return
        if len(self.pending[k])==128:self.count[k+'_overflow']+=1
        self.pending[k].append((stamp,now,tuple(values),bool(learn)))
        if not learn:self.count[k+'_context_only']+=1
        self.count[k+'_received']+=1
    def many(self,k,rows,fn,stamp,now):
        if not isinstance(rows,list):return
        valid=sorted((e for e in rows if isinstance(e,dict) and type(e.get(stamp)) is int),key=lambda e:e[stamp])
        if k not in self.last:
            self.last[k]=self.boot_ns # existing history not a new encounter
        for e in valid:
            if e[stamp]<=self.last[k]:continue
            try:v=fn(e)
            except (KeyError,ValueError,TypeError,IndexError):v=None
            self.put(k,e[stamp],v,now)
    def arm_rows(self):
        try:
            with self.arm.open('rb') as f:
                st=os.fstat(f.fileno());key=(st.st_dev,st.st_ino)
                if self.tail is None:
                    # With a restored observer, ignore duplicates until its cursor.
                    if not self.obs:
                        f.seek(0,2);self.tail=(key,f.tell());return []
                    offset=0
                elif self.tail[0]!=key:
                    old=self.arm.with_name('live-actions.previous')
                    try:
                        with old.open('rb') as q:
                            s=os.fstat(q.fileno())
                            if (s.st_dev,s.st_ino)!=self.tail[0]:raise OSError('gap')
                            q.seek(self.tail[1]);b=q.read(2_000_001)
                            if len(b)>2_000_000 or (b and not b.endswith(b'\n')):raise OSError('gap')
                            rows=[json.loads(l) for l in b.splitlines()]
                    except (OSError,ValueError):
                        self.count['arm_gap']+=1
                        if self.obs:self.obs.gap()
                        rows=[]
                    self.tail=(key,0)
                    return rows # new inode read next poll
                else:offset=self.tail[1]
                f.seek(offset);b=f.read(512_000);end=b.rfind(b'\n')+1
                self.tail=(key,offset+end)
                return [json.loads(l) for l in b[:end].splitlines()]
        except (OSError,ValueError):
            self.count['arm_read_error']+=1;return []
    def arm_value(self,r):
        k=r['kind'];x,z,dx,dz=[r[q] for q in ('x','z','dx','dz')]
        p=None
        if self.obs and self.motion and k=='roll' and self.obs.generation==r['generation']:
            gr=[None]*550
            for q,t in self.obs.traces.items():
                a,b=map(int,q.split(','))
                if 0<=a<25 and 0<=b<22:gr[b*25+a]=self.obs.relaxed.predict(q,self.obs.bound(t.total),t.step)
            if any(v is not None for v in gr):
                p=self.motion.forecast(gr,x,z,dx,dz)
                self.count['arm_prediction']+=1
        if self.obs:self.obs.consume(r)
        end=r.get('end');ez=r.get('end_z');v=r.get('value')
        return [float(k==j) for j in ('look','press','roll')]+[number(x,24),number(z,21),number(dx),number(dz),number(v,8),
          *[number(q,12) for q in r.get('texture',[None]*3)],
          number(end-x,24) if end is not None else None,number(ez-z,21) if ez is not None else None,number(r.get('steps'),44),
          number(p[0]-x,24) if p else None,number(p[1]-z,21) if p else None,number(p[2],8) if p else None,
          number(v-p[2],16) if p and v is not None else None]
    def poll(self):
        try:self.extra.poll(self)
        except (OSError,ValueError,TypeError,IndexError,KeyError):self.count['extra_read_error']+=1
        for k,(stamp,v) in self.host.poll().items():self.put(k,stamp,v,time.time_ns())
        r=self.read('greg-visual/kropp.json') or {}
        now=time.time_ns()
        self.put('cpu_more',r.get('at'),[number(r.get('cpu_mhz'),6000),number(r.get('psi_minne'),100),number(r.get('psi_io'),100)],now)
        self.put('gpu_more',r.get('gpu_at'),[number(r.get('gpu_mhz'),4000)],now)
        r=self.read('greg-visual/selvfoelelse.json') or {}
        self.put('self',r.get('at_ns'),[number(r.get('trykk'),16),number(r.get('egen_stemme_bit'),4),number(r.get('foelge_bit'),4)],time.time_ns())
        r=self.read('greg-visual/egen-retur.json') or {}
        if type(r.get('laert_fra_utsnitt')) is int and r.get('laert_fra_utsnitt')!=self.last.get('_air_count'):
            self.last['_air_count']=r['laert_fra_utsnitt']
            self.put('air',r.get('at_ns'),[number(r.get('forsinkelse_ms_median'),400),*[number(q,4) for q in r.get('rom_forsterkning_per_baand',[])]],time.time_ns())
        r=self.read('greg-visual/svar.json') or {}
        onsets=r.get('levende_innsatser')
        if isinstance(onsets,list):self.many('room_onset',[{'at':i} for i in onsets if type(i) is int],lambda e:[1.],'at',time.time_ns())
        self.many('after_voice',r.get('siste'),lambda e:[int(e['status']=='svar'),number(e.get('etter_ms'),1500)] if e.get('status') in ('svar','stille') else [None,None],'slutt_ns',time.time_ns())
        r=self.read('greg-visual/greg-voice-return.json') or {}
        self.many('voice_return',r.get('events'),voice,'at',time.time_ns())
        for k,p in [('ink_self','greg-visual/touch-common-greg.json'),('ink_other','greg-visual/touch-common-stryk-og-lyd.json')]:
            self.many(k,self.read(p),ink,'born',time.time_ns())
        r=self.read('greg-musicroom/state.json') or {}
        self.many('music',r.get('events'),lambda e:[e.get('kind')=='drums',number(e.get('value'),127),e.get('actor')=='greg',number(len(e.get('shape') or []),40)] if e.get('ok') else None,'at',time.time_ns())
        r=self.read('greg-nrk-radio/status.json') or {}
        # No repeated identical radio status as a new sensory target.
        token=[r.get('status'),r.get('volume'),r.get('room_local'),r.get('channel')]
        if r and token!=self.last.get('_radio'):
            self.last['_radio']=token
            self.put('radio',r.get('at'),[int(r.get('status')!='av') if r.get('status') in ('av','spiller') else None,number(r.get('volume'),100),int(bool(r.get('room_local')))],time.time_ns())
        rows=self.arm_rows();now=time.time_ns()
        for r in rows:
            try:
                if self.obs and self.obs.cursor and r['at']<=self.obs.cursor[0]:continue
                if not self.obs and r['at']<=self.last.get('arm',0):continue
                self.put('arm',r['at'],self.arm_value(r),now)
            except (ValueError,KeyError,TypeError,IndexError):
                self.count['arm_invalid']+=1
                if self.obs:self.obs.gap()
    def frame(self,t):
        v=np.full(D-29,np.nan);fresh=np.zeros(D-29,bool);age=np.ones(D-29)
        for k,q in self.pending.items():
            a=SL[k].start-29;b=SL[k].stop-29;got=[]
            if self.frame_end and t-self.frame_end!=DT:
                self.held.pop(k,None)
                while q and q[0][1]<=t-DT:q.popleft();self.count[k+'_gap_drop']+=1
            while q and q[0][1]<=t:got.append(q.popleft())
            if got:
                self.held[k]=got[-1];self.count[k+'_consumed']+=len(got)
                if len(got)>1:self.count[k+'_ambiguous']+=len(got)
            if k in self.held:
                stamp,_,vals,learn=self.held[k];ttl=SPECS[k][1]*10**9
                if 0<=t-stamp<=ttl:
                    v[a:b]=[np.nan if x is None else x for x in vals];age[a:b]=(t-stamp)/ttl
                    if len(got)==1 and learn:
                        fresh[a:b]=np.isfinite(v[a:b]);self.count[k+'_eligible']+=int(fresh[a:b].any())
        self.frame_end=t
        return v,fresh,age
    def state(self):
        return dict(last=self.last,counts=dict(self.count),observer=self.obs.state() if self.obs else None,artifact=self.artifact)

OLD=109
LAYOUT=[(k,n) for k,(n,_) in SPECS.items()]
SCALE=np.ones(D,np.float32);SCALE[SL['keyboard']]=1/np.sqrt(128.)
def features(v,a):
    k=np.isfinite(v);x=np.where(k,v,0.)
    scale=SCALE[:len(v)]
    return np.r_[1.,x,k*scale,np.where(k,a,0.)*scale].astype(np.float32)

def migrate_matrix(w,old,new,outputs):
    w=np.asarray(w,np.float32)
    if w.shape[1]!=1+3*old or w.shape[0]>outputs or not np.isfinite(w).all():raise ValueError('migration shape')
    out=np.zeros((outputs,1+3*new),np.float32);n=w.shape[0]
    age=w[:,1+2*old:]
    out[:n,0]=w[:,0]+age.sum(axis=1,dtype=np.float64)
    out[:n,1:1+old]=w[:,1:1+old]
    out[:n,1+new:1+new+old]=w[:,1+old:1+2*old]-age
    out[:n,1+2*new:1+2*new+old]=age
    return out
def estimate(w,x,base,limit=2.):
    return np.clip(np.nan_to_num(base,nan=0.)+np.sum(w*x,axis=1),-limit,limit)
class Joint:
    def __init__(self,root,arm,seed=None,state=None):
        s=state or {};self.hub=Hub(root,arm,seed,s.get('hub'))
        old=s.get('schema')==1
        if s and s.get('schema') not in (1,2):raise ValueError('G95 schema')
        if s.get('schema')==2 and [list(x) for x in LAYOUT]!=s.get('layout'):raise ValueError('G95 source layout')
        if old:
            self.W=migrate_matrix(s['W'],OLD,D,D)
            self.C=migrate_matrix(s['C'],29,29,18)
        else:
            self.W=np.asarray(s.get('W',np.zeros((D,1+3*D))),np.float32)
            self.C=np.asarray(s.get('C',np.zeros((18,88))),np.float32)
        if self.W.shape!=(D,1+3*D) or self.C.shape!=(18,88) or not np.isfinite(self.W).all() or not np.isfinite(self.C).all():raise ValueError('G94 weights')
        self.count=Counter(s.get('count',{}));self.prev=None;self.pending=deque(maxlen=3)
        self.evals=deque([] if old else s.get('evals',[]),maxlen=120);self.offer=0;self.last_gate=(0,0)
        if old:self.count['migration_g94']+=1;self.count['prior_trials']=len(s.get('evals',[]))
    def poll(self):self.hub.poll()
    def observe(self,t,h,w,w_known,body,bfresh):
        extra,fresh,age=self.hub.frame(t)
        v=np.r_[h,w if w_known else np.full(9,np.nan),body,extra]
        targets=np.r_[np.ones(9,bool),np.full(9,w_known),bfresh,fresh]&np.isfinite(v)
        a=np.r_[np.zeros(29),age]
        for q in tuple(self.pending):
            i=(t-q['t'])//DT-1
            if t<=q['t']:continue
            if 0<=i<40 and t==q['t']+(i+1)*DT:
                for j,sl in enumerate((slice(0,9),slice(9,18))):
                    if j and (not w_known or w[0]<.1 or not q['w_known']):continue
                    q['e'][j,i]=np.mean(np.abs(q['p'][:,i,sl]-v[sl]),axis=1)
            if i>=39:
                self.evals.append(np.where(np.isfinite(q['e']),q['e'],None).tolist());self.pending.remove(q)
        if self.prev and self.prev[0]+DT==t:
            _,pv,pa=self.prev
            x=features(pv,pa);c=features(pv[:29],pa[:29])
            for W,X,V,T,B in [(self.W,x,v,targets,pv),(self.C,c,v[:18],targets[:18],pv[:18])]:
                pred=estimate(W,X,B)
                err=np.where(T,np.clip(V-pred,-2.,2.),0.)
                W+=np.float32(.04/(1+np.dot(X,X)))*err[:,None]*X[None,:]
                np.clip(W,-2,2,out=W)
            self.count['frames']+=1
            self.count['voice_known']+=int(w_known)
            self.count['cross_context']+=int(np.isfinite(pv[29:]).any())
            self.count['aux_targets']+=int(targets[29:].sum())
        else:self.count['gaps']+=1
        self.prev=(t,v,a)
    def gate(self):
        if len(self.evals)<60:return (0,0)
        ar=np.asarray(self.evals,float);out=[]
        for j in range(2):
            n=0
            for i in range(40):
                m=ar[:,j,i,:];m=m[np.isfinite(m).all(axis=1)]
                if len(m)<60:break
                d=m[:,1:]-m[:,:1]
                if not (np.all(m[:,0].mean()<=.95*m[:,1:].mean(axis=0)) and np.all(d.mean(axis=0)>2*d.std(axis=0,ddof=1)/np.sqrt(len(m)))):break
                n+=1
            out.append(n)
        return tuple(out)
    def forecast(self,t_led,t_mic,heard,H,W):
        if not self.prev or self.prev[0]!=t_led or not 0<=t_mic-t_led<=1_500_000_000:return H,W,0,0
        if not np.isfinite(self.prev[1][29:]).any():return H,W,0,0
        if t_mic%DT!=t_led%DT:return H,W,0,0
        trial=t_mic-self.offer>=800_000_000
        if not trial and not any(self.last_gate):return H,W,0,0
        _,base,age=self.prev; hist=dict(heard);pred=[]
        for coef,d in [(self.W,D),(self.C,29)]:
            v=base[:d].copy();a=age[:d].copy();rows=[]
            for t in range(t_led+DT,t_mic+41*DT,DT):
                z=features(v,a);v[:18]=np.clip(estimate(coef[:18],z,v[:18]),0,2)
                if d==D:
                    for k,sl in SL.items():
                        a[sl]+=DT/(SPECS[k][1]*10**9)
                        v[sl]=np.where(a[sl]<=1,v[sl],np.nan)
                if t<=t_mic:
                    if t in hist:v[:9]=hist[t]
                else:rows.append(v[:18].copy())
            pred.append(np.array(rows))
        if any(x.shape!=(40,18) or not np.isfinite(x).all() for x in pred):return H,W,0,0
        persist=np.tile(np.r_[hist.get(t_mic,base[:9]),np.nan_to_num(base[9:18])],(40,1))
        p=np.stack([pred[0],pred[1],np.c_[H,W],persist])
        if trial:
            self.pending.append(dict(t=t_mic,p=p,e=np.full((2,40,4),np.nan),w_known=bool(np.isfinite(base[9:18]).all())))
            self.offer=t_mic
            self.last_gate=self.gate()
        self.cached=(t_mic,pred[0])
        return self.publish_cached(t_mic,H,W)
    def publish_cached(self,t,H,W):
        if not hasattr(self,'cached') or t!=self.cached[0]:return H,W,0,0
        h,w=self.last_gate;hh,ww=H.copy(),W.copy()
        hh[:h]=self.cached[1][:h,:9];ww[:w]=self.cached[1][:w,9:18]
        return hh,ww,h,w
    def status(self):
        return dict(schema=2,channels=D,counts=dict(self.count),source_counts=dict(self.hub.count),
                    trials=len(self.evals),gate=list(self.last_gate),known=[k for k,sl in SL.items() if self.prev is not None and np.isfinite(self.prev[1][sl]).any()])
    def state(self):
        return dict(schema=2,layout=[list(x) for x in LAYOUT],W=self.W.tolist(),C=self.C.tolist(),count=dict(self.count),evals=list(self.evals),hub=self.hub.state())
