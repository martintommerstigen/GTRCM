"""Read-only instrument and embodied-place contacts. No MIDI device commands."""
import json, math, os, time
from pathlib import Path

def snapshot(path):
    try:
        with Path(path).open('r') as f:
            stamp=os.fstat(f.fileno()).st_mtime_ns
            d=json.load(f)
        return stamp,d
    except (OSError,ValueError,TypeError):return None,None

def finite(x,scale=1):
    try:
        v=float(x)/scale
        return min(2.,max(-2.,v)) if math.isfinite(v) else None
    except (ValueError,TypeError,OverflowError):return None

def keys(d):
    if not isinstance(d,list) or len(d)!=2 or type(d[0]) is not bool or not isinstance(d[1],list):return None,None
    if not d[0]:return False,[None]*128
    a=[0.]*128;seen=set()
    for row in d[1]:
        if not isinstance(row,list) or len(row)!=4:return None,None
        n,v,age,held=row
        if type(n) is not int or not 0<=n<128 or n in seen or type(v) is not int or not 0<=v<=127 or type(age) is not int or not 0<=age<=2500 or type(held) is not bool:return None,None
        seen.add(n);a[n]=v/127*(1 if held else -1)
    return True,a

def pose(d):
    if not isinstance(d,dict) or not isinstance(d.get('room'),str):return None
    try:
        t=int(d['at']*1e9);x,y,z,yaw=map(float,(d['x'],d['y'],d['z'],d['yaw']))
        if not all(map(math.isfinite,(x,y,z,yaw))) or not (-1600<=x<=1600 and -1600<=y<=1600 and -20<=z<=400 and -360<=yaw<=360):return None
        seat=d.get('seated')
        a=[x/1600,y/1600,z/400,math.sin(math.radians(yaw)),math.cos(math.radians(yaw)),int(seat) if type(seat) is bool else None]
        return t,d['room'],a
    except (ValueError,TypeError,KeyError,OverflowError):return None

class Extra:
    def __init__(self, root):
        self.root=Path(root);self.last_poll=0;self.tokens={}
        self.dtx=Path(os.environ.get('GREG_G95_DTX',str(Path.home()/'Dokumenter/rustworld-grunn-2026-12-03/evidence/attention-continuity-20261205/state/yamaha-dtx/latest.json')))
    def state_receipt(self,hub,k,stamp,v,now,token):
        if stamp is None or now-stamp>3_000_000_000:return
        old=self.tokens.get(k)
        changed=old is not None and token!=old[0]
        if old is None or changed or now-old[1]>=500_000_000:
            self.tokens[k]=(token,now)
            # First observation establishes present context, not a fictitious new action.
            hub.put(k,stamp,v,now,learn=changed)
    def poll(self,h):
        now=time.time_ns()
        if now-self.last_poll<100_000_000:return
        self.last_poll=now
        stamp,d=snapshot(self.root/'greg-visual/oxygen-notes.json')
        linked,v=keys(d)
        if linked is not None:
            self.state_receipt(h,'keyboard_link',stamp,[float(linked)],now,linked)
            self.state_receipt(h,'keyboard',stamp,v,now,tuple(v))
        stamp,d=snapshot(self.dtx)
        if isinstance(d,dict) and type(d.get('connected')) is bool:
            # Device status can genuinely remain unchanged. mtime must be fresh
            # to create context; no timestamp fabricated if producer stopped.
            self.state_receipt(h,'dtx_link',stamp,[float(d['connected'])],now,d['connected'])
            rows=d.get('hits',[]);seq=d.get('last_seq')
            if type(seq) is int:
                last=h.last.get('_dtx_seq',-1)
                if last<0 or seq<last:
                    if seq<last and last>=0:h.count['dtx_epoch_gap']+=1
                    h.last['_dtx_seq']=seq # old retained hits never replayed
                elif d['connected'] and isinstance(rows,list):
                    for e in sorted((x for x in rows if isinstance(x,dict) and type(x.get('seq')) is int),key=lambda x:x['seq']):
                        if e['seq']<=h.last['_dtx_seq']:continue
                        h.last['_dtx_seq']=e['seq']
                        n,v=e.get('note'),e.get('velocity')
                        if type(n) is int and 0<=n<=127 and type(v) is int and 0<=v<=127:
                            h.put('dtx_hit',e.get('at'),[n/127,v/127],now)
                        else:h.count['dtx_invalid']+=1
        _,g=snapshot(self.root/'atelier-house-greg.json');_,m=snapshot(self.root/'atelier-house-martin.json')
        a,b=pose(g),pose(m)
        if a and 0<=now-a[0]<=3_000_000_000:
            self.state_receipt(h,'house_self',a[0],a[2],now,(a[1],tuple(a[2])))
        if a and b and 0<=now-a[0]<=3_000_000_000 and 0<=now-b[0]<=3_000_000_000 and abs(a[0]-b[0])<=500_000_000:
            same=a[1]==b[1]
            v=[float(same),*[b[2][i]-a[2][i] if same else None for i in range(3)]]
            self.state_receipt(h,'house_relation',max(a[0],b[0]),v,now,tuple(v))
