import json,re,subprocess,os
from pathlib import Path
b=Path('research/2026-12-01/universe-origin'); idx=json.loads((b/'blob-index.json').read_text())
patterns={k:re.compile(v,re.I) for k,v in {
'alpha':r'fine.structure|finstruktur|finstrukturkonstant|\balpha\b.{0,15}137|137\.03',
'recoil':r'atom.recoil|atomic.recoil|atomrekyl|Bouchendira|Parker.{0,40}2018|Morel.{0,40}2020|rubidium.{0,40}recoil|cesium.{0,40}recoil',
'g2':r'electron.{0,30}(?:g.?2|magnetic.moment|anomal)|elektron.{0,30}(?:g.?2|magnetisk.moment)|Hanneke|Fan.{0,20}2023|Aoyama',
'codata':r'CODATA|least.squares.adjustment|special.adjustment|minste.kvadrat.{0,20}konstant',
'holdout':r'hold.out|leave.one.out|leave.one.method.out|blind.predic|blind.{0,15}prediks|ubrukt.{0,20}måling|forhåndsregistrer|pre.regist',
'constants':r'fundamental.constants|naturkonstant|fundamentalkonstant|dimensionless.constant|dimensjonsløs.{0,15}konstant|Rydberg|Avogadro',
'thermo':r'Boltzmann.{0,15}konstant|primary.thermometr|\bJNT\b|\bDCGT\b|\bAGT\b'
}.items()}
p=subprocess.Popen(['git','-C',str(b/'corpus.git'),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,env={**os.environ,'GIT_NO_LAZY_FETCH':'1'})
rs=[];missing=[]
for h,m in idx.items():
 p.stdin.write((h+'\n').encode());p.stdin.flush();hdr=p.stdout.readline().split()
 if len(hdr)!=3:missing.append(h);continue
 s=p.stdout.read(int(hdr[2])).decode(errors='replace');p.stdout.read(1)
 hits={k:[(i+1,l[:260]) for i,l in enumerate(s.splitlines()) if r.search(l)] for k,r in patterns.items() if r.search(s)}
 if hits:rs.append(dict(oid=h,paths=m['paths'],refs=m['refs'],counts={k:len(v) for k,v in hits.items()},hits={k:v[:6] for k,v in hits.items()}))
p.stdin.close();p.wait()
d=Path('research/2026-12-02/constants-holdout-priority')
json.dump(rs,open(d/'hits.json','w'),ensure_ascii=False)
print('SCANNED',len(idx)-len(missing),'MISSING',len(missing))
for k in patterns:print(k,sum(k in r['hits'] for r in rs))
for r in rs:
 if set(r['hits'])&{'recoil','g2','codata','alpha'} or {'constants','holdout'}<=r['hits'].keys():
  print(r['oid'],r['paths'][0],r['refs'][0],','.join(r['hits']))
  for k in ('recoil','g2','codata','alpha'):
   if k in r['hits']:print(' ',k,r['hits'][k][:2])
print('MISSING relevant path candidates')
for h in missing:
 for s in idx[h]['paths']:
  if re.search(r'constant|konstant|codata|recoil|rekyl|alpha|lepton|metrolog|g.?2',s,re.I):print(h,s)
