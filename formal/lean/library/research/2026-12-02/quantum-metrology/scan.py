import json,subprocess,re,os
from pathlib import Path
b=Path('research/2026-12-01/universe-origin')
d=Path('research/2026-12-02/quantum-metrology')
idx=json.loads((b/'blob-index.json').read_text())
pats={k:re.compile(v,re.I) for k,v in {
'qmt':r'quantum.{0,15}metrolog\w*.{0,15}triang|metrolog\w*.{0,15}trekant|\bQMT\b|\bECCS\b',
'electrical':r'Josephson|von.Klitzing|quantum.Hall|kvante.Hall|electron.counting|single.electron.pump|enkelt.elektron|cryogenic.current.comparator',
'frequency':r'optical.clock|optical.frequency.ratio|optisk\w*.{0,25}(?:klokk|frekvens)|cesium|caesium|strontium|ytterbium|BACON|CIPM',
'loops':r'calibration.loop|kalibreringssløyf|kalibreringssløyfe|cross.calibrat|krysskalibr|calibration.graph|kalibreringsgraf',
'thermal':r'primary.thermometr|Johnson.noise|acoustic.gas.thermometr|Doppler.broadening|dielectric.constant.gas|termometr|Boltzmann.{0,25}konstant',
'photometry':r'candela|fotometri|photometr|luminous.efficacy|spectral.responsivity',
'mole':r'Avogadro|silisiumkule|silicon.sphere|\bXRCD\b'
}.items()}
p=subprocess.Popen(['git','-C',str(b/'corpus.git'),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,env={**os.environ,'GIT_NO_LAZY_FETCH':'1'})
records=[];missing=[];count=0
for oid,meta in idx.items():
 p.stdin.write((oid+'\n').encode());p.stdin.flush()
 hdr=p.stdout.readline().split()
 if len(hdr)!=3:missing.append(oid);continue
 data=p.stdout.read(int(hdr[2])).decode(errors='replace');p.stdout.read(1);count+=1
 hits={k:[(i+1,l[:300]) for i,l in enumerate(data.splitlines()) if r.search(l)] for k,r in pats.items() if r.search(data)}
 if hits:records.append(dict(oid=oid,paths=meta['paths'],refs=meta['refs'],counts={k:len(v) for k,v in hits.items()},hits={k:v[:8] for k,v in hits.items()}))
p.stdin.close();p.wait()
json.dump(records,open(d/'hits.json','w'),ensure_ascii=False)
print('SCANNED',count,'MISSING',len(missing))
for k in pats:print(k,sum(k in r['counts'] for r in records))
for r in records:
 if set(r['counts']) & {'qmt','electrical','thermal','photometry','mole','frequency','loops'}:
  print(r['oid'],r['paths'][0],r['refs'][0],','.join(r['counts']))
  for k in ('qmt','electrical','photometry','mole'): 
   if k in r['hits']:print(k,r['hits'][k][:2])
