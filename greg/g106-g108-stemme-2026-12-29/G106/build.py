"""Exact small transformations; abort if original source moved."""
from pathlib import Path
p=Path(__file__).parent
def edit(s,a,b):
    assert s.count(a)==1,(a,s.count(a));return s.replace(a,b)
e=(p/'original-eye.py').read_text()
e=edit(e,'from g95_organ import Joint','from g95_organ import Joint\nfrom g106_voice import Receipts')
e=edit(e,'ut = H.Utring(); siste = None;', 'ut = H.Utring(); vr = Receipts(H.UT); siste = None;')
e=edit(e,'ut.les(); y, rt = H.ring(); bs.poll((KROPP,ATEL,INK))','ut.les(); y, rt = H.ring(); bs.poll((KROPP,ATEL,INK))\n            vr.poll()')
e=edit(e,'wr = trekk(W)\n            vakt', 'wr = trekk(W)\n            # G106: isolated verified digital targets for Joint only; F3/S untouched.\n            vrows=[vr.window(int(a),B) for a in a0]\n            vw=trekk(np.stack([x if x is not None else np.zeros(B) for x,_ in vrows]))\n            vakt')
e=edit(e,'wk=ut.siste is not None and a0[k]+B<=ut.siste+1 and bool(ut.har[np.arange(a0[k],a0[k]+B)%ut.N].all())\n                        joint.observe(tf,h,w,wk,body,bfresh)','wk=vrows[k][0] is not None\n                        joint.observe(tf,h,vw[k],wk,body,bfresh,voice_verified=vrows[k][1])')
# eye publication already reads jw as a newly usable prefix; do not change consumer protocol.
e=edit(e,"r['g94']=dict(error=g94_error,**(joint.status() if joint is not None else {}))","r['g94']=dict(error=g94_error,g106_receipts=dict(vr.count),**(joint.status() if joint is not None else {}))")
j=(p/'original-joint.py').read_text()
j=edit(j,'from g101_surface import batch as surface_batch, N as SURFACE_N','from g101_surface import batch as surface_batch, N as SURFACE_N\nfrom g106_voice import VoiceAuthority')
j=edit(j,'self.influence=LocalInfluence(s.get(\'local_influence\'),self.evals)','self.influence=LocalInfluence(s.get(\'local_influence\'),self.evals)\n        self.voice_authority=VoiceAuthority(s.get(\'g106_voice\'))')
j=edit(j,'def observe(self,t,h,w,w_known,body,bfresh):','def observe(self,t,h,w,w_known,body,bfresh,voice_verified=False):')
j=edit(j,"q['mix_e'][j,i]=np.mean(np.abs(q['mix_p'][i,sl]-v[sl]))","q['mix_e'][j,i]=np.mean(np.abs(q['mix_p'][i,sl]-v[sl]))\n                        if j==1 and voice_verified:q['g106_vocal'][i]=True")
j=edit(j,"self.influence.observe(q['e'],q.get('mix_e'))","self.influence.observe(q['e'],q.get('mix_e'))\n                if 'mix_e' in q:self.voice_authority.observe(q['e'],q['mix_e'],q['g106_vocal'])")
j=edit(j,"self.count['voice_known']+=int(w_known)","self.count['voice_known']+=int(w_known)\n            self.count['g106_known']+=int(w_known)\n            self.count['g106_vocal']+=int(voice_verified and w_known)")
j=edit(j,"if not trial and not (weights[0,:ah].any() or weights[1,:aw].any()):return H,W,0,0","known=bool(np.isfinite(self.prev[1][9:18]).all())\n        run_w=self.voice_authority.prefix(aw,weights[1],known)\n        if not trial and not (weights[0,:ah].any() or weights[1,:run_w].any()):return H,W,0,0")
j=edit(j,"mix_p=np.c_[mh,mw],mix_e=np.full((2,40),np.nan))","mix_p=np.c_[mh,mw],mix_e=np.full((2,40),np.nan),g106_vocal=np.zeros(40,bool))")
j=edit(j,'self.cached=(t_mic,pred[0])','self.cached=(t_mic,pred[0]);self.cached_known=known')
j=edit(j,"hh,ww=self.influence.blend(H,W,self.cached[1],allowed_h,allowed_w)","own=self.voice_authority.prefix(allowed_w,self.influence.weights()[1],getattr(self,'cached_known',False))\n        hh,ww=self.influence.blend(H,W,self.cached[1],allowed_h,own)")
j=edit(j,'# No extension of either existing consumer\'s validity range.\n        return hh,ww,0,0','# Existing hearing range unchanged; own voice extension from its own actual mixed evidence.\n        return hh,ww,0,own if own>allowed_w else 0')
j=edit(j,"trials=len(self.evals),gate=list(self.last_gate),local_influence=self.influence.status(),","trials=len(self.evals),gate=list(self.last_gate),local_influence=self.influence.status(),g106_voice=self.voice_authority.status(),")
j=edit(j,"stereo_evals=list(self.stereo_evals),hub=self.hub.state(),local_influence=self.influence.state())","stereo_evals=list(self.stereo_evals),hub=self.hub.state(),local_influence=self.influence.state(),g106_voice=self.voice_authority.state())")
for n,s in [('candidate-eye.py',e),('candidate-joint.py',j)]:compile(s,n,'exec');(p/n).write_text(s)
print('built')
