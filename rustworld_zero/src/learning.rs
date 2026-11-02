//! Falkor R68: a finite, non-oracular, event-sourced correction process.
//! Not a fundamental physics model, sentience test, or physical source authenticator.
//! Four explicitly assumed context depths compete by errors on *arriving* symbols.
//! An unverified symbol is never a privileged Core field or command.
use std::collections::BTreeMap;
pub const CONTEXTS: usize = 4;
pub const MAX_STREAMS: usize = 16;
pub const WINDOW: usize = 128;

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Stream {
    pub next_seq: u64,
    pub history: Vec<String>,
    pub penalties: [u32; CONTEXTS],
    pub preferred: usize,
    pub revisions: u64,
    pub missed: u64,
    pub origin_claim: String,
    pub last_surprise: bool,
}
impl Stream {
    fn new(origin: &str) -> Self {
        Self { next_seq: 0, history: Vec::new(), penalties: [0; CONTEXTS],
               preferred: 0, revisions: 0, missed: 0,
               origin_claim: origin.to_string(), last_surprise: false }
    }
    /// All candidate priors/contexts are an explicit REP, not discovered ontology.
    fn proposal(&self, depth: usize) -> Option<(String, usize, usize)> {
        if self.history.len() < depth || depth >= CONTEXTS { return None; }
        let n = self.history.len();
        let suffix = &self.history[n-depth..n];
        let mut votes: BTreeMap<&str, usize> = BTreeMap::new();
        for i in depth..n {
            if &self.history[i-depth..i] == suffix {
                *votes.entry(self.history[i].as_str()).or_default() += 1;
            }
        }
        let total = votes.values().sum();
        let winner = votes.into_iter().max_by(|a,b|a.1.cmp(&b.1)
                          .then_with(||b.0.cmp(a.0)))?;
        Some((winner.0.to_string(), winner.1, total))
    }
    pub fn prediction(&self) -> Option<String> {
        self.proposal(self.preferred).map(|x|x.0)
    }
    pub fn curiosity(&self) -> &'static str {
        // A bounded, explicit investigative heuristic. Not autonomous sensor invention.
        if self.history.len()<8 { "INSPECT" }
        else if let Some((_,count,total))=self.proposal(self.preferred) {
            if total<4 || count*3<total*2 { "INSPECT" } else { "REST" }
        } else { "INSPECT" }
    }
}
#[derive(Clone, Debug, PartialEq, Eq, Default)]
pub struct LearningCore {
    pub streams: BTreeMap<String, Stream>,
    pub corrections: u64,
    pub surprises: u64,
}
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Observation {
    pub predicted: Option<String>,
    pub changed_model: bool,
    pub surprised: bool,
    pub preferred: usize,
    pub inquiry: String,
}
impl LearningCore {
    pub fn observe(&mut self, stream:&str, sequence:u64, symbol:&str, origin:&str)
      -> Result<Observation,String> {
        if stream.is_empty() || stream.len()>48 || symbol.is_empty()
            || symbol.len()>48 || origin.is_empty() || origin.len()>48
            || ![stream,symbol,origin].iter().all(|v|
               v.bytes().all(|b|b.is_ascii_alphanumeric() || b==b'_')) {
            return Err("bad experimental symbol/source/stream token".into());
        }
        // Never elevate a name that claims physical source authority.
        if origin!="local_manual" && origin!="synthetic" && origin!="unverified" {
            return Err("only synthetic/local/unverified observations: no attestation".into());
        }
        if !self.streams.contains_key(stream) && self.streams.len()>=MAX_STREAMS {
            return Err("learning stream budget exceeded".into());
        }
        let previous=self.streams.get(stream);
        let next=previous.map(|v|v.next_seq).unwrap_or(0);
        if sequence!=next { return Err("sequence replay or gap refused".into()); }
        if next==u64::MAX { return Err("stream exhausted sequence range".into()); }
        let original=self.streams.entry(stream.to_string())
            .or_insert_with(||Stream::new(origin));
        // Source change is allowed as an explicitly recorded untrusted claim.
        original.origin_claim=origin.to_string();
        let predicted=original.prediction();
        let surprised=predicted.as_deref().map(|v|v!=symbol).unwrap_or(true);
        let old_preferred=original.preferred;
        let options=(0..CONTEXTS).map(|d|original.proposal(d)
                                         .map(|(p,_,_)|p)).collect::<Vec<_>>();
        // Properly score each candidate against the *new*, previously unseen event.
        for depth in 0..CONTEXTS {
            let charge=match &options[depth] {
                Some(p) if p==symbol=>0,
                Some(_)=>24,
                None=>12,
            };
            original.penalties[depth]=original.penalties[depth].saturating_mul(7)/8
                                      + charge + depth as u32;
        }
        original.preferred=(0..CONTEXTS)
            .min_by_key(|&d|(original.penalties[d],d)).unwrap();
        let changed_model=original.preferred!=old_preferred;
        if changed_model {
            original.revisions+=1;self.corrections+=1;
        }
        if surprised {original.missed+=1;self.surprises+=1;}
        original.last_surprise=surprised;
        original.history.push(symbol.to_string());
        if original.history.len()>WINDOW {original.history.remove(0);}
        original.next_seq+=1;
        Ok(Observation {predicted,changed_model,surprised,
                         preferred:original.preferred,
                         inquiry:original.curiosity().into()})
    }
    pub fn summary(&self) -> String {
        let mut out=format!("learn_streams={} corrections={} surprises={}\n",
                         self.streams.len(),self.corrections,self.surprises);
        for (name,s) in &self.streams {
            out.push_str(&format!("learn:{} seen={} depth={} revisions={} missed={} next={:?} inquiry={} origin_claim={}\n",
                name,s.next_seq,s.preferred,s.revisions,s.missed,s.prediction(),
                s.curiosity(),s.origin_claim));
        }
        out
    }
}
#[cfg(test)] mod tests {
use super::*;
#[test] fn learns_and_revises_without_future_oracle() {
 let mut c=LearningCore::default();
 for (i,x) in (0..320).map(|i|["a","b","b","a"][i%4]).enumerate(){
  c.observe("local",i as u64,x,"synthetic").unwrap();
 }
 let first=c.streams["local"].prediction();
 assert!(first.is_some());
 let mut misses=0;
 for i in 0..160 {
  let expected=["a","b"][i%2];
  let predicted=c.streams["local"].prediction();
  if predicted.as_deref()!=Some(expected){misses+=1;}
  c.observe("local",(320+i) as u64,expected,"synthetic").unwrap();
 }
 assert!(misses<45,"failed to adjust to a changed pattern: {misses}");
 assert!(c.corrections>0);
 assert_eq!(c.streams["local"].next_seq,480);
}
#[test] fn source_attestation_and_replay_never_implicit() {
 let mut c=LearningCore::default();
 c.observe("s",0,"x","local_manual").unwrap();
 let before=c.clone();
 assert!(c.observe("s",0,"y","local_manual").is_err());
 assert!(c.observe("s",2,"y","local_manual").is_err());
 assert!(c.observe("s",1,"y","noaa").is_err());
 assert_eq!(c,before);
 assert!(c.observe("s",1,"y","unverified").is_ok());
 assert_eq!(c.streams["s"].origin_claim,"unverified");
}
#[test] fn bounded_unknown_symbols_and_streams() {
 let mut c=LearningCore::default();
 for i in 0..MAX_STREAMS {
  c.observe(&format!("s{i}"),0,"new_symbol","synthetic").unwrap();
 }
 assert!(c.observe("overflow",0,"z","synthetic").is_err());
 for i in 1..500 { c.observe("s0",i,"another","synthetic").unwrap(); }
 assert_eq!(c.streams["s0"].history.len(),WINDOW);
 assert!(c.streams["s0"].prediction().is_some());
}
#[test] fn noise_can_cause_changes_not_learning_proof() {
 let mut c=LearningCore::default();
 let mut state=2602u64;
 for i in 0..240u64 {
  state^=state<<13;state^=state>>7;state^=state<<17;
  c.observe("noise",i,if state&1==0{"yes"}else{"no"},"synthetic").unwrap();
 }
 // A history of corrections and even hypothesis switches is not a proof
 // of learning a real causal regularity: the generator was a pseudo-RNG.
 assert_eq!(c.streams["noise"].next_seq,240);
 assert!(c.surprises>0);
}
}