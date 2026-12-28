from pathlib import Path
P=Path(__file__).parent
def edit(s,a,b):assert s.count(a)==1,(a,s.count(a));return s.replace(a,b)
s=(P/'original-joint.py').read_text()
s=edit(s,'def forecast(self,t_led,t_mic,heard,H,W,allowed_h=0,allowed_w=0):','def forecast(self,t_led,t_mic,heard,H,W,allowed_h=0,allowed_w=0):\n        self.g108=None')
s=edit(s,"if not trial and not (weights[0,:ah].any() or weights[1,:run_w].any()):return H,W,0,0","partial_possible=known and bool((self.voice_authority.support() & (weights[1]>0)).any())\n        if not trial and not (weights[0,:ah].any() or weights[1,:run_w].any() or partial_possible):return H,W,0,0")
s=edit(s,"hh,ww=self.influence.blend(H,W,self.cached[1],allowed_h,own)","hh,ww=self.influence.blend(H,W,self.cached[1],allowed_h,own)\n        w=self.influence.weights()[1]\n        mask=self.voice_authority.support() & (w>0) & bool(getattr(self,'cached_known',False))\n        residual=w[:,None]*(self.cached[1][:,10:18]-W[:,1:9])\n        partial=[np.round(d,5).tolist() if a and np.isfinite(d).all() and np.any(np.abs(d)>1e-5) else None for d,a in zip(residual,mask)]\n        self.g108=(t,partial)\n        self.count['g108_offered_rows']+=sum(x is not None for x in partial)")
s=edit(s,"    def stereo_score(self):","    def partial(self,t):\n        q=getattr(self,'g108',None)\n        return q[1] if q and q[0]==t else None\n    def stereo_score(self):")
e=(P/'original-eye.py').read_text()
e=edit(e,'fortsett3 = dict(t0=t_mic, rader_h=',"fortsett3 = dict(t0=t_mic, g108_voice=joint.partial(t_mic) if joint is not None and g94_error is None and not vakt else None, rader_h=")
# Practice integration after established compensation; don't change full self prediction.
v=(P/'original-practice.py').read_text()
v=edit(v,"'digitalt_eller_ovelse':0}}","'digitalt_eller_ovelse':0,'g108_partial':0,'g108_partial_rows':0}}")
v=edit(v,"    if req.get('basis') is None:\n        # G73b","    whole_self=False\n    if req.get('basis') is None:\n        # G73b")
v=edit(v,"if _e is not None and len(_e)==len(h):h=_e;req['_ro_target']=_e","if _e is not None and len(_e)==len(h):h=_e;req['_ro_target']=_e;whole_self=True")
v=edit(v,"    h=h2\n    k=s['knots'];g=s['art']['graph']","    h=h2\n    if req.get('basis') is None and not whole_self:\n        try:\n            from g108_partial import apply_partial\n            import greg_felt_skygge as _fs\n            candidate,n=apply_partial(_fs._g75_les(),req.get('stamp'),h)\n            if candidate is not None:\n                h=candidate;req['_ro_target']=h;req['_g108_partial_rows']=n\n                _RO['n']['g108_partial']+=1;_RO['n']['g108_partial_rows']+=n;_ro_status()\n        except Exception:pass\n    k=s['knots'];g=s['art']['graph']")
v=edit(v,"if requests[i].get('_ro_target') is heard:out[i]['target']=[list(r) for r in heard]","if requests[i].get('_ro_target') is heard:out[i]['target']=[list(r) for r in heard]\n        if requests[i].get('_g108_partial_rows'):out[i]['g108_partial_rows']=requests[i]['_g108_partial_rows']")
for name,src in [('candidate-joint.py',s),('candidate-eye.py',e),('candidate-practice.py',v)]:compile(src,name,'exec');(P/name).write_text(src)
print('built G108')
