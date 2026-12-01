import json,subprocess,re,os
index=json.load(open('blob-index.json'))
pat={
'reheat':r'reheat|oppvarming|vacuum.decay|vakuumhenfall|running.vacuum|vacuum.to.radiation|vakuum.{0,40}stråling|stråling.{0,40}vakuum|graceful.exit|latent.heat|latent.varme',
'instability':r'spinodal|tachyon|tachyonisk|bifurcat|bifurka|pitchfork|tipping.point|destabili|instabilitet|instability|nucleat|nuklea',
'parent':r'foreldreregime|foreldrehull|parent.universe|datterunivers|baby.univers|Farhi|Guven|Guth.Guven',
'graphity':r'graphity|geometrogen|emergent.locality|emergent.lokalitet|emergent.geometri'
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
json.dump(out,open('second-pass-hits.json','w'),ensure_ascii=False)
print('scanned',scanned,'matched',len(out))
for k in pat:
 group=[x for x in out if k in x['hits']]
 docs=[x for x in group if any(p.endswith('.md') for p in x['paths'])]
 print(k,'blobs',len(group),'markdown',len(docs))
 if k in list(pat):
  for x in sorted(docs,key=lambda x:-len(x['hits'][k])):
   print(k,len(x['hits'][k]),x['oid'],x['paths'][0],x['hits'][k][0][1][:170])
