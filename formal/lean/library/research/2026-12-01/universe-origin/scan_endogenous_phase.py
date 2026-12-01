import json,subprocess,re,os
index=json.load(open('blob-index.json'))
pat={
'endogenous':r'endogen.{0,35}(?:kobling|coupling|parameter|terskel|transition|fase)|dynamis.{0,20}(?:koblingsstyrke|coupling strength)|self.tun|selvjuster|autonom.{0,25}(?:faseovergang|transition|bifurc)|intern.{0,30}(?:kontrollparameter|control parameter)',
'feedback':r'parametric.resonance|parametrisk.resonans|parametric.instability|parametrisk.instabilitet|autoparametric|autoparametrisk|Floquet|Mathieu|spinodal|quench|reheat|vakuumhenfall',
'energy':r'energ.{0,25}(?:overføring|transfer).{0,50}(?:modus|mode|sektor|sector)|(?:modus|mode).{0,20}(?:energiutveksling|energy exchange)|dynamical.bifurcation|slow.fast|fast.slow'
}
pat={k:re.compile(v,re.I) for k,v in pat.items()}
p=subprocess.Popen(['git','-C','corpus.git','cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,env={**os.environ,'GIT_NO_LAZY_FETCH':'1'})
out=[]; scanned=0
for l in open('object-status.txt'):
 parts=l.split()
 if len(parts)!=3 or parts[1]!='blob':continue
 oid=parts[0];p.stdin.write((oid+'\n').encode());p.stdin.flush()
 hdr=p.stdout.readline().split();n=int(hdr[2]);s=p.stdout.read(n).decode(errors='replace');p.stdout.read(1);scanned+=1
 found={k:[(i+1,line[:400]) for i,line in enumerate(s.splitlines()) if rg.search(line)] for k,rg in pat.items()}
 found={k:v for k,v in found.items() if v}
 if found:out.append({'oid':oid,'paths':index[oid]['paths'],'refs':index[oid]['refs'],'hits':found})
p.stdin.close();p.wait()
json.dump(out,open('endogenous-phase-hits.json','w'),ensure_ascii=False)
print('scanned',scanned,'matched',len(out))
for k in pat:
 group=[x for x in out if k in x['hits']]
 docs=[x for x in group if any(p.endswith('.md') for p in x['paths'])]
 print(k,'blobs',len(group),'markdown',len(docs))
 if k in list(pat):
  for x in sorted(docs,key=lambda x:-len(x['hits'][k])):
   print(k,len(x['hits'][k]),x['oid'],x['paths'][0],x['hits'][k][0][1][:170])
