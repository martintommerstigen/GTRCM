"""Programroom contact for Greg's existing body worker 709. No app/task policy.
Only raw relative mouse, button, wheel and key events. No host desktop,
process launching, text injection, screenshots on disk or external model."""
import os,sys,socket,json,base64,hashlib,signal,time,math,tempfile,collections,struct,stat
from pathlib import Path
from PIL import Image
CORE=Path.home()/'.local/share/greg-omen/2026-12-10-live/group-monsterbro'
sys.path.insert(0,str(CORE))
import cell_inquiry as inquiry
import greg_spor as SP
from operative_plasticity import Field, mixing
from shared_contact import HumanContact
from greg_whole import Whole, read_worker, ROOT, absorb, finish, BODY, SEEN
from greg_revisable_attention import witness_review
D=Path.home()/'.local/share/greg-programrom'
SOCK=D/'bridge/contact-fast.sock' if (D/'bridge/contact-fast.sock').exists() else D/'bridge/contact.sock'
STATUS=D/'contact-status.json'
FIELD=D/'operative-desktop.json'
STEPS=(12,48,132)
DIRS=((-1,-1),(0,-1),(1,-1),(-1,0),(1,0),(-1,1),(0,1),(1,1))
class Offline(Exception):pass
def req(message):
    try:
        with socket.socket(socket.AF_UNIX,socket.SOCK_STREAM) as s:
            s.settimeout(4)
            if not stat.S_ISSOCK(SOCK.lstat().st_mode):raise Offline('not a socket')
            s.connect(str(SOCK))
            pid,uid,_=struct.unpack('3i',s.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,12))
            if uid!=os.getuid() or '/greg-programrom.service' not in Path(f'/proc/{pid}/cgroup').read_text():raise Offline('wrong peer')
            s.sendall((json.dumps(message,separators=(',',':'))+'\n').encode())
            with s.makefile('rb') as f: buf=f.readline(3_000_000)
        if not buf or len(buf)>=3_000_000:raise Offline('bounded return')
        result=json.loads(buf)
        if result.get('ok') is not True:raise Offline('rejected or unavailable')
        return result['data']
    except (OSError,ValueError,TypeError,KeyError) as e:raise Offline('unavailable') from e
def frame(f):
    if f.get('size')!=[64,40]:raise Offline('frame size')
    rgb=base64.b64decode(f['rgb'],validate=True);p=f['pointer']
    if len(rgb)!=64*40*3 or not isinstance(p,list) or len(p)!=3 or any(type(v)is not int for v in p) or not 0<=p[0]<960 or not 0<=p[1]<600:raise Offline('frame')
    return rgb,tuple(p)
def state(f):
    raw,(x,y,mask)=f
    # Local visual and proprioceptive distinctions, no OCR, app ID, icon or object labels.
    u,v=x//15,y//15
    avg=[0,0,0];n=0
    for j in range(max(0,v-1),min(40,v+2)):
        for i in range(max(0,u-1),min(64,u+2)):
            pos=3*(j*64+i)
            for c in range(3):avg[c]+=raw[pos+c]
            n+=1
    code=''.join(str(min(3,a//max(1,n)//64)) for a in avg)
    return f'{x//160}:{y//120}:{mask&1805}:{code}'
def actions(f):
    _,(x,y,mask)=f
    a=[]
    for step in STEPS:
        for dx,dy in DIRS:
            if (max(0,min(959,x+step*dx)),max(0,min(599,y+step*dy)))!=(x,y):
                a.append(('move',step*dx,step*dy))
    for b in (1,2,3):a.append(('button',b,not bool(mask&(1<<(b+7)))))
    a.extend([('wheel',-1),('wheel',1)])
    a.extend(('key',k) for k in range(9,136) if k not in (37,50,64))
    for k,m in ((37,4),(50,1),(64,8)):a.append(('key_hold',k,not bool(mask&m)))
    # Observation without acting is an equally available encounter.
    a.append(('observe',))
    return a
def key_for(f,a):
    return 'desktop:'+state(f).replace(':',',')+':'+':'.join(str(int(x)) if type(x)is bool else str(x) for x in a)
def result(before,after):
    a,pa=before;b,pb=after
    # A coarse visual consequence, not a reward. Real position and button states
    # remain available for the next choice. GUI changes can have other causes.
    n=sum(max(abs(a[i+k]-b[i+k]) for k in range(3))>=20 for i in range(0,len(a),3))
    if not n:return 0
    return min(8,1+int(math.log2(n)))
def save_status(counts,whole,cell):
    val={'source':'worker 709 via existing Cell/Whole','session':whole.session,'seq':cell.seq,'counts':dict(counts),'active':True,'mode':'shared desktop, separately witnessed human/own returns; local metaplastic field; legacy matrix read-only','meta_rows':len(whole.meta.rows) if hasattr(whole,'meta') else 0,'meta_replaced':whole.meta.replaced if hasattr(whole,'meta') else 0}
    t=STATUS.with_suffix('.next');t.write_text(json.dumps(val));os.replace(t,STATUS)
def choose(cell,whole,f):
    offered={key_for(f,a):a for a in actions(f)}
    # Carry only reached desktop questions; do not close or change atelier ones.
    for k in whole.carried_offered(offered):
        cell.open[k]=cell.seq
    for k in tuple(cell.open):
        if k not in offered:cell.set_aside(k)
    # Existing cell chooses from mechanical affordances. No action target or score
    # comes from the window; ties depend on the present sensor frame and own sequence.
    seed=hashlib.blake2s(f[0]+str(cell.seq).encode(),digest_size=8).digest()
    keys=sorted(offered,key=lambda k:hashlib.blake2s(k.encode(),key=seed,digest_size=8).digest())
    for k in keys:
        if k not in cell.trace:
            v=SP.ventet(whole.meta.read(k,SP.forventning(k,whole.spor_rask,whole.spor_under))) if hasattr(whole,'meta') else whole.last(k)
            if v is not None:cell.trace[k]=[v]
    trial=cell.choose([inquiry.Offer('desktop-contact',k) for k in keys])
    return trial,offered
def once(cell,whole,counts):
    f=frame(req({'op':'observe'}))
    trial,offered=choose(cell,whole,f)
    if trial is None:counts['no_choice']+=1;return
    a=offered[trial.contact];match=False
    try:
        if a==('observe',):
            after=frame(req({'op':'observe'}));before=f;counts['look_only']+=1
        else:
            r=req({'op':'act','action':list(a)});before=frame(r['before']);after=frame(r['after']);counts['motor_return']+=1
            if before[1]!=f[1]:raise Offline('changed pointer before own action')
            counts['motor_'+a[0]]+=1
            if before[1]!=after[1]:counts['proprioceptive_difference']+=1
        if state(before)!=state(f):raise Offline('different accessible site')
        y=result(before,after);match=True
    except (Offline,ValueError,TypeError,KeyError):
        counts['unresolved']+=1
    if match and cell.receive(trial,'observed',y):
        if hasattr(whole,'meta'):
            # This is the consequence of this contact, not a replay or a
            # second teaching task. The same accepted return changes both
            # what is expected and how the next return can change it.
            prior=SP.forventning(trial.contact,whole.spor_rask,whole.spor_under)
            before_p=whole.meta.read(trial.contact,prior)
            if not whole.meta.contact(trial.contact,y,prior):raise RuntimeError('valid contact rejected')
            if SP.motsier(before_p,y):
                cell.open[trial.contact]=trial.seq
                counts['meta_contradiction']+=1
            counts['meta_contact']+=1
        else:
            whole.remember(trial.contact,y)
        counts['observed']+=1
        counts['visual_difference']+=int(y!=0)
        # Persistent questions remain an option, not required action.
        if trial.contact in cell.open:
            if trial.mode=='examine' or not whole.reopen(cell.seq):cell.set_aside(trial.contact)
        counts['learned_contact']+=1
    else:
        if cell.pending:cell.receive(trial,'unresolved',None)
    if len(cell.trace)>2048:
        for k in list(cell.trace)[:512]:
            if k not in cell.open:cell.trace.pop(k,None)
    if len(cell.journal)>512:del cell.journal[:-128]
def human_return(cell,whole,counts,a,before,after):
    # The same actual affordance is seen from another participant. The
    # evidence is not a Trial and does not enter the own motor journal.
    counts['human_witness']+=1
    y=result(before,after)
    counts['human_visual_difference']+=int(y!=0)
    counts['human_proprioceptive_difference']+=int(before[1]!=after[1])
    if a not in actions(before):
        counts['human_other_motion']+=1
        return
    k=key_for(before,a)
    prior=SP.forventning(k,whole.spor_rask,whole.spor_under)
    previous=whole.meta.read(k,prior)
    if not whole.meta.contact(k,y,prior):raise RuntimeError('human return rejected')
    counts['human_learned_contact']+=1
    if SP.motsier(previous,y):
        cell.open[k]=cell.seq
        counts['human_contradiction']+=1

def selftest():
    # no live state writes or real inputs
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp);g,w=read_worker()
        if not w:raise RuntimeError('worker unavailable')
        (root/'group-1.json').write_text(json.dumps({'v':1,'lo':357,'hi':714,'workers':{'709':w}}))
        whole=Whole(709,root);cell=inquiry.Cell(709);whole.restore_cell(cell)
        f=(bytes(64*40*3),(480,300,0))
        a=actions(f); assert ('observe',) in a and ('button',1,True) in a
        assert all(-160<=v<=160 for p in a if p[0]=='move' for v in p[1:])
        assert ('button',1,False) in actions((f[0],(480,300,256)))
        t,offers=choose(cell,whole,f);assert t.contact in offers
        assert cell.receive(t,'observed',0)
        whole.remember(t.contact,0);assert whole.save(cell,{},force=True,final=True)
        core={**w};done=absorb(root,357,714,lambda _:core,witness_review)
        assert done and whole.session in core[BODY]['spor']['flyttet'];finish(done)
        assert not list((root/'body-inbox').glob('*.json'))
        assert result(f,f)==0
        assert result(f,(b'\xff'*len(f[0]),f[1]))==8
        print('PASS existing worker 709 copied; independent offers; hold/release; actual observation; exact inbox absorption; no live writes')
def save_local(whole,cell,path=FIELD):
    # A bounded current organization, not observations or replay. The fast
    # connections remain operative across restart; the latest version replaces itself.
    v={'version':1,'worker':709,'seq':cell.seq,'rask':SP.gyldig(whole.spor_rask)}
    if hasattr(whole,'meta'):
        v['version']=2;v['meta']=whole.meta.dump()
    # The native route uses the same 709 sequence, separate operative local
    # support. Preserve it when returning to the old desktop route.
    if path.exists():
        existing=json.loads(path.read_text())
        if 'native_meta' in existing:
            extra=existing['native_meta']
            if not isinstance(extra,dict) or len(extra)>136:
                raise ValueError('invalid native support')
            v['native_meta']=extra
            v['native_cursor']=existing.get('native_cursor')
        if 'native_geometry' in existing:
            extra=existing['native_geometry']
            if not isinstance(extra,dict) or len(extra)>4096 or any(not k.startswith('desktop:omenG') for k in extra):
                raise ValueError('invalid geometry support')
            Field(extra) # validate before carrying the local organization forward
            v['native_geometry']=extra
    t=path.with_suffix('.next')
    with t.open('w') as f:
        json.dump(v,f,separators=(',',':'),allow_nan=False);f.flush();os.fsync(f.fileno())
    os.replace(t,path)
def restore_local(whole,cell,path=FIELD):
    if not path.exists():return
    if path.stat().st_size>8_000_000:raise RuntimeError('local field size')
    v=json.loads(path.read_text())
    if v.get('version') not in (1,2) or v.get('worker')!=709 or type(v.get('seq')) is not int:raise RuntimeError('local field invalid')
    if v['version']==2:
        if not hasattr(whole,'meta'):raise RuntimeError('local metaplastic field needs compatible contact')
        whole.meta=Field(v.get('meta'))
    rows=SP.gyldig(v.get('rask'))
    if len(rows)!=len(v['rask']):raise RuntimeError('invalid connections')
    whole.spor_rask=rows;cell.seq=max(cell.seq,v['seq'])
def localtest():
    # Verified only on copies and synthetic encounters. No live inbox touched.
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/'operative.json';whole=Whole(709,root=None);cell=inquiry.Cell(709)
        for i in range(1500):
            whole.remember(f'desktop:0,0,0,000:move:{i%199}',i%9)
        save_local(whole,cell,p);first=SP.gyldig(whole.spor_rask)
        whole2=Whole(709,root=None);cell2=inquiry.Cell(709);restore_local(whole2,cell2,p)
        assert whole2.spor_rask==first
        for i in range(3000):
            whole2.remember(f'desktop:1,1,0,111:key:{i%1024}',i%9)
        save_local(whole2,cell2,p)
        assert len(whole2.spor_rask)<=SP.N and len(list(Path(tmp).iterdir()))==1
        assert SP.gyldig(json.loads(p.read_text())['rask'])==whole2.spor_rask
        assert SP.slag('desktop:0,0,0,000:move:12:0')=='move'
        print('PASS 4500 synthetic encounters: fixed-size operative matrix, exact restore, one replacement file, no live write')
def main():
    # One local writer for the same worker's handoff, regardless of route.
    import fcntl
    writer_lock=os.open(FIELD.parent/'omen-native-writer.lock',os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW,0o600)
    fcntl.flock(writer_lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    proof=req({'op':'proof'})
    if not all(proof.get(k) is True for k in ('host_home_absent','host_runtime_absent','sudo_blocked','no_caps')):raise RuntimeError('isolation not verified')
    if any(not s.lstrip().startswith('lo:') for s in proof['interfaces']):raise RuntimeError('network not isolated')
    g,w=read_worker()
    if g is None or not w:raise RuntimeError('live body worker unavailable')
    whole=Whole(709);cell=inquiry.Cell(709);whole.restore_cell(cell)
    whole.meta=Field()
    restore_local(whole,cell)
    counters=collections.Counter();running=True;portion=0
    human=HumanContact(D/'human-contact.sock',req,frame,lambda a,b,c:human_return(cell,whole,counters,a,b,c),fast=(SOCK.name=='contact-fast.sock'))
    def stop(*_):
        nonlocal running
        running=False
    signal.signal(signal.SIGTERM,stop);signal.signal(signal.SIGINT,stop)
    print('LIVE LOCAL CONTACT',whole.session,'worker',g,'start-seq',cell.seq,flush=True)
    try:
        while running:
            if (D/'pause').exists():
                human.drop()
                try:req({'op':'act','action':['release']})
                except Offline:pass
                time.sleep(.8);continue
            before=counters['observed']+counters['human_learned_contact']
            was_human=human.peer is not None
            in_human=human.poll()
            if not in_human:
                if was_human:
                    # The just-changed organization, not a history of input,
                    # persists before autonomous contacts continue.
                    save_local(whole,cell);save_status(counters,whole,cell)
                try:once(cell,whole,counters)
                except Offline:
                    counters['unavailable']+=1;time.sleep(.6);continue
            portion+=counters['observed']+counters['human_learned_contact']-before
            if portion>=32:
                # The old shared legacy field is deliberately not written:
                # physical action and local plasticity remain; no new inbox archive.
                save_local(whole,cell);counters['operative_saves']+=1
                save_status(counters,whole,cell);portion=0
                if sum(f.lstat().st_size for f in (D/'home').rglob('*') if not f.is_symlink() and f.is_file())>512*1024*1024:
                    (D/'pause').touch();counters['workspace_limit']+=1
            elif (counters['observed']+counters['human_learned_contact']!=before and (counters['observed']+counters['human_learned_contact'])%8==0) or (in_human and counters['observed']+counters['human_learned_contact']!=before) or in_human!=was_human:save_status(counters,whole,cell)
            if not in_human:time.sleep(.15)
    finally:
        human.close()
        try:req({'op':'act','action':['release']})
        except Offline:pass
        save_local(whole,cell)
        save_status(counters,whole,cell)
        print('STOP',dict(counters),flush=True)
if __name__=='__main__':
    if '--selftest' in sys.argv:selftest()
    elif '--localtest' in sys.argv:localtest()
    else:main()
