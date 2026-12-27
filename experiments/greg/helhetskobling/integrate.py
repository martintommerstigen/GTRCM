from pathlib import Path
p=Path('G88-original.py');s=p.read_text()
def change(a,b):
 global s
 assert s.count(a)==1,repr(a)
 s=s.replace(a,b)
change('from body_sources import BodySources','from body_sources import BodySources\nfrom g94_organ import Joint\nG94_ENABLED=True')
change('    wprev = None; t_led = None;', '''    joint=None;g94_error=None
    if G94_ENABLED and os.environ.get('GREG_G94_ENABLED','1')=='1':
        try:
            joint=Joint(Path(os.environ.get('GREG_G94_ROOT',str(H.RUN))),ARM,
                        os.environ.get('GREG_G94_SEED',str(Path.home()/'Dokumenter/Greg-forskning/A-20261227-ny-organisering/A67_state.local.json')),
                        restored.get('g94'))
        except Exception as e:g94_error=type(e).__name__+': '+str(e)
    wprev = None; t_led = None;''')
change("        rt['body_sources']=bs.state()","        rt['body_sources']=bs.state()\n        if joint is not None:rt['g94']=joint.state()\n        elif restored.get('g94') is not None:rt['g94']=restored['g94']")
change('            ut.les(); y, rt = H.ring(); bs.poll((KROPP,ATEL,INK))', '''            ut.les(); y, rt = H.ring(); bs.poll((KROPP,ATEL,INK))
            if joint is not None and g94_error is None:
                try:joint.poll()
                except Exception as e:g94_error=type(e).__name__+': '+str(e)''')
change('            mask=np.ones(F3.dout,bool);mask[18:29]=bfresh', '''            mask=np.ones(F3.dout,bool);mask[18:29]=bfresh
            if joint is not None and g94_error is None and not vakt:
                try:
                    wk=ut.siste is not None and a0[k]+B<=ut.siste+1 and bool(ut.har[np.arange(a0[k],a0[k]+B)%ut.N].all())
                    joint.observe(tf,h,w,wk,body,bfresh)
                except Exception as e:g94_error=type(e).__name__+': '+str(e)''')
change('                        fortsett = dict(t0=t_mic, rader=[[round(float(v), 4) for v in r] for r in H3], gyldig=gyldig_lok, gyldig_maalt=gyldig)', '''                        pubH,pubW,jh,jw=H3,W3,0,0
                        if joint is not None and g94_error is None and not vakt:
                            try:pubH,pubW,jh,jw=joint.forecast(t_led,t_mic,nylig2,H3,W3)
                            except Exception as e:g94_error=type(e).__name__+': '+str(e)
                        fortsett = dict(t0=t_mic, rader=[[round(float(v), 4) for v in r] for r in pubH], gyldig=max(gyldig_lok,jh), gyldig_maalt=gyldig)''')
change('rader_h=[[round(float(v), 4) for v in r] for r in H3], rader_w=[[round(float(v), 4) for v in r] for r in W3]', 'rader_h=[[round(float(v), 4) for v in r] for r in pubH], rader_w=[[round(float(v), 4) for v in r] for r in pubW]')
change('gyldig_h=gyldig_h3, gyldig_w=gyldig_w, gyldig_s=0,', 'gyldig_h=max(gyldig_h3,jh), gyldig_w=max(gyldig_w,jw), gyldig_s=0,')
change('hale_ms=round(float(np.median(haler))) if len(haler) >= 10 else None)));','hale_ms=round(float(np.median(haler))) if len(haler) >= 10 else None,\n                                             g94=dict(error=g94_error,**(joint.status() if joint is not None else {})))));')
change("            fe = {'f': [], 'p': [], 'm': []}\n            if r['e_snitt']", "            r['g94']=dict(error=g94_error,**(joint.status() if joint is not None else {}))\n            fe = {'f': [], 'p': [], 'm': []}\n            if r['e_snitt']")
Path('greg_oeyeblikk_g94.py').write_text(s)
Path('greg_oeyeblikk_g94-off.py').write_text(s.replace('G94_ENABLED=True','G94_ENABLED=False',1))
