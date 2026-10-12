//! Demonstration of a *chosen, narrow* rule learned through experience and
//! successive mentoring encounters. Not open-ended learning or code synthesis.
use rustworld_care_relations::*;
use rustworld_care_relations::learning::{Choice, Cue, LearningSkin};

fn score(skin: &LearningSkin, probes: &[Cue]) -> usize {
    probes.iter().filter(|c| {
        let expected = if c.left > c.right { Choice::Approach } else { Choice::Wait };
        skin.act(**c) == expected
    }).count()
}

fn main() -> Result<(), Error> {
    let mut world = World::new();
    let first = world.bootstrap_agent("first learner");
    let second = world.bootstrap_agent("second learner");
    let third = world.bootstrap_agent("third learner");
    let sessions = [first, second, third].map(|agent| world.open_trusted_session(agent).unwrap());
    let workshop = world.bootstrap_room(RoomKind::Workshop, Entry::Open, Risk::Ordinary, None)?;
    for s in sessions { world.enter(s, workshop)?; }

    let mut a = LearningSkin::new();
    let mut b = LearningSkin::new();
    let mut c = LearningSkin::new();
    let examples = [Cue { left: 9, right: 1 }, Cue { left: 1, right: 9 },
                    Cue { left: 7, right: 2 }, Cue { left: 2, right: 7 }];
    let unseen = [Cue { left: 14, right: 2 }, Cue { left: 2, right: 14 },
                  Cue { left: 13, right: 3 }, Cue { left: 3, right: 13 },
                  Cue { left: 10, right: 4 }, Cue { left: 4, right: 10 }];
    println!("Untrained score on unseen cues: {}/{}", score(&a, &unseen), unseen.len());

    for cue in examples {
        let action = a.act(cue);
        let outcome = world.workshop_trial(sessions[0], cue, action)?;
        a.encounter_outcome(outcome); // internal learning, not a World skill write
    }
    println!("First generation after trying: {}/{}", score(&a, &unseen), unseen.len());

    world.offer_guidance(sessions[0], second)?;
    world.accept_guidance(sessions[1], first)?;
    for cue in examples {
        b.encounter_lesson(world.demonstrate(sessions[0], second, cue, a.act(cue))?);
    }
    println!("Second generation after guided encounters: {}/{}", score(&b, &unseen), unseen.len());

    world.offer_guidance(sessions[1], third)?;
    world.accept_guidance(sessions[2], second)?;
    for cue in examples {
        c.encounter_lesson(world.demonstrate(sessions[1], third, cue, b.act(cue))?);
    }
    println!("Third generation after guided encounters: {}/{}", score(&c, &unseen), unseen.len());
    println!("No learner's internal weights were copied into another learner.");
    Ok(())
}
