from pathlib import Path
p=Path.home()/'claude/hel-greg/omen-os-v0/build/native-body-20261230/g95_organ.py'
s=p.read_text()
a="        self.voice_authority=VoiceAuthority(s.get('g106_voice'))"
b=a+"""
        # Prospective one-step same-weights comparison, before the update.
        # Only aggregate error and n; no additional acoustic archive.
        self.native_compare=Counter(s.get('native_compare',{}))"""
assert s.count(a)==1;s=s.replace(a,b)
a="            x=features(pv,pa);c=features(pv[:29],pa[:29])"
b=a+"""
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
                        self.native_compare[key+'_masked_abs']+=float(np.abs(v[sl][selected]-masked[selected]).sum())"""
assert s.count(a)==1;s=s.replace(a,b)
a="known=[k for k,sl in SL.items()"
b="native_compare=dict(self.native_compare),known=[k for k,sl in SL.items()"
assert s.count(a)==1;s=s.replace(a,b)
a="g106_voice=self.voice_authority.state())"
b="g106_voice=self.voice_authority.state(),native_compare=dict(self.native_compare))"
assert s.count(a)==1;s=s.replace(a,b)
p.write_text(s)
