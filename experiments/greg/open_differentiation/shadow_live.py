"""Read-only local shadow for actual currently exposed physical sources.
No raw audio or sensor samples written/exported. Bounded 50 s, latest fresh
complete mic block per poll, not full stream. Sequence and overlap checks
guard reception; ordered read availability is not proof of physical causality.
"""
import pathlib,os,time,struct,json,sys,collections,numpy as np
from ordered_relations import OrderedBank
root=pathlib.Path('/run/user')/str(os.getuid()); bank=OrderedBank()
cnt=collections.Counter();last_seq=None;last_g=None;start=time.monotonic()
def contact(k,ident,values):
    before=bank.sources.get(k); old=None if before is None else before.ident
    if old is not None and ident<=old:
        cnt[k+'_duplicate' if ident==old else k+'_regressed']+=1;return
    bank.contact(k,ident,values);cnt[k+'_new']+=1
while time.monotonic()-start<50:
    try:
        q=root/'greg-contact-mic/stream.pcm';a=q.read_bytes()[:32016];b=q.read_bytes()[:32016]
        if a!=b or len(a)!=32016:cnt['mic_unstable']+=1
        else:
            seq,rt=struct.unpack_from('<QQ',a); lm=rt*8000//10**9; g=(lm+1)//160
            if last_seq is not None and seq<last_seq:cnt['mic_regression']+=1;break
            if last_g is None or g>last_g:
                idx=(g-1)*160-(lm-15999)
                if idx>=0 and idx+160<=16000:
                    frame=np.frombuffer(a,dtype='<i2',offset=16,count=16000)[idx:idx+160].astype(float)
                    contact('mic',g,frame)
                    if last_g is not None:cnt['mic_omitted_in_probe']+=max(0,g-last_g-1)
                    last_g=g
            last_seq=seq
    except (OSError,ValueError,struct.error):cnt['mic_unknown']+=1
    for file,sources in [
        ('greg-visual/kropp.json', [('cpu','at',1,['cpu_c','psi_cpu']),('gpu','gpu_at',1,['gpu_w','gpu_c','gpu_bruk'])]),
        ('atelier-house-martin.json',[('atelier','at',10**9,['x','y','z','yaw'])]),
        ('greg-ink-source-status.json',[('ink','at',1,['fresh_marks'])])]:
        try:x=json.loads((root/file).read_text())
        except (ValueError,OSError):cnt[file.split('/')[-1]+'_unknown']+=1;continue
        for k,field,factor,keys in sources:
            try:contact(k,int(x[field]*factor),[float(x[v]) for v in keys])
            except (KeyError,ValueError,TypeError,OverflowError):cnt[k+'_unknown']+=1
    time.sleep(.10)
# Publish counts and sizes only, not raw values, weights, or learned audio direction.
print(json.dumps(dict(polls=dict(cnt),sources={k:dict(count=s.count,dimension=s.n) for k,s in bank.sources.items()},
    edges={f'{a}->{b}':dict(paired=e.count,finite=bool(np.isfinite(e.C).all())) for (a,b),e in bank.edges.items()},
    matrix_bytes=sum(e.C.nbytes+e.fast.nbytes for e in bank.edges.values())),indent=2))
