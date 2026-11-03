//! R71: finite, provenance-preserving published measurement continuity.
//!
//! A publication and a measured interval are DIFFERENT individuation keys.
//! All claims remain untrusted, even when the publication bytes were seen
//! over an OS-validated HTTPS connection. A later document may reconfirm,
//! add a new interval, or disagree; disagreement is evidence, not a command
//! to overwrite an earlier accepted claim or an assertion of physical truth.
use std::collections::BTreeMap;

pub const MAX_EPOCHS: usize = 128;
pub const MAX_CLAIMS_PER_EPOCH: usize = 8;
pub const KP_SCALE: i32 = 100;
pub const KP_MAX: i32 = 900;
pub const PERIOD_SECONDS: u64 = 3*60*60;

#[derive(Clone,Debug,PartialEq,Eq)]
pub struct PublishedClaim {
    pub snapshot_prefix:String,
    pub centi_kp:i32,
}
#[derive(Clone,Debug,PartialEq,Eq)]
pub struct PeriodEvidence{
    pub unix_start:u64,
    pub first_centi_kp:i32,
    pub claims:Vec<PublishedClaim>,
    pub disputed:bool,
}
#[derive(Clone,Debug,PartialEq,Eq,Default)]
pub struct KpContinuity{
    pub periods:BTreeMap<u64,PeriodEvidence>,
    pub reconfirmed:u64,
    pub contradictions:u64,
    /// Data-derived candidate: a cut between two actually observed levels.
    /// This is only a suggested distinction; not a law, forecast, or truth.
    pub proposed_cut:Option<i32>,
    pub revised_cuts:u64,
}
#[derive(Clone,Debug,PartialEq,Eq)]
pub enum EvidenceOutcome{
    First{epoch:u64},
    Next{epoch:u64,changed_direction:&'static str},
    Reconfirmed{epoch:u64},
    Contradicted{epoch:u64,previous:i32,challenger:i32},
}
pub fn parse_r71_nonce(nonce:&str)->Result<(String,u64),String>{
    let bits=nonce.split('_').collect::<Vec<_>>();
    if bits.len()!=3 || bits[0]!="r71" || bits[1].len()!=24 ||
       bits[2].len()!=10 || !bits[1].bytes().all(|x|x.is_ascii_digit()||
           (b'a'..=b'f').contains(&x)) ||
       !bits[2].bytes().all(|x|x.is_ascii_digit()){
        return Err("R71 claim nonce must be r71_<24hex>_<10digit Unix start>".into());
    }
    let t=bits[2].parse::<u64>().map_err(|_|"bad epoch")?;
    // YYYY-2026 epochs are multiples of 3h since Unix epoch (UTC).
    if t<1_600_000_000 || t>2_300_000_000 || t%PERIOD_SECONDS!=0{
        return Err("measurement time outside bounded aligned epoch range".into());
    }
    Ok((bits[1].to_string(),t))
}
impl KpContinuity{
    pub fn latest_epoch(&self)->Option<u64>{self.periods.keys().next_back().copied()}
    pub fn is_known(&self,t:u64)->bool{self.periods.contains_key(&t)}
    pub fn next_epoch(&self)->Option<u64>{self.latest_epoch()?.checked_add(PERIOD_SECONDS)}
    pub fn unresolved(&self)->usize{self.periods.values().filter(|x|x.disputed).count()}
    pub fn observe(&mut self,unix_start:u64,centi_kp:i32,snapshot:&str)
        ->Result<EvidenceOutcome,String>{
        if centi_kp<0 || centi_kp>KP_MAX {
            return Err("outside finite preliminary Kp scale".into());
        }
        if snapshot.len()!=24 || !snapshot.bytes().all(|x|x.is_ascii_hexdigit()){
            return Err("invalid purported snapshot prefix".into());
        }
        if unix_start%PERIOD_SECONDS!=0 || unix_start<1_600_000_000 ||
           unix_start>2_300_000_000 {
            return Err("unexpected or unaligned UTC measurement start".into());
        }
        if let Some(e)=self.periods.get_mut(&unix_start){
            if e.claims.len()>=MAX_CLAIMS_PER_EPOCH{
                return Err("finite evidence capacity per measured interval".into());
            }
            if e.claims.iter().any(|c|c.snapshot_prefix==snapshot){
                return Err("same snapshot cannot reassert same interval".into());
            }
            e.claims.push(PublishedClaim{
                snapshot_prefix:snapshot.to_string(),centi_kp});
            if e.first_centi_kp==centi_kp{
                self.reconfirmed+=1;
                return Ok(EvidenceOutcome::Reconfirmed{epoch:unix_start});
            }
            e.disputed=true;
            self.contradictions+=1;
            return Ok(EvidenceOutcome::Contradicted{
                epoch:unix_start,previous:e.first_centi_kp,challenger:centi_kp});
        }
        if self.periods.len()>=MAX_EPOCHS {
            return Err("bounded source history is full; no silent evictions".into());
        }
        let before=self.latest_epoch();
        if let Some(last)=before {
            if last.checked_add(PERIOD_SECONDS)!=Some(unix_start){
                return Err("not next chronologically adjacent measurement".into());
            }
        }
        let previous=before.and_then(|last|self.periods.get(&last)
                             .map(|p|p.first_centi_kp));
        self.periods.insert(unix_start,PeriodEvidence{
            unix_start,first_centi_kp:centi_kp,disputed:false,
            claims:vec![PublishedClaim{snapshot_prefix:snapshot.to_string(),
                                      centi_kp}]});
        self.propose_cut_from_seen_levels();
        if let Some(prev)=previous{
            let direction=if centi_kp>prev{"up"}
                          else if centi_kp<prev{"down"}else{"same"};
            Ok(EvidenceOutcome::Next{epoch:unix_start,changed_direction:direction})
        }else{
            Ok(EvidenceOutcome::First{epoch:unix_start})
        }
    }
    /// Not one of a pre-enumerated list of actual threshold values: derive
    /// a midpoint after observing finite levels. The grammar and selection
    /// rule ARE chosen by the programmer, not generated from GTRCM ontology.
    fn propose_cut_from_seen_levels(&mut self){
        let mut levels=self.periods.values().map(|p|p.first_centi_kp)
             .collect::<Vec<_>>();
        levels.sort_unstable();levels.dedup();
        if levels.len()<3 {return}
        let mid=levels.len()/2;
        let candidate=(levels[mid-1]+levels[mid])/2;
        if self.proposed_cut!=Some(candidate){
            if self.proposed_cut.is_some(){self.revised_cuts+=1;}
            self.proposed_cut=Some(candidate);
        }
    }
    pub fn summary(&self)->String{
        let last=self.latest_epoch().unwrap_or(0);
        format!("r71_periods={} last_utc={} reconfirmed={} contradictions={} unresolved={} candidate_cut_centi={:?} cut_revisions={}\\n",
            self.periods.len(),last,self.reconfirmed,self.contradictions,
            self.unresolved(),self.proposed_cut,self.revised_cuts)
    }
}
#[cfg(test)]
mod tests {
 use super::*;
 const A:&str="0123456789abcdef01234567";
 const B:&str="fedcba9876543210fedcba98";
 const E:u64=1_793_001_600; // aligned to 3 h?
 fn start()->u64 { E - E%PERIOD_SECONDS }
 #[test]fn publication_changes_do_not_create_duplicate_natural_intervals(){
  let mut k=KpContinuity::default();
  let t=start();
  assert!(matches!(k.observe(t,167,A),Ok(EvidenceOutcome::First{..})));
  assert!(matches!(k.observe(t+PERIOD_SECONDS,100,A),Ok(EvidenceOutcome::Next{changed_direction:"down",..})));
  assert!(matches!(k.observe(t+PERIOD_SECONDS,100,B),Ok(EvidenceOutcome::Reconfirmed{..})));
  assert_eq!(k.periods.len(),2);assert_eq!(k.reconfirmed,1);
  assert!(k.observe(t+PERIOD_SECONDS,100,B).is_err());
  assert!(matches!(k.observe(t+PERIOD_SECONDS,133,"abcdefabcdefabcdefabcdef"),
    Ok(EvidenceOutcome::Contradicted{..})));
  assert_eq!(k.periods[&(t+PERIOD_SECONDS)].first_centi_kp,100);
  assert!(k.periods[&(t+PERIOD_SECONDS)].disputed);
  assert_eq!(k.contradictions,1);
 }
 #[test]fn chronology_and_range_rejected_without_mutation(){
  let mut k=KpContinuity::default();let t=start();
  k.observe(t,200,A).unwrap();let frozen=k.clone();
  assert!(k.observe(t+PERIOD_SECONDS*2,100,A).is_err());
  assert!(k.observe(t+1,100,A).is_err());
  assert!(k.observe(t+PERIOD_SECONDS,901,A).is_err());
  assert_eq!(k,frozen);
  assert!(parse_r71_nonce("r71_0123456789abcdef01234567_1793001600").is_ok()==(1793001600u64%PERIOD_SECONDS==0));
 }
 #[test]fn identical_direction_histories_can_require_different_level_distinctions(){
  let t=start();
  let mut a=KpContinuity::default();let mut b=KpContinuity::default();
  let low=[100,200,150,250,200,300,250,350];
  let high=[500,600,550,650,600,700,650,750];
  let sign=|v:&[i32;8]|(0..7).map(|i|((v[i+1]>v[i]) as i32)-((v[i+1]<v[i]) as i32)).collect::<Vec<_>>();
  assert_eq!(sign(&low),sign(&high)); // no sign-only analyst can distinguish them
  for (i,(x,y)) in low.iter().zip(high).enumerate(){
   a.observe(t+(i as u64)*PERIOD_SECONDS,*x,A).unwrap();
   b.observe(t+(i as u64)*PERIOD_SECONDS,y,B).unwrap();
  }
  assert_ne!(a.proposed_cut,b.proposed_cut);
  assert_eq!(a.periods.len(),b.periods.len());
  assert_ne!(a.periods[&t].first_centi_kp,b.periods[&t].first_centi_kp);
 }
 #[test]fn empirical_cut_is_not_preordained_and_revises(){
  let t=start();let mut k=KpContinuity::default();
  for (i,v) in [100,200,300,600,700,800,900].iter().enumerate(){
   k.observe(t+i as u64*PERIOD_SECONDS,*v,A).unwrap();
  }
  assert!(k.proposed_cut.is_some());
  assert!(k.revised_cuts>0);
 }
}
