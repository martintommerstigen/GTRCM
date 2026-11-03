//! G11 R36: no source-credential inflation and no old-world changes.
//! A local digest is a verifiable *claim*, not source authentication.
use crate::world::World;
use crate::active_probe::Request;
use crate::journal::Journal;
use std::sync::atomic::{AtomicUsize,Ordering};

static NEXT:AtomicUsize=AtomicUsize::new(0);
const DIGEST:&str="6d5484ee2d78e2c75d1421d9938d35b4039d9fc85d7f1c5613d2a1c22848d1bc";
const WRONG_BUT_WELLFORMED:&str="0000000000000000000000000000000000000000000000000000000000000000";

fn genesis()->String{World::initial_record_v11(&[11,22,33,44])}
#[test] fn opted_in_only_and_source_claims_do_not_grant_old_worlds() {
    let mut old=World::empty();
    old.apply(&World::initial_record_v10(&[11,22,33,44])).unwrap();
    old.apply("T").unwrap();
    let before=old.active_probe.clone();
    assert!(old.apply(&format!("PW;0;0;1;{};20261103T150000Z",DIGEST)).is_err());
    assert_eq!(old.active_probe,before);
    let mut new=World::empty();new.apply(&genesis()).unwrap();
    assert_eq!(new.policy_version,11);
    new.apply("T").unwrap();
    assert!(new.apply("PA;0;0;1;local_manual").is_err());
    assert!(new.apply("PG;0;2;allow;local_manual").is_err());
    assert!(new.active_probe.observations.is_empty());
    assert_eq!(new.active_probe.pending,Some(Request::Observation{seq:0,probe:0}));
}
#[test] fn witness_link_validated_for_shape_and_core_requested_contact() {
    let mut w=World::empty();w.apply(&genesis()).unwrap();
    w.apply("T").unwrap();
    let original=w.active_probe.clone();
    assert!(w.apply("PW;0;1;1;6d5484ee2d78e2c75d1421d9938d35b4039d9fc85d7f1c5613d2a1c22848d1bc;20261103T150000Z").is_err());
    assert!(w.apply("PW;0;0;0;NOPE;20261103T150000Z").is_err());
    assert!(w.apply(&format!("PW;0;0;0;{};bad",DIGEST)).is_err());
    assert_eq!(w.active_probe,original);
    w.apply(&format!("PW;0;0;1;{};20261103T150000Z",DIGEST)).unwrap();
    assert_eq!(w.active_probe.observations.len(),1);
    assert_eq!(w.active_probe.witnesses.len(),1);
    assert_eq!(w.active_probe.witnesses[0].raw_sha256,DIGEST);
    assert_eq!(w.active_probe.witnesses[0].sample_utc,"20261103T150000Z");
    assert!(w.apply(&format!("PW;0;0;1;{};20261103T150000Z",DIGEST)).is_err());
}
#[test] fn fake_well_formed_digest_needs_independent_raw_source_audit() {
    let mut w=World::empty();w.apply(&genesis()).unwrap();w.apply("T").unwrap();
    // The Core deliberately DOES NOT have raw NOAA bytes, TLS path or source
    // signature. It cannot reject a plausible *claim* with wrong content.
    w.apply(&format!("PW;0;0;1;{};20261103T150000Z",WRONG_BUT_WELLFORMED)).unwrap();
    assert_eq!(w.active_probe.witnesses[0].raw_sha256,WRONG_BUT_WELLFORMED);
    assert!(w.summary().contains("NOT_INSTRUMENT_ATTESTATION"));
}
#[test] fn replay_reconstitutes_exact_claimed_source_records() {
    let n=NEXT.fetch_add(1,Ordering::Relaxed);
    let home=std::env::temp_dir().join(format!("gtrcm_r36_claim_{}_{}",std::process::id(),n));
    let _=std::fs::remove_dir_all(&home);
    let mut j=Journal::new(&home,&genesis()).unwrap();
    j.append("T").unwrap();
    j.append(&format!("PW;0;0;0;{};20261102T180000Z",DIGEST)).unwrap();
    j.checked_replay().unwrap();
    let head=j.head.clone();
    let b=j.world.active_probe.witnesses.clone();
    assert!(j.append(&format!("PW;0;0;1;{};20261102T180000Z",DIGEST)).is_err());
    assert_eq!(j.head,head);
    let reopened=Journal::open(&home).unwrap();
    reopened.checked_replay().unwrap();
    assert_eq!(reopened.world.active_probe.witnesses,b);
    assert_eq!(reopened.head,head);
    let _=std::fs::remove_dir_all(&home);
}
#[test] fn refusal_and_silence_do_not_become_observations() {
    let mut w=World::empty();w.apply(&genesis()).unwrap();
    for _ in 0..25 {
        w.apply("T").unwrap();
        let req=match w.active_probe.pending.clone(){Some(r)=>r,None=>break};
        match req {
            Request::Permission{seq,probe}=>{
                w.apply(&format!("P11G;{};{};deny",seq,probe)).unwrap();
            }
            Request::Observation{seq,probe}=>{
                w.apply(&format!("PW;{};{};0;{};20261102T180000Z",
                    seq,probe,DIGEST)).unwrap();
            }
        }
    }
    assert_eq!(w.active_probe.replies,2);
    assert_eq!(w.active_probe.denials,6);
    assert_eq!(w.active_probe.witnesses.len(),2);
    assert_eq!(w.active_probe.live_count(),4);
    let mut silent=World::empty();silent.apply(&genesis()).unwrap();
    silent.apply("T").unwrap();
    for _ in 0..4{silent.apply("T").unwrap()}
    assert_eq!(silent.active_probe.timeouts,1);
    assert_eq!(silent.active_probe.replies,0);
    assert_eq!(silent.active_probe.denials,0);
    assert!(silent.active_probe.witnesses.is_empty());
}
