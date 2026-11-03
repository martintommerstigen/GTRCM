//! Independent integration checks for G10 within World/Journals.
//! The external synthetic law is held outside Core and never part of G10.
//! A real physical source binding remains an independent missing requirement.
use crate::active_probe::{model_answer, Request};
use crate::journal::Journal;
use crate::world::World;
use std::sync::atomic::{AtomicUsize,Ordering};
static NUMBER: AtomicUsize=AtomicUsize::new(0);

fn genesis() -> String {World::initial_record_v10(&[11,22,33,44])}

#[test]
fn opt_in_g10_preserves_all_previous_version_replay_and_no_unsolicited_inputs() {
    let mut old=World::empty();
    old.apply(&World::initial_record_v9(&[11,22,33,44])).unwrap();
    assert_eq!(old.policy_version,9);
    assert!(old.apply("PA;0;0;1;synthetic").is_err());
    assert_eq!(old.policy_version,9);

    let mut w=World::empty();
    w.apply(&genesis()).unwrap();
    assert_eq!(w.policy_version,10);
    assert_eq!(w.active_probe.live_count(),16);
    assert!(w.apply("PA;0;0;1;synthetic").is_err());
    assert!(w.apply("PG;0;2;allow;synthetic").is_err());
    assert_eq!(w.active_probe.observations.len(),0);

    w.apply("T").unwrap();
    let before=w.active_probe.clone();
    assert_eq!(w.active_probe.pending,
        Some(Request::Observation{seq:0,probe:0}));
    assert!(w.apply("PA;0;1;1;synthetic").is_err());
    assert!(w.apply("PA;0;0;1;noaa").is_err());
    assert!(w.apply("PG;0;0;allow;synthetic").is_err());
    assert_eq!(w.active_probe,before);
    w.apply("PA;0;0;0;synthetic").unwrap();
    assert_eq!(w.active_probe.live_count(),8);
    assert!(w.apply("PA;0;0;1;synthetic").is_err());
    assert_eq!(w.active_probe.replies,1);
    assert_eq!(w.active_probe.observations.len(),1);
}

#[test]
fn all_16_external_laws_learn_and_verify_new_probes_without_oracle() {
    for hidden in 0..16u8 {
        let mut w=World::empty();
        w.apply(&genesis()).unwrap();
        let initial_ledger=w.total_energy_v3();
        let mut heldout=false;
        for _ in 0..24 {
            w.apply("T").unwrap();
            let Some(req)=w.active_probe.pending.clone() else{break};
            match req {
                Request::Permission{seq,probe}=>{
                    w.apply(&format!("PG;{};{};allow;synthetic",seq,probe)).unwrap();
                }
                Request::Observation{seq,probe}=>{
                    w.apply(&format!("PA;{};{};{};synthetic",
                        seq,probe,model_answer(hidden,probe))).unwrap();
                }
            }
            if w.active_probe.replies==4 && !heldout {
                heldout=true;
                assert_eq!(w.active_probe.live_count(),1);
                assert_eq!(w.active_probe.minimum_mismatches,0);
                // Each never-before-probed input is an authentic OUT OF SAMPLE
                // test *within the synthetic family chosen by experimenter*.
                let unseen=(0..8u8).filter(|p|
                    w.active_probe.used_probes&(1u8<<p)==0).collect::<Vec<_>>();
                assert_eq!(unseen.len(),4);
                for p in unseen {
                    assert_eq!(w.active_probe.predict(p),Some(model_answer(hidden,p)));
                }
            }
        }
        assert!(heldout);
        assert_eq!(w.active_probe.replies,8);
        assert_eq!(w.active_probe.permissions,6);
        assert_eq!(w.active_probe.live_count(),1);
        assert_eq!(w.active_probe.minimum_mismatches,0);
        assert_eq!(w.active_probe.allowed,0xFF);
        assert!(w.active_probe.pending.is_none());
        assert_eq!(w.total_energy_v3(),initial_ledger+w.external_energy_in);
        assert!(w.dissipated_energy>=w.active_probe.issued as i64);
    }
}

#[test]
fn denial_and_silence_cannot_create_evidence() {
    let mut w=World::empty();w.apply(&genesis()).unwrap();
    for _ in 0..12 {
        w.apply("T").unwrap();
        let Some(req)=w.active_probe.pending.clone() else{break};
        match req {
            Request::Permission{seq,probe}=>w.apply(
                &format!("PG;{};{};deny;synthetic",seq,probe)).unwrap(),
            Request::Observation{seq,probe}=>w.apply(
                &format!("PA;{};{};{};synthetic",seq,probe,0)).unwrap(),
        }
    }
    assert_eq!(w.active_probe.replies,2);
    assert_eq!(w.active_probe.denials,6);
    assert_eq!(w.active_probe.live_count(),4);
    assert!(w.active_probe.pending.is_none());
    // Fresh separate world. Its unanswered request must never create a
    // fabricated observation or a fabricated explicit decline.
    let mut other=World::empty();other.apply(&genesis()).unwrap();
    other.apply("T").unwrap();
    assert!(other.active_probe.pending.is_some());
    for _ in 0..4 {other.apply("T").unwrap()}
    assert_eq!(other.active_probe.replies,0);
    assert_eq!(other.active_probe.timeouts,1);
    assert_eq!(other.active_probe.denials,0);
    assert!(other.active_probe.unresponsive&1!=0);
}

#[test]
fn nonlinear_external_world_refutes_unique_affine_explanation_on_later_access() {
    let mut w=World::empty();w.apply(&genesis()).unwrap();
    let nonlinear=|x:u8|model_answer(13,x)^(((x&1)!=0&&(x&2)!=0) as u8);
    let mut initially_unique=false;
    for _ in 0..24 {
        w.apply("T").unwrap();
        let Some(req)=w.active_probe.pending.clone() else{break};
        match req {
            Request::Permission{seq,probe}=>w.apply(
                &format!("PG;{};{};allow;synthetic",seq,probe)).unwrap(),
            Request::Observation{seq,probe}=>w.apply(
                &format!("PA;{};{};{};synthetic",seq,probe,nonlinear(probe))).unwrap(),
        }
        if w.active_probe.replies==4 {
            assert_eq!(w.active_probe.live_count(),1);
            assert_eq!(w.active_probe.minimum_mismatches,0);
            initially_unique=true;
        }
    }
    assert!(initially_unique);
    assert_eq!(w.active_probe.replies,8);
    assert!(w.active_probe.minimum_mismatches>0);
    assert!(w.summary().contains("conditional_model_not_truth"));
}

#[test]
fn journal_and_observer_replay_tie_core_questions_to_same_world() {
    let n=NUMBER.fetch_add(1,Ordering::Relaxed);
    let home=std::env::temp_dir().join(format!(
        "r35_gtrcm_journal_{}_{}",std::process::id(),n));
    let _=std::fs::remove_dir_all(&home);
    let mut j=Journal::new(&home,&genesis()).unwrap();
    assert_eq!(j.world.policy_version,10);
    j.append("T").unwrap();
    let req=j.world.active_probe.pending.clone().unwrap();
    assert_eq!(req,Request::Observation{seq:0,probe:0});
    j.append("PA;0;0;1;synthetic").unwrap();
    j.checked_replay().unwrap();
    let before=j.world.active_probe.clone();
    let head=j.head.clone();
    assert!(j.append("PA;0;0;0;synthetic").is_err());
    assert_eq!(j.world.active_probe,before);
    assert_eq!(j.head,head);
    j.append("T").unwrap();
    j.checked_replay().unwrap();
    let json=j.world.observatory_json();
    assert!(json.contains("\"g10_active_live\":"));
    assert!(json.contains("\"g10_unverified_not_absolute_truth\":true"));
    let reopened=Journal::open(&home).unwrap();
    assert_eq!(reopened.world.active_probe,j.world.active_probe);
    assert_eq!(reopened.head,j.head);
    let _=std::fs::remove_dir_all(&home);
}
