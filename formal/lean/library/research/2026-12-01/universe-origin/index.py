import subprocess,json,re
from collections import defaultdict
def git(*args):return subprocess.check_output(['git','-C','corpus.git',*args])
refs=[l.split() for l in open('refs.txt')]
entries={}
for ref,sha in refs:
 for line in git('ls-tree','-r','-z',sha).decode().split('\0'):
  if not line:continue
  hdr,p=line.split('\t',1); mode,typ,oid=hdr.split()
  if typ!='blob' or not re.search(r'\.(md|txt|tex|py|rs|lean|jl|ipynb)$',p,re.I):continue
  if oid not in entries:entries[oid]={'paths':set(),'refs':set()}
  entries[oid]['paths'].add(p);entries[oid]['refs'].add(ref)
for v in entries.values():
 for k in v:v[k]=sorted(v[k])
json.dump(entries,open('blob-index.json','w'),ensure_ascii=False)
print('unique text blobs',len(entries))
pat=re.compile(r'big.?bang|ursupp|primordial|cosmo|kosmo|univers|vacuum|vakuum|inflation|inflasjon|nucleat|nuklea|phase.?transition|faseovergang|symmetry.?break|symmetribrudd|percol|perkol|critical|kritisk|quench|condens|kondens|bootstrap|genesis|emergent|emergens|dimension|dimensjon|self.?rewir|closure|lukning|selvorganis|self.?organiz|metastab',re.I)
hits=[(oid,v['paths'],v['refs'][-1]) for oid,v in entries.items() if any(pat.search(p) for p in v['paths'])]
json.dump(hits,open('path-hits.json','w'),ensure_ascii=False)
print('path candidates',len(hits))
for oid,paths,ref in hits:
 print(oid,paths[0],ref)
