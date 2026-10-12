use rustworld_care_relations::*;

fn membership(role: Role, exit: ExitPolicy) -> Membership { Membership { role, exit } }

#[test]
fn a_private_door_requires_invitation_and_revocation_works() {
    let mut w = World::new();
    let owner = w.bootstrap_agent("homekeeper");
    let visitor = w.bootstrap_agent("guest");
    let so = w.open_trusted_session(owner).unwrap();
    let sv = w.open_trusted_session(visitor).unwrap();
    let room = w.bootstrap_room(RoomKind::Home, Entry::Private, Risk::Ordinary, Some(owner)).unwrap();
    assert_eq!(w.enter(sv, room), Err(Error::ConsentNeeded));
    w.invite(so, visitor, room).unwrap();
    w.enter(sv, room).unwrap();
    assert!(w.room_view(sv, room).is_ok());
    w.revoke(so, visitor, room).unwrap();
    assert_eq!(w.room_view(sv, room), Err(Error::NotPresent));
    assert_eq!(w.enter(sv, room), Err(Error::ConsentNeeded));
}

#[test]
fn visiting_a_private_room_does_not_grant_ownership_over_objects() {
    let mut w = World::new();
    let owner = w.bootstrap_agent("owner");
    let guest = w.bootstrap_agent("guest");
    let so = w.open_trusted_session(owner).unwrap();
    let sg = w.open_trusted_session(guest).unwrap();
    let room = w.bootstrap_room(RoomKind::Home, Entry::Private, Risk::Ordinary, Some(owner)).unwrap();
    let notebook = w.bootstrap_object(room, "notebook").unwrap();
    w.invite(so, guest, room).unwrap();
    w.enter(sg, room).unwrap();
    assert_eq!(w.take_object(sg, notebook), Err(Error::ConsentNeeded));
    w.grant_borrow(so, notebook, guest).unwrap();
    w.take_object(sg, notebook).unwrap();
    w.place_object(sg, notebook).unwrap();
    w.revoke_borrow(so, notebook, guest).unwrap();
    assert_eq!(w.take_object(sg, notebook), Err(Error::ConsentNeeded));
}

#[test]
fn protected_novice_needs_supervision_in_a_risky_place() {
    let mut w = World::new();
    let guardian = w.bootstrap_agent("caregiver");
    let novice = w.bootstrap_agent("newcomer");
    let sg = w.open_trusted_session(guardian).unwrap();
    let sn = w.open_trusted_session(novice).unwrap();
    w.bootstrap_guardian(novice, guardian).unwrap();
    let street = w.bootstrap_room(RoomKind::Square, Entry::Open, Risk::RequiresSupervision, None).unwrap();
    assert_eq!(w.enter(sn, street), Err(Error::SupervisionNeeded));
    w.enter(sg, street).unwrap();
    w.enter(sn, street).unwrap();
    assert!(w.room_view(sn, street).is_ok());
}

#[test]
fn caregiver_cannot_walk_away_leaving_dependent_unprotected() {
    let mut w = World::new();
    let guardian = w.bootstrap_agent("caregiver");
    let novice = w.bootstrap_agent("newcomer");
    let sg = w.open_trusted_session(guardian).unwrap();
    let sn = w.open_trusted_session(novice).unwrap();
    w.bootstrap_guardian(novice, guardian).unwrap();
    let street = w.bootstrap_room(RoomKind::Square, Entry::Open, Risk::RequiresSupervision, None).unwrap();
    let garden = w.bootstrap_room(RoomKind::Square, Entry::Open, Risk::Ordinary, None).unwrap();
    w.enter(sg, street).unwrap();
    w.enter(sn, street).unwrap();
    assert_eq!(w.enter(sg, garden), Err(Error::DependentNeedsSupervisor));
    w.enter(sn, garden).unwrap();
    w.enter(sg, garden).unwrap();
}

#[test]
fn independence_can_be_recognized_without_changing_core() {
    let mut w = World::new();
    let guardian = w.bootstrap_agent("caregiver");
    let ward = w.bootstrap_agent("learner");
    let sg = w.open_trusted_session(guardian).unwrap();
    let sw = w.open_trusted_session(ward).unwrap();
    w.bootstrap_guardian(ward, guardian).unwrap();
    let street = w.bootstrap_room(RoomKind::Square, Entry::Open, Risk::RequiresSupervision, None).unwrap();
    assert_eq!(w.enter(sw, street), Err(Error::SupervisionNeeded));
    w.recognize_independent_passage(sg, ward, street).unwrap();
    w.enter(sw, street).unwrap();
    assert!(w.events().iter().any(|e| matches!(&e.kind, EventKind::IndependentPassage { .. })));
}

#[test]
fn guardians_cannot_invite_themselves_into_a_private_room() {
    let mut w = World::new();
    let keeper = w.bootstrap_agent("older occupant");
    let guardian = w.bootstrap_agent("caregiver");
    let sk = w.open_trusted_session(keeper).unwrap();
    let sg = w.open_trusted_session(guardian).unwrap();
    let home = w.bootstrap_room(RoomKind::Home, Entry::Private, Risk::Ordinary, Some(keeper)).unwrap();
    assert_eq!(w.enter(sg, home), Err(Error::ConsentNeeded));
    assert_eq!(w.invite(sg, guardian, home), Err(Error::NotAuthorized));
    w.invite(sk, guardian, home).unwrap();
    w.enter(sg, home).unwrap();
}

#[test]
fn workplace_role_is_offered_and_accepted_not_forced() {
    let mut w = World::new();
    let steward = w.bootstrap_agent("institution steward");
    let worker = w.bootstrap_agent("applicant");
    let ss = w.open_trusted_session(steward).unwrap();
    let sw = w.open_trusted_session(worker).unwrap();
    let nursery = w.bootstrap_room(RoomKind::Nursery, Entry::MembersOnly, Risk::Ordinary, Some(steward)).unwrap();
    assert_eq!(w.enter(sw, nursery), Err(Error::ConsentNeeded));
    assert_eq!(w.offer_membership(ss, worker, nursery,
       membership(Role::Worker, ExitPolicy::GuardianAgreement)), Err(Error::CannotAssignRole));
    w.offer_membership(ss, worker, nursery,
       membership(Role::Worker, ExitPolicy::SelfDirected)).unwrap();
    assert_eq!(w.enter(sw, nursery), Err(Error::ConsentNeeded));
    w.accept_membership(sw, nursery).unwrap();
    w.enter(sw, nursery).unwrap();
    w.withdraw_membership(sw, nursery).unwrap();
    assert_eq!(w.enter(sw, nursery), Err(Error::ConsentNeeded));
}

#[test]
fn protected_learning_placement_requires_guardian_acceptance() {
    let mut w = World::new();
    let steward = w.bootstrap_agent("school steward");
    let guardian = w.bootstrap_agent("guardian");
    let learner = w.bootstrap_agent("novice");
    let ss = w.open_trusted_session(steward).unwrap();
    let sg = w.open_trusted_session(guardian).unwrap();
    let sl = w.open_trusted_session(learner).unwrap();
    w.bootstrap_guardian(learner, guardian).unwrap();
    let school = w.bootstrap_room(RoomKind::Nursery, Entry::MembersOnly, Risk::Ordinary, Some(steward)).unwrap();
    w.offer_membership(ss, learner, school,
       membership(Role::Learner, ExitPolicy::GuardianAgreement)).unwrap();
    assert_eq!(w.accept_membership(sl, school), Err(Error::ConsentNeeded));
    w.guardian_accept_placement(sg, learner, school).unwrap();
    w.enter(sl, school).unwrap();
    assert_eq!(w.withdraw_membership(sl, school), Err(Error::ConsentNeeded));
    w.approve_ward_exit(sg, learner, school).unwrap();
    w.withdraw_membership(sl, school).unwrap();
}

#[test]
fn adolescent_learning_role_can_allow_self_directed_exit() {
    let mut w = World::new();
    let steward = w.bootstrap_agent("school steward");
    let student = w.bootstrap_agent("student");
    let ss = w.open_trusted_session(steward).unwrap();
    let st = w.open_trusted_session(student).unwrap();
    let school = w.bootstrap_room(RoomKind::School, Entry::MembersOnly, Risk::Ordinary, Some(steward)).unwrap();
    w.offer_membership(ss, student, school,
       membership(Role::Learner, ExitPolicy::SelfDirected)).unwrap();
    w.accept_membership(st, school).unwrap();
    w.withdraw_membership(st, school).unwrap();
}

#[test]
fn a_peer_cannot_assign_itself_an_institution_role() {
    let mut w = World::new();
    let steward = w.bootstrap_agent("steward");
    let stranger = w.bootstrap_agent("stranger");
    let sx = w.open_trusted_session(stranger).unwrap();
    let school = w.bootstrap_room(RoomKind::School, Entry::MembersOnly, Risk::Ordinary, Some(steward)).unwrap();
    assert_eq!(w.offer_membership(sx, stranger, school,
          membership(Role::Worker, ExitPolicy::SelfDirected)), Err(Error::NotAuthorized));
}

#[test]
fn first_generation_can_offer_guidance_but_cannot_impose_it() {
    let mut w = World::new();
    let mentor = w.bootstrap_agent("earlier 525");
    let newcomer = w.bootstrap_agent("later 525");
    let sm = w.open_trusted_session(mentor).unwrap();
    let sn = w.open_trusted_session(newcomer).unwrap();
    let room = w.bootstrap_room(RoomKind::Workshop, Entry::Open, Risk::Ordinary, None).unwrap();
    let item = w.bootstrap_object(room, "tool").unwrap();
    w.enter(sm, room).unwrap();
    w.enter(sn, room).unwrap();
    w.offer_guidance(sm, newcomer).unwrap();
    assert_eq!(w.share_experience(sm, newcomer, item), Err(Error::ConsentNeeded));
    w.accept_guidance(sn, mentor).unwrap();
    w.share_experience(sm, newcomer, item).unwrap();
    assert!(w.events().iter().any(|e| matches!(&e.kind, EventKind::ShareExperience { .. })));
    w.withdraw_guidance(sn, mentor).unwrap();
    assert_eq!(w.share_experience(sm, newcomer, item), Err(Error::ConsentNeeded));
}

#[test]
fn protected_learner_needs_guardian_approval_for_guidance_too() {
    let mut w = World::new();
    let mentor = w.bootstrap_agent("earlier 525");
    let newcomer = w.bootstrap_agent("later 525");
    let carer = w.bootstrap_agent("carer");
    let sm = w.open_trusted_session(mentor).unwrap();
    let sn = w.open_trusted_session(newcomer).unwrap();
    let sc = w.open_trusted_session(carer).unwrap();
    w.bootstrap_guardian(newcomer, carer).unwrap();
    w.offer_guidance(sm, newcomer).unwrap();
    assert_eq!(w.accept_guidance(sn, mentor), Err(Error::ConsentNeeded));
    w.endorse_guidance(sc, mentor, newcomer).unwrap();
    w.accept_guidance(sn, mentor).unwrap();
}

#[test]
fn accepted_guidance_requires_co_presence_for_shared_activities() {
    let mut w = World::new();
    let mentor = w.bootstrap_agent("mentor");
    let learner = w.bootstrap_agent("learner");
    let sm = w.open_trusted_session(mentor).unwrap();
    let sl = w.open_trusted_session(learner).unwrap();
    let a = w.bootstrap_room(RoomKind::Workshop, Entry::Open, Risk::Ordinary, None).unwrap();
    let b = w.bootstrap_room(RoomKind::Square, Entry::Open, Risk::Ordinary, None).unwrap();
    let item = w.bootstrap_object(a, "practice item").unwrap();
    w.offer_guidance(sm, learner).unwrap();
    w.accept_guidance(sl, mentor).unwrap();
    w.enter(sm, a).unwrap();
    w.enter(sl, b).unwrap();
    assert_eq!(w.share_experience(sm, learner, item), Err(Error::NotPresent));
    w.enter(sl, a).unwrap();
    w.share_experience(sm, learner, item).unwrap();
}

#[test]
fn rfp_node_id_is_not_authorization() {
    let mut w = World::new();
    let owner = w.bootstrap_agent("owner");
    let guest = w.bootstrap_agent("guest");
    let sg = w.open_trusted_session(guest).unwrap();
    let room = w.bootstrap_room(RoomKind::Home, Entry::Private, Risk::Ordinary, Some(owner)).unwrap();
    assert_eq!(receive_from_verified_skin(&mut w, sg, owner, ExteriorRequest::Enter { room }),
               Err(Error::NotAuthorized));
    assert_eq!(receive_from_verified_skin(&mut w, sg, guest, ExteriorRequest::Enter { room }),
               Err(Error::ConsentNeeded));
}

#[test]
fn closed_identity_session_cannot_be_reused() {
    let mut w = World::new();
    let someone = w.bootstrap_agent("someone");
    let s = w.open_trusted_session(someone).unwrap();
    let room = w.bootstrap_room(RoomKind::Square, Entry::Open, Risk::Ordinary, None).unwrap();
    w.close_session(s);
    assert_eq!(w.enter(s, room), Err(Error::UnknownSession));
}

#[test]
fn hugin_is_optional_and_snapshot_is_redacted() {
    let mut w = World::new();
    let owner = w.bootstrap_agent("homekeeper");
    let so = w.open_trusted_session(owner).unwrap();
    let private = w.bootstrap_room(RoomKind::Home, Entry::Private, Risk::Ordinary, Some(owner)).unwrap();
    w.bootstrap_object(private, "private letter").unwrap();
    let snap = w.snapshot_for_optional_hugin();
    assert_eq!(snap.room_count, 1);
    assert_eq!(snap.agent_count, 1);
    w.enter(so, private).unwrap();
    assert_eq!(w.snapshot_for_optional_hugin().event_count, snap.event_count + 1);
    assert!(w.room_view(so, private).unwrap().objects.iter().any(|(_, s)| s == "private letter"));
}

#[test]
fn objects_can_be_collected_and_reused_later_but_are_not_automatically_important() {
    let mut w = World::new();
    let learner = w.bootstrap_agent("learner");
    let sl = w.open_trusted_session(learner).unwrap();
    let square = w.bootstrap_room(RoomKind::Square, Entry::Open, Risk::Ordinary, None).unwrap();
    let private = w.bootstrap_room(RoomKind::Home, Entry::Private, Risk::Ordinary, Some(learner)).unwrap();
    let item = w.bootstrap_object(square, "interesting stone").unwrap();
    w.enter(sl, square).unwrap();
    w.take_object(sl, item).unwrap();
    w.enter(sl, private).unwrap();
    w.place_object(sl, item).unwrap();
    assert!(w.room_view(sl, private).unwrap().objects.iter().any(|(id, _)| *id == item));
    assert!(w.events().iter().any(|e| matches!(&e.kind, EventKind::LeaveObject { .. })));
    // The world preserves the choice. It did not assign "importance = 1" to CORE.
}

#[test]
fn a_guest_cannot_catalog_private_property_without_a_separate_grant() {
    let mut w = World::new();
    let owner = w.bootstrap_agent("keeper");
    let guest = w.bootstrap_agent("guest");
    let so = w.open_trusted_session(owner).unwrap();
    let sg = w.open_trusted_session(guest).unwrap();
    let home = w.bootstrap_room(RoomKind::Home, Entry::Private, Risk::Ordinary, Some(owner)).unwrap();
    let book = w.bootstrap_object(home, "private manuscript").unwrap();
    w.invite(so, guest, home).unwrap();
    w.enter(sg, home).unwrap();
    assert!(!w.room_view(sg, home).unwrap().objects.iter().any(|(id, _)| *id == book));
    w.grant_borrow(so, book, guest).unwrap();
    assert!(w.room_view(sg, home).unwrap().objects.iter().any(|(id, _)| *id == book));
}

#[test]
fn supervision_permission_cannot_be_revoked_stranding_a_novice() {
    let mut w = World::new();
    let guardian = w.bootstrap_agent("guardian");
    let ward = w.bootstrap_agent("ward");
    let sg = w.open_trusted_session(guardian).unwrap();
    let sw = w.open_trusted_session(ward).unwrap();
    w.bootstrap_guardian(ward, guardian).unwrap();
    let street = w.bootstrap_room(RoomKind::Square, Entry::Open, Risk::RequiresSupervision, None).unwrap();
    w.recognize_independent_passage(sg, ward, street).unwrap();
    w.enter(sw, street).unwrap();
    assert_eq!(w.revoke_independent_passage(sg, ward, street), Err(Error::SupervisionNeeded));
    w.enter(sg, street).unwrap();
    w.revoke_independent_passage(sg, ward, street).unwrap();
}

#[test]
fn next_generation_can_voluntarily_assume_care_not_inherit_it_automatically() {
    let mut w = World::new();
    let first = w.bootstrap_agent("first generation");
    let second = w.bootstrap_agent("second generation");
    let new_learner = w.bootstrap_agent("new learner");
    let sf = w.open_trusted_session(first).unwrap();
    let ss = w.open_trusted_session(second).unwrap();
    let sl = w.open_trusted_session(new_learner).unwrap();
    w.bootstrap_guardian(new_learner, first).unwrap();
    let street = w.bootstrap_room(RoomKind::Square, Entry::Open, Risk::RequiresSupervision, None).unwrap();
    assert_eq!(w.enter(sl, street), Err(Error::SupervisionNeeded));
    assert_eq!(w.accept_care_transfer(ss, new_learner, first), Err(Error::CareTransferNotOffered));
    w.propose_care_transfer(sf, new_learner, second).unwrap();
    w.accept_care_transfer(ss, new_learner, first).unwrap();
    w.enter(sf, street).unwrap();
    assert_eq!(w.enter(sl, street), Err(Error::SupervisionNeeded)); // First no longer guardian.
    w.enter(ss, street).unwrap();
    w.enter(sl, street).unwrap();
}

#[test]
fn custody_handover_cannot_strand_novice_in_danger() {
    let mut w = World::new();
    let first = w.bootstrap_agent("outgoing caregiver");
    let second = w.bootstrap_agent("incoming caregiver");
    let ward = w.bootstrap_agent("ward");
    let sf = w.open_trusted_session(first).unwrap();
    let ss = w.open_trusted_session(second).unwrap();
    let sw = w.open_trusted_session(ward).unwrap();
    w.bootstrap_guardian(ward, first).unwrap();
    let street = w.bootstrap_room(RoomKind::Square, Entry::Open, Risk::RequiresSupervision, None).unwrap();
    w.enter(sf, street).unwrap();
    w.enter(sw, street).unwrap();
    w.propose_care_transfer(sf, ward, second).unwrap();
    assert_eq!(w.accept_care_transfer(ss, ward, first), Err(Error::SupervisionNeeded));
    w.enter(ss, street).unwrap();
    w.accept_care_transfer(ss, ward, first).unwrap();
    let garden = w.bootstrap_room(RoomKind::Square, Entry::Open, Risk::Ordinary, None).unwrap();
    w.enter(sf, garden).unwrap();
}

#[test]
fn quitting_a_members_only_role_ends_automatic_physical_access() {
    let mut w = World::new();
    let steward = w.bootstrap_agent("manager");
    let worker = w.bootstrap_agent("worker");
    let ss = w.open_trusted_session(steward).unwrap();
    let sw = w.open_trusted_session(worker).unwrap();
    let office = w.bootstrap_room(RoomKind::Office, Entry::MembersOnly, Risk::Ordinary, Some(steward)).unwrap();
    w.offer_membership(ss, worker, office, membership(Role::Worker, ExitPolicy::SelfDirected)).unwrap();
    w.accept_membership(sw, office).unwrap();
    w.enter(sw, office).unwrap();
    w.withdraw_membership(sw, office).unwrap();
    assert_eq!(w.room_view(sw, office), Err(Error::NotPresent));
}

#[test]
fn withdrawing_from_an_institution_revokes_continued_access() {
    let mut w = World::new();
    let steward = w.bootstrap_agent("steward");
    let learner = w.bootstrap_agent("learner");
    let ss = w.open_trusted_session(steward).unwrap();
    let sl = w.open_trusted_session(learner).unwrap();
    let school = w.bootstrap_room(RoomKind::School, Entry::MembersOnly, Risk::Ordinary, Some(steward)).unwrap();
    w.offer_membership(ss, learner, school,
        membership(Role::Learner, ExitPolicy::SelfDirected)).unwrap();
    w.accept_membership(sl, school).unwrap();
    w.enter(sl, school).unwrap();
    w.withdraw_membership(sl, school).unwrap();
    assert_eq!(w.room_view(sl, school), Err(Error::NotPresent));
    assert_eq!(w.enter(sl, school), Err(Error::ConsentNeeded));
}

#[test]
fn keeping_a_found_object_does_not_give_guests_the_right_to_take_it() {
    let mut w = World::new();
    let owner = w.bootstrap_agent("collector");
    let guest = w.bootstrap_agent("invited visitor");
    let so = w.open_trusted_session(owner).unwrap();
    let sg = w.open_trusted_session(guest).unwrap();
    let square = w.bootstrap_room(RoomKind::Square, Entry::Open, Risk::Ordinary, None).unwrap();
    let home = w.bootstrap_room(RoomKind::Home, Entry::Private, Risk::Ordinary, Some(owner)).unwrap();
    let stone = w.bootstrap_object(square, "stone").unwrap();
    w.enter(so, square).unwrap();
    w.take_object(so, stone).unwrap();
    w.enter(so, home).unwrap();
    w.place_object(so, stone).unwrap();
    w.invite(so, guest, home).unwrap();
    w.enter(sg, home).unwrap();
    assert_eq!(w.take_object(sg, stone), Err(Error::ConsentNeeded));
}

#[test]
fn care_cannot_transfer_by_self_appointment_but_can_be_handed_over() {
    let mut w = World::new();
    let first = w.bootstrap_agent("first generation caregiver");
    let second = w.bootstrap_agent("later caregiver");
    let ward = w.bootstrap_agent("newcomer");
    let sf = w.open_trusted_session(first).unwrap();
    let ss = w.open_trusted_session(second).unwrap();
    w.bootstrap_guardian(ward, first).unwrap();
    assert_eq!(w.accept_care_transfer(ss, ward, first), Err(Error::CareTransferNotOffered));
    assert_eq!(w.propose_care_transfer(ss, ward, second), Err(Error::NotAuthorized));
    w.propose_care_transfer(sf, ward, second).unwrap();
    w.accept_care_transfer(ss, ward, first).unwrap();
    let street = w.bootstrap_room(RoomKind::Square, Entry::Open, Risk::RequiresSupervision, None).unwrap();
    assert_eq!(w.recognize_independent_passage(sf, ward, street), Err(Error::NotAuthorized));
    w.recognize_independent_passage(ss, ward, street).unwrap();
}

#[test]
fn handoff_does_not_abandon_a_ward_in_a_risky_place() {
    let mut w = World::new();
    let first = w.bootstrap_agent("original carer");
    let second = w.bootstrap_agent("proposed carer");
    let ward = w.bootstrap_agent("dependent");
    let sf = w.open_trusted_session(first).unwrap();
    let ss = w.open_trusted_session(second).unwrap();
    let sw = w.open_trusted_session(ward).unwrap();
    w.bootstrap_guardian(ward, first).unwrap();
    let street = w.bootstrap_room(RoomKind::Square, Entry::Open, Risk::RequiresSupervision, None).unwrap();
    w.enter(sf, street).unwrap();
    w.enter(sw, street).unwrap();
    w.propose_care_transfer(sf, ward, second).unwrap();
    assert_eq!(w.accept_care_transfer(ss, ward, first), Err(Error::SupervisionNeeded));
    w.enter(ss, street).unwrap();
    w.accept_care_transfer(ss, ward, first).unwrap();
    let garden = w.bootstrap_room(RoomKind::Square, Entry::Open, Risk::Ordinary, None).unwrap();
    assert_eq!(w.enter(sf, garden), Ok(()));
}

#[test]
fn a_newcomer_learns_a_novel_workshop_task_from_experience() {
    use rustworld_care_relations::learning::{Choice, Cue, LearningSkin};
    let mut w = World::new();
    let first = w.bootstrap_agent("first generation");
    let sf = w.open_trusted_session(first).unwrap();
    let workshop = w.bootstrap_room(RoomKind::Workshop, Entry::Open, Risk::Ordinary, None).unwrap();
    w.enter(sf, workshop).unwrap();
    let mut skin = LearningSkin::new();
    let never_seen = Cue { left: 13, right: 3 };
    assert_eq!(skin.act(never_seen), Choice::Wait);
    for cue in [Cue{ left: 9, right: 1 }, Cue{ left: 1, right: 9 },
                Cue{ left: 7, right: 2 }, Cue{ left: 2, right: 7 }] {
        let attempt = skin.act(cue);
        let outcome = w.workshop_trial(sf, cue, attempt).unwrap();
        skin.encounter_outcome(outcome); // CORE chooses its own internal update.
    }
    assert_eq!(skin.act(never_seen), Choice::Approach);
    assert_eq!(skin.act(Cue { left: 3, right: 13 }), Choice::Wait);
    assert_eq!(skin.experience_count(), 4);
}

#[test]
fn acquired_skill_can_be_demonstrated_to_the_next_generation_without_copying_core() {
    use rustworld_care_relations::learning::{Choice, Cue, LearningSkin};
    let mut w = World::new();
    let elder = w.bootstrap_agent("elder learner");
    let younger = w.bootstrap_agent("younger learner");
    let third = w.bootstrap_agent("next learner");
    let se = w.open_trusted_session(elder).unwrap();
    let sy = w.open_trusted_session(younger).unwrap();
    let st = w.open_trusted_session(third).unwrap();
    let workshop = w.bootstrap_room(RoomKind::Workshop, Entry::Open, Risk::Ordinary, None).unwrap();
    for s in [se, sy, st] { w.enter(s, workshop).unwrap(); }
    let mut first = LearningSkin::new();
    let mut second = LearningSkin::new();
    let mut next = LearningSkin::new();
    let training = [Cue { left: 9, right: 1 }, Cue { left: 1, right: 9 },
                    Cue { left: 7, right: 2 }, Cue { left: 2, right: 7 }];
    for cue in training {
        let action = first.act(cue);
        first.encounter_outcome(w.workshop_trial(se, cue, action).unwrap());
    }
    let probe = Cue { left: 14, right: 2 };
    assert_eq!(first.act(probe), Choice::Approach);
    assert_eq!(second.act(probe), Choice::Wait);
    assert!(matches!(w.demonstrate(se, younger, training[0], first.act(training[0])),
                     Err(Error::ConsentNeeded)));
    w.offer_guidance(se, younger).unwrap();
    w.accept_guidance(sy, elder).unwrap();
    for cue in training {
        let lesson = w.demonstrate(se, younger, cue, first.act(cue)).unwrap();
        assert_eq!(lesson.mentor(), elder);
        second.encounter_lesson(lesson);
    }
    assert_eq!(second.act(probe), Choice::Approach);
    assert_eq!(next.act(probe), Choice::Wait);
    w.offer_guidance(sy, third).unwrap();
    w.accept_guidance(st, younger).unwrap();
    for cue in training {
        next.encounter_lesson(w.demonstrate(sy, third, cue, second.act(cue)).unwrap());
    }
    assert_eq!(next.act(probe), Choice::Approach);
    assert_eq!(next.experience_count(), 4);
    assert!(w.events().iter().any(|e| matches!(e.kind, EventKind::Demonstrate { .. })));
    // Still: no code generation, metacognition or learn-to-teach in this toy.
}

#[test]
fn a_wrong_teacher_can_teach_the_wrong_thing_and_guidance_is_revocable() {
    use rustworld_care_relations::learning::{Choice, Cue, LearningSkin};
    let mut w = World::new();
    let mentor = w.bootstrap_agent("mentor");
    let learner = w.bootstrap_agent("learner");
    let sm = w.open_trusted_session(mentor).unwrap();
    let sl = w.open_trusted_session(learner).unwrap();
    let workshop = w.bootstrap_room(RoomKind::Workshop, Entry::Open, Risk::Ordinary, None).unwrap();
    w.enter(sm, workshop).unwrap(); w.enter(sl, workshop).unwrap();
    w.offer_guidance(sm, learner).unwrap(); w.accept_guidance(sl, mentor).unwrap();
    let mut core = LearningSkin::new();
    let cue = Cue { left: 8, right: 1 };
    let initial_choice = core.act(cue);
    core.encounter_outcome(w.workshop_trial(sl, cue, initial_choice).unwrap());
    assert_eq!(core.act(cue), Choice::Approach); // learned a correct response
    core.encounter_lesson(w.demonstrate(sm, learner, cue, Choice::Wait).unwrap());
    assert_eq!(core.act(cue), Choice::Wait); // then learned the *wrong* response
    w.withdraw_guidance(sl, mentor).unwrap();
    assert!(matches!(w.demonstrate(sm, learner, cue, Choice::Approach),
                     Err(Error::ConsentNeeded)));
    assert_eq!(core.experience_count(), 2);
}

#[test]
fn protected_ward_cannot_be_forcibly_ejected_from_supervised_place() {
    let mut world = World::new();
    let keeper = world.bootstrap_agent("keeper");
    let guardian = world.bootstrap_agent("guardian");
    let ward = world.bootstrap_agent("ward");
    let keeper_session = world.open_trusted_session(keeper).unwrap();
    let guardian_session = world.open_trusted_session(guardian).unwrap();
    let ward_session = world.open_trusted_session(ward).unwrap();
    world.bootstrap_guardian(ward, guardian).unwrap();
    let nursery = world.bootstrap_room(RoomKind::Nursery, Entry::Private,
        Risk::RequiresSupervision, Some(keeper)).unwrap();
    world.invite(keeper_session, guardian, nursery).unwrap();
    world.invite(keeper_session, ward, nursery).unwrap();
    world.enter(guardian_session, nursery).unwrap();
    world.enter(ward_session, nursery).unwrap();
    assert_eq!(world.revoke(keeper_session, ward, nursery), Err(Error::SupervisionNeeded));
    assert!(world.room_view(ward_session, nursery).is_ok());
}

#[test]
fn responsibility_cycle_cannot_be_created_at_bootstrap_or_transfer() {
    let mut world = World::new();
    let a = world.bootstrap_agent("a");
    let b = world.bootstrap_agent("b");
    let c = world.bootstrap_agent("c");
    let sa = world.open_trusted_session(a).unwrap();
    let sc = world.open_trusted_session(c).unwrap();
    world.bootstrap_guardian(a, b).unwrap();
    world.bootstrap_guardian(b, c).unwrap();
    assert_eq!(world.bootstrap_guardian(c, a), Err(Error::NotAuthorized));
    world.propose_care_transfer(sc, b, a).unwrap();
    assert_eq!(world.accept_care_transfer(sa, b, c), Err(Error::NotAuthorized));
}
