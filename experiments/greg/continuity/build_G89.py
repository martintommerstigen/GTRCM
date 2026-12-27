"""Build G89 from exactly audited G87, without live writes."""
from pathlib import Path
import hashlib
p=Path("G87.py");s=p.read_text()
assert hashlib.sha256(p.read_bytes()).hexdigest()=="642eb5c2d72bb624bb8f7a895077f25871b33470d004a155936c080ca67490c1"
def replace(old,new):
 global s
 if s.count(old)!=1:raise RuntimeError("patch anchor: "+old[:80])
 s=s.replace(old,new,1)
replace("import numpy as np\n","import numpy as np\nimport greg_checkpoint_g89 as G89\nfrom concurrent.futures import ThreadPoolExecutor\n")
replace("    S = Spor(); borte = S.les_inn()\n","    S = Spor(); borte = None   # G89: fravær av sansekontakt er ukjent, ikke målt stillhet\n")
replace("F3 = Felt('oy5', 18 + NB + 2 + RASK * 18, 26122080, dout=22 + NB, ny_inn=(29, 2), ny_ut=(29, 2)); F3.les_inn()   # G82: utvidet, ikke byttet. G80: ett felt for det han hører, gjør, er og faktisk gjør (oy4 står)","""F3 = Felt('oy5', 18 + NB + 2 + RASK * 18, 26122080, dout=22 + NB, ny_inn=(29, 2), ny_ut=(29, 2))
    F3._g89_M=M
    cfg=dict(M=M,C=F3.c,dinn=F3.R.shape[1],seed=26122080,K=K,eta=ETA,NB=NB,rask=RASK,tau=TAU.tolist(),dt=DT,
             layout=[29,2],kernel_sha=G89.digest(HER/'greg_felt_oy5.so'))
    store=G89.Store(STATE)
    snap,entry=store.load(cfg)
    legacy_import=snap is None
    if legacy_import:
        # The old process must have completed its legacy final save. Never start a new field accidentally.
        snap=G89.legacy(STATE,cfg,F3.R,LOGG)
        entry=store.save(snap,cfg)
    else:
        store.export_mirror(entry,cfg,verify=False)
    G89.apply(F3,S,snap)
    restored=snap['runtime'];ra=snap['arrays']
    del snap
    writer=ThreadPoolExecutor(max_workers=1,thread_name_prefix='g89-writer');pending=None""")
replace("    start = time.monotonic(); minutt = start + 60; lagring = start + 600\n","""    # G89: preserve persistent statistical context, but do not bridge an unobserved gap
    # with old acoustic samples, outstanding predictions, or fabricated arm contacts.
    if not legacy_import and restored.get('version')==1:
        startmid=float(restored['startmid']); n_tilb=int(restored['n_tilb'])
        nmid=list(map(int,restored['nmid'])); nmid_b=int(restored['nmid_b']); smid=float(restored['smid'])
        gyldig=int(restored['gyldig']); gyldig_w=int(restored['gyldig_w']); gyldig_h3=int(restored['gyldig_h3'])
        gyldig_b=int(restored['gyldig_b']); gyldig_s=int(restored['gyldig_s'])
        mid=ra.get('mid'); wmid=ra.get('wmid'); wmid_s=ra.get('wmid_s'); bmid=ra.get('bmid')
        for target,key in ((rf,'rf'),(rf3,'rf3'),(rb3,'rb3'),(rs1,'rs1'),(rs3,'rs3'),(haler,'haler')):
            target.extend(ra.get(key,[]))
    def snapshot(L):
        keys=('startmid','n_tilb','nmid','nmid_b','smid','gyldig','gyldig_w','gyldig_h3','gyldig_b','gyldig_s')
        rt={k:L[k] for k in keys};rt['version']=1
        rt['cursor']={'audio_frame':L['siste'],'mic_frame':L['siste2'],'learned_until_ns':L['t_led'],
                      'arm_inode':L['ast'][0] if L['ast'] else None,'arm_offset':L['ast'][1] if L['ast'] else None,
                      'hand_mtime':L['hand'][0], 'ut_last':L['ut'].siste,'ut_mtime':L['ut'].mtime}
        arr={k:np.asarray(L[k],dtype=np.float64).copy() for k in ('mid','wmid','wmid_s','bmid','rf','rf3','rb3','rs1','rs3','haler')
             if L[k] is not None}
        return G89.grab(F3,S,rt,arr)
    def event(hendelse,**kw):
        with LOGG.open('a') as u:
            u.write(json.dumps(dict(t=time.strftime('%H:%M:%S'),hendelse=hendelse,**kw))+'\\n')
            u.flush();os.fsync(u.fileno())
    start = time.monotonic(); minutt = start + 60; lagring = start + 600
""")
replace("    with LOGG.open('a') as u: u.write(json.dumps(dict(t=time.strftime('%H:%M:%S'), hendelse='start', spor_n=S.n, borte_s=round(borte, 1) if borte else None, felt_n=[F3.n])) + '\\n')","    event('start',spor_n=S.n,borte_s=None,felt_n=[F3.n],g89=True,legacy_import=legacy_import,generation=entry['id'],resume_gap='unknown',prior_cursor=restored.get('cursor'))")
replace("        time.sleep(.1)\n        try:\n            ut.les();", """        time.sleep(.1)
        if pending is not None and pending.done():
            try:
                e=pending.result();event('g89_checkpoint',generation=e['id'])
            except Exception as exc:event('g89_checkpoint_error',error=repr(exc))
            pending=None
        try:
            ut.les();""")
replace("""        if now >= lagring:
            lagring = now + 600
            for x in (F3, S):
                try: x.lagre()
                except Exception: pass
    for x in (F3, S):
        try: x.lagre()
        except Exception: pass
    with LOGG.open('a') as u: u.write(json.dumps(dict(t=time.strftime('%H:%M:%S'), hendelse='stopp', spor_n=S.n, felt_n=[F3.n])) + '\\n')""","""        if now >= lagring:
            lagring = now + 600
            if pending is None:
                try: pending=writer.submit(store.save,snapshot(locals()),cfg)
                except Exception as exc:event('g89_checkpoint_error',error=repr(exc))
            else:event('g89_checkpoint_busy')
    # Orderly shutdown is the only promise of an exact final generation.
    # A marker prevents a silent rewind if the final transaction fails.
    store.mark_stop(F3.n,S.n)
    if pending is not None:
        try:pending.result()
        except Exception as exc:event('g89_checkpoint_error',error=repr(exc))
    writer.shutdown(wait=True)
    try:
        entry=store.save(snapshot(locals()),cfg)
        store.clear_stop()
        event('stopp',spor_n=S.n,felt_n=[F3.n],g89=True,generation=entry['id'])
    except Exception as exc:
        event('g89_stop_error',spor_n=S.n,felt_n=[F3.n],error=repr(exc))
        raise""")
Path("greg_oeyeblikk.py").write_text(s)
