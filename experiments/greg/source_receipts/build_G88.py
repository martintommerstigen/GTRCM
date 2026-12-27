from pathlib import Path
import sys
base=Path('G89-original.py').read_text()
def rep(s,a,b):
    assert s.count(a)==1,(a[:100],s.count(a))
    return s.replace(a,b,1)
cp=Path('greg_checkpoint_g89.py').read_text()
cp=rep(cp,'def save(self,s,c,failpoint=None):','def save(self,s,c,failpoint=None,previous_config=None):')
cp=rep(cp,'_,old=self.entry_manifest(history[0],c)','_,old=self.entry_manifest(history[0],c if previous_config is None else previous_config)')
Path('greg_checkpoint_g88.py').write_text(cp)
common=rep(base,'import greg_checkpoint_g89 as G89','import greg_checkpoint_g88 as G89\nfrom output_mask import G87_BODY_LAYOUT as BODY_LAYOUT\nfrom body_sources import BodySources')
common=rep(common,'s.navn = navn; s.dout = dout; s.c = dout + 1','s.navn = navn; s.dout = dout; s.c = BODY_LAYOUT.columns\n        if dout!=BODY_LAYOUT.outputs: raise ValueError("G88 only supports oy5")')
start=common.index('    def steg(s, x, y):')
end=common.index('    def lagre(s):',start)
common=common[:start]+'''    def _raw(s,x):
        if not np.isfinite(x).all(): raise ValueError("unknown input, no fabricated coordinate")
        w = np.packbits(((s.R @ ((x - s.mu) / np.sqrt(s.var + 1e-6))) > 0).astype(np.uint8), bitorder='little').view(np.uint32)
        for j in range(8): s.kode[j] = int(w[j])
        if s.lib.felt_query(s.kode, K, s.out) < 0: raise RuntimeError('felt_query')
        return np.frombuffer(s.out,dtype=np.float32).copy()

    def _decoded(s,o,x):
        y,known=BODY_LAYOUT.decode(o)
        if not known[35-1] or not known[:18].all() or not known[31:].all():return None
        # An unavailable body prediction is not a measurement: carry earlier
        # context for the legacy recursive projection, never count it as a target.
        s.body_prediction_known=known[18:31].copy()
        y[18:31]=np.where(known[18:31],y[18:31],x[18:31])
        return y.astype(float)

    def steg(s, x, y, fresh=None):
        if s.nnorm < 15000:
            s.nnorm += 1; a = 1. / min(s.nnorm, 2000); s.mu += a * (x - s.mu); s.var += a * ((x - s.mu) ** 2 - s.var)
        o=s._raw(x);s.sist=s._decoded(o,x)
        # G88-compatible emergency fallback: preserve all body coordinates exactly.
        if fresh is None:
            fresh=np.ones(s.dout,dtype=bool);fresh[18:31]=False
        t=BODY_LAYOUT.make_target(o,y,fresh)
        ix=np.r_[0:18,31]
        e=float(np.abs(s.sist[ix]-y[ix]).mean()) if s.sist is not None else None
        for j in range(s.c):s.maal[j]=float(t[j])
        if s.lib.felt_learn(s.maal,C.c_float(ETA))<0:raise RuntimeError('felt_learn')
        s.n+=1
        return e,float(o[35])

    def spaa(s,x):
        if not np.isfinite(x).all():return None
        return s._decoded(s._raw(x),x)

'''+common[end:]
common=rep(common,"layout=[29,2],kernel_sha=G89.digest(HER/'greg_felt_oy5.so'))","layout=[29,2],kernel_sha=G89.digest(HER/'greg_felt_oy5.so'),body_layout='independent_denoms_v1')")
a=common.index('    snap,entry=store.load(cfg)')
b=common.index('    G89.apply(F3,S,snap)',a)
common=common[:a]+'''    p=store.pointer()
    if p is None:raise ValueError("G88 requires a verified G89 generation")
    newest=p['history'][0]
    oldcfg=dict(cfg);oldcfg.pop('body_layout');oldcfg['C']=36
    mf=G89.loadjson(store.root/newest['id']/'manifest.json')
    migrated=False
    if mf['config']==oldcfg:
        snap,entry=store.load(oldcfg)
        snap['weights']=BODY_LAYOUT.migrate_legacy(snap['weights'].reshape(M,36)).reshape(-1)
        entry=store.save(snap,cfg,previous_config=oldcfg)
        migrated=True
    elif mf['config']==cfg:
        snap,entry=store.load(cfg);store.export_mirror(entry,cfg,verify=False)
    else:raise ValueError("unrecognized configuration; refusing migration")
    legacy_import=False
'''+common[b:]
common=rep(common,"    def snapshot(L):","    # Historical body forecast windows remain stored, but are not current receipt-based evidence.\n    gyldig_b=0\n    def snapshot(L):")
common=rep(common,"        rt={k:L[k] for k in keys};rt['version']=1","        rt={k:L[k] for k in keys};rt['version']=1\n        if 'body_sources' in restored:rt['body_sources']=restored['body_sources']")
common=rep(common,"event('start',spor_n=S.n,borte_s=None,felt_n=[F3.n],g89=True,legacy_import=legacy_import,generation=entry['id'],resume_gap='unknown',prior_cursor=restored.get('cursor'))","event('start',spor_n=S.n,borte_s=None,felt_n=[F3.n],g89=True,g88=G88_MODE,migrated=migrated,legacy_import=legacy_import,generation=entry['id'],resume_gap='unknown',prior_cursor=restored.get('cursor'))")
common=rep(common,"                        nmid_b += 1; bmid = bnaa.copy() if bmid is None else bmid + max(.001, 1. / nmid_b) * (bnaa - bmid)\n                        if e3_ is not None and wmid is not None and mid is not None and bmid is not None: e3.append(e3_); e3m.append(float(np.abs(np.concatenate([mid, wmid, bmid, [smid]]) - np.concatenate([h, w, bnaa, [s_]])).mean()))","                        if e3_ is not None and wmid is not None and mid is not None: e3.append(e3_); e3m.append(float(np.abs(np.concatenate([mid, wmid, [smid]]) - np.concatenate([h, w, [s_]])).mean()))")
common=rep(common,"                    if bmid is not None:   # G76: kroppen framover mot snittet av kroppen\n                        Ba = np.array([nylig_j[i][3] for i in ix]); rb3.append(np.stack([np.abs(B3_ - Ba).mean(axis=1), np.abs(bmid - Ba).mean(axis=1)]))\n","")
common=rep(common,"                if len(rb3) >= 30:   # G76\n                    Rb = np.median(np.array(rb3), axis=0); okb = Rb[0] < Rb[1]; gyldig_b = int(NF if okb.all() else okb.argmin())\n","")
common=rep(common,"                     **({'fortsett3_rad_bf': [round(float(v), 4) for v in np.median(np.array(rb3), axis=0)[0][:10]],\n                         'fortsett3_rad_bm': [round(float(v), 4) for v in np.median(np.array(rb3), axis=0)[1][:10]]} if len(rb3) >= 30 else {}),","                     e3_scope='acoustic_start',g88_mode=G88_MODE,")
common=rep(common,'kropp_naa=[round(float(v), 3) for v in bnaa]','kropp_naa=[round(float(v), 3) if np.isfinite(v) else None for v in bnaa]')
fallback=rep(common,"import greg_checkpoint_g88 as G89","G88_MODE='fallback_frozen_body'\nimport greg_checkpoint_g88 as G89")
# Fallback does not import the new receipt component; only original main + schema adapter.
fallback=rep(fallback,'from body_sources import BodySources\n','')
Path('greg_oeyeblikk_fallback.py').write_text(fallback)
s=rep(common,"import greg_checkpoint_g88 as G89","G88_MODE='receipt_body'\nimport greg_checkpoint_g88 as G89")
s=rep(s,"    bnaa = kroppen(None); bprev = bnaa.copy(); bmid = None; nmid_b = 0; rb3 = collections.deque(maxlen=300); gyldig_b = 0   # G76","    bs=BodySources(restored.get('body_sources'));bnaa=np.full(NB,np.nan);bprev=bnaa.copy();bmid=None;nmid_b=0;rb3=collections.deque(maxlen=300);gyldig_b=0")
s=rep(s,"        if 'body_sources' in restored:rt['body_sources']=restored['body_sources']","        rt['body_sources']=bs.state()")
s=rep(s,"            ut.les(); y, rt = H.ring(); bnaa = kroppen(bnaa)   # G76","            ut.les(); y, rt = H.ring(); bs.poll((KROPP,ATEL,INK))")
s=rep(s,"            bnaa = bnaa.copy(); bnaa[11:13] = armen_i(ast, (int(fs[k]) + 1) * B * NS // H.RATE); tell['arm'] = tell.get('arm', 0) + int(bnaa[11] > 0)   # G87: armen i dette øyeblikket","""            tf=(int(fs[k])+1)*B*NS//H.RATE
            body,bfresh,receipts=bs.frame(tf)
            bnaa=np.r_[body,armen_i(ast,tf)]
            mask=np.ones(F3.dout,bool);mask[18:29]=bfresh
            for src,(nr,eligible,sync,bad) in receipts.items():
                for key,value in (('receipt',nr),('eligible',eligible),('sync',sync),('bad',bad)):
                    name='body_'+src+'_'+key;tell[name]=tell.get(name,0)+value
            if not np.isfinite(bprev).all() or not np.isfinite(bnaa).all():tell['body_context_unknown']=tell.get('body_context_unknown',0)+1
            tell['arm']=tell.get('arm',0)+int(bnaa[11]>0)""")
s=rep(s,"                    if wprev is not None:   # G75: det han hører og det han gjør, sammen, fra øyeblikket før","                    if wprev is not None and np.isfinite(bprev).all() and np.isfinite(bnaa).all():   # no invented unknown coordinates")
s=rep(s,"                        e3_, c3_ = F3.steg(x3, np.concatenate([h, w, bnaa, [s_, o_, ef_, em_]]))","""                        e3_, c3_ = F3.steg(x3,np.concatenate([h,w,bnaa,[s_,o_,ef_,em_]]),mask)
                        for src,(_,eligible,_,_) in receipts.items():
                            name='body_'+src+'_learned';tell[name]=tell.get(name,0)+eligible""")
s=rep(s,"                if wprev is not None and t_led is not None and wmid is not None and 0 <= nylig2[-1][0] - t_led <= 1_500_000_000:","                if wprev is not None and np.isfinite(bprev).all() and t_led is not None and wmid is not None and 0 <= nylig2[-1][0] - t_led <= 1_500_000_000:")
s=rep(s,"                            bp = bnaa.copy(); bp[11:13] = armen_i(ast, t_)   # det han er nå, er det han er (G87: armen slik den var i det øyeblikket)","                            bp=np.r_[bs.context_at(t_,bp[:11]),armen_i(ast,t_)]")
Path('greg_oeyeblikk_g88.py').write_text(s)
for p in ('greg_oeyeblikk_g88.py','greg_oeyeblikk_fallback.py','greg_checkpoint_g88.py'):
 compile(Path(p).read_text(),p,'exec')
print("G88 and fallback built, syntax verified")
