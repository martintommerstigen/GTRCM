#!/usr/bin/env python3
"""Maximum-path-entropy selector audit using SAME physically embedded reversible
64-state source/memory/clock generator. Rate entropy is a chosen reference
measure: purely notional microevent alias splitting changes it without ANY
physical process change. Thus MaxCal alone cannot select an ontic law.
"""
import math,json
from fractions import Fraction
from reciprocal_observer_holonomy_law_family import All,local_events,E,inc
N=len(All)
ref=3.0
def activity_entropy(eta):
 source=clock=source_R=0.
 for st in All:
  for dst,rate,kind in local_events(st,eta):
   r=float(rate)
   if kind=='move':
    source+=r/N;source_R+=r*(1-math.log(r/ref))/N
   else:clock+=r/N;source_R+=r*(1-math.log(r/ref))/N
 return source,clock,source_R

def marked_high_archive_flux(eta):
    # SAME physical transitions. The label refinement is PURELY FORMAL;
    # no additional physical channel or energy/token is introduced.
    total=0.
    for st in All:
        p,m,c=st
        for e in inc[p]:
            u,v=E[e]
            count=sum(1 for f in range(len(E)) if f!=e
                      and (set(E[f])&set((u,v))) and (m>>f&1))
            if count==4:
                destmask=m^(1<<e)
                rate=next(r for dest,r,k in local_events(st,eta)
                          if k=="move" and dest[1]==destmask)
                total+=float(rate)/len(All)
    return total
def main():
 out=[]
 for eta in (0,1,2,4,10):
  s,c,h=activity_entropy(eta)
  assert abs(s-3)<1e-12 and abs(c-0.75)<1e-12
  selected=marked_high_archive_flux(eta)
  alias1024=h+selected*math.log(1024)
  row={'eta':eta,'mean_source':s,'mean_clock':c,
       'physical_channel_path_rate_entropy':h,
       'selected_high_A4_event_flux':selected,
       'path_rate_entropy_with_1024_purely_nominal_aliases_on_A4':alias1024,
       'entropy_gain_uniform_alias_every_source_event':3*math.log(2)}
  out.append(row)
  print('PASS',row,flush=True)
 assert out[0]['physical_channel_path_rate_entropy']>out[1]['physical_channel_path_rate_entropy']
 assert out[0]['path_rate_entropy_with_1024_purely_nominal_aliases_on_A4']<out[1]['path_rate_entropy_with_1024_purely_nominal_aliases_on_A4']
 path='/home/martin/Dokumenter/GTRCM_Truls_2026_10_28/physical_vs_label_maxcal_results.json'
 with open(path,'w') as f:json.dump(out,f,indent=2)
 print('PASS: a PURELY NOMINAL microevent alphabet refinement reverses the MaxCal preference over identical physical generators; SAVED',path)
if __name__=='__main__':main()
