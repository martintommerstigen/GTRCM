import json,subprocess,re,os
from pathlib import Path
b=Path('research/2026-12-01/universe-origin')
d=Path('research/2026-12-02/metrology-priority')
idx=json.loads((b/'blob-index.json').read_text())
pats={k:re.compile(v,re.I) for k,v in {
'kg_realization':r'Kibble|watt.balance|wattvekt|joule.balance|XRCD|x.ray.crystal.density|røntgenkrystall|silicon.sphere|silisiumkule|CCM[. ]M.K8',
'kg_consensus':r'consensus.value.{0,80}kilogram|kilogram.{0,80}consensus|kilogram.{0,80}konsensus|CCM[. ]R.kg|key.comparison.{0,60}kilogram',
'unit_history':r'metrolog\w*|SI.enhet\w*|SI.units|SI.base|måleenhet\w*|unit.realiz|enhetsrealiser|defining.constant|definisjonskonstant',
'constants':r'Planck.{0,25}(?:constant|konstant)|Avogadro|Josephson|von.Klitzing|quantum.Hall|Rydberg',
'traceability':r'traceability|sporbarhet|kalibreringskjede|calibration.chain|uncertainty.budget|usikkerhetsbudsjett',
'mass':r'\b(?:mass|masse|kilogram|treghet|inertia)\b'
}.items()}
p=subprocess.Popen(['git','-C',str(b/'corpus.git'),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,env={**os.environ,'GIT_NO_LAZY_FETCH':'1'})
records=[];missing=[];count=0
for oid,meta in idx.items():
 p.stdin.write((oid+'\n').encode());p.stdin.flush()
 hdr=p.stdout.readline().split()
 if len(hdr)!=3:missing.append(oid);continue
 data=p.stdout.read(int(hdr[2])).decode(errors='replace');p.stdout.read(1);count+=1
 hits={k:[(i+1,l[:350]) for i,l in enumerate(data.splitlines()) if r.search(l)] for k,r in pats.items() if r.search(data)}
 if hits:records.append(dict(oid=oid,paths=meta['paths'],refs=meta['refs'],counts={k:len(v) for k,v in hits.items()},hits={k:v[:12] for k,v in hits.items()}))
p.stdin.close();p.wait()
json.dump(records,open(d/'hits.json','w'),ensure_ascii=False)
print('SCANNED',count,'MISSING',len(missing))
for k in pats:print(k,sum(k in r['counts'] for r in records))
for r in records:
 if 'kg_realization' in r['counts'] or 'kg_consensus' in r['counts']:
  print(r['oid'],r['paths'][0],r['refs'][0])
  for k in ['kg_realization','kg_consensus']:print(k,r['hits'].get(k,[]))
print('METROLOGY AND MASS')
for r in records:
 if 'mass' in r['counts'] and ('unit_history' in r['counts'] or 'traceability' in r['counts']):
  print(r['oid'],r['paths'][0],r['refs'][0],r['hits'].get('unit_history',r['hits'].get('traceability'))[:2])
print('MISSING PATH CANDIDATES')
for h in missing:
 for path in idx[h]['paths']:
  if re.search(r'metrolog|unit|enhet|calibrat|kalibr|mass|masse|constant|konstant',path,re.I):print(h,path,idx[h]['refs'][0])
