#!/usr/bin/env python3
"""GTRCM independent, non-invasive audit toolkit. Python stdlib only.

Commands: scan, audit, compare. Never modifies source files.
"""
import argparse, ast, hashlib, json, math, os, pathlib, re, sys, time

SKIP={'.git','.venv','venv','node_modules','target','build','dist','__pycache__','.mypy_cache','gtrcm_env','.gtrcm-tools','site-packages','dist-packages'}
RULES={
 'tanh_squashing_review':re.compile(r'\b(?:np|jnp|torch)\.tanh\s*\('),
 'forced_normalization':re.compile(r'(?:\b(?:phi|field|U|M)\s*/=\s*\(?\s*(?:jnp\.|np\.)?max\s*\(|\b(?:phi|field|U|M)\s*=\s*(?:phi|field|U|M)\s*/\s*\(?\s*(?:jnp\.|np\.)?max\s*\()',re.I),
 'hard_clipping':re.compile(r'\b(?:np|jnp|torch)\.clip\s*\(|\bclamp\s*\('),
 'fixed_seed':re.compile(r'\b(?:random\.seed|PRNGKey|manual_seed|default_rng)\s*\('),
 'imported_lattice':re.compile(r'\b(?:meshgrid|linspace|fftfreq)\s*\('),
 'source_inertia_same_proxy':re.compile(r'\b(?:inertia|source|mass|gravity)\b',re.I),
}

def digest(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
 return h.hexdigest()

def scan(root, limit=20000):
 root=pathlib.Path(root).resolve(); out=[]; n=0
 for base, dirs, files in os.walk(root):
  dirs[:]=[d for d in dirs if d not in SKIP and not d.startswith('.git')]
  for name in files:
   if n>=limit:return {'root':str(root),'files_seen':n,'truncated':True,'findings':out}
   if not name.endswith(('.py','.rs','.wgsl','.swift')):continue
   path=pathlib.Path(base)/name
   try:
    if path.stat().st_size>2_000_000:continue
    lines=path.read_text(encoding='utf8',errors='replace').splitlines()
   except (OSError,UnicodeError):continue
   n+=1
   for i,line in enumerate(lines,1):
    if line.lstrip().startswith(('#','//')):continue
    for rule,pattern in RULES.items():
     if pattern.search(line):out.append({'file':str(path.relative_to(root)),'line':i,'kind':rule,'excerpt':line.strip()[:180]})
 return {'root':str(root),'files_seen':n,'truncated':False,'findings':out}

def audit():
 # Mac Lab22: exact linear Fourier-mode Jacobian for U/M at origin.
 modes=[]
 for k2 in (0,.25,1,4):
  a=-1-.2*k2-2.25*k2*k2;d=-1-.2*k2
  modes.append({'k2':k2,'eig_U':a,'eig_M':d,'growing':max(a,d)>0})
 # Greg: two distinct trajectories have identical normalized observable.
 trajectories=[]
 for t in range(11):
  x=.1*math.exp(-t); y=.1*math.exp(-2*t)
  trajectories.append({'t':t,'x':x,'y':y,'normalized_x':x/abs(x),'normalized_y':y/abs(y)})
 # A state-space representation is NOT a primitive ontology.
 F=(1,2,3,0)
 def closed(p):return all(p[F[i]]==p[F[j]] for i in range(4) for j in range(4) if p[i]==p[j])
 # Transient event can produce a durable consequence without self-persistence.
 transient=[{'b':b,'r':r,'after_b':0,'after_r':r^b} for b in (0,1) for r in (0,1)]
 result={'mac_linear_modes':modes,'greg_normalization_nonidentifiability':trajectories,'macro_closure':{'parity':closed((0,1,0,1)),'adjacent':closed((0,0,1,1))},'transient_individuation':transient,'limits':['Analytical checks, not full numerical reproduction','Chosen finite representation does not establish fundamental ontology']}
 assert not any(x['growing'] for x in modes)
 assert result['macro_closure']=={'parity':True,'adjacent':False}
 assert all(z['normalized_x']==z['normalized_y'] for z in trajectories)
 assert transient[2]['after_r']!=transient[0]['after_r']
 return result

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('command',choices=['scan','audit','compare'])
 p.add_argument('--root',default='.')
 p.add_argument('--other')
 p.add_argument('--out',default='gtrcm_audit.json')
 a=p.parse_args()
 if a.command=='scan':r=scan(a.root)
 elif a.command=='audit':r=audit()
 else:
  if not a.other:p.error('--other is required for compare')
  x=scan(a.root);y=scan(a.other)
  def counts(z):
   d={}
   for f in z['findings']:d[f['kind']]=d.get(f['kind'],0)+1
   return d
  r={'left':{'root':x['root'],'files':x['files_seen'],'counts':counts(x)},'right':{'root':y['root'],'files':y['files_seen'],'counts':counts(y)}}
 dest=pathlib.Path(a.out);dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(json.dumps(r,indent=2,ensure_ascii=False))
 print(json.dumps({'command':a.command,'output':str(dest),'findings':len(r.get('findings',[])),'passed':True},ensure_ascii=False))
if __name__=='__main__':main()
