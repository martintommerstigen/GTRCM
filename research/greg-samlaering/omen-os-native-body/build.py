from pathlib import Path
import shutil
H=Path.home()
base=H/'claude/hel-greg'
src=base/'omen-os-v0/src/native_worker.py'
organ=base/'ytre/oeyeblikk/g95_organ.py'
lab=base/'omen-os-v0/build/native-body-20261230'
lab.mkdir(parents=True,exist_ok=True)
for p in (src,organ):
    dst=lab/(p.name+'.original')
    if not dst.exists():shutil.copy2(p,dst)
def rep(s,a,b):
    assert s.count(a)==1,(a,s.count(a))
    return s.replace(a,b)
s=src.read_text()
s=rep(s,'        self.dirty=False\n    def learn','        self.dirty=False\n        self.witness=None\n    def emit(self,r):\n        if self.witness is not None:\n            try:self.witness(r)\n            except OSError:self.count["witness_unavailable"]+=1\n    def learn')
s=rep(s,'                self.count["other_local_witness"]+=1','                self.count["other_local_witness"]+=1\n                self.emit(r)')
s=rep(s,'            self.count["own_accepted" if y==1 else "own_refused"]+=1','            self.count["own_accepted" if y==1 else "own_refused"]+=1\n            self.emit(r)')
s=rep(s,'    b=restore(whole,cell,FIELD)','    b=restore(whole,cell,FIELD)\n    out=Path(os.environ.get("XDG_RUNTIME_DIR",f"/run/user/{os.getuid()}"))/"greg-visual"/"native-body.json"\n    def witness(r):\n        # Timestamp is reception by the existing worker, not implied instant of motor act.\n        atomic(out,{"v":1,"at_ns":time.time_ns(),"receipt":r})\n    b.witness=witness')
(lab/'native_worker.py').write_text(s)
s=organ.read_text()
s=rep(s,"'host_visual_2':(64,1.5)}","'host_visual_2':(64,1.5), 'native_body':(11,1.5)}")
insert='''def native_body_features(d):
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
    if ok and (amount!=unit or err is not None):return None,None,None
    if not ok and (amount!=0 or err not in ('EEXIST','ENOENT','EAGAIN','EWOULDBLOCK')):return None,None,None
    # Preserve origin provenance, operation, sensation before/after, and kernel consequence.
    return d['at_ns'],[epoch,seq],[float(route=='worker_route'),*[float(act==x) for x in actions],*pre,*post,float(ok),amount/unit]

'''
s=rep(s,'class Hub:\n',insert+'class Hub:\n')
s=rep(s,"        stamp,vals=stereo_features(self.read('greg-visual/to-orer.json'))","""        stamp,cursor,vals=native_body_features(self.read('greg-visual/native-body.json'))
        if stamp is not None and stamp>self.boot_ns:
            prev=self.last.get('_native_body_cursor')
            if prev!=cursor and (not prev or prev[0]!=cursor[0] or prev[1]<cursor[1]):
                if prev and prev[0]==cursor[0] and cursor[1]>prev[1]+1:
                    self.count['native_body_unseen_gap']+=cursor[1]-prev[1]-1
                self.last['_native_body_cursor']=cursor
                self.put('native_body',stamp,vals,time.time_ns())
        stamp,vals=stereo_features(self.read('greg-visual/to-orer.json'))""")
s=rep(s,"        prior5=LAYOUT[:-2];prior6=LAYOUT[:-1]","        gnative=s.get('schema')==7\n        prior7=LAYOUT[:-1];prior5=prior7[:-2];prior6=prior7[:-1]")
s=rep(s,"else prior6 if gvisual1 else prior5","else prior6 if gvisual1 else prior7 if gnative else prior5")
s=rep(s,"not in (1,2,3,4,5,6,7)","not in (1,2,3,4,5,6,7,8)")
s=rep(s,"g101 or gvisual1) and","g101 or gvisual1 or gnative) and")
s=rep(s,"s.get('schema')==7 and","s.get('schema')==8 and")
s=rep(s,"elif g95 or g97 or g98 or g101 or gvisual1:","elif g95 or g97 or g98 or g101 or gvisual1 or gnative:")
s=rep(s,"in (4,5,6,7) else","in (4,5,6,7,8) else")
s=rep(s,"        if gvisual1:self.count['migration_host_visual_2']+=1","        if gvisual1:self.count['migration_host_visual_2']+=1\n        if gnative:self.count['migration_native_body']+=1")
s=rep(s,"            self.count['host_visual_2_context_frames']+=int(np.isfinite(pv[SL['host_visual_2']]).any())","            self.count['host_visual_2_context_frames']+=int(np.isfinite(pv[SL['host_visual_2']]).any())\n            self.count['native_body_trained_targets']+=int(targets[SL['native_body']].sum())\n            self.count['native_body_context_frames']+=int(np.isfinite(pv[SL['native_body']]).any())")
assert s.count('dict(schema=7,')==2
s=s.replace('dict(schema=7,','dict(schema=8,')
(lab/'g95_organ.py').write_text(s)
print('candidate',lab)
