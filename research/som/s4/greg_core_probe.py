#!/usr/bin/env python3
"""Isolated retrospective real-recorder replay; NOT forward prediction or consciousness.
Skin reads preserved USGS publication counts, asks unmodified G4 Core to record
one bounded symbol via its CLI. Only Core writes its journal. No sensor fetches,
chat writes, Core code changes, or mutations of original observer/worlds.
"""
import argparse,hashlib,json,random,re,shutil,subprocess,time
from pathlib import Path

def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--exe',type=Path,required=True);p.add_argument('--source',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 if a.out.exists():raise RuntimeError('refuse existing experiment')
 a.out.mkdir(mode=0o700,parents=True);raw=a.source.read_bytes();(a.out/'source_snapshot.jsonl').write_bytes(raw)
 records={}
 for line in raw.splitlines():
  try:r=json.loads(line)
  except ValueError:continue
  if r.get('sensor')!='usgs_hour' or r.get('status')!='ok':continue
  o=r.get('observation',{});key=o.get('generated');value=o.get('count')
  if not isinstance(key,int) or not isinstance(value,int):continue
  # Latest 96 unique publication epochs. This is reported feed count, not raw quakes.
  records.setdefault(key,{'epoch':key,'count':value,'received':r['received_utc'],'source_url':r['source_url'],'raw_record_sha':sha(line),'publication_sha':r.get('sha256')})
 rows=sorted(records.values(),key=lambda r:r['epoch'])[-96:]
 if len(rows)<24:raise RuntimeError('insufficient distinct real publication epochs')
 symbols=['up' if b['count']>x['count'] else 'down' if b['count']<x['count'] else 'same' for x,b in zip(rows,rows[1:])]
 (a.out/'mapping.json').write_text(json.dumps({'snapshot_sha256':sha(raw),'representation':'direction of reported usgs_hour metadata.count between unique generated epochs','rows':rows,'symbols':symbols,'source_claim':'local recorder; original HTTP bytes not retained by observer; no physical attestation'},indent=2))
 def run(*args,ok=True):
  z=subprocess.run([str(a.exe),*map(str,args)],capture_output=True,text=True,timeout=20)
  if ok and z.returncode:raise RuntimeError(z.stderr)
  return z
 def info(w):
  s=run('learn-status',w).stdout
  m=re.search(r'learn:observed seen=(\d+) depth=(\d+) revisions=(\d+) missed=(\d+) next=(None|Some\("(\w+)"\)) inquiry=(\w+)',s)
  return {'seen':int(m[1]),'depth':int(m[2]),'revisions':int(m[3]),'missed':int(m[4]),'prediction':m[6],'inquiry':m[7]} if m else {'seen':0,'prediction':None}
 initial=a.out/'initial';run('init-v4',initial)
 for name in ['history','shuffled','cold','reversed']:shutil.copytree(initial,a.out/name)
 split=len(symbols)//2;sequences={'history':symbols,'shuffled':random.Random(71107).sample(symbols,len(symbols)),'reversed':list(reversed(symbols)),'cold':symbols[split:]}
 results={};trace=[]
 for name,sequence in sequences.items():
  w=a.out/name;miss=0;firsthalf=None
  for n,symbol in enumerate(sequence):
   before=info(w);miss+=before['prediction']!=symbol
   run('experience',w,'observed',n,symbol)
   trace.append({'arm':name,'n':n,'prediction_before':before['prediction'],'actual':symbol})
   if n==split-1:firsthalf=info(w)
  # Every subprocess is a fresh process reconstructing Core from its own journal.
  x=info(w);before=(w/'events.rw0').read_bytes();bad=run('experience',w,'observed',len(sequence)-1,'injected',ok=False)
  assert bad.returncode!=0 and before==(w/'events.rw0').read_bytes()
  status1=run('learn-status',w).stdout;status2=run('learn-status',w).stdout;assert status1==status2
  assert run('verify',w).stdout.startswith('PASS')
  results[name]={'n':len(sequence),'prediction_errors':miss,'error_rate':miss/len(sequence),'state':x,'midpoint':firsthalf,'duplicate_refused_without_journal_change':True,'restart_projection_exact':True,'journal_sha256':sha(before)}
 (a.out/'prediction_trace.json').write_text(json.dumps(trace,indent=2))
 result={'kind':'retrospective_real_recorder_replay_NOT_future_validation','unique_publications':len(rows),'symbols':len(symbols),'source_snapshot_sha256':sha(raw),'same_multiset_history_shuffled':sorted(symbols)==sorted(sequences['shuffled']),'results':results,'first_vs_last_epoch':[rows[0]['epoch'],rows[-1]['epoch']],'observed_at':time.time(),'limits':['fixed 4 context depths and explicit symbol transform','history is not a direct physical-source attestation','no inference of generic intelligence, subjective experience or general improvement','different journal hashes alone are not a learning test; inspect public prediction state and errors']}
 (a.out/'result.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
if __name__=='__main__':main()
