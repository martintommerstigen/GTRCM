#!/usr/bin/env python3
"""Bounded passive Skin: NEW recorder events -> unchanged Core CLI.
No chat/model invocations, sensor fetches, simulated sources, or Core-file writes.
The model's INSPECT/REST output is reported; it DOES NOT control the recorder.
"""
import argparse,json,hashlib,re,shutil,subprocess,time
from pathlib import Path

def main():
 p=argparse.ArgumentParser();p.add_argument('--exe',type=Path,required=True);p.add_argument('--source',type=Path,required=True);p.add_argument('--trained-world',type=Path,required=True);p.add_argument('--previous-mapping',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--seconds',type=int,default=125);a=p.parse_args()
 if a.out.exists():raise RuntimeError('fresh isolated live directory required')
 if not 1<=a.seconds<=180:raise ValueError('bounded 1..180 second trial')
 a.out.mkdir(mode=0o700,parents=True);w=a.out/'world';shutil.copytree(a.trained_world,w)
 prior=json.loads(a.previous_mapping.read_text());last=prior['rows'][-1];started=time.time();accepted=[];read_offset=a.source.stat().st_size
 def run(*args,okay=True):
  z=subprocess.run([str(a.exe),*map(str,args)],capture_output=True,text=True,timeout=15)
  if okay and z.returncode:raise RuntimeError(z.stderr)
  return z
 def info():return run('learn-status',w).stdout
 initial=info();seq=int(re.search(r'learn:observed seen=(\d+)',initial)[1]);initial_seq=seq
 deadline=time.monotonic()+a.seconds
 while time.monotonic()<deadline:
  with a.source.open('rb') as f:f.seek(read_offset);chunk=f.read()
  # Only commit offsets through newline: a torn last recorder line is not an event.
  n=chunk.rfind(b'\n')
  if n>=0:
   for line in chunk[:n+1].splitlines():
    r=json.loads(line);o=r.get('observation',{})
    if r.get('sensor')!='usgs_hour' or r.get('status')!='ok' or not isinstance(o.get('generated'),int) or o['generated']<=last['epoch']:continue
    value=o.get('count')
    if not isinstance(value,int):continue
    symbol='up' if value>last['count'] else 'down' if value<last['count'] else 'same'
    before=info();run('experience',w,'observed',seq,symbol)
    event={'record_sha256':hashlib.sha256(line).hexdigest(),'recorder_received':r['received_utc'],'core_ingested_utc_epoch':time.time(),'publication_epoch':o['generated'],'count':value,'previous_count':last['count'],'symbol':symbol,'sequence':seq,'prediction_state_before':before,'state_after':info(),'raw_record':r}
    with (a.out/'accepted.jsonl').open('a') as f:f.write(json.dumps(event)+'\n')
    accepted.append(event);seq+=1;last={'epoch':o['generated'],'count':value}
   read_offset+=n+1
  time.sleep(1)
 final=info();assert initial_seq+len(accepted)==int(re.search(r'learn:observed seen=(\d+)',final)[1]);verify=run('verify',w).stdout.strip()
 result={'started':started,'ended':time.time(),'duration_seconds':time.time()-started,'new_real_publications':len(accepted),'initial_seq':initial_seq,'final_seq':seq,'state_before':initial,'state_after':final,'verify':verify,'source':'existing local recorder of unverified USGS feed','role':'passive live Skin plus G4 learning; no language agent, no autonomous sensor choice','limits':'Core confidence does not yet control the recorder; stored observations do not prove future predictive gain or subjective life'}
 (a.out/'result.json').write_text(json.dumps(result,indent=2));print(json.dumps(result),flush=True)
if __name__=='__main__':main()
