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
from g101_surface import batch as surface_batch, N as SURFACE_N
from g106_voice import VoiceAuthority

DT=20_000_000
SPECS={'cpu_more':(3,3),'gpu_more':(1,3),'self':(3,12),'air':(8,15),
       'voice_return':(10,15),'ink_self':(7,3),'ink_other':(7,3),
       'music':(4,3),'radio':(3,5),'arm':(18,3),
       'memory':(3,6),'storage':(4,6),'fans':(2,6),'network':(2,6),'os':(2,6),
       'room_onset':(1,12),'after_voice':(2,12),
       'keyboard':(128,3),'keyboard_link':(1,3),'dtx_hit':(2,3),'dtx_link':(1,3),
       'house_self':(6,3),'house_relation':(4,3), 'organ_cpu':(10,45), 'stereo':(8,.30), 'surface_own':(SURFACE_N,3), 'surface_other':(SURFACE_N,3), 'host_visual':(64,1.5), 'host_visual_2':(64,1.5), 'native_body':(11,1.5), 'native_geometry':(4,1.5)}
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

def stereo_features(d):
    """Uninterpreted measured differences; no direction, speaker or significance label."""
    if not isinstance(d,dict) or d.get('v')!=1 or not isinstance(d.get('siste'),dict):
        return None,None
    e=d['siste'];stamp=e.get('ns')
    if type(e.get('seq')) is not int or e['seq']<=0 or type(stamp) is not int:
        return None,None
    def bounded(k,lo,hi,scale):
        v=e.get(k)
        return number(v,scale) if type(v) in (int,float) and lo<=v<=hi else None
    l=bounded('nivaa1_db',-200,100,60);r=bounded('nivaa2_db',-200,100,60)
    peak=bounded('tydelig',0,1,1)
    lag=bounded('lag_ms',-8,8,8) if peak is not None and peak>0 else None
    dif=e.get('forskjell_db')
    bands=[number(x,40) if type(x) in (float,int) and math.isfinite(x) else None for x in dif] if isinstance(dif,list) and len(dif)==3 else [None]*3
    balance=number((e['nivaa1_db']-e['nivaa2_db']),40) if l is not None and r is not None else None
    vals=[lag,peak,l,r,balance,*bands]
    return stamp,vals if any(x is not None for x in vals) else None

def host_visual_features(d):
    """Actual local, consented visual receipt; no key codes, app names or content labels."""
    if not isinstance(d,dict) or d.get('v')!=1 or type(d.get('at_ns')) is not int or type(d.get('seq')) is not int or d['seq']<1 or type(d.get('changed')) is not bool:return None,None,False
    vals=d.get('values')
    if not isinstance(vals,list) or len(vals)!=64:return None,None,False
    if any(type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<=1 for x in vals[:48]):return None,None,False
    if any(x is not None and (type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<=1) for x in vals[48:]):return None,None,False
    return d['at_ns'],vals,d['changed']

def native_geometry(r,pre,post,act,ok,amount):
    # All four values are actual constraints or occupancies from the same
    # physical receipt. A bounded monotone representation, not a motor rule.
    g,h=r.get('geometry_before'),r.get('geometry_after')
    if g is None and h is None:return None
    def parse(x,p):
        if not isinstance(x,dict) or set(x)!={'pipe_bytes','pipe_capacity','pipe_atomic'}:raise ValueError('geometry')
        n,c,a=(x[k] for k in ('pipe_bytes','pipe_capacity','pipe_atomic'))
        if any(type(v) is not int for v in (n,c,a)) or not 0<=n<=c<=99999999 or not 0<a<=c:raise ValueError('geometry bounds')
        if abs(p[1]-n/c)>1e-8:raise ValueError('geometry differs from ratio')
        return n,c,a
    n,c,a=parse(g,pre);m,cc,aa=parse(h,post)
    if (c,a)!=(cc,aa):raise ValueError('geometry changed')
    if not ok:
        if m!=n or pre[0]!=post[0]:raise ValueError('refused changed body')
    elif act in ('write','drain'):
        if m-n!=(amount if act=='write' else -amount) or pre[0]!=post[0]:raise ValueError('physical amount')
    elif m!=n or (pre[0],post[0])!=((0.,1.) if act=='create' else (1.,0.)):raise ValueError('file change')
    return [math.log1p(x)/math.log1p(99999999) for x in (n,m,c,a)]

def native_body_features(d):
    """Receipt of a physically executed, matched contact in one worker route.
    No assigned identity or reward. Unknown/invalid never becomes refusal."""
    if not isinstance(d,dict) or d.get('v')!=1 or type(d.get('at_ns')) is not int:return None,None,None
    r=d.get('receipt')
    if not isinstance(r,dict):return None,None,None
    epoch,seq=r.get('epoch'),r.get('seq')
    if not isinstance(epoch,str) or len(epoch)!=32 or any(x not in '0123456789abcdef' for x in epoch) or type(seq) is not int or seq<1:return None,None,None
    route=r.get('origin');act=r.get('action');actions=('create','remove','write','drain')
    if route not in ('worker_route','other_local') or act not in actions:return None,None,None
    def physical(p):
        if not isinstance(p,dict) or set(p)!={'file_present','pipe_fill'}:return None
        f,b=p['file_present'],p['pipe_fill']
        if type(f) not in (float,int) or f not in (0,1) or type(b) not in (float,int) or not math.isfinite(b) or not 0<=b<=1:return None
        return float(f),float(b)
    pre=physical(r.get('before'));post=physical(r.get('after'));e=r.get('effect')
    if pre is None or post is None or not isinstance(e,dict):return None,None,None
    ok,amount,err=e.get('accepted'),e.get('amount'),e.get('errno')
    unit=4096 if act in ('write','drain') else 1
    if type(ok) is not bool or type(amount) is not int:return None,None,None
    has_geo='geometry_before' in r or 'geometry_after' in r
    if ok and (err is not None or (not 1<=amount<=unit if has_geo else amount!=unit)):return None,None,None
    if has_geo:
        try:
            if native_geometry(r,pre,post,act,ok,amount) is None:return None,None,None
        except (ValueError,TypeError,KeyError,ZeroDivisionError):return None,None,None
    if not ok and (amount!=0 or err not in ('EEXIST','ENOENT','EAGAIN','EWOULDBLOCK')):return None,None,None
    # Preserve origin provenance, operation, sensation before/after, and kernel consequence.
    return d['at_ns'],[epoch,seq],[float(route=='worker_route'),*[float(act==x) for x in actions],*pre,*post,float(ok),amount/unit]

def native_geometry_features(d):
    stamp,cursor,body=native_body_features(d)
    if stamp is None:return None
    r=d['receipt']
    if 'geometry_before' not in r and 'geometry_after' not in r:return None
    return native_geometry(r,(body[5],body[6]),(body[7],body[8]),r['action'],r['effect']['accepted'],r['effect']['amount'])

class Hub:
    def __init__(self, root, arm, seed, state=None):
        self.root=Path(root);self.arm=Path(arm);self.s=state or {};self.boot_ns=time.time_ns()
        self.last=dict(self.s.get('last',{}));self.pending={k:deque(maxlen=128) for k in SPECS}
        self.surface_enabled=os.environ.get('GREG_G101_DISABLE','0')!='1'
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
        # User can revoke at any point; absence is unknown, not a black screen.
        for k,source in (('host_visual','vertsyn.json'),('host_visual_2','vertsyn-2.json')):
            stamp,vals,changed=host_visual_features(self.read('greg-visual/'+source))
            now=time.time_ns()
            if stamp is not None and 0<=now-stamp<=SPECS[k][1]*1e9:
                self.put(k,stamp,vals,now,learn=changed)
            else:
                self.held.pop(k,None)
                self.pending[k].clear()
        # Latest single measurement, not ten overlapping historical windows.
        # Availability = time of this read, not retroactive acoustic simultaneity.
        native=self.read('greg-visual/native-body.json')
        stamp,cursor,vals=native_body_features(native)
        if stamp is not None and stamp>self.boot_ns:
            prev=self.last.get('_native_body_cursor')
            if prev!=cursor and (not prev or prev[0]!=cursor[0] or prev[1]<cursor[1]):
                if prev and prev[0]==cursor[0] and cursor[1]>prev[1]+1:
                    self.count['native_body_unseen_gap']+=cursor[1]-prev[1]-1
                self.last['_native_body_cursor']=cursor
                now=time.time_ns()
                self.put('native_body',stamp,vals,now)
                geometry=native_geometry_features(native)
                if geometry is not None:self.put('native_geometry',stamp,geometry,now)
                else:
                    self.held.pop('native_geometry',None)
                    self.pending['native_geometry'].clear()
        stamp,vals=stereo_features(self.read('greg-visual/to-orer.json'))
        if stamp is not None:self.put('stereo',stamp,vals,time.time_ns())
        health=self.read('greg-visual/helse-v1.json') or {}
        if not isinstance(health,dict):health={}
        r=health.get('resource_receipt') or {}
        if isinstance(r,dict) and r.get('schema')==1:
            period=r.get('period_s')
            if isinstance(period,(float,int)) and 10<=period<=75:
                organs=r.get('organs') or {}
                if not isinstance(organs,dict):organs={}
                names=('greg-omen-kontakt','greg-oeyeblikk','greg-selv','greg-egen-retur',
                       'greg-omen-stemme','greg-atelier-unreal','greg-kroppssans','greg-helse-observasjon')
                cap=float(max(1,os.cpu_count() or 1))
                def cpu(v):
                    return number(v,cap) if isinstance(v,(int,float)) and 0<=v<=cap*1.2 else None
                vals=[cpu(organs[k].get('cpu_cores')) if isinstance(organs.get(k),dict) else None for k in names]
                vals += [cpu(r.get('whole_cpu_cores')),cpu(r.get('unclassified_cpu_cores'))]
                if any(x is not None for x in vals):
                    self.put('organ_cpu',health.get('at_ns'),vals,time.time_ns())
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
            rows=self.read(p);now=time.time_ns()
            self.many(k,rows,ink,'born',now)
            if self.surface_enabled:
                sk='surface_own' if k=='ink_self' else 'surface_other'
                w=max(self.boot_ns,self.last.get(sk,-1))
                stamp,vals,n,rejected=surface_batch(rows,w,now,k=='ink_self',int(SPECS[sk][1]*1e9))
                if stamp is not None:
                    self.count[sk+'_marks']+=n
                    self.count[sk+'_rejected']+=rejected
                    self.put(sk,stamp,vals,now)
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
for k in ('surface_own','surface_other'):SCALE[SL[k]]=1/np.sqrt(SURFACE_N)
SCALE[SL['host_visual']]=1/np.sqrt(64.)
SCALE[SL['host_visual_2']]=1/np.sqrt(64.)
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
def extend_schema2(w,old,new):
    """Exact embedding: existing bias, value, known and age weights all retained."""
    w=np.asarray(w,np.float32)
    if w.shape!=(old,1+3*old) or not np.isfinite(w).all():raise ValueError('G97 migration shape')
    out=np.zeros((new,1+3*new),np.float32)
    out[:old,0]=w[:,0]
    for i in range(3):
        out[:old,1+i*new:1+i*new+old]=w[:,1+i*old:1+(i+1)*old]
    return out
def estimate(w,x,base,limit=2.):
    return np.clip(np.nan_to_num(base,nan=0.)+np.sum(w*x,axis=1),-limit,limit)
class LocalInfluence:
    """Paired consequences, not a permission gate or a global goal.
    Each cell belongs to a modality and an observed future relation.
    Unknown target => no update. Signed evidence can cancel earlier evidence.
    No clock decay, fixed sample minimum, fixed percentage or expiry.
    """
    def __init__(self, state=None, prior=()):
        self.a=np.zeros((2,40,4),np.float64) # n, base error, signed advantage, squared disagreement
        self.mix=np.zeros((2,40,3),np.float64) # n, base error, actual mixed error
        self.published=np.zeros(2,np.int64)
        self.seeded=0
        if state is None:
            for e in prior:
                self.observe(np.asarray(e,float))
                self.seeded+=1
        else:
            if state.get('version')!=1:raise ValueError('G99 version')
            self.a=np.asarray(state['evidence'],float)
            self.mix=np.asarray(state['mix'],float)
            self.published=np.asarray(state['published'],np.int64)
            self.seeded=int(state['seeded'])
            if self.a.shape!=(2,40,4) or self.mix.shape!=(2,40,3) or self.published.shape!=(2,) or not np.isfinite(self.a).all() or not np.isfinite(self.mix).all() or (self.a[:,:,[0,1,3]]<0).any() or (self.mix<0).any() or (self.published<0).any() or self.seeded<0:
                raise ValueError('G99 evidence')
    def observe(self,e,me=None):
        b=e[:,:,2];j=e[:,:,0]
        ok=np.isfinite(b)&np.isfinite(j)&(b>=0)&(j>=0)
        d=np.where(ok,b-j,0.)
        self.a[:,:,0]+=ok
        self.a[:,:,1]+=np.where(ok,b,0.)
        self.a[:,:,2]+=d
        self.a[:,:,3]+=d*d
        if me is not None:
            valid=ok&np.isfinite(me)&(me>=0)
            self.mix[:,:,0]+=valid
            self.mix[:,:,1]+=np.where(valid,b,0.)
            self.mix[:,:,2]+=np.where(valid,me,0.)
    def weights(self):
        den=self.a[:,:,1]+np.sqrt(self.a[:,:,3])
        return np.clip(np.divide(np.maximum(0.,self.a[:,:,2]),den,out=np.zeros_like(den),where=den>0),0.,1.)
    def blend(self,H,W,J,allowed_h,allowed_w,weights=None):
        w=self.weights() if weights is None else weights
        hh,ww=H.copy(),W.copy()
        for idx,(a,z,n) in enumerate(((hh,J[:,:9],allowed_h),(ww,J[:,9:18],allowed_w))):
            n=max(0,min(40,int(n)))
            a[:n]=a[:n]+w[idx,:n,None]*(z[:n]-a[:n])
        return hh,ww
    def status(self):
        w=self.weights()
        examples={}
        for j,name in enumerate(('hearing','own_voice')):
            for i in (0,4,9,39):
                n,b,m=self.mix[j,i]
                examples[f'{name}_{i+1}']=dict(n=int(self.a[j,i,0]),weight=float(w[j,i]),mixed_n=int(n),base_mae=float(b/n) if n else None,mixed_mae=float(m/n) if n else None)
        return dict(version=1,seeded_trials=self.seeded,max_weight=w.max(axis=1).tolist(),published_rows=self.published.tolist(),examples=examples)
    def state(self):
        return dict(version=1,evidence=self.a.tolist(),mix=self.mix.tolist(),published=self.published.tolist(),seeded=self.seeded)

class Joint:
    def __init__(self,root,arm,seed=None,state=None):
        s=state or {};self.hub=Hub(root,arm,seed,s.get('hub'))
        old=s.get('schema')==1; g95=s.get('schema')==2; g97=s.get('schema')==3; g98=s.get('schema')==4; g101=s.get('schema')==5; gvisual1=s.get('schema')==6
        gnative=s.get('schema')==7; ggeometry=s.get('schema')==8
        prior8=LAYOUT[:-1];prior7=prior8[:-1];prior5=prior7[:-2];prior6=prior7[:-1]
        prior_layout=prior5[:-4] if g95 else prior5[:-3] if g97 else prior5[:-2] if g98 else prior6 if gvisual1 else prior7 if gnative else prior8 if ggeometry else prior5
        prior_dim=29+sum(n for _,n in prior_layout)
        if s and s.get('schema') not in (1,2,3,4,5,6,7,8,9):raise ValueError('host visual schema')
        if (g95 or g97 or g98 or g101 or gvisual1 or gnative or ggeometry) and [list(x) for x in prior_layout]!=s.get('layout'):raise ValueError('prior source layout')
        if s.get('schema')==9 and [list(x) for x in LAYOUT]!=s.get('layout'):raise ValueError('host visual layout')
        if old:
            self.W=migrate_matrix(s['W'],OLD,D,D)
            self.C=migrate_matrix(s['C'],29,29,18)
        elif g95 or g97 or g98 or g101 or gvisual1 or gnative or ggeometry:
            self.W=extend_schema2(s['W'],prior_dim,D);self.C=np.asarray(s['C'],np.float32)
        else:
            self.W=np.asarray(s.get('W',np.zeros((D,1+3*D))),np.float32)
            self.C=np.asarray(s.get('C',np.zeros((18,88))),np.float32)
        if self.W.shape!=(D,1+3*D) or self.C.shape!=(18,88) or not np.isfinite(self.W).all() or not np.isfinite(self.C).all():raise ValueError('G94 weights')
        self.count=Counter(s.get('count',{}));self.prev=None;self.pending=deque(maxlen=3)
        self.evals=deque([] if old or g95 or g97 else s.get('evals',[]),maxlen=120);self.offer=0;self.last_gate=(0,0)
        self.stereo_evals=deque(s.get('stereo_evals',[]) if s.get('schema') in (4,5,6,7,8,9) else [],maxlen=120)
        self.influence=LocalInfluence(s.get('local_influence'),self.evals)
        self.voice_authority=VoiceAuthority(s.get('g106_voice'))
        # Prospective one-step same-weights comparison, before the update.
        # Only aggregate error and n; no additional acoustic archive.
        self.native_compare=Counter(s.get('native_compare',{}))
        self.geometry_compare=Counter(s.get('geometry_compare',{}))
        if old:self.count['migration_g94']+=1;self.count['prior_trials']=len(s.get('evals',[]))
        if g95:self.count['migration_g97']+=1;self.count['prior_g95_trials']=len(s.get('evals',[]))
        if g97:self.count['migration_g98']+=1;self.count['prior_g97_trials']=len(s.get('evals',[]))
        if g98:self.count['migration_g101']+=1;self.count['prior_g101_trials']=len(s.get('evals',[]))
        if g101:self.count['migration_host_visual']+=1
        if gvisual1:self.count['migration_host_visual_2']+=1
        if gnative:self.count['migration_native_body']+=1
        if ggeometry:self.count['migration_native_geometry']+=1
    def poll(self):self.hub.poll()
    def observe(self,t,h,w,w_known,body,bfresh,voice_verified=False):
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
                    if 'mix_p' in q:
                        q['mix_e'][j,i]=np.mean(np.abs(q['mix_p'][i,sl]-v[sl]))
                        if j==1 and voice_verified:q['g106_vocal'][i]=True
                    if 'stereo_mask_p' in q:
                        q['se'][j,i]=[q['e'][j,i,0],np.mean(np.abs(q['stereo_mask_p'][i,sl]-v[sl]))]
            if i>=39:
                self.influence.observe(q['e'],q.get('mix_e'))
                if 'mix_e' in q:self.voice_authority.observe(q['e'],q['mix_e'],q['g106_vocal'])
                self.evals.append(np.where(np.isfinite(q['e']),q['e'],None).tolist())
                if 'se' in q and np.isfinite(q['se']).any():
                    self.stereo_evals.append(np.where(np.isfinite(q['se']),q['se'],None).tolist())
                self.pending.remove(q)
        if self.prev and self.prev[0]+DT==t:
            _,pv,pa=self.prev
            x=features(pv,pa);c=features(pv[:29],pa[:29])
            if np.isfinite(pv[SL['native_body']]).any():
                vx=pv.copy();ax=pa.copy();vx[SL['native_body']]=np.nan;ax[SL['native_body']]=1.
                # Compare actual new microphone/own voice targets, never a fabricated target.
                xx=features(vx,ax)
                for key,sl in (('hearing',slice(0,9)),('voice',slice(9,18))):
                    selected=targets[sl]
                    if selected.any():
                        full=estimate(self.W[sl],x,pv[sl]);masked=estimate(self.W[sl],xx,pv[sl])
                        self.native_compare[key+'_n']+=int(selected.sum())
                        self.native_compare[key+'_full_abs']+=float(np.abs(v[sl][selected]-full[selected]).sum())
                        self.native_compare[key+'_masked_abs']+=float(np.abs(v[sl][selected]-masked[selected]).sum())
            if np.isfinite(pv[SL['native_geometry']]).any():
                vx=pv.copy();ax=pa.copy();vx[SL['native_geometry']]=np.nan;ax[SL['native_geometry']]=1.
                xx=features(vx,ax)
                for key,sl in (('hearing',slice(0,9)),('voice',slice(9,18)),('physical',SL['native_body'])):
                    selected=targets[sl]
                    if selected.any():
                        full=estimate(self.W[sl],x,pv[sl]);masked=estimate(self.W[sl],xx,pv[sl])
                        self.geometry_compare[key+'_n']+=int(selected.sum())
                        self.geometry_compare[key+'_full_abs']+=float(np.abs(v[sl][selected]-full[selected]).sum())
                        self.geometry_compare[key+'_masked_abs']+=float(np.abs(v[sl][selected]-masked[selected]).sum())
            for W,X,V,T,B in [(self.W,x,v,targets,pv),(self.C,c,v[:18],targets[:18],pv[:18])]:
                pred=estimate(W,X,B)
                err=np.where(T,np.clip(V-pred,-2.,2.),0.)
                W+=np.float32(.04/(1+np.dot(X,X)))*err[:,None]*X[None,:]
                np.clip(W,-2,2,out=W)
            self.count['frames']+=1
            self.count['voice_known']+=int(w_known)
            self.count['g106_known']+=int(w_known)
            self.count['g106_vocal']+=int(voice_verified and w_known)
            self.count['cross_context']+=int(np.isfinite(pv[29:]).any())
            self.count['aux_targets']+=int(targets[29:].sum())
            self.count['stereo_trained_targets']+=int(targets[SL['stereo']].sum())
            self.count['stereo_context_frames']+=int(np.isfinite(pv[SL['stereo']]).any())
            self.count['host_visual_trained_targets']+=int(targets[SL['host_visual']].sum())
            self.count['host_visual_context_frames']+=int(np.isfinite(pv[SL['host_visual']]).any())
            self.count['host_visual_2_trained_targets']+=int(targets[SL['host_visual_2']].sum())
            self.count['host_visual_2_context_frames']+=int(np.isfinite(pv[SL['host_visual_2']]).any())
            self.count['native_body_trained_targets']+=int(targets[SL['native_body']].sum())
            self.count['native_body_context_frames']+=int(np.isfinite(pv[SL['native_body']]).any())
            self.count['native_geometry_trained_targets']+=int(targets[SL['native_geometry']].sum())
            self.count['native_geometry_context_frames']+=int(np.isfinite(pv[SL['native_geometry']]).any())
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
    def forecast(self,t_led,t_mic,heard,H,W,allowed_h=0,allowed_w=0):
        if not self.prev or self.prev[0]!=t_led or not 0<=t_mic-t_led<=1_500_000_000:return H,W,0,0
        if not np.isfinite(self.prev[1][29:]).any():return H,W,0,0
        if t_mic%DT!=t_led%DT:return H,W,0,0
        trial=t_mic-self.offer>=800_000_000
        weights=self.influence.weights()
        ah=max(0,min(40,int(allowed_h)));aw=max(0,min(40,int(allowed_w)))
        known=bool(np.isfinite(self.prev[1][9:18]).all())
        run_w=self.voice_authority.prefix(aw,weights[1],known)
        if not trial and not (weights[0,:ah].any() or weights[1,:run_w].any()):return H,W,0,0
        _,base,age=self.prev; hist=dict(heard);pred=[]
        ss=SL['stereo'];ttl=SPECS['stereo'][1]*10**9
        # The joint field is behind the newest microphone frame. Bridge only with
        # stereo receipts actually available by each already elapsed frame, without
        # consuming them, relabeling them as targets, or using future measurements.
        stereo=tuple(r for r in self.hub.pending['stereo'] if r[1]<=t_mic)
        stereo_known=np.isfinite(base[ss]).any() or any(
            r[1]<=t_mic and 0<=t_mic-r[0]<=ttl and any(x is not None for x in r[2]) for r in stereo)
        surfaces={k:tuple(r for r in self.hub.pending[k] if r[1]<=t_mic)
                  for k in ('surface_own','surface_other','host_visual','host_visual_2')}
        def run(coef,d,mask_stereo=False):
            v=base[:d].copy();a=age[:d].copy();rows=[];cursor=0;sc={k:0 for k in surfaces}
            if d==D and mask_stereo:v[ss]=np.nan;a[ss]=1.
            for t in range(t_led+DT,t_mic+41*DT,DT):
                z=features(v,a);v[:18]=np.clip(estimate(coef[:18],z,v[:18]),0,2)
                if d==D:
                    for k,sl in SL.items():
                        a[sl]+=DT/(SPECS[k][1]*10**9)
                        v[sl]=np.where(a[sl]<=1,v[sl],np.nan)
                    for k,rr in surfaces.items():
                        last=None;sl=SL[k]
                        while sc[k]<len(rr) and rr[sc[k]][1]<=t:
                            last=rr[sc[k]];sc[k]+=1
                        if last is not None and 0<=t-last[0]<=SPECS[k][1]*1e9:
                            v[sl]=[np.nan if x is None else x for x in last[2]]
                            a[sl]=(t-last[0])/(SPECS[k][1]*1e9)
                    if not mask_stereo:
                        last=None
                        while cursor<len(stereo) and stereo[cursor][1]<=t:
                            last=stereo[cursor];cursor+=1
                        if last is not None and 0<=t-last[0]<=ttl:
                            v[ss]=[np.nan if x is None else x for x in last[2]]
                            a[ss]=(t-last[0])/ttl
                if t<=t_mic:
                    if t in hist:v[:9]=hist[t]
                else:rows.append(v[:18].copy())
            return np.array(rows)
        # Controls need the restricted field only for a real paired trial.
        pred=[run(self.W,D),run(self.C,29) if trial else None]
        if any(x.shape!=(40,18) or not np.isfinite(x).all() for x in pred if x is not None):return H,W,0,0
        persist=np.tile(np.r_[hist.get(t_mic,base[:9]),np.nan_to_num(base[9:18])],(40,1))
        if trial:
            p=np.stack([pred[0],pred[1],np.c_[H,W],persist])
            # Actual prospective comparison, before the new observations arrive.
            # Evaluate all potential rows but only publish base-validated rows.
            mh,mw=self.influence.blend(H,W,pred[0],40,40,weights=weights)
            q=dict(t=t_mic,p=p,e=np.full((2,40,4),np.nan),w_known=bool(np.isfinite(base[9:18]).all()),mix_p=np.c_[mh,mw],mix_e=np.full((2,40),np.nan),g106_vocal=np.zeros(40,bool))
            if stereo_known:
                masked=run(self.W,D,True)
                if masked.shape==(40,18) and np.isfinite(masked).all():
                    q.update(stereo_mask_p=masked,se=np.full((2,40,2),np.nan))
            self.pending.append(q)
            self.offer=t_mic
            self.last_gate=self.gate()
        self.cached=(t_mic,pred[0]);self.cached_known=known
        return self.publish_cached(t_mic,H,W,ah,aw)
    def publish_cached(self,t,H,W,allowed_h=0,allowed_w=0):
        if not hasattr(self,'cached') or t!=self.cached[0]:return H,W,0,0
        own=self.voice_authority.prefix(allowed_w,self.influence.weights()[1],getattr(self,'cached_known',False))
        hh,ww=self.influence.blend(H,W,self.cached[1],allowed_h,own)
        # Count rows whose rounded representation really differs at publication.
        self.influence.published+=np.array([np.any(np.round(hh,4)!=np.round(H,4),axis=1).sum(),np.any(np.round(ww,4)!=np.round(W,4),axis=1).sum()])
        # Existing hearing range unchanged; own voice extension from its own actual mixed evidence.
        return hh,ww,0,own if own>allowed_w else 0
    def stereo_score(self):
        # Paired same-weights input masking, not an independently trained control.
        result={}
        if self.stereo_evals:
            a=np.asarray(self.stereo_evals,float)
            for j,name in enumerate(('hearing','own_voice')):
                for i in (0,4,9,39):
                    m=a[:,j,i,:];m=m[np.isfinite(m).all(axis=1)]
                    if len(m):
                        result[f'{name}_{20*(i+1)}ms']=dict(n=len(m),with_stereo=float(m[:,0].mean()),masked=float(m[:,1].mean()))
        return result
    def status(self):
        return dict(schema=9,channels=D,surface_enabled=self.hub.surface_enabled,counts=dict(self.count),source_counts=dict(self.hub.count),
                    trials=len(self.evals),gate=list(self.last_gate),local_influence=self.influence.status(),g106_voice=self.voice_authority.status(),stereo_trials=len(self.stereo_evals),stereo_score=self.stereo_score(),
                    native_compare=dict(self.native_compare),geometry_compare=dict(self.geometry_compare),known=[k for k,sl in SL.items() if self.prev is not None and np.isfinite(self.prev[1][sl]).any()])
    def state(self):
        return dict(schema=9,layout=[list(x) for x in LAYOUT],W=self.W.tolist(),C=self.C.tolist(),count=dict(self.count),evals=list(self.evals),
                    stereo_evals=list(self.stereo_evals),hub=self.hub.state(),local_influence=self.influence.state(),g106_voice=self.voice_authority.state(),native_compare=dict(self.native_compare),geometry_compare=dict(self.geometry_compare))
