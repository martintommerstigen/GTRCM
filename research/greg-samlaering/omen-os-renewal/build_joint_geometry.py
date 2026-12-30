from pathlib import Path
import shutil
L=Path(__file__).resolve().parent
O=Path.home()/"claude/hel-greg/ytre/oeyeblikk"
src=O/"g95_organ.py"
s=src.read_text()
(L/"g95_organ.schema8.original.py").write_text(s)
def replace(a,b):
 global s
 if s.count(a)!=1:raise ValueError((a,s.count(a)))
 s=s.replace(a,b)
replace("'native_body':(11,1.5)}","'native_body':(11,1.5), 'native_geometry':(4,1.5)}")
replace("def native_body_features(d):","""def native_geometry(r,pre,post,act,ok,amount):
    # All four values are actual constraints or occupancies from the same
    # physical receipt. A bounded monotone representation, not a motor rule.
    g,h=r.get('geometry_before'),r.get('geometry_after')
    if g is None and h is None:return None
    def parse(x,p):
        if not isinstance(x,dict) or set(x)!={'pipe_bytes','pipe_capacity','pipe_atomic'}:raise ValueError('geometry')
        n,c,a=(x[k] for k in ('pipe_bytes','pipe_capacity','pipe_atomic'))
        if any(type(v) is not int for v in (n,c,a)) or not 0<=n<=c<=99999999 or not 0<a<=c:raise ValueError('geometry bounds')
        if abs(p[1]-n/c)>1e-8:raise ValueError('geometry differs from ratio')
        return n,c,a
    n,c,a=parse(g,pre);m,cc,aa=parse(h,post)
    if (c,a)!=(cc,aa):raise ValueError('geometry changed')
    if not ok:
        if m!=n or pre[0]!=post[0]:raise ValueError('refused changed body')
    elif act in ('write','drain'):
        if m-n!=(amount if act=='write' else -amount) or pre[0]!=post[0]:raise ValueError('physical amount')
    elif m!=n or (pre[0],post[0])!=((0.,1.) if act=='create' else (1.,0.)):raise ValueError('file change')
    return [math.log1p(x)/math.log1p(99999999) for x in (n,m,c,a)]

def native_body_features(d):""")
replace("    if ok and (amount!=unit or err is not None):return None,None,None",
"""    has_geo='geometry_before' in r or 'geometry_after' in r
    if ok and (err is not None or (not 1<=amount<=unit if has_geo else amount!=unit)):return None,None,None
    if has_geo:
        try:
            if native_geometry(r,pre,post,act,ok,amount) is None:return None,None,None
        except (ValueError,TypeError,KeyError,ZeroDivisionError):return None,None,None""")
replace("class Hub:",
"""def native_geometry_features(d):
    stamp,cursor,body=native_body_features(d)
    if stamp is None:return None
    r=d['receipt']
    if 'geometry_before' not in r and 'geometry_after' not in r:return None
    return native_geometry(r,(body[5],body[6]),(body[7],body[8]),r['action'],r['effect']['accepted'],r['effect']['amount'])

class Hub:""")
replace("        stamp,cursor,vals=native_body_features(self.read('greg-visual/native-body.json'))","        native=self.read('greg-visual/native-body.json')\n        stamp,cursor,vals=native_body_features(native)")
replace("                self.put('native_body',stamp,vals,time.time_ns())",
"""                now=time.time_ns()
                self.put('native_body',stamp,vals,now)
                geometry=native_geometry_features(native)
                if geometry is not None:self.put('native_geometry',stamp,geometry,now)
                else:
                    self.held.pop('native_geometry',None)
                    self.pending['native_geometry'].clear()""")
replace("        gnative=s.get('schema')==7\n        prior7=LAYOUT[:-1];prior5=prior7[:-2];prior6=prior7[:-1]",
"""        gnative=s.get('schema')==7; ggeometry=s.get('schema')==8
        prior8=LAYOUT[:-1];prior7=prior8[:-1];prior5=prior7[:-2];prior6=prior7[:-1]""")
replace("else prior7 if gnative else prior5","else prior7 if gnative else prior8 if ggeometry else prior5")
replace("not in (1,2,3,4,5,6,7,8)","not in (1,2,3,4,5,6,7,8,9)")
replace("(g95 or g97 or g98 or g101 or gvisual1 or gnative)","(g95 or g97 or g98 or g101 or gvisual1 or gnative or ggeometry)")
replace("if s.get('schema')==8 and","if s.get('schema')==9 and")
replace("elif g95 or g97 or g98 or g101 or gvisual1 or gnative:","elif g95 or g97 or g98 or g101 or gvisual1 or gnative or ggeometry:")
replace("in (4,5,6,7,8) else []","in (4,5,6,7,8,9) else []")
replace("        self.native_compare=Counter(s.get('native_compare',{}))","        self.native_compare=Counter(s.get('native_compare',{}))\n        self.geometry_compare=Counter(s.get('geometry_compare',{}))")
replace("        if gnative:self.count['migration_native_body']+=1","        if gnative:self.count['migration_native_body']+=1\n        if ggeometry:self.count['migration_native_geometry']+=1")
replace("            for W,X,V,T,B in [(self.W,x,v,targets,pv),(self.C,c,v[:18],targets[:18],pv[:18])]:",
"""            if np.isfinite(pv[SL['native_geometry']]).any():
                vx=pv.copy();ax=pa.copy();vx[SL['native_geometry']]=np.nan;ax[SL['native_geometry']]=1.
                xx=features(vx,ax)
                for key,sl in (('hearing',slice(0,9)),('voice',slice(9,18)),('physical',SL['native_body'])):
                    selected=targets[sl]
                    if selected.any():
                        full=estimate(self.W[sl],x,pv[sl]);masked=estimate(self.W[sl],xx,pv[sl])
                        self.geometry_compare[key+'_n']+=int(selected.sum())
                        self.geometry_compare[key+'_full_abs']+=float(np.abs(v[sl][selected]-full[selected]).sum())
                        self.geometry_compare[key+'_masked_abs']+=float(np.abs(v[sl][selected]-masked[selected]).sum())
            for W,X,V,T,B in [(self.W,x,v,targets,pv),(self.C,c,v[:18],targets[:18],pv[:18])]:""")
replace("            self.count['native_body_context_frames']+=int(np.isfinite(pv[SL['native_body']]).any())","""            self.count['native_body_context_frames']+=int(np.isfinite(pv[SL['native_body']]).any())
            self.count['native_geometry_trained_targets']+=int(targets[SL['native_geometry']].sum())
            self.count['native_geometry_context_frames']+=int(np.isfinite(pv[SL['native_geometry']]).any())""")
replace("native_compare=dict(self.native_compare),known=","native_compare=dict(self.native_compare),geometry_compare=dict(self.geometry_compare),known=")
replace("native_compare=dict(self.native_compare))","native_compare=dict(self.native_compare),geometry_compare=dict(self.geometry_compare))")
assert s.count("dict(schema=8,")==2
s=s.replace("dict(schema=8,","dict(schema=9,")
(L/"g95_organ.py").write_text(s)
