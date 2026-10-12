//! A fictional care handoff and learned synthetic discrimination task.
//! This is NOT a conscious 525, biological parenthood or the ability to code.
use rustworld_care_relations::*;
use rustworld_care_relations::learning::{Choice, Cue, LearningSkin};

fn accurate(agent: &LearningSkin, tasks: &[Cue]) -> usize {
    tasks.iter().filter(|c| agent.act(**c) ==
        (if c.left > c.right { Choice::Approach } else { Choice::Wait })).count()
}

fn main() -> Result<(), Error> {
    let mut world = World::new();
    let elder = world.bootstrap_agent("first-generation learner");
    let second = world.bootstrap_agent("second-generation learner");
    let third = world.bootstrap_agent("third-generation learner");
    let steward = world.bootstrap_agent("school steward");
    let se = world.open_trusted_session(elder)?;
    let ss = world.open_trusted_session(second)?;
    let st = world.open_trusted_session(third)?;
    let si = world.open_trusted_session(steward)?;

    world.bootstrap_guardian(second, elder)?;
    world.bootstrap_guardian(third, elder)?;
    let home = world.bootstrap_room(RoomKind::Home, Entry::Private, Risk::Ordinary, Some(elder))?;
    let nursery = world.bootstrap_room(RoomKind::Nursery, Entry::MembersOnly, Risk::Ordinary, Some(steward))?;
    let workshop = world.bootstrap_room(RoomKind::Workshop, Entry::Open, Risk::Ordinary, None)?;
    let tool = world.bootstrap_object(workshop, "mechanical puzzle")?;
    world.enter(se, home)?;
    world.invite(se, second, home)?;
    world.enter(ss, home)?;
    world.offer_membership(si, second, nursery, Membership {
        role: Role::Learner, exit: ExitPolicy::GuardianAgreement,
    })?;
    world.guardian_accept_placement(se, second, nursery)?;
    world.enter(ss, nursery)?;

    for session in [se, ss, st] { world.enter(session, workshop)?; }
    let mut a = LearningSkin::new();
    let mut b = LearningSkin::new();
    let mut c = LearningSkin::new();
    let cues = [Cue { left: 9, right: 1 }, Cue { left: 1, right: 9 },
                Cue { left: 7, right: 2 }, Cue { left: 2, right: 7 }];
    let unseen = [Cue { left: 14, right: 2 }, Cue { left: 2, right: 14 },
                  Cue { left: 13, right: 3 }, Cue { left: 3, right: 13 },
                  Cue { left: 10, right: 4 }, Cue { left: 4, right: 10 }];
    println!("Untrained result: {}/{}", accurate(&a, &unseen), unseen.len());

    // First learner encounters WORLD outcomes; only its CORE adjusts weights.
    for cue in cues {
        let chosen = a.act(cue);
        a.encounter_outcome(world.workshop_trial(se, cue, chosen)?);
    }
    // First learner offers demonstration. Second learner must consent, and its
    // care relationship endorses this guided encounter in a protected phase.
    world.offer_guidance(se, second)?;
    world.endorse_guidance(se, elder, second)?;
    world.accept_guidance(ss, elder)?;
    world.share_experience(se, second, tool)?;
    for cue in cues {
        b.encounter_lesson(world.demonstrate(se, second, cue, a.act(cue))?);
    }

    // The existing caregiver proposes handoff, successor accepts. Neither step
    // gives anyone permission to modify the third learner's internal state.
    world.propose_care_transfer(se, third, second)?;
    world.accept_care_transfer(ss, third, elder)?;
    world.offer_guidance(ss, third)?;
    world.endorse_guidance(ss, second, third)?;
    world.accept_guidance(st, second)?;
    for cue in cues {
        c.encounter_lesson(world.demonstrate(ss, third, cue, b.act(cue))?);
    }

    println!("First after experience: {}/{}", accurate(&a, &unseen), unseen.len());
    println!("Second after demonstrations: {}/{}", accurate(&b, &unseen), unseen.len());
    println!("Third after second's demonstrations: {}/{}", accurate(&c, &unseen), unseen.len());
    println!("Optional Hugin summary: {:?}", world.snapshot_for_optional_hugin());
    println!("The learner can discriminate a synthetic task. No code was learned or generated.");
    Ok(())
}
