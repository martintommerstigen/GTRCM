import json,re,subprocess,os
from pathlib import Path
b=Path('research/2026-12-01/universe-origin')
idx=json.loads((b/'blob-index.json').read_text())
patterns={k:re.compile(v,re.I) for k,v in {
'primary':r'primary.thermometr|primær.{0,12}termometr|acoustic.gas|akustisk.gass|Johnson.noise|Johnson.støy|dielectric.constant.gas|dielektrisk.{0,20}gass|Doppler.broadening.thermometr|\bAGT\b|\bDCGT\b|\bJNT\b',
'codata':r'CODATA|special.adjustment|Boltzmann.project',
'boltzmann':r'Boltzmann|\bk_B\b|\bkB\b|kelvin',
'thermal_access':r'termometr|thermometr|temperaturmåling|temperature.measurement',
'noise':r'fluctuation.dissipation|Nyquist|thermal.noise|termisk.støy|noise.thermometr',
'energy_temperature':r'energitemperatur|energy.temperature|negative.temperature|negativ.{0,12}temperatur|canonical.ensemble|kanonisk.{0,12}(ensemble|kilde)|Gibbs'
}.items()}
p=subprocess.Popen(['git','-C',str(b/'corpus.git'),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,env={**os.environ,'GIT_NO_LAZY_FETCH':'1'})
rs=[];missing=[]
for h,m in idx.items():
 p.stdin.write((h+'\n').encode());p.stdin.flush();hdr=p.stdout.readline().split()
 if len(hdr)!=3:missing.append(h);continue
 s=p.stdout.read(int(hdr[2])).decode(errors='replace');p.stdout.read(1)
 hits={k:[(i+1,l[:250]) for i,l in enumerate(s.splitlines()) if r.search(l)] for k,r in patterns.items() if r.search(s)}
 if hits:rs.append(dict(oid=h,paths=m['paths'],refs=m['refs'],counts={k:len(v) for k,v in hits.items()},hits={k:v[:5] for k,v in hits.items()}))
p.stdin.close();p.wait()
d=Path('research/2026-12-02/thermometry-priority')
json.dump(rs,open(d/'hits.json','w'),ensure_ascii=False)
print('SCANNED',len(idx)-len(missing),'MISSING',len(missing))
for k in patterns:print(k,sum(k in r['hits'] for r in rs))
for r in rs:
 if set(r['hits'])&{'primary','codata','thermal_access','noise','boltzmann'}:
  print(r['oid'],r['paths'][0],','.join(r['hits']))
  if 'primary' in r['hits']:print('  ',r['hits']['primary'])
print('MISSING named candidates')
for h in missing:
 for s in idx[h]['paths']:
  if re.search(r'therm|term|boltzmann|kelvin|codata|noise|støy|temperature|temperatur|metrolog',s,re.I):print(h,s)
