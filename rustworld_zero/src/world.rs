//! RustWorld Zero: an event-constituted world, not a model of pre-existing things.
//! Rules are explicit experimental choices, NOT derived fundamental laws.
//! A stable node ID is a handle for provenance, NOT a soul, credential or ontology.
use crate::hash::hash;
use crate::learning::LearningCore;
use crate::continuity::{KpContinuity,EvidenceOutcome,parse_r71_nonce};
use crate::discrimination::{InquiryMind,Purpose};
use crate::active_probe::{ActiveProbeCore,Request};
use crate::analogy::{AnalogyLedger,AuditTarget,audit_capability,minimal_audit_upgrade_plan,pair_graph_consistent,pair_transfer,error_explanations_up_to_budget};
use crate::temporal::{TemporalContinuityLedger,TemporalExplanationSet,TemporalExplanationState,Pair};
use std::collections::{BTreeMap,BTreeSet};

pub const REGIONS:[&str;6]=["ocean","shore","forest","mountain","river","marsh"];
const LIGHT:[i32;6]=[380,790,340,200,610,500];
const FLOW:[i32;6]=[920,710,380,800,660,400];
const SHELTER:[i32;6]=[100,350,830,450,620,700];
const MAX_NODES:usize=10;
fn clamp(x:i32)->i32{x.clamp(0,1000)}
fn safe_token(s:&str)->bool{
    !s.is_empty()&&s.len()<=48&&s.bytes().all(|b|b.is_ascii_alphanumeric()||b==b'_')
}
fn num(v:&str)->Result<i32,String>{v.parse::<i32>().map_err(|_|"invalid numeric argument".into())}
fn uid(v:&str)->Result<u128,String>{v.parse::<u128>().map_err(|_|"invalid id".into())}
fn pair_key(a:&str,b:&str)->(String,String){
    if a<b{(a.to_string(),b.to_string())}else{(b.to_string(),a.to_string())}
}
fn r63_nonce_index(nonce:&str)->Option<(String,u64)>{
    let v=nonce.split('_').collect::<Vec<_>>();
    if v.len()!=3 || v[0]!="r63" || v[1].len()!=24 || v[2].len()!=3
       || !v[1].bytes().all(|b|b.is_ascii_digit()||(b'a'..=b'f').contains(&b))
       || !v[2].bytes().all(|b|b.is_ascii_digit()) {return None;}
    let idx=v[2].parse::<u64>().ok()?;
    if idx==0 {return None;}
    Some((format!("kp_{}",v[1]),idx-1))
}
fn g5_denial_nonce_index(nonce:&str)->Option<(String,u64,u64)> {
    let v=nonce.split('_').collect::<Vec<_>>();
    if v.len()!=4 || v[0]!="deny" || v[1].len()!=24 ||
       v[2].len()!=3 || v[3].is_empty() || v[3].len()>16 ||
       !v[1].bytes().all(|b|b.is_ascii_digit()||(b'a'..=b'f').contains(&b)) ||
       !v[2].bytes().all(|b|b.is_ascii_digit()) ||
       !v[3].bytes().all(|b|b.is_ascii_digit()) {return None;}
    let idx=v[2].parse::<u64>().ok()?;
    if idx==0{return None;}
    Some((format!("kp_{}",v[1]),idx-1,v[3].parse::<u64>().ok()?))
}

#[derive(Clone,Debug,PartialEq,Eq)]
pub struct Node {
    pub id:u128,pub label:String,pub mature:bool,pub region:usize,
    pub energy:i32,pub coherence:i32,pub trust:i32,pub curiosity:i32,
    pub memory:[i32;6],pub visits:[u32;6],pub accepts:u64,
    pub declines:u64,pub senses:u64,pub last_difference:i32,
}
#[derive(Clone,Debug)]
pub struct Offer{pub source:String,pub target:String,pub channel:String,
                 pub amount:i32,pub nonce:String}
/// A Core-originated, revocable request; no SKIN or physical authority.
#[derive(Clone,Debug,PartialEq,Eq)]
pub struct Inquiry{pub expected_seq:u64,pub stream:Option<String>,pub opened_cycle:u64}
#[derive(Clone,Debug,PartialEq,Eq)]
pub struct AnalogyPairInquiry{
    pub family:String,pub event_id:String,pub a:String,pub b:String,
    pub target:AuditTarget,pub opened_cycle:u64,
}
#[derive(Clone,Debug,PartialEq,Eq)]
pub struct TemporalPairInquiry{
    pub pair:Pair,pub opened_cycle:u64,
}
#[derive(Clone,Debug)]
pub struct World{
    pub policy_version:u32,pub event_index:u64,pub cycles:u64,pub nodes:Vec<Node>,
    pub pending:Vec<Offer>,pub used_nonces:BTreeSet<String>,
    pub external_field:i32,pub probes:u64,pub births:u64,
    /// V3-only finite landscape reservoirs and explicitly accounted inflow/sinks.
    pub region_resources:[i32;6],pub external_energy_in:i64,
    pub dissipated_energy:i64,pub rest_events:u64,
    pub last_outcomes:Vec<String>,
    pub learning:LearningCore,
    pub inquiry:Option<Inquiry>,pub inquiry_stream:Option<String>,
    pub inquiries:u64,pub inquiry_denials:u64,pub silences:u64,
    pub next_inquiry_cycle:u64,
    pub continuity:KpContinuity,
    pub tested_cut:Option<i32>,
    pub inquiry_mind:InquiryMind,
    pub analogy:Option<AnalogyLedger>,
    pub analogy_pending:BTreeMap<(String,String),BTreeMap<String,u8>>,
    pub analogy_pair_edges:BTreeMap<String,BTreeMap<(String,String),u8>>,
    pub analogy_pair_forbidden:BTreeMap<String,BTreeSet<(String,String)>>,
    pub analogy_pair_inquiry:Option<AnalogyPairInquiry>,
    pub analogy_pair_requests:u64,
    pub analogy_pair_declines:u64,
    pub analogy_pair_timeouts:u64,
    pub analogy_pair_conflicts:u64,
    pub analogy_localized_bad:Option<(String,String)>,
    pub analogy_budget1_explanations:usize,
    pub analogy_budget2_explanations:usize,
    pub next_analogy_cycle:u64,
    pub analogy_pair_complete:bool,
    pub active_probe:ActiveProbeCore,
    pub active_probe_open_cycle:u64,
    pub temporal_bridge:Option<TemporalContinuityLedger>,
    pub temporal_budget:Option<usize>,
    pub temporal_inquiry:Option<TemporalPairInquiry>,
    pub temporal_requests:u64,
    pub temporal_declines:u64,
    pub temporal_timeouts:u64,
    pub temporal_unresponsive:BTreeMap<Pair,u64>,
    pub temporal_cooldown:BTreeSet<Pair>,
    pub temporal_complete:bool,
    pub temporal_premise_sensitive:bool,
    pub next_temporal_cycle:u64,
}
impl World {
    pub fn empty()->Self{Self{policy_version:0,event_index:0,cycles:0,nodes:vec![],pending:vec![],
        used_nonces:BTreeSet::new(),external_field:0,probes:0,births:0,
        region_resources:[0;6],external_energy_in:0,dissipated_energy:0,
        rest_events:0,last_outcomes:vec![],learning:LearningCore::default(),
        inquiry:None,inquiry_stream:None,inquiries:0,inquiry_denials:0,silences:0,
        next_inquiry_cycle:0,continuity:KpContinuity::default(),tested_cut:None,
        inquiry_mind:InquiryMind::default(),analogy:None,
        analogy_pending:BTreeMap::new(),analogy_pair_edges:BTreeMap::new(),
        analogy_pair_forbidden:BTreeMap::new(),analogy_pair_inquiry:None,
        analogy_pair_requests:0,analogy_pair_declines:0,analogy_pair_timeouts:0,
        analogy_pair_conflicts:0,analogy_localized_bad:None,
        analogy_budget1_explanations:0,analogy_budget2_explanations:0,
        next_analogy_cycle:0,analogy_pair_complete:false,
        active_probe:ActiveProbeCore::default(),active_probe_open_cycle:0,
        temporal_bridge:None,temporal_budget:None,
        temporal_inquiry:None,temporal_requests:0,temporal_declines:0,
        temporal_timeouts:0,temporal_unresponsive:BTreeMap::new(),
        temporal_cooldown:BTreeSet::new(),temporal_complete:false,
        temporal_premise_sensitive:false,next_temporal_cycle:0}}
    pub fn initial_record(ids:&[u128;4])->String{
        format!("G;{};{};{};{}",ids[0],ids[1],ids[2],ids[3])
    }
    pub fn initial_record_v2(ids:&[u128;4])->String{
        format!("G2;{};{};{};{}",ids[0],ids[1],ids[2],ids[3])
    }
    pub fn initial_record_v3(ids:&[u128;4])->String{
        format!("G3;{};{};{};{}",ids[0],ids[1],ids[2],ids[3])
    }
    pub fn initial_record_v4(ids:&[u128;4])->String{
        format!("G4;{};{};{};{}",ids[0],ids[1],ids[2],ids[3])
    }
    pub fn initial_record_v5(ids:&[u128;4])->String{
        format!("G5;{};{};{};{}",ids[0],ids[1],ids[2],ids[3])
    }
    pub fn initial_record_v6(ids:&[u128;4])->String{
        format!("G6;{};{};{};{}",ids[0],ids[1],ids[2],ids[3])
    }
    pub fn initial_record_v7(ids:&[u128;4])->String{
        format!("G7;{};{};{};{}",ids[0],ids[1],ids[2],ids[3])
    }
    pub fn initial_record_v8(ids:&[u128;4])->String{
        format!("G8;{};{};{};{}",ids[0],ids[1],ids[2],ids[3])
    }
    pub fn initial_record_v9(ids:&[u128;4])->String{
        format!("G9;{};{};{};{}",ids[0],ids[1],ids[2],ids[3])
    }
    pub fn initial_record_v10(ids:&[u128;4])->String{
        format!("G10;{};{};{};{}",ids[0],ids[1],ids[2],ids[3])
    }
    pub fn initial_record_v11(ids:&[u128;4])->String{
        format!("G11;{};{};{};{}",ids[0],ids[1],ids[2],ids[3])
    }
    pub fn initial_record_v12(ids:&[u128;4])->String{
        format!("G12;{};{};{};{}",ids[0],ids[1],ids[2],ids[3])
    }
    pub fn initial_record_v13(ids:&[u128;4])->String{
        format!("G13;{};{};{};{}",ids[0],ids[1],ids[2],ids[3])
    }
    pub fn temporal_answer_record(a:&str,b:&str,changed:u8,provenance:&str)->Result<String,String>{
        for token in [a,b,provenance]{if !safe_token(token){return Err("unsafe temporal answer token".into())}}
        if a==b||changed>1{return Err("invalid temporal answer".into())}
        Ok(format!("TA;{};{};{};{}",a,b,changed,provenance))
    }
    pub fn temporal_inquiry_decline_record(a:&str,b:&str,provenance:&str)->Result<String,String>{
        for token in [a,b,provenance]{if !safe_token(token){return Err("unsafe temporal decline token".into())}}
        if a==b{return Err("invalid temporal inquiry decline".into())}
        Ok(format!("TX;{};{};{}",a,b,provenance))
    }
    pub fn temporal_open_record(from_epoch:&str,to_epoch:&str,budget:usize)->Result<String,String>{
        if !safe_token(from_epoch)||!safe_token(to_epoch)||from_epoch==to_epoch{
            return Err("invalid temporal epoch ids".into())
        }
        if budget>8{return Err("temporal audit-error budget exceeds research cap".into())}
        Ok(format!("TB;{};{};{}",from_epoch,to_epoch,budget))
    }
    pub fn temporal_report_record(a:&str,b:&str,changed:u8,provenance:&str)->Result<String,String>{
        for token in [a,b,provenance]{if !safe_token(token){return Err("unsafe temporal token".into())}}
        if a==b||changed>1{return Err("invalid temporal report".into())}
        Ok(format!("TR;{};{};{};{}",a,b,changed,provenance))
    }
    pub fn temporal_decline_record(a:&str,b:&str,provenance:&str)->Result<String,String>{
        for token in [a,b,provenance]{if !safe_token(token){return Err("unsafe temporal token".into())}}
        if a==b{return Err("invalid temporal decline".into())}
        Ok(format!("TD;{};{};{}",a,b,provenance))
    }
    pub fn analogy_pair_answer_record(
        family:&str,event_id:&str,a:&str,report_a:u8,b:&str,report_b:u8,provenance:&str
    )->Result<String,String>{
        for s in [family,event_id,a,b,provenance]{
            if !safe_token(s){return Err("unsafe pair analogy token".into())}
        }
        if a==b || report_a>1 || report_b>1{return Err("invalid pair analogy answer".into())}
        Ok(format!("AR;{family};{event_id};{a};{report_a};{b};{report_b};{provenance}"))
    }
    pub fn analogy_pair_decline_record(
        family:&str,event_id:&str,a:&str,b:&str,provenance:&str
    )->Result<String,String>{
        for s in [family,event_id,a,b,provenance]{
            if !safe_token(s){return Err("unsafe pair analogy token".into())}
        }
        if a==b{return Err("invalid pair analogy decline".into())}
        Ok(format!("AD;{family};{event_id};{a};{b};{provenance}"))
    }
    pub fn analogy_record(family:&str,event_id:&str,node:&str,report:u8,provenance:&str)->Result<String,String>{
        for s in [family,event_id,node,provenance]{
            if !safe_token(s){return Err("unsafe analogy token".into())}
        }
        if report>1{return Err("binary analogy report required".into())}
        Ok(format!("A;{family};{event_id};{node};{report};{provenance}"))
    }
    pub fn offer_record(source:&str,target:&str,channel:&str,amount:i32,nonce:&str)->Result<String,String>{
        for s in [source,target,channel,nonce]{if !safe_token(s){return Err("unsafe field token".into())}}
        if !(-1000..=1000).contains(&amount){return Err("out of declared telemetry range".into())}
        Ok(format!("O;{source};{target};{channel};{amount};{nonce}"))
    }
    pub fn witness_record(target:&str,mode:&str)->Result<String,String>{
        if !safe_token(target)||!matches!(mode,"gentle"|"strong"){return Err("invalid probe".into())}
        Ok(format!("W;{target};{mode}"))
    }
    pub fn apply(&mut self,body:&str)->Result<(),String>{
        if body.len()>320||body.contains('\n'){return Err("oversized event".into())}
        let v:Vec<&str>=body.split(';').collect();
        match v.as_slice(){
            ["G",a,b,c,d] | ["G2",a,b,c,d] | ["G3",a,b,c,d] | ["G4",a,b,c,d] | ["G5",a,b,c,d] | ["G6",a,b,c,d] | ["G7",a,b,c,d] | ["G8",a,b,c,d] | ["G9",a,b,c,d] | ["G10",a,b,c,d] | ["G11",a,b,c,d] | ["G12",a,b,c,d] | ["G13",a,b,c,d]=>{
                // Validate everything BEFORE mutating Core, including
                // direct World::apply callers outside the Journal wrapper.
                if self.event_index!=0||!self.nodes.is_empty(){return Err("second genesis denied".into())}
                let ids=[uid(a)?,uid(b)?,uid(c)?,uid(d)?];
                if ids.iter().any(|x|*x==0)||ids.iter().collect::<BTreeSet<_>>().len()!=4{
                    return Err("duplicate/zero genesis identity".into())
                }
                self.policy_version=match v[0]{"G2"=>2,"G3"=>3,"G4"=>4,"G5"=>5,"G6"=>6,"G7"=>7,"G8"=>8,"G9"=>9,"G10"=>10,"G11"=>11,"G12"=>12,"G13"=>13,_=>1};
                if self.policy_version>=3{self.region_resources=[4000;6];}
                let names=["mentor_ro","mentor_lek","spire_1","spire_2"];
                for (i,(label,id)) in names.iter().zip(ids).enumerate(){
                    let mature=i<2;
                    self.nodes.push(Node{id,label:label.to_string(),mature,region:if mature{1}else{2},
                        energy:if mature{850}else{650},
                        coherence:if mature{830}else{470},
                        trust:if mature{750}else{340},
                        curiosity:if mature{380}else{750},
                        memory:[500;6],visits:[0;6],accepts:0,declines:0,senses:0,
                        last_difference:0});
                }
                if self.policy_version>=8{
                    let labels=self.nodes.iter().map(|n|n.label.clone()).collect::<Vec<_>>();
                    self.analogy=Some(AnalogyLedger::new(labels)?);
                }
                self.last_outcomes=vec!["genesis-created-four-handles-not-physical-beginnings".into()];
            }
            ["TB",from_epoch,to_epoch,budget]=>{
                if self.policy_version!=12 && self.policy_version!=13{
                    return Err("temporal bridge requires opt-in G12/G13".into())
                }
                if self.policy_version==13 && self.active_probe.pending.is_some(){
                    return Err("finish active witness inquiry before opening G13 temporal bridge".into())
                }
                if self.temporal_bridge.is_some(){return Err("temporal bridge already open".into())}
                if !safe_token(from_epoch)||!safe_token(to_epoch)||from_epoch==to_epoch{
                    return Err("invalid temporal epoch ids".into())
                }
                let budget=budget.parse::<usize>().map_err(|_|"invalid temporal budget")?;
                if budget>8{return Err("temporal audit-error budget exceeds research cap".into())}
                let labels=self.nodes.iter().map(|n|n.label.clone()).collect::<Vec<_>>();
                self.temporal_bridge=Some(TemporalContinuityLedger::new(
                    from_epoch.to_string(),to_epoch.to_string(),labels)?);
                self.temporal_budget=Some(budget);
                self.last_outcomes=vec![format!(
                    "G12_TEMPORAL_BRIDGE_OPEN:from={}:to={}:budget={}:MODEL_PREMISE_NOT_IDENTITY_PROOF",
                    from_epoch,to_epoch,budget)];
            }
            ["TA",a,b,changed,provenance]=>{
                if self.policy_version!=13{return Err("Core-owned temporal answer requires G13".into())}
                if !safe_token(a)||!safe_token(b)||!safe_token(provenance){
                    return Err("invalid temporal answer field".into())
                }
                let changed=changed.parse::<u8>().map_err(|_|"invalid temporal changed bit")?;
                if changed>1{return Err("binary temporal answer required".into())}
                let pending=self.temporal_inquiry.clone()
                    .ok_or_else(||"no Core-owned temporal inquiry".to_string())?;
                if pair_key(a,b)!=pending.pair{
                    return Err("off-target temporal answer".into())
                }
                let bridge=self.temporal_bridge.as_mut()
                    .ok_or_else(||"no temporal bridge open".to_string())?;
                bridge.observe(a,b,changed,provenance.to_string())?;
                self.temporal_cooldown.remove(&pending.pair);
                self.temporal_inquiry=None;
                self.next_temporal_cycle=self.cycles+1;
                let budget=self.temporal_budget.ok_or_else(||"missing temporal budget".to_string())?;
                let e=bridge.explanation_set(budget)?;
                self.last_outcomes=vec![format!(
                    "G13_TEMPORAL_ANSWER_ACCEPTED:edge={}-{}:changed={}:state={:?}:candidates={}:UNIQUE_REMAINS_PROVISIONAL_WHILE_CHALLENGE_EXISTS",
                    pending.pair.0,pending.pair.1,changed,e.state,e.candidates.len())];
            }
            ["TX",a,b,provenance]=>{
                if self.policy_version!=13{return Err("Core-owned temporal decline requires G13".into())}
                if !safe_token(a)||!safe_token(b)||!safe_token(provenance){
                    return Err("invalid temporal decline field".into())
                }
                let pending=self.temporal_inquiry.clone()
                    .ok_or_else(||"no Core-owned temporal inquiry".to_string())?;
                if pair_key(a,b)!=pending.pair{
                    return Err("off-target temporal decline".into())
                }
                let bridge=self.temporal_bridge.as_mut()
                    .ok_or_else(||"no temporal bridge open".to_string())?;
                bridge.decline(a,b)?;
                self.temporal_declines+=1;
                self.temporal_cooldown.remove(&pending.pair);
                self.temporal_inquiry=None;
                self.next_temporal_cycle=self.cycles+1;
                self.last_outcomes=vec![format!(
                    "G13_TEMPORAL_INQUIRY_DECLINED:edge={}-{}:provenance={}:NO_REPORT_CREATED",
                    pending.pair.0,pending.pair.1,provenance)];
            }
            ["TR",a,b,changed,provenance]=>{
                if self.policy_version!=12{return Err("manual temporal report requires G12".into())}
                if !safe_token(a)||!safe_token(b)||!safe_token(provenance){
                    return Err("invalid temporal report field".into())
                }
                let changed=changed.parse::<u8>().map_err(|_|"invalid temporal changed bit")?;
                let bridge=self.temporal_bridge.as_mut()
                    .ok_or_else(||"no temporal bridge open".to_string())?;
                bridge.observe(a,b,changed,provenance.to_string())?;
                let budget=self.temporal_budget.ok_or_else(||"missing temporal budget".to_string())?;
                let e=bridge.explanation_set(budget)?;
                self.last_outcomes=vec![format!(
                    "G12_TEMPORAL_REPORT_STORED:edge={}-{}:changed={}:state={:?}:candidates={}:BUDGET_PREMISE={}",
                    a,b,changed,e.state,e.candidates.len(),budget)];
            }
            ["TD",a,b,provenance]=>{
                if self.policy_version!=12{return Err("temporal decline requires opt-in G12".into())}
                if !safe_token(a)||!safe_token(b)||!safe_token(provenance){
                    return Err("invalid temporal decline field".into())
                }
                let bridge=self.temporal_bridge.as_mut()
                    .ok_or_else(||"no temporal bridge open".to_string())?;
                bridge.decline(a,b)?;
                self.last_outcomes=vec![format!(
                    "G12_TEMPORAL_AUDIT_DECLINED:edge={}-{}:provenance={}:NO_CONTINUITY_REPORT_CREATED",
                    a,b,provenance)];
            }
            ["PW",seq,probe,answer,digest,sample]=>{
                if self.policy_version!=11 && self.policy_version!=12 && self.policy_version!=13{
                    return Err("witness-linked answer requires opt-in G11/G12/G13".into())
                }
                let seq=seq.parse::<u64>().map_err(|_|"invalid witness sequence")?;
                let probe=probe.parse::<u8>().map_err(|_|"invalid witness probe")?;
                let answer=answer.parse::<u8>().map_err(|_|"invalid witness answer")?;
                self.active_probe.observe_witness(seq,probe,answer,digest,sample)?;
                self.last_outcomes=vec![format!(
                    "G11_UNVERIFIED_PUBLIC_HTTPS_WITNESS:seq={}:probe={}:raw_sha256={}:sample={}:model_mismatch={}:NOT_INSTRUMENT_ATTESTATION",
                    seq,probe,digest,sample,self.active_probe.minimum_mismatches)];
            }
            ["P11G",seq,probe,decision]=>{
                if self.policy_version!=11 && self.policy_version!=12 && self.policy_version!=13{
                    return Err("witness-permission requires opt-in G11/G12/G13".into())
                }
                let seq=seq.parse::<u64>().map_err(|_|"invalid permission sequence")?;
                let probe=probe.parse::<u8>().map_err(|_|"invalid permission probe")?;
                let allow=match *decision {
                    "allow"=>true,"deny"=>false,
                    _=>return Err("invalid permission value".into()),
                };
                // This records only offered API capability, not verified
                // independent physical hardware or instrument signature.
                self.active_probe.permission(seq,probe,allow,"unverified")?;
                self.last_outcomes=vec![format!(
                    "G11_UNVERIFIED_SOURCE_ACCESS:{}:probe={}:NOT_SENSOR_PERMISSION",
                    if allow{"ALLOW"}else{"DENY"},probe)];
            }
            ["PA",seq,probe,answer,origin]=>{
                if self.policy_version!=10 {
                    return Err("active probe answer requires opt-in G10 world".into())
                }
                let n=seq.parse::<u64>().map_err(|_|"bad active probe sequence")?;
                let p=probe.parse::<u8>().map_err(|_|"bad active probe id")?;
                let y=answer.parse::<u8>().map_err(|_|"bad active probe answer")?;
                self.active_probe.observe(n,p,y,origin)?;
                self.last_outcomes=vec![format!(
                    "G10_UNVERIFIED_PROBE_CONSEQUENCE:probe={}:source_claim={}:live={}:minimum_mismatches={}:NOT_ABSOLUTE_TRUTH",
                    p,origin,self.active_probe.live_count(),
                    self.active_probe.minimum_mismatches)];
            }
            ["PG",seq,probe,decision,origin]=>{
                if self.policy_version!=10 {
                    return Err("probe permission requires opt-in G10 world".into())
                }
                let n=seq.parse::<u64>().map_err(|_|"bad permission sequence")?;
                let p=probe.parse::<u8>().map_err(|_|"bad permission probe")?;
                let grant=match *decision {
                    "allow"=>true,"deny"=>false,
                    _=>return Err("permission must be allow or deny".into()),
                };
                self.active_probe.permission(n,p,grant,origin)?;
                self.last_outcomes=vec![format!(
                    "G10_UNVERIFIED_CAPABILITY_PERMISSION:{}:probe={}:NOT_SENSOR_ATTESTATION",
                    if grant{"ALLOW"}else{"DENY"},p)];
            }
            ["AR",family,event_id,a,report_a,b,report_b,provenance]=>{
                if self.policy_version!=9{return Err("pair analogy answer requires opt-in G9 world".into())}
                if ![family,event_id,a,b,provenance].iter().all(|x|safe_token(x)){
                    return Err("invalid pair analogy field".into())
                }
                let va=report_a.parse::<u8>().map_err(|_|"invalid pair report")?;
                let vb=report_b.parse::<u8>().map_err(|_|"invalid pair report")?;
                if va>1||vb>1||a==b{return Err("invalid pair analogy answer".into())}
                let expected=self.analogy_pair_inquiry.clone()
                    .ok_or_else(||"no Core-owned pair inquiry".to_string())?;
                if expected.family!=*family || expected.event_id!=*event_id ||
                   pair_key(&expected.a,&expected.b)!=pair_key(a,b){
                    return Err("off-target pair analogy answer".into())
                }
                let labels=self.nodes.iter().map(|n|n.label.clone()).collect::<Vec<_>>();
                if !labels.iter().any(|n|n==a)||!labels.iter().any(|n|n==b){
                    return Err("unknown pair analogy node".into())
                }
                let key=pair_key(a,b);
                let mut proposed=self.analogy_pair_edges.clone();
                let family_edges=proposed.entry(family.to_string()).or_default();
                if family_edges.contains_key(&key){return Err("pair analogy edge already observed".into())}
                let was_consistent=pair_graph_consistent(&labels,family_edges)?;
                family_edges.insert(key.clone(),va^vb);
                let consistent=pair_graph_consistent(&labels,family_edges)?;
                self.analogy_pair_edges=proposed;
                if was_consistent && !consistent{self.analogy_pair_conflicts+=1;}
                self.analogy_pair_inquiry=None;
                self.next_analogy_cycle=self.cycles+1;
                self.last_outcomes=vec![format!(
                    "G9_PAIR_AUDIT_ACCEPTED:family={}:event={}:edge={}-{}:consistent={}:RELATION_NOT_ABSOLUTE_TRUTH",
                    family,event_id,key.0,key.1,consistent)];
            }
            ["AD",family,event_id,a,b,provenance]=>{
                if self.policy_version!=9{return Err("pair analogy decline requires opt-in G9 world".into())}
                if ![family,event_id,a,b,provenance].iter().all(|x|safe_token(x))||a==b{
                    return Err("invalid pair analogy decline".into())
                }
                let expected=self.analogy_pair_inquiry.clone()
                    .ok_or_else(||"no Core-owned pair inquiry".to_string())?;
                let key=pair_key(a,b);
                if expected.family!=*family || expected.event_id!=*event_id ||
                   pair_key(&expected.a,&expected.b)!=key{
                    return Err("off-target pair analogy decline".into())
                }
                self.analogy_pair_forbidden.entry(family.to_string()).or_default().insert(key.clone());
                self.analogy_pair_declines+=1;
                self.analogy_pair_inquiry=None;
                self.next_analogy_cycle=self.cycles+1;
                self.last_outcomes=vec![format!(
                    "G9_PAIR_AUDIT_DECLINED:family={}:event={}:edge={}-{}:NO_RELATION_CREATED",
                    family,event_id,key.0,key.1)];
            }
            ["A",family,event_id,node,report,provenance]=>{
                if self.policy_version!=8{return Err("analogy audit requires opt-in G8 world".into())}
                if ![family,event_id,node,provenance].iter().all(|x|safe_token(x)){
                    return Err("invalid analogy field".into())
                }
                let value=report.parse::<u8>().map_err(|_|"invalid analogy report")?;
                if value>1{return Err("binary analogy report required".into())}
                if !self.nodes.iter().any(|n|n.label==*node){
                    return Err("unknown analogy node".into())
                }
                if self.analogy.as_ref().map(|ledger|ledger.history.iter().any(|e|
                    e.family==*family && e.audit_event_id==*event_id)).unwrap_or(false){
                    return Err("completed analogy audit cannot be replayed".into())
                }

                let key=(family.to_string(),event_id.to_string());
                let mut proposed_pending=self.analogy_pending.clone();
                let bucket=proposed_pending.entry(key.clone()).or_default();
                if bucket.contains_key(*node){return Err("duplicate node report in analogy audit".into())}
                bucket.insert(node.to_string(),value);

                if bucket.len()==self.nodes.len(){
                    let reports=bucket.clone();
                    let mut ledger=self.analogy.clone().ok_or_else(||"missing G8 analogy ledger".to_string())?;
                    let epoch=ledger.ingest_full_audit(family,event_id,&reports,provenance)?;
                    proposed_pending.remove(&key);
                    self.analogy=Some(ledger);
                    self.last_outcomes=vec![format!(
                        "G8_ANALOGY_EPOCH_COMMITTED:family={}:epoch={}:event={}:INFERENCES_NOT_OBSERVATIONS",
                        family,epoch.epoch_id,event_id)];
                }else{
                    self.last_outcomes=vec![format!(
                        "G8_ANALOGY_AUDIT_PENDING:family={}:event={}:reports={}/{}",
                        family,event_id,bucket.len(),self.nodes.len())];
                }
                self.analogy_pending=proposed_pending;
            }
            ["O",source,target,channel,amount,nonce]=>{
                if self.nodes.is_empty(){return Err("missing world".into())}
                let a=num(amount)?;
                if ![source,target,channel,nonce].iter().all(|x|safe_token(x))
                   ||!(-1000..=1000).contains(&a){return Err("invalid offer".into())}
                if !self.nodes.iter().any(|n|n.label==*target&&!n.mature){
                    return Err("cannot target unknown or anchor node".into())
                }
                if self.used_nonces.contains(*nonce){return Err("replayed offer".into())}
                if self.pending.len()>=16{return Err("pending limit exceeded".into())}
                self.used_nonces.insert(nonce.to_string());
                self.pending.push(Offer{source:source.to_string(),target:target.to_string(),
                    channel:channel.to_string(),amount:a,nonce:nonce.to_string()});
                self.last_outcomes=vec!["untrusted-offer-queued-not-core-command".into()];
            }
            ["T"]=>{
                if self.nodes.is_empty(){return Err("missing world".into())}
                self.advance();
            }
            ["F",marker]=>{
                // Core-only operation: identity is a continuation lineage,
                // not a synonym for the byte-for-byte common genesis.
                // The Journal recipient ID will become the hash of this F
                // EVENT INCLUDING the previous history commitment.
                if self.nodes.is_empty() || self.policy_version<3{
                    return Err("explicit fork requires an existing G3/G4 world".into())
                }
                if marker.len()!=32 || !marker.bytes().all(|b|b.is_ascii_digit()||(b'a'..=b'f').contains(&b)){
                    return Err("fork marker must be 128 random bits in lowercase hex".into())
                }
                self.last_outcomes=vec!["EXPLICIT_LINEAGE_BRANCH_NOT_PHYSICAL_BIRTH".into()];
            }
            ["E",origin,stream,seq,symbol]=>{
                if self.nodes.is_empty()||self.policy_version!=4{
                    return Err("learning events require explicit G4".into())
                }
                let sequence=seq.parse::<u64>().map_err(|_|"invalid experience sequence")?;
                // G4 experience is not free. It consumes one locally bounded
                // energy unit from the learner handle, not a fabricated sensor.
                let observer=self.nodes.iter().position(|n|n.label=="spire_1")
                    .ok_or("G4 learner handle missing")?;
                if self.nodes[observer].energy<1 {
                    return Err("no paid capacity for further experience".into());
                }
                // Validate the correction without mutating *any* Core fields
                // until both source/sequence and energy checks have passed.
                let mut corrected=self.learning.clone();
                let result=corrected.observe(stream,sequence,symbol,origin)?;
                self.learning=corrected;
                self.nodes[observer].energy-=1;
                self.nodes[observer].senses+=1;
                self.nodes[observer].last_difference=if result.surprised{1}else{0};
                self.dissipated_energy+=1;
                self.last_outcomes=vec![format!("PAID_CORE_EXPERIENCE:{}:{}:surprised={}:revision={}:depth={}:inquiry={}",
                    stream,sequence,result.surprised,result.changed_model,result.preferred,result.inquiry)];
            }
            ["W",target,mode]=>{
                if self.nodes.is_empty(){return Err("missing world".into())}
                let n=self.nodes.iter_mut().find(|n|n.label==*target)
                      .ok_or_else(||"unknown subject".to_string())?;
                if !matches!(*mode,"gentle"|"strong"){return Err("probe mode denied".into())}
                // Operational measurement includes an explicit local effect.
                let cost=if *mode=="strong"{5}else{1};
                let actual=cost.min(n.energy);
                n.energy=clamp(n.energy-cost);n.last_difference+=actual;
                if self.policy_version>=3{self.dissipated_energy+=actual as i64;}
                self.probes+=1;
                self.last_outcomes=vec![format!("probe-affects-subject:{}:{}",target,cost)];
            }
            _=>return Err("unknown event (not authorized to change Core)".into())
        }
        self.event_index+=1;Ok(())
    }
    /// G5 chooses whether to ask from its own retained experience.
    /// REST is a real action (no message), with periodic reevaluation
    /// to avoid an indefinite silence lock. The cadence is chosen REP.
    fn choose_inquiry(&mut self){
        if self.policy_version<5 || self.policy_version>8 || self.inquiry.is_some()
            || self.cycles<self.next_inquiry_cycle {return;}
        let state=self.inquiry_stream.as_ref().and_then(|key|self.learning.streams.get(key));
        let rest=state.map(|x|x.curiosity()=="REST").unwrap_or(false);
        // G7 can select a *different* probe when actual reported consequences
        // disagree. A disagreement is not a verdict about which source is true.
        let next_probe=if self.policy_version>=7 {
            Some(self.inquiry_mind.suggest(&self.continuity))
        } else {None};
        let evidence_problem=if self.policy_version==6{
            self.continuity.unresolved()>0 ||
                self.continuity.proposed_cut!=self.tested_cut
        }else if self.policy_version>=7{
            matches!(next_probe,Some(Purpose::Conflict{..})) ||
                self.continuity.proposed_cut!=self.tested_cut
        }else{false};
        if rest && !evidence_problem && self.cycles%5!=0 {
            self.silences+=1;
            self.last_outcomes.push("CORE_CHOSE_REST_NO_INQUIRY".into());
            return;
        }
        let next=if self.policy_version>=6{self.continuity.periods.len() as u64}
                 else{state.map(|s|s.next_seq).unwrap_or(0)};
        if next>=999 {
            self.last_outcomes.push("INQUIRY_SEQUENCE_LIMIT".into());
            return;
        }
        if self.nodes.iter().find(|n|n.label=="spire_1")
             .map(|n|n.energy<1).unwrap_or(true) {
            self.silences+=1;
            self.last_outcomes.push("NO_ENERGY_FOR_INQUIRY".into());
            return;
        }
        if let Some(goal)=next_probe {
            self.inquiry_mind.open(goal,&self.continuity);
        }
        self.inquiry=Some(Inquiry{expected_seq:next,
            stream:if self.policy_version>=6{None}else{self.inquiry_stream.clone()},
            opened_cycle:self.cycles});
        if self.policy_version>=6{self.tested_cut=self.continuity.proposed_cut;}
        self.inquiries+=1;
        self.last_outcomes.push(format!("CORE_REQUESTS_{}:seq={}:cycle={}",
            if self.policy_version>=7 {
                self.inquiry_mind.pending.as_ref().map(|p|p.label()).unwrap_or("NO_PURPOSE")
            }else if self.policy_version==6{"KP_EVIDENCE"}else{"KP_CHANGE"},
            next,self.cycles));
    }
    fn analogy_pair_capability(&self,family:&str)->Result<crate::analogy::AuditCapability,String>{
        let labels=self.nodes.iter().map(|n|n.label.clone()).collect::<Vec<_>>();
        let edges=self.analogy_pair_edges.get(family)
            .map(|m|m.keys().cloned().collect::<Vec<_>>()).unwrap_or_default();
        audit_capability(&labels,&edges)
    }
    fn choose_analogy_pair_inquiry(&mut self){
        if self.policy_version!=9 || self.analogy_pair_inquiry.is_some()
           || self.analogy_pair_complete || self.cycles<self.next_analogy_cycle{return;}
        let family="P";
        let labels=self.nodes.iter().map(|n|n.label.clone()).collect::<Vec<_>>();
        let edges=self.analogy_pair_edges.get(family)
            .map(|m|m.keys().cloned().collect::<Vec<_>>()).unwrap_or_default();
        let forbidden=self.analogy_pair_forbidden.get(family).cloned().unwrap_or_default();
        let target=if self.analogy_pair_conflicts>0{
            AuditTarget::LocalizeOneBadRelation
        }else{
            AuditTarget::DetectOneBadRelation
        };
        let plan=match minimal_audit_upgrade_plan(&labels,&edges,target,&forbidden){
            Ok(v)=>v,
            Err(reason)=>{
                self.analogy_pair_complete=true;
                self.last_outcomes.push(format!("G9_AUDIT_PLANNER_ERROR:{}",reason));
                return;
            }
        };
        let plan=match plan{
            Some(v)=>v,
            None=>{
                self.analogy_pair_complete=true;
                self.last_outcomes.push("G9_AUDIT_TARGET_IMPOSSIBLE_AFTER_ACCESS_LIMITS".into());
                return;
            }
        };
        if plan.is_empty(){
            self.analogy_pair_complete=true;
            if target==AuditTarget::LocalizeOneBadRelation{
                let relations=self.analogy_pair_edges.get(family).cloned().unwrap_or_default();
                match (
                    error_explanations_up_to_budget(&labels,&relations,1),
                    error_explanations_up_to_budget(&labels,&relations,2),
                ){
                    (Ok(b1),Ok(b2))=>{
                        self.analogy_budget1_explanations=b1.len();
                        self.analogy_budget2_explanations=b2.len();
                        if b1.len()==1 && b1[0].len()==1{
                            let edge=b1[0][0].clone();
                            self.analogy_localized_bad=Some(edge.clone());
                            self.last_outcomes.push(format!(
                                "G9_SINGLE_BAD_RELATION_CANDIDATE_UNDER_BUDGET_1:edge={}-{}:budget1_explanations={}:budget2_explanations={}:NOT_ABSOLUTE_BLAME",
                                edge.0,edge.1,b1.len(),b2.len()));
                        }else{
                            self.last_outcomes.push(format!(
                                "G9_LOCALIZATION_UNRESOLVED:budget1_explanations={}:budget2_explanations={}",
                                b1.len(),b2.len()));
                        }
                    }
                    (Err(reason),_)|(_,Err(reason))=>{
                        self.last_outcomes.push(format!("G9_LOCALIZATION_ERROR:{}",reason));
                    }
                }
            }else{
                self.last_outcomes.push("G9_AUDIT_TARGET_DETECT_ACHIEVED".into());
            }
            return;
        }
        let payer=match self.nodes.iter().position(|n|n.label=="spire_1"){
            Some(i) if self.nodes[i].energy>=1=>i,
            _=>{
                self.last_outcomes.push("G9_NO_ENERGY_FOR_PAIR_INQUIRY".into());
                self.next_analogy_cycle=self.cycles+2;
                return;
            }
        };
        let (a,b)=plan[0].clone();
        self.analogy_pair_requests+=1;
        let event_id=format!("g9p_{}_{}",self.analogy_pair_requests,self.cycles);
        self.nodes[payer].energy-=1;
        self.dissipated_energy+=1;
        self.analogy_pair_inquiry=Some(AnalogyPairInquiry{
            family:family.into(),event_id:event_id.clone(),a:a.clone(),b:b.clone(),
            target,opened_cycle:self.cycles,
        });
        self.last_outcomes.push(format!(
            "G9_CORE_REQUESTS_PAIR_AUDIT:family={}:event={}:edge={}-{}:target={:?}:cost=1",
            family,event_id,a,b,target));
    }
    fn g9_expire_pair_inquiry(&mut self){
        if self.policy_version!=9{return;}
        let elapsed=self.analogy_pair_inquiry.as_ref()
            .map(|q|self.cycles.saturating_sub(q.opened_cycle)).unwrap_or(0);
        if elapsed<4 || self.analogy_pair_inquiry.is_none(){return;}
        let expired=self.analogy_pair_inquiry.take().unwrap();
        self.analogy_pair_timeouts+=1;
        self.next_analogy_cycle=self.cycles+2;
        self.last_outcomes.push(format!(
            "G9_PAIR_AUDIT_TIMEOUT:family={}:event={}:edge={}-{}:NO_RELATION_NO_DECLINE",
            expired.family,expired.event_id,expired.a,expired.b));
    }
    fn g5_response(&mut self,offer:&Offer,idx:usize) {
        let current=self.inquiry.clone();
        let indexed=if offer.channel=="kp_decline" {
            g5_denial_nonce_index(&offer.nonce).and_then(|(stream,seq,cycle)|{
                if current.as_ref().map(|q|q.opened_cycle)==Some(cycle) {
                    Some((stream,seq))
                } else {None}
            })
        } else {r63_nonce_index(&offer.nonce)};
        let matching=current.as_ref().zip(indexed.as_ref()).map(|(q,(stream,seq))|
            q.expected_seq==*seq && (offer.channel=="kp_decline" || q.stream.as_ref().map(|s|s==stream).unwrap_or(true))
        ).unwrap_or(false);
        let source_ok=offer.source=="unverified" && offer.target=="spire_1";
        if !source_ok || !matching || self.nodes[idx].energy<1 {
            self.nodes[idx].declines+=1;
            self.last_outcomes.push(format!("G5_UNSOLICITED_OR_INVALID_REFUSAL:{}",offer.nonce));
            return;
        }
        if offer.channel=="kp_decline" && offer.amount==0 {
            // An access refusal is evidence about Skin access, NOT a Kp observation.
            self.inquiry_denials+=1;
            self.nodes[idx].declines+=1;
            self.inquiry=None;
            self.next_inquiry_cycle=self.cycles+3;
            self.last_outcomes.push(format!("G5_SKIN_DECLINED_NO_KP_LEARNING:{}",offer.nonce));
            return;
        }
        if offer.channel!="kp_change" || !(-1..=1).contains(&offer.amount){
            self.nodes[idx].declines+=1;
            self.last_outcomes.push(format!("G5_REJECT_BAD_OBSERVATION:{}",offer.nonce));
            return;
        }
        let (stream,seq)=indexed.expect("checked G5 query matches indexed source");
        let symbol=if offer.amount<0{"down"}else if offer.amount>0{"up"}else{"same"};
        // All validations first: no partial state mutation on failed learning.
        let mut corrected=self.learning.clone();
        let result=match corrected.observe(&stream,seq,symbol,"unverified"){
            Ok(r)=>r,
            Err(_)=>{
                self.nodes[idx].declines+=1;
                self.last_outcomes.push("G5_CORRECTION_REFUSED".into());
                return;
            }
        };
        self.learning=corrected;
        self.inquiry_stream=Some(stream);
        self.inquiry=None;
        self.next_inquiry_cycle=self.cycles+1;
        let n=&mut self.nodes[idx];
        n.energy-=1;n.senses+=1;n.accepts+=1;
        n.last_difference=if result.surprised{1}else{0};
        self.dissipated_energy+=1;
        self.last_outcomes.push(format!(
            "G5_CORE_LEARNED:{}:seq={}:changed={}:without_field_authority",
            offer.nonce,seq,result.changed_model));
    }
    /// G6 keeps published claims separately from measured-period identity.
    /// Even a conflicting source cannot silently overwrite past observations.
    fn g6_response(&mut self, offer:&Offer,idx:usize){
        if offer.channel=="kp_decline" {
            self.g5_response(offer,idx);
            return;
        }
        if offer.channel!="kp_level" || offer.source!="unverified" ||
           offer.target!="spire_1" || self.inquiry.is_none() ||
           self.nodes[idx].energy<1 {
            self.nodes[idx].declines+=1;
            self.last_outcomes.push("G6_REFUSE_UNSOLICITED_OR_UNPAID_SOURCE".into());
            return;
        }
        let (snapshot,epoch)=match parse_r71_nonce(&offer.nonce){
            Ok(x)=>x,Err(_)=>{
                self.nodes[idx].declines+=1;
                self.last_outcomes.push("G6_REFUSE_BAD_EPOCH_PROVENANCE".into());
                return;
            }
        };
        let mut proposed=self.continuity.clone();
        let result=match proposed.observe(epoch,offer.amount,&snapshot){
            Ok(x)=>x,Err(reason)=>{
                self.nodes[idx].declines+=1;
                self.last_outcomes.push(format!("G6_REFUSE_MEASUREMENT:{}",reason));
                return;
            }
        };
        let mut learner=self.learning.clone();
        let new_experience=if let EvidenceOutcome::Next{changed_direction,..}=result {
            let key="planetary_kp_direction";
            let sequence=learner.streams.get(key).map(|s|s.next_seq).unwrap_or(0);
            match learner.observe(key,sequence,changed_direction,"unverified"){
                Ok(v)=>Some(v),Err(_)=>{
                    self.nodes[idx].declines+=1;
                    self.last_outcomes.push("G6_REFUSE_LEARNING_BUDGET".into());
                    return;
                }
            }
        } else {None};
        // Commit atomically only after validating both the claim and learning.
        self.continuity=proposed;
        self.learning=learner;
        self.inquiry_stream=Some("planetary_kp_direction".into());
        self.inquiry=None;
        self.next_inquiry_cycle=self.cycles+1;
        let node=&mut self.nodes[idx];
        node.energy-=1;node.senses+=1;node.accepts+=1;
        node.last_difference=if new_experience.as_ref().map(|v|v.surprised)
                                   .unwrap_or(false){1}else{0};
        self.dissipated_energy+=1;
        self.last_outcomes.push(format!("G6_CLAIM:{:?}:cut={:?}:no_field_authority",
                                        result,self.continuity.proposed_cut));
    }
    /// A G7 query has an explicit target. Unsolicited source assertions,
    /// including ones signed by the local SKIN group, cannot change a period.
    /// The third party may lie, so even a query answer is only a *claim*.
    fn g7_response(&mut self,offer:&Offer,idx:usize){
        let goal=match self.inquiry_mind.pending.clone(){
            Some(q) if self.inquiry.is_some()=>q,
            _=>{
                self.nodes[idx].declines+=1;
                self.last_outcomes.push("G7_NO_CORE_QUERY_REFUSE".into());
                return;
            }
        };
        if offer.channel=="kp_decline"{
            // Distinguish an access refusal from an incompatible value.
            self.g6_response(offer,idx);
            if self.inquiry.is_none(){self.inquiry_mind.conclude(false);}
            return;
        }
        let epoch=match parse_r71_nonce(&offer.nonce){
            Ok((_,epoch))=>epoch,
            Err(_)=>{
                self.nodes[idx].declines+=1;
                self.last_outcomes.push("G7_REJECT_NO_EPOCH".into());return;
            }
        };
        let matches=match goal{
            Purpose::First=>self.continuity.periods.is_empty(),
            Purpose::Next{epoch:target}|Purpose::Audit{epoch:target}|
            Purpose::Conflict{epoch:target,..}=>epoch==target
        };
        if !matches {
            self.nodes[idx].declines+=1;
            self.last_outcomes.push("G7_REJECT_OFF_TARGET_SOURCE_CLAIM".into());
            return;
        }
        self.g6_response(offer,idx);
        if self.inquiry.is_none(){
            self.inquiry_mind.conclude(true);
            self.last_outcomes.push(format!(
                "G7_QUERY_COMPLETED:{}:reality_status_UNRESOLVED={}",
                epoch,self.continuity.unresolved()>0));
        }
    }
    /// Local missing reply is not NEI from Skin and not a Kp observation.
    /// Bounded wait prevents a node being pinned forever by silence.
    fn g7_expire_unanswered(&mut self){
        if !(7..=8).contains(&self.policy_version){return;}
        let elapsed=self.inquiry.as_ref().map(|q|
            self.cycles.saturating_sub(q.opened_cycle)).unwrap_or(0);
        if elapsed<4 || self.inquiry.is_none(){return;}
        self.inquiry_mind.time_out();
        self.inquiry=None;
        self.next_inquiry_cycle=self.cycles+2;
        self.last_outcomes.push(format!(
            "G7_INQUIRY_TIMEOUT_NO_SENSOR_REPLY:local_elapsed={}",elapsed));
    }
    fn sensor_response(&mut self){
        let offers=std::mem::take(&mut self.pending);
        for offer in offers {
            let idx=self.nodes.iter().position(|n|n.label==offer.target).unwrap();
            if self.policy_version>=7{
                self.g7_response(&offer,idx);
                continue;
            }
            if self.policy_version==6{
                self.g6_response(&offer,idx);
                continue;
            }
            if self.policy_version==5 {
                self.g5_response(&offer,idx);
                continue;
            }
            // G4 is permitted to learn TENTATIVELY from a Skin-delivered
            // unverified observation. This NEVER authorizes an environmental
            // field change. The channel's 3-value alphabet is a chosen REP.
            if self.policy_version==4 && offer.channel=="kp_change" {
                let indexed=r63_nonce_index(&offer.nonce);
                let in_sequence=indexed.as_ref().map(|(stream,seq)|
                    self.learning.streams.get(stream).map(|s|s.next_seq).unwrap_or(0)==*seq
                ).unwrap_or(false);
                let permitted=offer.source=="unverified"
                    && offer.target=="spire_1"
                    && (-1..=1).contains(&offer.amount)
                    && self.nodes[idx].energy>=1 && in_sequence;
                if permitted {
                    let symbol=if offer.amount<0{"down"}
                               else if offer.amount>0{"up"}else{"same"};
                    let (stream,seq)=indexed.expect("already validated r63 nonce");
                    let change=self.learning.observe(
                        &stream,seq,symbol,"unverified")
                        .expect("bounded Core Kp channel must admit declared token");
                    let n=&mut self.nodes[idx];
                    n.energy-=1;
                    n.senses+=1;
                    n.last_difference=if change.surprised{1}else{0};
                    n.accepts+=1;
                    self.dissipated_energy+=1;
                    self.last_outcomes.push(format!(
                        "TENTATIVE_KP_LEARN:{}:{}:seq={}:revision={}:no_field_authority",
                        symbol,offer.nonce,seq,change.changed_model));
                } else {
                    self.nodes[idx].declines+=1;
                    self.last_outcomes.push(format!(
                        "REFUSE_UNVERIFIED_KP:{}:{}",offer.target,offer.nonce));
                }
                continue;
            }
            let n=&mut self.nodes[idx];
            // The source field is untrusted. These are locally chosen bounded
            // policies, not authentication, intent or a new physical law.
            let accepted=offer.channel=="geomagnetic"&&offer.amount.abs()<=700
                 &&n.energy>=250&&n.trust>=200&&offer.source=="noaa";
            if accepted{
                n.accepts+=1;
                n.last_difference=(offer.amount-self.external_field).abs();
                self.external_field=offer.amount;
                n.trust=clamp(n.trust+2);
                if self.policy_version>=3{
                    // Accepted external information is not costless.
                    n.energy-=3;
                    self.dissipated_energy+=3;
                }
                self.last_outcomes.push(format!("ACCEPT:{}:{}",n.label,offer.nonce));
            }else{
                n.declines+=1;
                self.last_outcomes.push(format!("DECLINE:{}:{}",n.label,offer.nonce));
            }
        }
    }
    pub fn temporal_explanations(&self)->Result<TemporalExplanationSet,String>{
        if self.policy_version!=12 && self.policy_version!=13{
            return Err("temporal explanations require G12/G13 world".into())
        }
        let bridge=self.temporal_bridge.as_ref()
            .ok_or_else(||"no temporal bridge open".to_string())?;
        let budget=self.temporal_budget.ok_or_else(||"missing temporal budget".to_string())?;
        bridge.explanation_set(budget)
    }
    pub fn analogy_predict(&self,family:&str,reference_report:u8)->Result<BTreeMap<String,u8>,String>{
        if self.policy_version!=8{return Err("analogy prediction requires G8 world".into())}
        self.analogy.as_ref().ok_or_else(||"missing analogy ledger".to_string())?
            .predict_from_reference(family,reference_report)
    }
    pub fn analogy_pair_predict(
        &self,family:&str,reference:&str,reference_report:u8,target:&str
    )->Result<Option<u8>,String>{
        if self.policy_version!=9{return Err("pair analogy prediction requires G9 world".into())}
        let labels=self.nodes.iter().map(|n|n.label.clone()).collect::<Vec<_>>();
        let empty=BTreeMap::new();
        let relations=self.analogy_pair_edges.get(family).unwrap_or(&empty);
        pair_transfer(&labels,relations,reference,reference_report,target)
    }
    pub fn field(&self,region:usize)->[i32;3]{
        let phase=(self.cycles%11) as i32-5;
        [clamp(LIGHT[region]+phase*11),
         clamp(FLOW[region]-phase*7+self.external_field/12),
         clamp(SHELTER[region]+phase*9)]
    }
    fn score(node:&Node,f:[i32;3])->i32{
        // Prediction error and retained response asymmetry, not ontology.
        1000-(f[0]-400).abs()/3-(f[1]-650).abs()/3+(f[2]-500)/4
           +(node.curiosity-500)/10
    }
    fn choose_temporal_inquiry(&mut self){
        if self.policy_version!=13 || self.temporal_bridge.is_none()
           || self.temporal_inquiry.is_some() || self.temporal_complete
           || self.cycles<self.next_temporal_cycle{return;}

        let budget=match self.temporal_budget{
            Some(v)=>v,
            None=>return,
        };

        let state=match self.temporal_bridge.as_ref().unwrap().explanation_set(budget){
            Ok(e)=>e.state,
            Err(reason)=>{
                self.temporal_complete=true;
                self.last_outcomes.push(format!("G13_TEMPORAL_DECODER_ERROR:{}",reason));
                return;
            }
        };

        if state==TemporalExplanationState::Contradiction{
            self.temporal_complete=true;
            self.last_outcomes.push(
                "G13_TEMPORAL_CONTRADICTION:MODEL_OR_BUDGET_FAILED:NO_FORCE_FIT".into());
            return;
        }

        let choice=self.temporal_bridge.as_ref().unwrap()
            .choose_next_audit(budget,&self.temporal_cooldown);

        let mut choice=match choice{
            Ok(v)=>v,
            Err(reason)=>{
                self.temporal_complete=true;
                self.last_outcomes.push(format!("G13_TEMPORAL_QUERY_ERROR:{}",reason));
                return;
            }
        };

        if choice.is_none(){
            let bridge=self.temporal_bridge.as_ref().unwrap();
            let all_pairs=(0..bridge.nodes.len()).flat_map(|i|
                ((i+1)..bridge.nodes.len()).map(move |j|
                    pair_key(&bridge.nodes[i],&bridge.nodes[j])))
                .collect::<Vec<_>>();
            let remaining_nonrefused=all_pairs.iter().any(|pair|
                !bridge.reports.contains_key(pair) && !bridge.refused.contains(pair));

            if remaining_nonrefused && !self.temporal_cooldown.is_empty(){
                self.temporal_cooldown.clear();
                self.next_temporal_cycle=self.cycles+1;
                self.last_outcomes.push(
                    "G13_TEMPORAL_COOLDOWN_ROUND_EXHAUSTED:NO_EVIDENCE_CREATED".into());
                return;
            }

            let current=bridge.explanation_set(budget).unwrap();
            let relaxed=if budget<8 {bridge.explanation_set(budget+1).ok()} else {None};
            self.temporal_premise_sensitive=relaxed.as_ref()
                .map(|e|e.candidates.len()>current.candidates.len())
                .unwrap_or(false);
            self.temporal_complete=true;
            self.last_outcomes.push(format!(
                "G13_TEMPORAL_ACCESS_EXHAUSTED:state={:?}:candidates={}:budget={}:premise_sensitive_to_budget_plus_1={}",
                current.state,current.candidates.len(),budget,self.temporal_premise_sensitive));
            return;
        }

        let choice=choice.take().unwrap();
        let payer=match self.nodes.iter().position(|n|n.label=="spire_1" && n.energy>=1){
            Some(i)=>i,
            None=>{
                self.last_outcomes.push("G13_NO_ENERGY_FOR_TEMPORAL_INQUIRY".into());
                self.next_temporal_cycle=self.cycles+2;
                return;
            }
        };

        self.nodes[payer].energy-=1;
        self.dissipated_energy+=1;
        self.temporal_requests+=1;
        self.temporal_inquiry=Some(TemporalPairInquiry{
            pair:choice.pair.clone(),
            opened_cycle:self.cycles,
        });
        self.last_outcomes.push(format!(
            "G13_CORE_REQUESTS_TEMPORAL_AUDIT:edge={}-{}:if0={}:if1={}:worst={}:budget={}:cost=1",
            choice.pair.0,choice.pair.1,choice.candidates_if_zero,
            choice.candidates_if_one,choice.worst_case_candidates,budget));
    }

    fn expire_temporal_inquiry(&mut self){
        if self.policy_version!=13{return;}
        let elapsed=self.temporal_inquiry.as_ref()
            .map(|q|self.cycles.saturating_sub(q.opened_cycle)).unwrap_or(0);
        if elapsed<4 || self.temporal_inquiry.is_none(){return;}

        let expired=self.temporal_inquiry.take().unwrap();
        *self.temporal_unresponsive.entry(expired.pair.clone()).or_insert(0)+=1;
        self.temporal_cooldown.insert(expired.pair.clone());
        self.temporal_timeouts+=1;
        self.next_temporal_cycle=self.cycles;
        self.last_outcomes.push(format!(
            "G13_TEMPORAL_TIMEOUT:edge={}-{}:UNRESPONSIVE_NOT_DECLINED:NO_REPORT_CREATED",
            expired.pair.0,expired.pair.1));
    }

    fn choose_active_probe(&mut self){
        if self.policy_version!=10 && self.policy_version!=11 && self.policy_version!=12 && self.policy_version!=13 {return}
        if self.active_probe.pending.is_some() &&
           self.cycles.saturating_sub(self.active_probe_open_cycle)>=4 {
            self.active_probe.expire_without_answer();
            self.last_outcomes.push("G10_UNANSWERED_REQUEST_TIMED_OUT_NO_FABRICATED_EVIDENCE".into());
        }
        let Some(req)=self.active_probe.propose() else {return};
        let Some(payer)=self.nodes.iter().position(|n|n.label=="spire_1" && n.energy>=1)
        else {
            self.last_outcomes.push("G10_CORE_DECLINED_INQUIRY_NO_ENERGY".into());
            return;
        };
        let event=match &req {
            Request::Permission{seq,probe}=>format!("G10_CORE_REQUESTS_NEW_CAPABILITY:seq={}:probe={}:PERMISSION_NOT_SENSOR",seq,probe),
            Request::Observation{seq,probe}=>format!("G10_CORE_REQUESTS_OBSERVATION:seq={}:probe={}:UNVERIFIED_SOURCE_PENDING",seq,probe),
        };
        if self.active_probe.open(req).is_ok() {
            self.nodes[payer].energy-=1;
            self.dissipated_energy+=1;
            self.active_probe_open_cycle=self.cycles;
            self.last_outcomes.push(event);
        }
    }
    fn advance(&mut self){
        match self.policy_version{
            13=>{
                self.advance_v3();
                if self.temporal_bridge.is_some(){
                    self.expire_temporal_inquiry();
                    self.choose_temporal_inquiry();
                }else{
                    self.choose_active_probe();
                }
            },
            12|11|10=>{self.advance_v3();self.choose_active_probe();},
            9=>{self.advance_v3();self.g9_expire_pair_inquiry();self.choose_analogy_pair_inquiry();},
            8|7=>{self.advance_v3();self.g7_expire_unanswered();self.choose_inquiry();},
            6|5=>{self.advance_v3();self.choose_inquiry();},
            4|3=>self.advance_v3(),
            2=>self.advance_v2(),
            _=>self.advance_v1(),
        }
    }
    /// Third explicitly selected experimental law. Unlike v2, every
    /// v3 energy transfer is accounted for as local reservoir flux, source
    /// inflow, or dissipated energy (including future observation costs).
    /// Nothing here is a claim of GTRCM's real micro-event law.
    pub fn total_energy_v3(&self)->i64{
        self.nodes.iter().map(|n|n.energy as i64).sum::<i64>()+
        self.region_resources.iter().map(|r|*r as i64).sum::<i64>()+
        self.dissipated_energy
    }
    fn advance_v3(&mut self){
        self.cycles+=1;
        self.last_outcomes.clear();
        self.sensor_response();
        // Explicit outside-world influx from the chosen synthetic field.
        // When a reservoir is full, there is NO hidden injected energy.
        const SUN:[i32;6]=[7,10,8,6,9,8];
        for r in 0..6{
            let input=SUN[r].min(8000-self.region_resources[r]);
            self.region_resources[r]+=input;
            self.external_energy_in+=input as i64;
        }
        for i in 0..self.nodes.len(){
            let region=self.nodes[i].region;
            let f=self.field(region);
            // Environments cannot hand out more than their actual stock.
            let need=1000-self.nodes[i].energy;
            let harvest=6.min(need).min(self.region_resources[region]);
            self.region_resources[region]-=harvest;
            self.nodes[i].energy+=harvest;
            // The mature participants also have non-free maintenance costs.
            let maintenance=1.min(self.nodes[i].energy);
            self.nodes[i].energy-=maintenance;
            self.dissipated_energy+=maintenance as i64;
            if self.nodes[i].mature{continue}
            // The mature nodes precede learners. Borrow disjoint slices so
            // a learner's encounter can charge the actual mentor's energy.
            let (mature_and_earlier,current)=self.nodes.split_at_mut(i);
            let n=&mut current[0];
            if n.energy>=2{
                n.energy-=2;self.dissipated_energy+=2;
                let difference=(f[0]-n.memory[region]).abs();
                n.last_difference=difference;
                n.memory[region]=(n.memory[region]*4+f[0])/5;
                n.visits[region]+=1;n.senses+=1;
                n.coherence=clamp(n.coherence+((500-difference)/100)-2);
                n.trust=clamp(n.trust+((f[2]-300)/35).clamp(-6,12));
            }else{
                self.rest_events+=1;
                self.last_outcomes.push(format!("REST_NO_OBSERVATION:{}",n.label));
            }
            if self.cycles%4==0{
                let mentor=(self.cycles/4) as usize%2;
                if n.energy>=100&&n.trust>=375&&(self.cycles+i as u64)%3!=0{
                    n.accepts+=1;n.trust=clamp(n.trust+5);
                    // Signal production is charged to the mentor, not
                    // to an infinite outsider. If unavailable, decline.
                    if mature_and_earlier[mentor].energy>0{
                        mature_and_earlier[mentor].energy-=1;
                        self.dissipated_energy+=1;
                        self.last_outcomes.push(format!("MENTOR_ACCEPT:{}:{}",n.label,mentor));
                    }
                }else{
                    n.declines+=1;
                    self.last_outcomes.push(format!("MENTOR_DECLINE:{}:{}",n.label,mentor));
                }
            }
        }
        // Travel costs energy. Choosing another context uses only stored
        // experience and locally current resources, not future outcomes.
        for i in 0..self.nodes.len(){
            if self.nodes[i].mature||self.nodes[i].energy<25||
               self.cycles%3!=i as u64%3{continue}
            let here=self.nodes[i].region;
            let options=[(here+5)%6,here,(here+1)%6];
            let valuation=|r:usize| -> i64{
                self.region_resources[r] as i64/12
                -(self.nodes[i].visits[r] as i64/4)
                +(SHELTER[r] as i64/45)
            };
            let dest=*options.iter().max_by_key(|&&r|valuation(r)).unwrap();
            if dest!=here&&valuation(dest)>valuation(here)+3{
                self.nodes[i].energy-=5;
                self.dissipated_energy+=5;
                self.nodes[i].region=dest;
                self.last_outcomes.push(format!("PAID_CONTEXT_MOVE:{}:{}",
                                                 self.nodes[i].label,REGIONS[dest]));
            }
        }
        // New participants receive their full starting resources from two
        // existing non-mature participants. A born node is NOT free energy.
        if self.cycles%80==0&&self.nodes.len()<MAX_NODES{
            let donors=self.nodes.iter().enumerate()
                .filter(|(_,n)|!n.mature&&n.energy>=300)
                .map(|(i,_)|i).take(2).collect::<Vec<_>>();
            if donors.len()==2{
                let mut data=Vec::new();
                for &i in &donors{data.extend_from_slice(&self.nodes[i].id.to_be_bytes());}
                data.extend_from_slice(&self.cycles.to_be_bytes());
                let h=hash(&data);
                let id=u128::from_be_bytes(h[..16].try_into().unwrap());
                if id!=0&&!self.nodes.iter().any(|n|n.id==id){
                    for i in donors{self.nodes[i].energy-=120;}
                    let label=format!("spire_{}",self.nodes.len()-1);
                    self.nodes.push(Node{id,label:label.clone(),mature:false,region:2,
                        energy:240,coherence:400,trust:330,curiosity:850,
                        memory:[500;6],visits:[0;6],accepts:0,declines:0,
                        senses:0,last_difference:0});
                    self.births+=1;
                    self.last_outcomes.push(format!("RESOURCE_TRANSFER_BIRTH:{label}"));
                }
            }
        }
    }
    fn advance_v2(&mut self){
        // A new explicit law version. Prior G events always keep v1 rules.
        // Trust can now respond to suitable relational experiences even before
        // any mentorship is accepted; without this v1 had a trust deadlock.
        for n in self.nodes.iter_mut().filter(|n|!n.mature){
            let shelter=SHELTER[n.region];
            n.trust=clamp(n.trust+((shelter-300)/25).clamp(-8,15));
        }
        self.advance_v1();
        // Explore from retained asymmetry: fewest encounters first, then
        // locally valued expected shelter. Never require a persistent label
        // to count an encounter; node IDs here are only accounting handles.
        for i in 0..self.nodes.len(){
            if self.nodes[i].mature||self.nodes[i].senses<2
               ||self.cycles%3 != i as u64%3||self.nodes[i].energy<250{continue}
            let choice=(0..REGIONS.len()).min_by_key(|&r|{
                (self.nodes[i].visits[r],-(SHELTER[r]+self.nodes[i].memory[r]/5))
            }).unwrap();
            if choice!=self.nodes[i].region{
                self.nodes[i].region=choice;
                self.nodes[i].energy=clamp(self.nodes[i].energy-22);
                self.last_outcomes.push(format!("CONTEXT_EXPLORATION:{}:{}",
                    self.nodes[i].label,REGIONS[choice]));
            }
        }
    }
    fn advance_v1(&mut self){
        self.cycles+=1;
        self.last_outcomes.clear();
        self.sensor_response();
        let mentor=(self.cycles/4) as usize % 2;
        let mut moves=Vec::new();
        for idx in 0..self.nodes.len(){
            if self.nodes[idx].mature{continue}
            let region=self.nodes[idx].region;
            let f=self.field(region);
            let n=&mut self.nodes[idx];
            let error=(f[0]-n.memory[region]).abs();
            n.last_difference=error;
            n.memory[region]=(n.memory[region]*4+f[0])/5;
            n.visits[region]+=1;n.senses+=1;
            n.energy=clamp(n.energy+((f[2]-500)/50)-4);
            n.coherence=clamp(n.coherence+((500-error)/100)-2);
            // A rotating mature presence is an OFFER, not a command.
            if self.cycles%4==0{
                let accept=(n.trust>375)&&((self.cycles+idx as u64)%3!=0);
                if accept{
                    n.accepts+=1;n.trust=clamp(n.trust+12);
                    self.last_outcomes.push(format!("MENTOR_ACCEPT:{}:{}",n.label,mentor));
                }else{
                    n.declines+=1;
                    self.last_outcomes.push(format!("MENTOR_DECLINE:{}:{}",n.label,mentor));
                }
            }
            if self.cycles%2==(idx as u64%2) {
                let now=Self::score(n,f);
                let mut choice=region;let mut best=now;
                for r in 0..REGIONS.len(){
                    // Differences encountered in new contexts can change choice.
                    let candidate_field=[
                        clamp(LIGHT[r]+((self.cycles%11) as i32-5)*11),
                        clamp(FLOW[r]-((self.cycles%11) as i32-5)*7+self.external_field/12),
                        clamp(SHELTER[r]+((self.cycles%11) as i32-5)*9)
                    ];
                    let novel=if n.visits[r]==0{125}else{0};
                    let val=Self::score(n,candidate_field)+novel-(r as i32-region as i32).abs()*8;
                    if val>best+15{choice=r;best=val;}
                }
                if choice!=region && n.energy>=220 {
                    moves.push((idx,choice));
                }
            }
        }
        for (i,r) in moves {
            self.nodes[i].region=r;
            self.nodes[i].energy=clamp(self.nodes[i].energy-14);
            self.last_outcomes.push(format!("SELF_MOVE:{}:{}",self.nodes[i].label,REGIONS[r]));
        }
        // Not required for individuation: even one ephemeral encounter counts.
        // Birth is a chosen lab policy and is NOT a derived physical creation law.
        let eligible=self.cycles%10==0&&self.nodes.len()<MAX_NODES
            &&self.nodes.iter().filter(|n|!n.mature&&n.senses>=5).count()>=2;
        if eligible{
            let seeds=self.nodes.iter().filter(|n|!n.mature).take(2)
                .map(|n|n.id.to_be_bytes()).collect::<Vec<_>>();
            let mut raw=Vec::new();
            for s in &seeds{raw.extend_from_slice(s)}
            raw.extend_from_slice(&self.cycles.to_be_bytes());
            let h=hash(&raw);
            let id=u128::from_be_bytes(h[..16].try_into().unwrap());
            if id>0&&!self.nodes.iter().any(|n|n.id==id){
                let label=format!("spire_{}",self.nodes.len()-1);
                self.nodes.push(Node{id,label:label.clone(),mature:false,region:0,
                    energy:620,coherence:410,trust:310,curiosity:870,
                    memory:[500;6],visits:[0;6],accepts:0,declines:0,
                    senses:0,last_difference:0});
                self.births+=1;
                self.last_outcomes.push(format!("BIRTH_AS_EXPERIMENTAL_POLICY:{label}"));
            }
        }
    }
    /// The observatory is a projection of Core, not the authority to change it.
    /// These are sanitized ASCII labels from controlled events, not user HTML.
    pub fn observatory_json(&self)->String{
        let mut entries=Vec::new();
        for n in &self.nodes{
            let memory=n.memory.iter().map(|x|x.to_string()).collect::<Vec<_>>().join(",");
            let visited=n.visits.iter().map(|x|x.to_string()).collect::<Vec<_>>().join(",");
            entries.push(format!(
                "{{\"node_id\":\"{}\",\"label\":\"{}\",\"mature\":{},\"region\":\"{}\",\"energy\":{},\"coherence\":{},\"trust\":{},\"curiosity\":{},\"senses\":{},\"accepts\":{},\"declines\":{},\"memory\":[{}],\"visits\":[{}]}}",
                n.id,n.label,n.mature,REGIONS[n.region],n.energy,n.coherence,n.trust,
                n.curiosity,n.senses,n.accepts,n.declines,memory,visited));
        }
        let regions=REGIONS.iter().map(|s|format!("\"{}\" ",s).trim().to_string()).collect::<Vec<_>>().join(",");
        let mut projection=format!("{{\"protocol\":\"rustworld-zero-observer-v1\",\"policy_version\":{},\"event_count\":{},\"local_cycles\":{},\"births\":{},\"probes\":{},\"external_field\":{},\"external_energy_in\":{},\"dissipated_energy\":{},\"rest_events\":{},\"region_resources\":[{}],\"regions\":[{}],\"nodes\":[{}]}}",
          self.policy_version,self.event_index,self.cycles,self.births,self.probes,
          self.external_field,self.external_energy_in,self.dissipated_energy,
          self.rest_events,self.region_resources.iter().map(|x|x.to_string()).collect::<Vec<_>>().join(","),
          regions,entries.join(","));
        if self.policy_version>=4 {
            let extra=format!(",\"learning_streams\":{},\"learning_corrections\":{},\"learning_surprises\":{}",
                self.learning.streams.len(),self.learning.corrections,self.learning.surprises);
            projection.insert_str(projection.len()-1,&extra);
        }
        if self.policy_version>=5 {
            let inquiry=self.inquiry.as_ref();
            let extra=format!(",\"core_inquiry_active\":{},\"core_expected_kp_index\":{},\"core_inquiry_stream\":\"{}\",\"core_inquiry_opened_cycle\":{},\"core_inquiry_denials\":{},\"core_inquiry_rest\":{},\"core_inquiry_count\":{}",
              inquiry.is_some(),inquiry.map(|q|q.expected_seq+1).unwrap_or(0),
              inquiry.and_then(|q|q.stream.as_deref()).unwrap_or(""),
              inquiry.map(|q|q.opened_cycle).unwrap_or(0),
              self.inquiry_denials,self.silences,self.inquiries);
            projection.insert_str(projection.len()-1,&extra);
        }
        if self.policy_version>=6 {
            let extra=format!(",\"r71_epochs\":{},\"r71_last_epoch\":{},\"r71_confirmed\":{},\"r71_contradictions\":{},\"r71_disputed_periods\":{},\"r71_candidate_cut_centi\":{},\"r71_cut_revisions\":{}",
                 self.continuity.periods.len(),self.continuity.latest_epoch().unwrap_or(0),
                 self.continuity.reconfirmed,self.continuity.contradictions,
                 self.continuity.unresolved(),
                 self.continuity.proposed_cut.map(|v|v.to_string()).unwrap_or("null".into()),
                 self.continuity.revised_cuts);
            projection.insert_str(projection.len()-1,&extra);
        }
        if self.policy_version>=7 {
            let pending=self.inquiry_mind.pending.as_ref();
            let extra=format!(",\"r72_probe_type\":\"{}\",\"r72_probe_epoch\":{},\"r72_probe_count\":{},\"r72_probe_answered\":{},\"r72_probe_denied\":{},\"r72_probe_timeout\":{},\"r72_abstentions\":{},\"r72_unresolved\":{}",
                pending.map(|p|p.label()).unwrap_or("NONE"),
                pending.and_then(|p|p.epoch()).unwrap_or(0),
                self.inquiry_mind.offered,self.inquiry_mind.answered,
                self.inquiry_mind.declined,self.inquiry_mind.timed_out,self.inquiry_mind.unresolved_decisions,
                self.continuity.unresolved());
            projection.insert_str(projection.len()-1,&extra);
        }
        if self.policy_version==9 {
            let capability=self.analogy_pair_capability("P").ok();
            let pending=self.analogy_pair_inquiry.as_ref();
            let extra=format!(
                ",\"g9_pair_edges\":{},\"g9_pair_forbidden\":{},\"g9_pair_requests\":{},\"g9_pair_declines\":{},\"g9_pair_timeouts\":{},\"g9_pair_conflicts\":{},\"g9_can_transfer\":{},\"g9_can_detect\":{},\"g9_can_localize\":{},\"g9_pair_active\":{},\"g9_pair_a\":\"{}\",\"g9_pair_b\":\"{}\",\"g9_inferred_not_observed\":true",
                self.analogy_pair_edges.get("P").map(|m|m.len()).unwrap_or(0),
                self.analogy_pair_forbidden.get("P").map(|s|s.len()).unwrap_or(0),
                self.analogy_pair_requests,self.analogy_pair_declines,self.analogy_pair_timeouts,
                self.analogy_pair_conflicts,
                capability.as_ref().map(|c|c.can_transfer).unwrap_or(false),
                capability.as_ref().map(|c|c.can_detect_any_single_bad_relation).unwrap_or(false),
                capability.as_ref().map(|c|c.can_localize_any_single_bad_relation).unwrap_or(false),
                pending.is_some(),pending.map(|q|q.a.as_str()).unwrap_or(""),
                pending.map(|q|q.b.as_str()).unwrap_or(""));
            projection.insert_str(projection.len()-1,&extra);
        }
        if self.policy_version==10 || self.policy_version==11 || self.policy_version==12 || self.policy_version==13 {
            let pending=self.active_probe.pending.as_ref();
            let extra=format!(
                ",\"g10_active_live\":{},\"g10_min_mismatches\":{},\"g10_allowed\":{},\"g10_refused\":{},\"g10_unresponsive\":{},\"g10_pending_kind\":\"{}\",\"g10_pending_probe\":{},\"g10_pending_seq\":{},\"g10_observations\":{},\"g10_unverified_not_absolute_truth\":true",
                self.active_probe.live_count(),self.active_probe.minimum_mismatches,
                self.active_probe.allowed,self.active_probe.refused,self.active_probe.unresponsive,
                match pending { Some(Request::Permission{..})=>"PERMISSION",
                                Some(Request::Observation{..})=>"OBSERVATION", None=>"NONE" },
                pending.map(|p|p.probe()).unwrap_or(0),
                pending.map(|p|p.seq()).unwrap_or(0),
                self.active_probe.observations.len());
            projection.insert_str(projection.len()-1,&extra);
        }
        if self.policy_version==11 || self.policy_version==12 || self.policy_version==13 {
            let extra=format!(
                ",\"g11_claimed_raw_links\":{},\"g11_source_signed\":false,\"g11_frozen_raw_outside_core\":true",
                self.active_probe.witnesses.len());
            projection.insert_str(projection.len()-1,&extra);
        }
        projection
    }
    pub fn summary(&self)->String{
        let mut s=format!("RustWorld ZERO :: policy={} events={} local_cycles={} nodes={} births={} probes={} geomagnetic_offset={}\n",
            self.policy_version,self.event_index,self.cycles,self.nodes.len(),self.births,self.probes,self.external_field);
        if self.policy_version>=3 {
            s.push_str(&format!("v{}_energy ledger_total={} injected={} dissipated={} remaining={:?} rest_events={}\n",
                self.policy_version,
                self.total_energy_v3(),self.external_energy_in,self.dissipated_energy,
                self.region_resources,self.rest_events));
        }
        if self.policy_version>=4{s.push_str(&self.learning.summary());}
        if self.policy_version>=5 {
            s.push_str(&format!("g5_inquiry={:?} requests={} denials={} rest={} next_cycle={}\n",
                 self.inquiry,self.inquiries,self.inquiry_denials,self.silences,self.next_inquiry_cycle));
        }
        if self.policy_version>=6{s.push_str(&self.continuity.summary());}
        if self.policy_version>=7{s.push_str(&self.inquiry_mind.summary(&self.continuity));}
        if self.policy_version==8{
            let epochs=self.analogy.as_ref().map(|a|a.history.len()).unwrap_or(0);
            s.push_str(&format!("g8_analogy_epochs={} pending_audits={} inferred_values_are_not_observations=true\n",
                epochs,self.analogy_pending.len()));
        }
        if self.policy_version==9{
            let capability=self.analogy_pair_capability("P").ok();
            let edges=self.analogy_pair_edges.get("P").map(|m|m.len()).unwrap_or(0);
            let forbidden=self.analogy_pair_forbidden.get("P").map(|s|s.len()).unwrap_or(0);
            s.push_str(&format!(
                "g9_pair_family=P edges={} forbidden={} requests={} declines={} timeouts={} conflicts={} localized_bad={:?} budget1_explanations={} budget2_explanations={} transfer={} detect={} localize={} complete={} active={:?} inferred_values_are_not_observations=true\n",
                edges,forbidden,self.analogy_pair_requests,self.analogy_pair_declines,
                self.analogy_pair_timeouts,self.analogy_pair_conflicts,self.analogy_localized_bad,
                self.analogy_budget1_explanations,self.analogy_budget2_explanations,
                capability.as_ref().map(|c|c.can_transfer).unwrap_or(false),
                capability.as_ref().map(|c|c.can_detect_any_single_bad_relation).unwrap_or(false),
                capability.as_ref().map(|c|c.can_localize_any_single_bad_relation).unwrap_or(false),
                self.analogy_pair_complete,self.analogy_pair_inquiry));
        }
        if self.policy_version==10 || self.policy_version==11 || self.policy_version==12 || self.policy_version==13 {
            s.push_str(&self.active_probe.summary());
            if self.policy_version==11 || self.policy_version==12 || self.policy_version==13 {
                s.push_str(&format!(
                    "g11_unverified_witness_links={} (raw source bytes NOT in Core journal)\n",
                    self.active_probe.witnesses.len()));
            }
        }
        if self.policy_version==12 || self.policy_version==13 {
            match (&self.temporal_bridge,self.temporal_budget) {
                (Some(bridge),Some(budget))=>{
                    match bridge.explanation_set(budget) {
                        Ok(e)=>s.push_str(&format!(
                            "g12_temporal from={} to={} budget={} reports={} refused={} state={:?} candidates={} journal_order_is_not_continuity=true\n",
                            bridge.from_epoch,bridge.to_epoch,budget,bridge.reports.len(),
                            bridge.refused.len(),e.state,e.candidates.len())),
                        Err(reason)=>s.push_str(&format!(
                            "g12_temporal state=ERROR reason={} journal_order_is_not_continuity=true\n",reason)),
                    }
                }
                _=>s.push_str("g12_temporal bridge=NONE journal_order_is_not_continuity=true\n"),
            }
        }
        if self.policy_version==13 {
            s.push_str(&format!(
                "g13_temporal_inquiry={:?} requests={} declines={} timeouts={} unresponsive={:?} cooldown={:?} complete={} premise_sensitive={} next_cycle={}\n",
                self.temporal_inquiry,self.temporal_requests,self.temporal_declines,
                self.temporal_timeouts,self.temporal_unresponsive,self.temporal_cooldown,
                self.temporal_complete,self.temporal_premise_sensitive,self.next_temporal_cycle));
        }
        for n in &self.nodes {
            s.push_str(&format!("{} id={} {} place={} energy={} coherence={} trust={} experiences={} accepted={} refused={}\n",
                n.label,n.id,if n.mature{"mentor"}else{"learner"},
                REGIONS[n.region],n.energy,n.coherence,n.trust,n.senses,n.accepts,n.declines));
        }
        for o in &self.last_outcomes{s.push_str(&format!("last: {o}\n"))}
        s
    }
}
#[cfg(test)]mod tests{
#[test]fn g7_sensor_silence_is_timeout_not_denial_or_false_observation(){
 let mut w=World::empty();
 w.apply(&World::initial_record_v7(&[11,22,33,44])).unwrap();
 w.apply("T").unwrap();assert!(w.inquiry.is_some());
 let before=w.continuity.clone();
 for _ in 0..4{w.apply("T").unwrap();}
 assert_eq!(w.inquiry_mind.timed_out,1);
 assert_eq!(w.inquiry_mind.declined,0);
 assert!(w.inquiry.is_none());
 assert_eq!(w.continuity,before);
 assert_eq!(w.external_field,0);
 assert!(w.observatory_json().contains("\"r72_probe_timeout\":1"));
}
fn g7_wait_for_inquiry(w:&mut World){
  for _ in 0..12{
    if w.inquiry.is_some(){return;}
    w.apply("T").unwrap();
  }
  panic!("Core did not inquire within bounded rest intervals");
}
#[test]fn g7_asks_for_discrimination_instead_of_repeating_next_forever(){
 let mut w=World::empty();w.apply(&World::initial_record_v7(&[1,2,3,4])).unwrap();
 let t=1_793_001_600u64-1_793_001_600u64%10800;
 w.apply("T").unwrap();
 w.apply(&format!("O;unverified;spire_1;kp_level;100;r71_0123456789abcdef01234567_{}",t)).unwrap();
 w.apply("T").unwrap();
 for i in 1..8u64 {
   g7_wait_for_inquiry(&mut w);
   w.apply(&format!("O;unverified;spire_1;kp_level;{};r71_0123456789abcdef01234567_{}",
                     100+(i as i32)*10,t+i*10800)).unwrap();
   w.apply("T").unwrap();
 }
 assert_eq!(w.continuity.periods.len(),8);
 g7_wait_for_inquiry(&mut w);
 assert!(matches!(w.inquiry_mind.pending,Some(Purpose::Audit{..})));
 let last=t+7*10800;
 w.apply(&format!("O;unverified;spire_1;kp_level;444;r71_fedcba9876543210fedcba98_{}",last)).unwrap();
 w.apply("T").unwrap();
 assert_eq!(w.continuity.periods.len(),8);
 assert_eq!(w.continuity.unresolved(),1);
 g7_wait_for_inquiry(&mut w);
 assert!(matches!(w.inquiry_mind.pending,Some(Purpose::Conflict{epoch,..}) if epoch==last));
 // An off-target 'answer' is refused, and cannot change Core evidence.
 let claims=w.continuity.periods[&last].claims.len();
 w.apply(&format!("O;unverified;spire_1;kp_level;555;r71_aaaaaaaaaaaaaaaaaaaaaaaa_{}",t)).unwrap();
 w.apply("T").unwrap();
 assert_eq!(w.continuity.periods[&last].claims.len(),claims);
 assert_eq!(w.continuity.periods[&t].claims.len(),1);
 assert!(matches!(w.inquiry_mind.pending,Some(Purpose::Conflict{..})));
 // Skin may deny; this is no new Kp measurement and no resolution.
 let cycle=w.inquiry.as_ref().unwrap().opened_cycle;
 let idx=w.inquiry.as_ref().unwrap().expected_seq+1;
 w.apply(&format!("O;unverified;spire_1;kp_decline;0;deny_000000000000000000000000_{:03}_{}",idx,cycle)).unwrap();
 w.apply("T").unwrap();
 assert!(w.inquiry.is_none());
 assert_eq!(w.continuity.unresolved(),1);
 assert_eq!(w.inquiry_mind.declined,1);
}
#[test]fn g7_repeated_incompatible_claims_never_become_a_privileged_truth(){
 let mut w=World::empty();w.apply(&World::initial_record_v7(&[1,2,3,4])).unwrap();
 let t=1_793_001_600u64-1_793_001_600u64%10800;
 w.continuity.observe(t,100,"0123456789abcdef01234567").unwrap();
 w.continuity.observe(t,300,"fedcba9876543210fedcba98").unwrap();
 w.apply("T").unwrap();
 assert!(matches!(w.inquiry_mind.pending,Some(Purpose::Conflict{..})));
 assert_eq!(w.continuity.periods[&t].first_centi_kp,100);
 assert_eq!(w.continuity.unresolved(),1);
 assert_eq!(w.external_field,0);
}


#[test]fn g6_carries_unverified_kp_over_new_publications_without_history_reset(){
 let mut w=World::empty();
 w.apply(&World::initial_record_v6(&[1,2,3,4])).unwrap();
 let t=1_793_001_600u64-(1_793_001_600u64%10800);
 let a="0123456789abcdef01234567";
 let b="fedcba9876543210fedcba98";
 for (i,val) in [167,100,133,200].iter().enumerate(){
     w.apply("T").unwrap();
     assert!(w.inquiry.is_some());
     w.apply(&format!("O;unverified;spire_1;kp_level;{};r71_{}_{}",val,a,t+i as u64*10800)).unwrap();
     w.apply("T").unwrap();
 }
 assert_eq!(w.continuity.periods.len(),4);
 assert_eq!(w.learning.streams["planetary_kp_direction"].next_seq,3);
 let prior=w.learning.clone();
 w.apply("T").unwrap();
 w.apply(&format!("O;unverified;spire_1;kp_level;200;r71_{}_{}",b,t+3*10800)).unwrap();
 w.apply("T").unwrap();
 assert_eq!(w.continuity.periods.len(),4);
 assert_eq!(w.continuity.reconfirmed,1);
 assert_eq!(w.learning,prior);
 w.apply("T").unwrap();
 w.apply(&format!("O;unverified;spire_1;kp_level;100;r71_{}_{}",b,t+4*10800)).unwrap();
 w.apply("T").unwrap();
 assert_eq!(w.continuity.periods.len(),5);
 assert_eq!(w.learning.streams["planetary_kp_direction"].next_seq,4);
 assert_eq!(w.external_field,0);
}
#[test]fn g6_preserves_disagreement_as_disagreement_not_overwrite(){
 let mut w=World::empty();
 w.apply(&World::initial_record_v6(&[1,2,3,4])).unwrap();
 let t=1_793_001_600u64-(1_793_001_600u64%10800);
 w.apply("T").unwrap();
 w.apply(&format!("O;unverified;spire_1;kp_level;167;r71_0123456789abcdef01234567_{}",t)).unwrap();
 w.apply("T").unwrap();
 w.apply("T").unwrap();
 w.apply(&format!("O;unverified;spire_1;kp_level;100;r71_fedcba9876543210fedcba98_{}",t)).unwrap();
 w.apply("T").unwrap();
 assert_eq!(w.continuity.periods[&t].first_centi_kp,167);
 assert_eq!(w.continuity.contradictions,1);
 assert_eq!(w.continuity.unresolved(),1);
 assert!(w.learning.streams.is_empty());
 assert_eq!(w.external_field,0);
}
#[test]fn g6_old_g5_rejects_new_channel_and_g6_requires_core_inquiry(){
 let mut old=World::empty();
 old.apply(&World::initial_record_v5(&[1,2,3,4])).unwrap();
 old.apply("O;unverified;spire_1;kp_level;167;r71_0123456789abcdef01234567_1792972800").unwrap();
 old.apply("T").unwrap();
 assert_eq!(old.external_field,0);
 assert_eq!(old.learning.streams.len(),0);
 let mut w=World::empty();
 w.apply(&World::initial_record_v6(&[1,2,3,4])).unwrap();
 w.apply("O;unverified;spire_1;kp_level;167;r71_0123456789abcdef01234567_1792972800").unwrap();
 w.apply("T").unwrap();
 assert_eq!(w.continuity.periods.len(),0);
}


#[test]fn g5_request_is_core_owned_and_refusal_is_not_fake_observation(){
 let mut w=World::empty();
 w.apply(&World::initial_record_v5(&[1,2,3,4])).unwrap();
 assert!(w.inquiry.is_none());
 // unsolicited observation before any Core query is rejected
 w.apply("O;unverified;spire_1;kp_change;1;r63_0123456789abcdef01234567_001").unwrap();
 w.apply("T").unwrap();
 assert!(w.learning.streams.is_empty());
 assert_eq!(w.inquiries,1);
 assert_eq!(w.inquiry.as_ref().unwrap().expected_seq,0);
 w.apply("O;unverified;spire_1;kp_decline;0;deny_0123456789abcdef01234567_001_1").unwrap();
 w.apply("T").unwrap();
 assert!(w.inquiry.is_none());
 assert_eq!(w.inquiry_denials,1);
 assert!(w.learning.streams.is_empty());
 assert_eq!(w.external_field,0);
 w.apply("T").unwrap();assert!(w.inquiry.is_none());
 w.apply("T").unwrap();assert!(w.inquiry.is_none());
 w.apply("T").unwrap();assert!(w.inquiry.is_some());
}
#[test]fn g5_can_decline_without_ever_receiving_source_data(){
 let mut w=World::empty();
 w.apply(&World::initial_record_v5(&[11,22,33,44])).unwrap();
 w.apply("T").unwrap();
 assert!(w.inquiry.is_some());
 w.apply("O;unverified;spire_1;kp_decline;0;deny_000000000000000000000000_001_1").unwrap();
 w.apply("T").unwrap();
 assert_eq!(w.inquiry_denials,1);
 assert!(w.learning.streams.is_empty());
 assert_eq!(w.external_field,0);
 assert!(w.inquiry.is_none());
}
#[test]fn g5_correction_requires_pending_matching_request(){
 let mut w=World::empty();
 w.apply(&World::initial_record_v5(&[1,2,3,4])).unwrap();
 w.apply("T").unwrap();
 w.apply("O;unverified;spire_1;kp_change;-1;r63_0123456789abcdef01234567_002").unwrap();
 w.apply("T").unwrap();
 assert!(w.learning.streams.is_empty());
 assert!(w.inquiry.is_some());
 w.apply("O;unverified;spire_1;kp_change;1;r63_0123456789abcdef01234567_001").unwrap();
 w.apply("T").unwrap();
 let key="kp_0123456789abcdef01234567";
 assert_eq!(w.learning.streams[key].next_seq,1);
 assert!(w.inquiry.is_none()); // next inquiry is deferred one local cycle
 assert_eq!(w.external_field,0);
 w.apply("O;unverified;spire_1;kp_change;1;r63_fedcba9876543210fedcba98_002").unwrap();
 w.apply("T").unwrap();
 assert_eq!(w.learning.streams[key].next_seq,1);
 assert_eq!(w.inquiry.as_ref().unwrap().stream.as_deref(),Some(key));
}
#[test]fn g5_rests_without_unrequested_sensing_when_history_confident(){
 let mut w=World::empty();
 w.apply(&World::initial_record_v5(&[1,2,3,4])).unwrap();
 let key="kp_0123456789abcdef01234567";
 for i in 0..24u64 {w.learning.observe(key,i,"same","synthetic").unwrap();}
 w.inquiry_stream=Some(key.into());
 assert_eq!(w.learning.streams[key].curiosity(),"REST");
 w.cycles=5;
 w.apply("T").unwrap(); // cycle=6, not periodic check: chooses REST
 assert!(w.inquiry.is_none());
 assert!(w.silences>0);
 assert_eq!(w.external_field,0);
}

#[test]fn r69_kp_requires_verified_order_in_its_unverified_stream(){
 let mut w=World::empty();
 w.apply(&World::initial_record_v4(&[1,2,3,4])).unwrap();
 let first="r63_0123456789abcdef01234567_001";
 let third="r63_0123456789abcdef01234567_003";
 let second="r63_0123456789abcdef01234567_002";
 w.apply(&format!("O;unverified;spire_1;kp_change;-1;{third}")).unwrap();
 w.apply("T").unwrap();
 assert!(w.learning.streams.is_empty(),"chronology must fail closed");
 w.apply(&format!("O;unverified;spire_1;kp_change;1;{first}")).unwrap();
 w.apply("T").unwrap();
 assert_eq!(w.learning.streams["kp_0123456789abcdef01234567"].next_seq,1);
 w.apply(&format!("O;unverified;spire_1;kp_change;-1;{second}")).unwrap();
 w.apply("T").unwrap();
 assert_eq!(w.learning.streams["kp_0123456789abcdef01234567"].next_seq,2);
 assert_eq!(w.learning.streams["kp_0123456789abcdef01234567"].history,vec!["up","down"]);
 assert_eq!(w.external_field,0);
}

#[test]fn g4_skin_unverified_kp_informs_learning_not_environment(){
 let mut w=World::empty();
 w.apply(&World::initial_record_v4(&[1,2,3,4])).unwrap();
 let energy=w.total_energy_v3();
 w.apply("O;unverified;spire_1;kp_change;1;r63_0123456789abcdef01234567_001").unwrap();
 assert!(w.learning.streams.is_empty());
 assert_eq!(w.external_field,0);
 w.apply("T").unwrap();
 assert_eq!(w.external_field,0);
 assert_eq!(w.learning.streams["kp_0123456789abcdef01234567"].next_seq,1);
 assert_eq!(w.learning.streams["kp_0123456789abcdef01234567"].history,vec!["up"]);
 assert_eq!(w.learning.streams["kp_0123456789abcdef01234567"].origin_claim,"unverified");
 assert_eq!(w.total_energy_v3(),energy+w.external_energy_in);
 w.apply("O;noaa;spire_1;kp_change;-1;fake_source").unwrap();
 w.apply("T").unwrap();
 assert_eq!(w.learning.streams["kp_0123456789abcdef01234567"].next_seq,1);
 assert_eq!(w.external_field,0);
 let mut old=World::empty();
 old.apply(&World::initial_record_v3(&[1,2,3,4])).unwrap();
 old.apply("O;unverified;spire_1;kp_change;1;legacy").unwrap();
 old.apply("T").unwrap();
 assert!(old.learning.streams.is_empty());
 assert_eq!(old.external_field,0);
}
#[test]fn g4_kp_learning_refuses_unpaid_or_out_of_domain_offer(){
 let mut w=World::empty();
 w.apply(&World::initial_record_v4(&[1,2,3,4])).unwrap();
 w.nodes[2].energy=0;
 w.apply("O;unverified;spire_1;kp_change;1;r63_0123456789abcdef01234567_001").unwrap();
 w.apply("T").unwrap();
 assert_eq!(w.learning.streams.len(),0);
 w.nodes[2].energy=50;
 w.apply("O;unverified;spire_1;kp_change;99;r63_fedcba9876543210fedcba98_001").unwrap();
 w.apply("T").unwrap();
 assert_eq!(w.learning.streams.len(),0);
}

#[test]fn g4_cannot_experience_without_paid_capacity(){
 let mut w=World::empty();
 w.apply(&World::initial_record_v4(&[1,2,3,4])).unwrap();
 w.nodes[2].energy=0;
 let original=w.summary();
 assert!(w.apply("E;synthetic;sp;0;new").is_err());
 assert_eq!(original,w.summary());
 assert_eq!(w.learning.streams.len(),0);
 w.nodes[2].energy=1;
 let before=w.total_energy_v3();
 w.apply("E;synthetic;sp;0;new").unwrap();
 assert_eq!(before,w.total_energy_v3());
 assert_eq!(w.nodes[2].energy,0);
 assert_eq!(w.dissipated_energy,1);
}

#[test]fn g4_json_projection_has_actual_quoted_field_names_not_slash_quote_text(){
 let mut w=World::empty();
 w.apply(&World::initial_record_v4(&[11,22,33,44])).unwrap();
 w.apply("E;synthetic;s;0;blue").unwrap();
 let j=w.observatory_json();
 assert!(j.contains(",\"learning_streams\":1"));
 assert!(!j.as_bytes().windows(2).any(|p|p==b"\\\""));
 assert!(j.ends_with('}'));
}
#[test]fn g4_experience_core_is_opt_in_and_old_world_stays_unchanged(){
 let mut w=World::empty();
 w.apply(&World::initial_record_v4(&[11,22,33,44])).unwrap();
 for i in 0..160 {
  w.apply(&format!("E;synthetic;pattern;{};{}",i,if i%2==0{"left"}else{"right"})).unwrap();
 }
 assert_eq!(w.learning.streams["pattern"].next_seq,160);
 assert!(w.learning.streams["pattern"].prediction().is_some());
 let previous=w.summary();
 assert!(w.apply("E;synthetic;pattern;159;left").is_err());
 assert!(w.apply("E;noaa;pattern;160;right").is_err());
 assert_eq!(previous,w.summary());
 assert!(w.observatory_json().contains("learning_streams"));
 w.apply("F;0123456789abcdef0123456789abcdef").unwrap();
 let mut old=World::empty();
 old.apply(&World::initial_record_v3(&[11,22,33,44])).unwrap();
 assert!(old.apply("E;synthetic;pattern;0;left").is_err());
 assert_eq!(old.learning.streams.len(),0);
}

use super::*;
fn world()->World{
    let mut w=World::empty();w.apply(&World::initial_record(&[1,2,3,4])).unwrap();w
}
#[test]fn genesis_and_events(){let w=world();assert_eq!(w.nodes.len(),4);assert_eq!(w.event_index,1);}
#[test]fn cannot_overwrite_anchor(){
    let mut w=world();assert!(w.apply("O;noaa;mentor_ro;geomagnetic;20;nonce1").is_err());
    assert_eq!(w.nodes[0].energy,850);
}
#[test]fn untrusted_offer_not_authority(){
 let mut w=world();w.apply("O;noaa;spire_1;geomagnetic;350;one").unwrap();
 assert_eq!(w.external_field,0);
 w.apply("T").unwrap();assert_eq!(w.external_field,350);
 assert_eq!(w.nodes[2].accepts,1);
 assert!(w.apply("O;noaa;spire_1;geomagnetic;350;one").is_err());
}
#[test]fn refusal_and_probe_cost(){
 let mut w=world();w.apply("O;fake;spire_1;geomagnetic;500;reject").unwrap();
 w.apply("T").unwrap();assert_eq!(w.external_field,0);
 assert_eq!(w.nodes[2].declines,1);
 let before=w.nodes[2].energy;w.apply("W;spire_1;gentle").unwrap();
 assert_eq!(w.nodes[2].energy,before-1);
}
#[test]fn new_individuation_from_multiple_coupled_histories(){
 let mut w=world();for _ in 0..21{w.apply("T").unwrap();}
 assert!(w.nodes.len()>4);assert!(w.births>=1);
 assert!(w.nodes.iter().any(|n|!n.mature&&n.visits.iter().any(|x|*x>0)));
}
#[test]fn identical_initial_world_different_histories_diff_future(){
 let mut a=world();let mut b=a.clone();
 a.apply("O;noaa;spire_1;geomagnetic;600;onlya").unwrap();
 a.apply("T").unwrap();b.apply("T").unwrap();
 assert_ne!(a.external_field,b.external_field);
 assert_ne!(a.nodes[2].accepts,b.nodes[2].accepts);
}
#[test]fn v2_allows_mentoring_and_differentiated_continent(){
 let mut w=World::empty();w.apply(&World::initial_record_v2(&[1,2,3,4])).unwrap();
 assert_eq!(w.policy_version,2);
 for _ in 0..26{w.apply("T").unwrap();}
 assert!(w.nodes.iter().filter(|n|!n.mature).any(|n|n.accepts>0));
 assert!(w.nodes.iter().filter(|n|!n.mature).any(|n|n.visits.iter().filter(|&&v|v>0).count()>2));
}
#[test]fn v1_historical_policy_is_unchanged(){
 let mut w=world();for _ in 0..25{w.apply("T").unwrap();}
 assert_eq!(w.policy_version,1);
 assert_eq!(w.nodes[2].accepts,0);
 assert_eq!(w.nodes[2].declines,6);
 assert_eq!(w.nodes.len(),6);
}
#[test]fn observatory_projection_does_not_mutate_core(){
 let mut w=world();w.apply("T").unwrap();let old=w.summary();
 let snapshot=w.observatory_json();
 assert!(snapshot.contains("rustworld-zero-observer-v1"));
 assert!(snapshot.contains("\"nodes\":["));
 assert_eq!(old,w.summary());
}
#[test]fn v3_energy_balance_and_active_observation_after_512_cycles(){
 let mut w=World::empty();w.apply(&World::initial_record_v3(&[11,22,33,44])).unwrap();
 let conserved=w.total_energy_v3();
 assert_eq!(conserved,27000);
 for _ in 0..512 {
     w.apply("T").unwrap();
     assert_eq!(w.total_energy_v3(),conserved+w.external_energy_in);
 }
 assert_eq!(w.policy_version,3);
 assert!(w.nodes.len()>=5);
 assert!(w.nodes.iter().filter(|n|!n.mature).any(|n|n.energy>0&&n.senses>=100));
 assert!(w.nodes.iter().all(|n|n.energy>=0));
}
#[test]fn v3_active_probe_must_account_energy_transfer(){
 let mut w=World::empty();w.apply(&World::initial_record_v3(&[1,2,3,4])).unwrap();
 let conserved=w.total_energy_v3();
 w.apply("W;spire_1;strong").unwrap();
 assert_eq!(w.total_energy_v3(),conserved);
 assert_eq!(w.nodes[2].energy,645);
 assert_eq!(w.dissipated_energy,5);
}
#[test]fn v1_and_v2_energy_rules_unchanged(){
 let mut a=world();let mut b=World::empty();
 b.apply(&World::initial_record_v2(&[1,2,3,4])).unwrap();
 for _ in 0..512{a.apply("T").unwrap();b.apply("T").unwrap();}
 assert_eq!(a.policy_version,1);
 assert_eq!(b.policy_version,2);
 assert!(b.nodes.iter().filter(|n|!n.mature).any(|n|n.energy==0));
 assert_eq!(a.external_energy_in,0);
 assert_eq!(b.external_energy_in,0);
}
#[test]fn v3_starvation_refuses_free_experience(){
 let mut w=World::empty();
 w.apply(&World::initial_record_v3(&[101,202,303,404])).unwrap();
 w.region_resources=[0;6]; // lab negative control: no inherited stored resources
 w.nodes[2].energy=0;w.nodes[3].energy=0;
 let prior=w.total_energy_v3();
 w.apply("T").unwrap();
 assert_eq!(w.total_energy_v3(),prior+w.external_energy_in);
 assert!(w.rest_events>0,"a zero-resource learner must rest");
 assert_eq!(w.nodes[3].senses,0,"no sensory experience without paid cost");
 for _ in 0..30{w.apply("T").unwrap();}
 assert_eq!(w.total_energy_v3(),prior+w.external_energy_in);
 assert!(w.nodes[3].senses>0,"resource supply can permit later observation");
}
#[test]fn v3_external_signal_has_dissipative_cost(){
 let mut w=World::empty();
 w.apply(&World::initial_record_v3(&[1,2,3,4])).unwrap();
 let prior=w.total_energy_v3();
 w.apply("O;noaa;spire_1;geomagnetic;230;costed1").unwrap();
 assert_eq!(w.total_energy_v3(),prior);
 w.apply("T").unwrap();
 assert_eq!(w.total_energy_v3(),prior+w.external_energy_in);
 assert_eq!(w.external_field,230);
 assert_eq!(w.nodes[2].accepts,1);
}
#[test]fn denied_genesis_is_transactional_even_without_journal(){
 let mut w=World::empty();
 assert!(w.apply("G3;1;2;2;4").is_err());
 assert_eq!(w.policy_version,0);
 assert_eq!(w.region_resources,[0;6]);
 assert!(w.nodes.is_empty());
 w.apply(&World::initial_record(&[1,2,3,4])).unwrap();
 let version=w.policy_version;let resources=w.region_resources;let before=w.summary();
 assert!(w.apply("G3;4;5;6;7").is_err());
 assert_eq!(w.policy_version,version);
 assert_eq!(w.region_resources,resources);
 assert_eq!(w.summary(),before);
}
#[test]fn g3_branch_is_explicit_event_without_free_resource(){
 let mut a=World::empty();a.apply(&World::initial_record_v3(&[1,2,3,4])).unwrap();
 let before=a.total_energy_v3();let prior_nodes=a.nodes.len();
 a.apply("F;0123456789abcdef0123456789abcdef").unwrap();
 assert_eq!(a.total_energy_v3(),before);
 assert_eq!(a.nodes.len(),prior_nodes);
 assert_eq!(a.event_index,2);
 assert!(a.apply("F;notvalid").is_err());
 let mut v2=World::empty();v2.apply(&World::initial_record_v2(&[1,2,3,4])).unwrap();
 assert!(v2.apply("F;0123456789abcdef0123456789abcdef").is_err());
}
#[test]fn record_format_refuses_payload(){
 assert!(World::offer_record("x;w","spire_1","geomagnetic",1,"n").is_err());
 assert!(World::offer_record("x","spire_1","geomagnetic",1001,"n").is_err());
}
}
#[cfg(test)]
mod andreas_g16_tests {
    use super::*;

    fn ids()->[u128;4]{[101,102,103,104]}

    #[test]
    fn g8_full_same_event_audit_commits_epoch_and_predicts_read_only() {
        let mut w=World::empty();
        w.apply(&World::initial_record_v8(&ids())).unwrap();
        assert_eq!(w.policy_version,8);
        assert!(w.analogy.is_some());

        let rows=[
            ("mentor_ro",0u8),
            ("mentor_lek",1u8),
            ("spire_1",0u8),
            ("spire_2",1u8),
        ];
        for (node,value) in rows {
            let event=World::analogy_record("P","event_1",node,value,"local_manual").unwrap();
            w.apply(&event).unwrap();
        }

        assert_eq!(w.analogy_pending.len(),0);
        assert_eq!(w.analogy.as_ref().unwrap().history.len(),1);
        let before_events=w.event_index;
        let inferred=w.analogy_predict("P",1).unwrap();
        assert_eq!(inferred["mentor_ro"],1);
        assert_eq!(inferred["mentor_lek"],0);
        assert_eq!(inferred["spire_1"],1);
        assert_eq!(inferred["spire_2"],0);
        assert_eq!(w.event_index,before_events);
    }

    #[test]
    fn g8_different_event_ids_never_form_one_audit() {
        let mut w=World::empty();
        w.apply(&World::initial_record_v8(&ids())).unwrap();

        for (event,node,value) in [
            ("e1","mentor_ro",0u8),
            ("e1","mentor_lek",1u8),
            ("e2","spire_1",0u8),
            ("e2","spire_2",1u8),
        ] {
            w.apply(&World::analogy_record("P",event,node,value,"local_manual").unwrap()).unwrap();
        }

        assert_eq!(w.analogy.as_ref().unwrap().history.len(),0);
        assert_eq!(w.analogy_pending.len(),2);
        assert!(w.analogy_predict("P",0).is_err());
    }

    #[test]
    fn g8_reaudit_changes_only_target_family_epoch() {
        let mut w=World::empty();
        w.apply(&World::initial_record_v8(&ids())).unwrap();

        for (family,event,values) in [
            ("P","p0",[0u8,1,0,1]),
            ("Q","q0",[1u8,1,0,0]),
        ] {
            for (node,value) in ["mentor_ro","mentor_lek","spire_1","spire_2"].into_iter().zip(values) {
                w.apply(&World::analogy_record(family,event,node,value,"local_manual").unwrap()).unwrap();
            }
        }

        let q_before=w.analogy.as_ref().unwrap().current["Q"].clone();

        for (node,value) in ["mentor_ro","mentor_lek","spire_1","spire_2"].into_iter().zip([1u8,0,0,0]) {
            w.apply(&World::analogy_record("P","p1",node,value,"local_manual").unwrap()).unwrap();
        }

        let ledger=w.analogy.as_ref().unwrap();
        assert_eq!(ledger.current["P"].epoch_id,1);
        assert_eq!(ledger.current["Q"],q_before);
        assert_eq!(ledger.history.len(),3);
    }

    #[test]
    fn g7_cannot_accept_g8_analogy_events() {
        let mut w=World::empty();
        w.apply(&World::initial_record_v7(&ids())).unwrap();
        let before=w.summary();
        let event=World::analogy_record("P","e1","mentor_ro",0,"local_manual").unwrap();
        assert!(w.apply(&event).is_err());
        assert_eq!(w.summary(),before);
        assert_eq!(w.policy_version,7);
    }

    #[test]
    fn completed_g8_audit_cannot_be_replayed_as_new_epoch() {
        let mut w=World::empty();
        w.apply(&World::initial_record_v8(&ids())).unwrap();
        for (node,value) in ["mentor_ro","mentor_lek","spire_1","spire_2"].into_iter().zip([0u8,1,0,1]) {
            w.apply(&World::analogy_record("P","e1",node,value,"local_manual").unwrap()).unwrap();
        }
        let before=w.analogy.as_ref().unwrap().history.len();
        let replay=World::analogy_record("P","e1","mentor_ro",0,"local_manual").unwrap();
        assert!(w.apply(&replay).is_err());
        assert_eq!(w.analogy.as_ref().unwrap().history.len(),before);
    }
}

#[cfg(test)]
mod andreas_g17_tests {
    use super::*;

    fn ids()->[u128;4]{[201,202,203,204]}

    fn answer_current(w:&mut World,ra:u8,rb:u8){
        let q=w.analogy_pair_inquiry.clone().expect("Core pair inquiry");
        let event=World::analogy_pair_answer_record(
            &q.family,&q.event_id,&q.a,ra,&q.b,rb,"unit_skin").unwrap();
        w.apply(&event).unwrap();
    }

    #[test]
    fn g9_core_builds_detection_graph_and_transfer_is_read_only(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v9(&ids())).unwrap();
        assert_eq!(w.policy_version,9);

        for _ in 0..4 {
            w.apply("T").unwrap();
            assert!(w.analogy_pair_inquiry.is_some());
            answer_current(&mut w,0,0);
        }
        w.apply("T").unwrap();

        let cap=w.analogy_pair_capability("P").unwrap();
        assert!(cap.can_transfer);
        assert!(cap.can_detect_any_single_bad_relation);
        assert!(!cap.can_localize_any_single_bad_relation);
        assert!(w.analogy_pair_complete);
        assert_eq!(w.analogy_pair_edges["P"].len(),4);

        let before=w.event_index;
        assert_eq!(w.analogy_pair_predict("P","mentor_ro",1,"spire_2").unwrap(),Some(1));
        assert_eq!(w.event_index,before);
    }

    #[test]
    fn g9_decline_creates_no_relation_and_forces_replan(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v9(&ids())).unwrap();
        w.apply("T").unwrap();
        let first=w.analogy_pair_inquiry.clone().unwrap();
        let first_key=pair_key(&first.a,&first.b);

        let event=World::analogy_pair_decline_record(
            &first.family,&first.event_id,&first.a,&first.b,"unit_skin").unwrap();
        w.apply(&event).unwrap();

        assert_eq!(w.analogy_pair_edges.get("P").map(|m|m.len()).unwrap_or(0),0);
        assert!(w.analogy_pair_forbidden["P"].contains(&first_key));
        assert_eq!(w.analogy_pair_declines,1);

        w.apply("T").unwrap();
        let second=w.analogy_pair_inquiry.clone().unwrap();
        assert_ne!(pair_key(&second.a,&second.b),first_key);
    }

    #[test]
    fn g9_odd_cycle_marks_conflict_and_blocks_counterfactual_transfer(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v9(&ids())).unwrap();

        for i in 0..4 {
            w.apply("T").unwrap();
            if i<3 {answer_current(&mut w,0,0)}
            else {answer_current(&mut w,0,1)}
        }

        assert_eq!(w.analogy_pair_conflicts,1);
        let labels=w.nodes.iter().map(|n|n.label.clone()).collect::<Vec<_>>();
        assert!(!pair_graph_consistent(&labels,&w.analogy_pair_edges["P"]).unwrap());
        assert!(w.analogy_pair_predict("P","mentor_ro",0,"spire_2").is_err());
    }

    #[test]
    fn g9_silence_is_timeout_not_decline_and_does_not_forbid_edge(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v9(&ids())).unwrap();
        w.apply("T").unwrap();
        let q=w.analogy_pair_inquiry.clone().unwrap();
        let edge=pair_key(&q.a,&q.b);

        for _ in 0..4 {w.apply("T").unwrap();}

        assert_eq!(w.analogy_pair_timeouts,1);
        assert_eq!(w.analogy_pair_declines,0);
        assert!(!w.analogy_pair_forbidden.get("P").map(|s|s.contains(&edge)).unwrap_or(false));
        assert!(w.analogy_pair_inquiry.is_none());
    }

    #[test]
    fn g8_and_g7_remain_distinct_from_g9_pair_events(){
        let pair=World::analogy_pair_answer_record(
            "P","e","mentor_ro",0,"mentor_lek",0,"unit_skin").unwrap();

        let mut g8=World::empty();
        g8.apply(&World::initial_record_v8(&ids())).unwrap();
        assert!(g8.apply(&pair).is_err());

        let mut g7=World::empty();
        g7.apply(&World::initial_record_v7(&ids())).unwrap();
        assert!(g7.apply(&pair).is_err());
    }
}


#[cfg(test)]
mod andreas_g18_world_tests {
    use super::*;

    fn ids()->[u128;4]{[301,302,303,304]}

    fn answer(w:&mut World,ra:u8,rb:u8)->(String,String){
        let q=w.analogy_pair_inquiry.clone().expect("active pair inquiry");
        let edge=pair_key(&q.a,&q.b);
        let event=World::analogy_pair_answer_record(
            &q.family,&q.event_id,&q.a,ra,&q.b,rb,"g18_unit_skin").unwrap();
        w.apply(&event).unwrap();
        edge
    }

    fn build_detect_conflict(w:&mut World)->(String,String){
        let mut bad=None;
        for i in 0..4 {
            w.apply("T").unwrap();
            if i<3 {answer(w,0,0);}
            else {bad=Some(answer(w,0,1));}
        }
        assert_eq!(w.analogy_pair_conflicts,1);
        bad.unwrap()
    }

    #[test]
    fn conflict_escalates_from_detect_to_localize_and_finds_budget1_candidate(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v9(&ids())).unwrap();
        let bad=build_detect_conflict(&mut w);

        // C4-like DETECT topology is insufficient for localization.
        let cap=w.analogy_pair_capability("P").unwrap();
        assert!(cap.can_detect_any_single_bad_relation);
        assert!(!cap.can_localize_any_single_bad_relation);

        // Core now asks for localization rather than stopping at detection.
        w.apply("T").unwrap();
        let q5=w.analogy_pair_inquiry.clone().unwrap();
        assert_eq!(q5.target,AuditTarget::LocalizeOneBadRelation);
        answer(&mut w,0,0);

        w.apply("T").unwrap();
        let q6=w.analogy_pair_inquiry.clone().unwrap();
        assert_eq!(q6.target,AuditTarget::LocalizeOneBadRelation);
        answer(&mut w,0,0);

        // One more Core cycle evaluates the now sufficient topology.
        w.apply("T").unwrap();
        let cap=w.analogy_pair_capability("P").unwrap();
        assert!(cap.can_localize_any_single_bad_relation);
        assert_eq!(w.analogy_pair_edges["P"].len(),6);
        assert_eq!(w.analogy_pair_conflicts,1);
        assert_eq!(w.analogy_localized_bad,Some(bad));
        assert!(w.analogy_pair_complete);
        assert!(w.last_outcomes.iter().any(|x|
            x.contains("CANDIDATE_UNDER_BUDGET_1")));
    }

    #[test]
    fn refusal_of_required_localization_edge_preserves_unresolved_blame(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v9(&ids())).unwrap();
        build_detect_conflict(&mut w);

        w.apply("T").unwrap();
        let q=w.analogy_pair_inquiry.clone().unwrap();
        assert_eq!(q.target,AuditTarget::LocalizeOneBadRelation);
        let refused=pair_key(&q.a,&q.b);
        let event=World::analogy_pair_decline_record(
            &q.family,&q.event_id,&q.a,&q.b,"g18_unit_skin").unwrap();
        w.apply(&event).unwrap();

        assert!(w.analogy_pair_forbidden["P"].contains(&refused));
        assert_eq!(w.analogy_localized_bad,None);

        // K4 is the only simple four-node topology with lambda>=3.
        // Permanently forbidding one missing edge makes the target impossible.
        w.apply("T").unwrap();
        assert!(w.analogy_pair_complete);
        assert_eq!(w.analogy_localized_bad,None);
        assert!(w.last_outcomes.iter().any(|x|
            x.contains("TARGET_IMPOSSIBLE_AFTER_ACCESS_LIMITS")));
    }

    #[test]
    fn unresolved_conflict_is_counted_once_while_extra_audits_accumulate(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v9(&ids())).unwrap();
        build_detect_conflict(&mut w);
        assert_eq!(w.analogy_pair_conflicts,1);

        w.apply("T").unwrap();
        answer(&mut w,0,0);
        assert_eq!(w.analogy_pair_conflicts,1);

        w.apply("T").unwrap();
        answer(&mut w,0,0);
        assert_eq!(w.analogy_pair_conflicts,1);
    }
}


#[cfg(test)]
mod andreas_g19_world_tests {
    use super::*;

    fn ids()->[u128;4]{[401,402,403,404]}

    fn answer(w:&mut World,ra:u8,rb:u8)->(String,String){
        let q=w.analogy_pair_inquiry.clone().unwrap();
        let edge=pair_key(&q.a,&q.b);
        let event=World::analogy_pair_answer_record(
            &q.family,&q.event_id,&q.a,ra,&q.b,rb,"g19_unit_skin").unwrap();
        w.apply(&event).unwrap();
        edge
    }

    #[test]
    fn one_error_world_is_unique_at_budget1_but_has_three_budget2_explanations(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v9(&ids())).unwrap();

        for i in 0..4{
            w.apply("T").unwrap();
            if i<3{answer(&mut w,0,0);}else{answer(&mut w,0,1);}
        }
        for _ in 0..2{
            w.apply("T").unwrap();
            answer(&mut w,0,0);
        }
        w.apply("T").unwrap();

        assert_eq!(w.analogy_budget1_explanations,1);
        assert_eq!(w.analogy_budget2_explanations,3);
        assert!(w.analogy_localized_bad.is_some());
        assert!(w.last_outcomes.iter().any(|x|
            x.contains("budget1_explanations=1") &&
            x.contains("budget2_explanations=3")));
    }

    #[test]
    fn two_error_world_has_same_budget_counts_and_wrong_budget1_candidate(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v9(&ids())).unwrap();

        let mut actual_bad=Vec::new();
        for i in 0..4{
            w.apply("T").unwrap();
            if i<3{answer(&mut w,0,0);}
            else{actual_bad.push(answer(&mut w,0,1));}
        }

        w.apply("T").unwrap();
        actual_bad.push(answer(&mut w,0,1));
        w.apply("T").unwrap();
        answer(&mut w,0,0);
        w.apply("T").unwrap();

        assert_eq!(w.analogy_budget1_explanations,1);
        assert_eq!(w.analogy_budget2_explanations,3);

        let candidate=w.analogy_localized_bad.clone().unwrap();
        assert!(!actual_bad.contains(&candidate));
        assert_eq!(actual_bad.len(),2);
    }
}


#[cfg(test)]
mod andreas_g24_world_tests {
    use super::*;
    use crate::temporal::TemporalExplanationState;

    fn ids()->[u128;4]{[401,402,403,404]}

    #[test]
    fn g12_requires_explicit_bridge_before_temporal_reports(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v12(&ids())).unwrap();
        assert_eq!(w.policy_version,12);
        assert!(w.temporal_bridge.is_none());

        let report=World::temporal_report_record(
            "mentor_ro","mentor_lek",0,"unit").unwrap();
        assert!(w.apply(&report).is_err());
        assert!(w.temporal_bridge.is_none());
    }

    #[test]
    fn g12_k4_one_bit_report_is_zero_only_under_budget1(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v12(&ids())).unwrap();
        w.apply(&World::temporal_open_record("epoch0","epoch1",1).unwrap()).unwrap();

        for (a,b,q) in [
            ("mentor_ro","mentor_lek",1),
            ("mentor_ro","spire_1",0),
            ("mentor_ro","spire_2",0),
            ("mentor_lek","spire_1",0),
            ("mentor_lek","spire_2",0),
            ("spire_1","spire_2",0),
        ] {
            w.apply(&World::temporal_report_record(a,b,q,"unit").unwrap()).unwrap();
        }

        let e=w.temporal_explanations().unwrap();
        assert_eq!(e.state,TemporalExplanationState::ZeroOnly);
        assert_eq!(e.candidates.len(),1);
        assert_eq!(e.candidates[0].required_audit_errors.len(),1);
        assert!(e.candidates[0].full_pair_change.values().all(|q|*q==0));
    }

    #[test]
    fn g12_decline_is_not_zero_report(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v12(&ids())).unwrap();
        w.apply(&World::temporal_open_record("epoch0","epoch1",1).unwrap()).unwrap();

        w.apply(&World::temporal_report_record(
            "mentor_ro","mentor_lek",0,"unit").unwrap()).unwrap();
        w.apply(&World::temporal_decline_record(
            "mentor_lek","spire_1","unit").unwrap()).unwrap();

        let bridge=w.temporal_bridge.as_ref().unwrap();
        assert_eq!(bridge.reports.len(),1);
        assert_eq!(bridge.refused.len(),1);
        assert!(!bridge.reports.contains_key(&pair_key("mentor_lek","spire_1")));
    }

    #[test]
    fn g11_rejects_g12_temporal_events_and_remains_unchanged(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v11(&ids())).unwrap();
        let before=w.summary();
        let event=World::temporal_open_record("epoch0","epoch1",1).unwrap();
        assert!(w.apply(&event).is_err());
        assert_eq!(w.summary(),before);
        assert!(w.temporal_bridge.is_none());
    }

    #[test]
    fn g12_preserves_g11_active_probe_loop(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v12(&ids())).unwrap();
        w.apply("T").unwrap();
        assert!(w.active_probe.pending.is_some());
    }
}


#[cfg(test)]
mod andreas_g27_world_tests {
    use super::*;

    fn ids()->[u128;4]{[501,502,503,504]}

    fn open(w:&mut World){
        w.apply(&World::temporal_open_record("epoch0","epoch1",1).unwrap()).unwrap();
    }

    fn answer_current(w:&mut World,changed:u8){
        let q=w.temporal_inquiry.clone().expect("temporal inquiry");
        let e=World::temporal_answer_record(
            &q.pair.0,&q.pair.1,changed,"g27_unit_skin").unwrap();
        w.apply(&e).unwrap();
    }

    #[test]
    fn g13_core_selects_temporal_pair_after_bridge_open(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v13(&ids())).unwrap();
        open(&mut w);
        w.apply("T").unwrap();
        assert!(w.temporal_inquiry.is_some());
        assert!(w.active_probe.pending.is_none());
        assert_eq!(w.temporal_requests,1);
    }

    #[test]
    fn g13_unique_candidate_still_gets_last_physical_challenge(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v13(&ids())).unwrap();
        open(&mut w);

        for _ in 0..5 {
            w.apply("T").unwrap();
            answer_current(&mut w,0);
        }

        let e=w.temporal_explanations().unwrap();
        assert_eq!(e.candidates.len(),1);

        w.apply("T").unwrap();
        assert!(w.temporal_inquiry.is_some());
        assert_eq!(w.temporal_requests,6);
        answer_current(&mut w,0);

        w.apply("T").unwrap();
        assert!(w.temporal_complete);
        assert!(w.temporal_inquiry.is_none());
    }

    #[test]
    fn g13_decline_forbids_only_requested_edge_and_replans(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v13(&ids())).unwrap();
        open(&mut w);
        w.apply("T").unwrap();
        let first=w.temporal_inquiry.clone().unwrap();

        let e=World::temporal_inquiry_decline_record(
            &first.pair.0,&first.pair.1,"g27_unit_skin").unwrap();
        w.apply(&e).unwrap();

        assert!(w.temporal_bridge.as_ref().unwrap().refused.contains(&first.pair));
        assert!(!w.temporal_bridge.as_ref().unwrap().reports.contains_key(&first.pair));

        w.apply("T").unwrap();
        let second=w.temporal_inquiry.clone().unwrap();
        assert_ne!(second.pair,first.pair);
    }

    #[test]
    fn g13_timeout_marks_unresponsive_not_refused_and_asks_alternate(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v13(&ids())).unwrap();
        open(&mut w);
        w.apply("T").unwrap();
        let first=w.temporal_inquiry.clone().unwrap();

        for _ in 0..4 {w.apply("T").unwrap();}

        assert_eq!(w.temporal_timeouts,1);
        assert_eq!(w.temporal_unresponsive[&first.pair],1);
        assert!(!w.temporal_bridge.as_ref().unwrap().refused.contains(&first.pair));
        assert!(!w.temporal_bridge.as_ref().unwrap().reports.contains_key(&first.pair));
        let next=w.temporal_inquiry.clone().expect("alternate temporal inquiry");
        assert_ne!(next.pair,first.pair);
    }

    #[test]
    fn g13_full_one_error_history_marks_budget_plus_one_premise_sensitivity(){
        let mut w=World::empty();
        w.apply(&World::initial_record_v13(&ids())).unwrap();
        open(&mut w);

        for i in 0..6 {
            w.apply("T").unwrap();
            answer_current(&mut w,if i==0{1}else{0});
        }
        w.apply("T").unwrap();

        assert!(w.temporal_complete);
        assert!(w.temporal_premise_sensitive);
        assert_eq!(w.temporal_explanations().unwrap().candidates.len(),1);
    }
}
