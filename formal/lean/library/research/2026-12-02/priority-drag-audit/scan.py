import json,subprocess,re,os,collections
from pathlib import Path
base=Path('research/2026-12-01/universe-origin')
out=Path('research/2026-12-02/priority-drag-audit')
index=json.loads((base/'blob-index.json').read_text())
patterns={
'mass':r'\b(?:masse|mass|inerti\w*|treghet\w*)\b',
'drag':r'\b(?:drag|friction|friksjon\w*|entrainment|medriv\w*|dissipat\w*|demping\w*)\b',
'memory':r'\b(?:memory|minne\w*|histor\w*|kernel|kjerne)\b',
'gravity':r'\b(?:gravit\w*|gravitasjon\w*|kildestyrke\w*|source.strength)\b',
'response':r'\b(?:respons\w*|response\w*|susceptib\w*|admittance|impedance)\b',
'cross':r'\b(?:cross.spectrum|cross.spectral|cross.susceptib\w*|kryssrespons\w*|cross.response|off.diagonal|offdiagonal|mixed.derivative|mixed.response|reciprocal.response|kryssledd)\b',
'fluct':r'\b(?:fluctuation.dissipation|fluktuasjons.dissipasjon|Green.Kubo|Kramers.Kronig|Nyquist|Onsager|passivity|passivitet|positive.real)\b',
'metric':r'\b(?:kinetic.metric|kinetisk.metrikk|mass.tensor|inertia.tensor|inertial.tensor|treghetstensor|Fisher.metric|quantum.metric|geometric.tensor|Berry.curvature|Schur.complement)\b',
'calibration':r'\b(?:calibrat\w*|kalibrer\w*|kalibrering\w*|meter|måler\w*|probe\w*)\b',
'noise':r'\b(?:noise|støy\w*|fluctuation\w*|fluktuasjon\w*|thermal|termisk\w*)\b',
'nonstationary':r'\b(?:non.stationary|nonstationary|ikke.stasjonær\w*|aging|ageing|hysteresis|hysterese|two.time|tidsavhengig.kjerne)\b',
'finiteprobe':r'\b(?:finite.duration|endelig.varighet|finite.time|endelig.tid|finite.bandwidth|båndbredde|bandwidth)\b',
'sumrule':r'\b(?:sum.rule|sumregel|spectral.moment|spektral.moment|f.sum|f-sum|dispersion.relation)\b',
'contact':r'\b(?:contact\w*|kontakt\w*|interaction\w*|vekselvirk\w*)\b'
}
ps={k:re.compile(v,re.I) for k,v in patterns.items()}
p=subprocess.Popen(['git','-C',str(base/'corpus.git'),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,env={**os.environ,'GIT_NO_LAZY_FETCH':'1'})
records=[]; missing=[]; count=0
for oid,meta in index.items():
 p.stdin.write((oid+'\n').encode());p.stdin.flush()
 h=p.stdout.readline().split()
 if len(h)!=3:missing.append(oid);continue
 n=int(h[2]);s=p.stdout.read(n).decode(errors='replace');p.stdout.read(1);count+=1
 hits={k:len(r.findall(s)) for k,r in ps.items()}
 if not any(hits.values()):continue
 # nearby co-occurrences and exact words; whole-file coincidence alone not evidence
 lines=s.splitlines()
 nearby=[]
 for i,line in enumerate(lines):
  if any(ps[k].search(line) for k in ['cross','fluct','metric','nonstationary','sumrule']):
   window=' '.join(lines[max(0,i-2):i+3])
   if ps['mass'].search(window) or ps['drag'].search(window) or ps['gravity'].search(window):
    nearby.append((i+1,line[:280]))
 records.append(dict(oid=oid,paths=meta['paths'],refs=meta['refs'],hits=hits,nearby=nearby[:25]))
p.stdin.close();p.wait()
json.dump(records,open(out/'hits.json','w'),ensure_ascii=False)
json.dump(missing,open(out/'missing.json','w'))
print('SCANNED',count,'MISSING',len(missing),'RECORDS',len(records))
for k in ps:
 print(k,sum(r['hits'][k]>0 for r in records), 'WITH MASS',sum(r['hits'][k]>0 and r['hits']['mass']>0 for r in records))
for r in sorted([r for r in records if r['nearby']],key=lambda r:-len(r['nearby']))[:70]:
 print(r['oid'],r['paths'][0],r['nearby'][:2])
