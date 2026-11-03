//! R72: investigate competing reported consequences without inventing truth.
//!
//! This is a FINITE controller over represented source claims. Claim diversity
//! does not imply physically independent instruments; each source may lie.
//! Disagreement is a reason to ask, not evidence that any one value is true.
use crate::continuity::KpContinuity;
use std::collections::BTreeMap;

pub const MAX_CONFLICT_INQUIRIES:u32=2;

#[derive(Clone,Debug,PartialEq,Eq)]
pub enum Purpose{
    First,
    Next{epoch:u64},
    Audit{epoch:u64},
    Conflict{epoch:u64,alternatives:Vec<i32>},
}
impl Purpose{
    pub fn epoch(&self)->Option<u64>{
        match self{Self::First=>None,Self::Next{epoch}|Self::Audit{epoch}|
                    Self::Conflict{epoch,..}=>Some(*epoch)}
    }
    pub fn label(&self)->&'static str{
        match self{Self::First=>"FIRST",Self::Next{..}=>"NEXT",
                   Self::Audit{..}=>"AUDIT",Self::Conflict{..}=>"DISCRIMINATE"}
    }
}
#[derive(Clone,Debug,PartialEq,Eq,Default)]
pub struct InquiryMind{
    pub pending:Option<Purpose>,
    pub conflict_requests:BTreeMap<u64,u32>,
    pub last_audited_length:usize,
    pub offered:u64,
    pub answered:u64,
    pub declined:u64,
    pub timed_out:u64,
    /// Retained decision to NOT pick a winner of unauthenticated claims.
    pub unresolved_decisions:u64,
}
impl InquiryMind{
    pub fn best_conflict(&self,evidence:&KpContinuity)->Option<(u64,Vec<i32>)>{
        let mut possible=Vec::new();
        for (epoch,period) in &evidence.periods {
            if !period.disputed || self.conflict_requests.get(epoch).copied().unwrap_or(0)
                                        >=MAX_CONFLICT_INQUIRIES {continue}
            let mut levels=period.claims.iter().map(|p|p.centi_kp)
                                        .collect::<Vec<_>>();
            levels.sort_unstable();levels.dedup();
            if levels.len()<2 {continue}
            let gap=levels[levels.len()-1]-levels[0];
            possible.push((gap,*epoch,levels));
        }
        // Query the largest observed incompatibility. Tie: earliest epoch.
        possible.sort_by(|a,b|b.0.cmp(&a.0).then_with(||a.1.cmp(&b.1)));
        possible.into_iter().next().map(|(_,epoch,levels)|(epoch,levels))
    }
    pub fn suggest(&self,evidence:&KpContinuity)->Purpose{
        if let Some((epoch,alternatives))=self.best_conflict(evidence){
            return Purpose::Conflict{epoch,alternatives};
        }
        if let Some(epoch)=evidence.latest_epoch(){
            if evidence.periods.len()%8==0 &&
                self.last_audited_length!=evidence.periods.len(){
                return Purpose::Audit{epoch};
            }
            return Purpose::Next{epoch:epoch+10_800};
        }
        Purpose::First
    }
    pub fn open(&mut self,what:Purpose,evidence:&KpContinuity){
        if let Purpose::Conflict{epoch,..}=&what {
            *self.conflict_requests.entry(*epoch).or_default()+=1;
        }
        if let Purpose::Audit{..}=&what{
            self.last_audited_length=evidence.periods.len();
        }
        if evidence.unresolved()>0 {self.unresolved_decisions+=1}
        self.pending=Some(what);
        self.offered+=1;
    }
    pub fn conclude(&mut self,answered:bool){
        if answered{self.answered+=1}else{self.declined+=1}
        self.pending=None;
    }
    pub fn time_out(&mut self){
        // Local time is a sequence of Core turns, not a universal clock.
        // No observation is fabricated and this is not a Skin refusal.
        self.timed_out+=1;
        self.pending=None;
    }
    pub fn summary(&self,evidence:&KpContinuity)->String{
        format!("r72_questions={} answered={} declined={} timed_out={} unresolved_decisions={} disputed_periods={} active={:?}\n",
            self.offered,self.answered,self.declined,self.timed_out,self.unresolved_decisions,
            evidence.unresolved(),self.pending)
    }
}
#[cfg(test)]mod tests{
 use super::*;
 use crate::continuity::EvidenceOutcome;
 const A:&str="0123456789abcdef01234567";
 const B:&str="fedcba9876543210fedcba98";
 const C:&str="aaaaaaaaaaaaaaaaaaaaaaaa";
 fn at()->u64 {let n=1_793_001_600u64;n-n%10800}
 #[test]fn incompatible_reports_form_alternatives_not_answer(){
  let mut e=KpContinuity::default();let t=at();
  e.observe(t,100,A).unwrap();
  assert!(matches!(e.observe(t,300,B),Ok(EvidenceOutcome::Contradicted{..})));
  let mut mind=InquiryMind::default();
  assert_eq!(mind.suggest(&e),Purpose::Conflict{epoch:t,alternatives:vec![100,300]});
  mind.open(mind.suggest(&e),&e);
  mind.conclude(false);
  assert_eq!(mind.suggest(&e),Purpose::Conflict{epoch:t,alternatives:vec![100,300]});
  mind.open(mind.suggest(&e),&e);
  e.observe(t,100,C).unwrap();
  mind.conclude(true);
  assert!(e.periods[&t].disputed);
  assert_eq!(e.periods[&t].first_centi_kp,100);
  assert!(matches!(mind.suggest(&e),Purpose::Next{..}));
  assert_eq!(mind.unresolved_decisions,2);
 }
 #[test]fn a_spoofed_extreme_can_misdirect_gap_priority(){
   let t=at();
   let mut ledger=KpContinuity::default();
   // Entire setup is SYNTHETIC; no real physical source attested.
   ledger.observe(t,100,A).unwrap();
   ledger.observe(t,900,B).unwrap();
   ledger.observe(t+10_800,200,A).unwrap();
   ledger.observe(t+10_800,250,C).unwrap();
   let decision=InquiryMind::default().suggest(&ledger);
   // Negative result: the unverified 800-centi conflict wins even when
   // the later (smaller) conflict might be scientifically more meaningful.
   assert_eq!(decision,Purpose::Conflict{epoch:t,alternatives:vec![100,900]});
   assert_eq!(ledger.unresolved(),2);
 }
 #[test]fn a_duplicate_publication_does_not_count_as_new_evidence(){
  let mut e=KpContinuity::default();let t=at();
  e.observe(t,150,A).unwrap();
  let before=e.clone();
  assert!(e.observe(t,150,A).is_err());
  assert_eq!(e,before);
 }
 #[test]fn predictable_reaudit_is_different_from_unsolicited_measurement(){
  let mut e=KpContinuity::default();let t=at();
  for i in 0..8 { e.observe(t+i*10_800,100+(i as i32)*10,A).unwrap();}
  let mut mind=InquiryMind::default();
  assert_eq!(mind.suggest(&e),Purpose::Audit{epoch:t+7*10_800});
  mind.open(mind.suggest(&e),&e);
  mind.conclude(false);
  assert_eq!(mind.suggest(&e),Purpose::Next{epoch:t+8*10_800});
  assert_eq!(mind.declined,1);
 }
}
