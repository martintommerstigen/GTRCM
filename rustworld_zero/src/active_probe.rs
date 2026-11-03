//! R35: a *represented* Core-owned capability/inquiry experiment.
//! The Core selects probes from live alternative response laws, cannot
//! promote an unsolicited answer or access permission to its own law,
//! and keeps the entire unverified observation chain.
//!
//! CANDIDATE MODEL ONLY: all 16 affine Boolean response maps on 3 probe bits.
//! Neither the model family nor the permission to interrogate a physical
//! system is derived from GTRCM. No claim of verified physical sensor binding.

pub const HYPOTHESES: u16 = 0xFFFF;
pub const MAX_EVIDENCE: usize = 24;
pub const MAX_REQUESTS: u64 = 20;

#[derive(Clone, Debug, PartialEq, Eq)]
pub enum Request {
    Permission { seq: u64, probe: u8 },
    Observation { seq: u64, probe: u8 },
}
impl Request {
    pub fn seq(&self) -> u64 {
        match self {
            Self::Permission {seq,..} | Self::Observation {seq,..} => *seq
        }
    }
    pub fn probe(&self) -> u8 {
        match self {
            Self::Permission {probe,..} | Self::Observation {probe,..} => *probe
        }
    }
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Evidence {
    pub seq: u64,
    pub probe: u8,
    pub answer: u8,
    pub source_claim: String,
}
/// Represents an audit *claim* to one immutable public feed snapshot.
/// A SHA-256 reference is NOT proof that the feed or a magnetometer signed it.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct WitnessLink {
    pub seq:u64,
    pub probe:u8,
    pub answer:u8,
    pub raw_sha256:String,
    pub sample_utc:String,
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct ActiveProbeCore {
    pub allowed: u8,
    pub refused: u8,
    pub unresponsive: u8,
    pub timeouts: u64,
    pub pending: Option<Request>,
    pub issued: u64,
    pub permissions: u64,
    pub denials: u64,
    pub replies: u64,
    pub observations: Vec<Evidence>,
    pub witnesses: Vec<WitnessLink>,
    pub live: u16,
    pub minimum_mismatches: u32,
    pub used_probes: u8,
    pub exhausted: bool,
}
impl Default for ActiveProbeCore {
    fn default() -> Self {
        Self {
            allowed: 0b00000011, // Probe 0 and 1 pre-existing, not authoritative.
            refused: 0, unresponsive: 0, timeouts: 0,
            pending: None, issued: 0,
            permissions: 0, denials: 0, replies: 0,
            observations: Vec::new(), witnesses: Vec::new(), live: HYPOTHESES,
            minimum_mismatches: 0, used_probes: 0, exhausted: false,
        }
    }
}
pub fn model_answer(model: u8, probe: u8) -> u8 {
    // Input 0..7 specifies three physical/represented intervention bits.
    // Model 0..15 specifies constant and three XOR coefficients.
    let mut result = model & 1;
    for bit in 0..3 {
        result ^= ((model >> (bit + 1)) & 1) & ((probe >> bit) & 1);
    }
    result
}
impl ActiveProbeCore {
    pub fn live_count(&self) -> usize { self.live.count_ones() as usize }
    pub fn predict(&self, probe: u8) -> Option<u8> {
        if probe >= 8 {return None}
        let mut candidate=None;
        for h in 0..16u8 {
            if self.live & (1u16 << h) == 0 { continue }
            let y=model_answer(h,probe);
            if candidate.is_some_and(|v| v!=y) { return None }
            candidate=Some(y);
        }
        candidate
    }
    pub fn split(&self, probe: u8) -> usize {
        let zeros=(0..16u8).filter(|h|
            self.live & (1u16 << h) != 0 && model_answer(*h,probe)==0).count();
        zeros.min(self.live_count()-zeros)
    }
    fn best_probe(&self, mask: u8) -> Option<u8> {
        (0..8u8).filter(|p| (mask&(1<<p))!=0)
            .map(|p|(p,self.split(p)))
            .filter(|(_,value)| *value>0)
            .max_by(|(p,s),(q,t)| s.cmp(t).then_with(||q.cmp(p)))
            .map(|(p,_)|p)
    }
    pub fn propose(&self) -> Option<Request> {
        if self.pending.is_some() || self.exhausted ||
            self.issued>=MAX_REQUESTS || self.observations.len()>=8 ||
            self.observations.len()>=MAX_EVIDENCE {return None}
        let unseen_allowed=self.allowed & !self.used_probes & !self.unresponsive;
        let unavailable= !self.allowed & !self.refused & !self.unresponsive;
        if self.live_count()>1 {
            if let Some(p)=self.best_probe(unseen_allowed) {
                return Some(Request::Observation{seq:self.issued,probe:p})
            }
            if let Some(p)=self.best_probe(unavailable) {
                return Some(Request::Permission{seq:self.issued,probe:p})
            }
        }
        // Unique UNDER AN ASSUMED MODEL FAMILY is not established truth.
        // Core still tries a first unused contact to test that family.
        if self.live_count()==1 || self.minimum_mismatches>0 {
            if unseen_allowed!=0 {
                return Some(Request::Observation{
                    seq:self.issued,probe:unseen_allowed.trailing_zeros() as u8})
            }
            if unavailable!=0 {
                return Some(Request::Permission{
                    seq:self.issued,probe:unavailable.trailing_zeros() as u8})
            }
        }
        None
    }
    pub fn open(&mut self, request:Request) -> Result<(),String> {
        if self.pending.is_some() || self.propose()!=Some(request.clone()) {
            return Err("request must originate from Core's current planner".into());
        }
        self.pending=Some(request);
        self.issued+=1;
        Ok(())
    }
    pub fn permission(&mut self, seq:u64, probe:u8, granted:bool, source:&str)
        ->Result<(),String> {
        if !matches!(source,"synthetic"|"local_manual"|"unverified") {
            return Err("no claimed physical attestation for permission".into());
        }
        match &self.pending {
            Some(Request::Permission{seq:s,probe:p}) if *s==seq && *p==probe => (),
            _ => return Err("unsolicited/replayed/off-target permission".into()),
        }
        let bit=1u8<<probe;
        if granted {
            self.allowed|=bit;
            self.permissions+=1;
        } else {
            self.refused|=bit;
            self.denials+=1;
        }
        self.pending=None;
        Ok(())
    }
    pub fn observe(&mut self, seq:u64, probe:u8, answer:u8, source:&str)
        ->Result<(),String> {
        if answer>1 || probe>=8 {return Err("binary response/probe required".into())}
        if !matches!(source,"synthetic"|"local_manual"|"unverified") {
            return Err("unverified source must never impersonate authentication".into());
        }
        match &self.pending {
            Some(Request::Observation{seq:s,probe:p}) if *s==seq && *p==probe => (),
            _=>return Err("unsolicited/replayed/off-target observation".into()),
        }
        if self.allowed&(1<<probe)==0 {return Err("probe is not actually permitted".into())}
        if self.observations.len()>=MAX_EVIDENCE {
            return Err("observation resource limit".into());
        }
        self.observations.push(Evidence{
            seq, probe, answer, source_claim:source.to_string(),
        });
        self.used_probes|=1<<probe;
        self.replies+=1;
        self.pending=None;
        self.refit();
        Ok(())
    }
    /// G11 only. The Core validates the request/record shape, not the
    /// authenticity of the physical source. The external read-only witness
    /// retains the raw HTTPS response for later independent comparison.
    pub fn observe_witness(&mut self,seq:u64,probe:u8,answer:u8,
        digest:&str,sample:&str)->Result<(),String>{
        if digest.len()!=64 || !digest.bytes().all(|x|
            x.is_ascii_digit() || (b'a'..=b'f').contains(&x)){
            return Err("invalid claimed raw sha256 digest".into());
        }
        let t=sample.as_bytes();
        if t.len()!=16 || t[8]!=b'T' || t[15]!=b'Z' ||
           !t.iter().enumerate().all(|(i,b)|i==8||i==15||b.is_ascii_digit()){
            return Err("invalid claimed UTC source timestamp".into());
        }
        self.observe(seq,probe,answer,"unverified")?;
        self.witnesses.push(WitnessLink{
            seq,probe,answer,
            raw_sha256:digest.to_string(),sample_utc:sample.to_string(),
        });
        Ok(())
    }
    fn refit(&mut self) {
        let mut minimum=u32::MAX;
        let mut live=0u16;
        for model in 0..16u8 {
            let mismatches=self.observations.iter()
                .filter(|obs|model_answer(model,obs.probe)!=obs.answer)
                .count() as u32;
            if mismatches<minimum {minimum=mismatches;live=0}
            if mismatches==minimum {live|=1u16<<model}
        }
        self.minimum_mismatches=minimum;
        self.live=live;
    }
    pub fn expire_without_answer(&mut self) {
        if let Some(req)=self.pending.take() {
            self.unresponsive |= 1u8 << req.probe();
            self.timeouts+=1;
        }
    }
    pub fn summary(&self)->String {
        format!("g10_core_owned_active_probe: live={} min_mismatches={} allowed={:08b} refused={:08b} unresponsive={:08b} issued={} answers={} permissions={} denials={} timeouts={} pending={:?} conditional_model_not_truth\n",
            self.live_count(),self.minimum_mismatches,self.allowed,
            self.refused,self.unresponsive,self.issued,self.replies,self.permissions,self.denials,self.timeouts,self.pending)
    }
}

#[cfg(test)]
mod tests {
 use super::*;
 fn respond(c:&mut ActiveProbeCore,model:u8,permit:bool)->bool {
    let Some(req)=c.propose() else{return false};
    c.open(req.clone()).unwrap();
    match req {
        Request::Permission{seq,probe}=>c.permission(seq,probe,permit,"synthetic").unwrap(),
        Request::Observation{seq,probe}=>c.observe(seq,probe,model_answer(model,probe),"synthetic").unwrap(),
    }
    true
 }
 #[test] fn all_sixteen_sealed_affine_worlds_have_out_of_sample_predictions(){
    for model in 0..16u8 {
        let mut core=ActiveProbeCore::default();
        let mut frozen_pre_audit=false;
        for _ in 0..20 {
            if !respond(&mut core,model,true){break}
            if core.replies==4 && !frozen_pre_audit {
                frozen_pre_audit=true;
                assert_eq!(core.live_count(),1);
                assert_eq!(core.minimum_mismatches,0);
                // Four genuinely future inputs have not yet been used to
                // fit the model at this point. They are a sealed evaluation.
                let heldout=(0..8).filter(|p|core.used_probes&(1<<p)==0)
                    .collect::<Vec<_>>();
                assert_eq!(heldout.len(),4);
                for p in heldout {
                    assert_eq!(core.predict(p),Some(model_answer(model,p)));
                }
            }
        }
        assert!(frozen_pre_audit);
        assert_eq!(core.live_count(),1);
        assert_eq!(core.minimum_mismatches,0);
        assert_eq!(core.replies,8);
        assert_eq!(core.permissions,6);
        assert_eq!(core.observations.len(),8);
    }
 }
 #[test] fn denied_new_capabilities_do_not_fabricate_learning(){
    for model in 0..16u8 {
        let mut core=ActiveProbeCore::default();
        for _ in 0..12{if !respond(&mut core,model,false){break}}
        assert_eq!(core.replies,2);
        assert_eq!(core.live_count(),4);
        assert_eq!(core.permissions,0);
        assert_eq!(core.denials,6);
        assert!(core.propose().is_none());
        assert_eq!(core.minimum_mismatches,0);
    }
 }
 #[test] fn unrequested_replayed_and_impostor_answers_refused_without_mutation(){
    let mut core=ActiveProbeCore::default();
    let before=core.clone();
    assert!(core.observe(0,0,1,"synthetic").is_err());
    assert_eq!(core,before);
    let req=core.propose().unwrap();
    core.open(req).unwrap();
    let pending=core.clone();
    assert!(core.observe(0,2,1,"synthetic").is_err());
    assert!(core.observe(0,0,1,"noaa").is_err());
    assert!(core.permission(0,0,true,"synthetic").is_err());
    assert_eq!(core,pending);
    core.observe(0,0,0,"synthetic").unwrap();
    assert!(core.observe(0,0,1,"synthetic").is_err());
 }
 #[test] fn model_prior_can_fail_on_nonlinear_unseen_contacts(){
    let mut core=ActiveProbeCore::default();
    let hidden=|p:u8|model_answer(13,p)^(((p&1)!=0 && (p&2)!=0) as u8);
    for _ in 0..20 {
        let Some(req)=core.propose() else{break};
        core.open(req.clone()).unwrap();
        match req {
            Request::Permission{seq,probe}=>core.permission(seq,probe,true,"synthetic").unwrap(),
            Request::Observation{seq,probe}=>core.observe(seq,probe,hidden(probe),"synthetic").unwrap(),
        }
    }
    assert_eq!(core.replies,8);
    // The first four training responses match an affine hypothesis.
    // Later previously-unseen probes disconfirm that hypothesis family.
    assert!(core.minimum_mismatches>=1);
    assert!(core.live_count()>=1);
    assert_eq!(core.observations.len(),8);
 }
 #[test] fn exact_model_prediction_can_be_corrected_but_source_is_only_claim(){
    let mut core=ActiveProbeCore::default();
    core.open(core.propose().unwrap()).unwrap();
    core.observe(0,0,0,"synthetic").unwrap();
    assert_eq!(core.live_count(),8);
    let old=core.predict(0);
    // Contradictory repetition is not allowed as a unsolicited physical
    // observation: a new explicit Core-owned audit would be needed.
    assert_eq!(old,Some(0));
    assert!(core.observe(0,0,1,"synthetic").is_err());
 }
}
