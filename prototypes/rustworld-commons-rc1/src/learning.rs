//! A deliberately small *learnable* binary task, not a preinstalled skill.
//! The in-world task and cues are a chosen REP. No coding or parenting ability
//! is claimed. SKIN owns transduction; only the internal learner updates itself.
use super::AgentId;

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct Cue { pub left: i8, pub right: i8 }
impl Cue {
    fn features(self) -> [f64; 3] {
        [self.left as f64 / 16.0, self.right as f64 / 16.0, 1.0]
    }
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Choice { Approach, Wait }
impl Choice {
    fn sign(self) -> f64 { if self == Self::Approach { 1.0 } else { -1.0 } }
    fn opposite(self) -> Self { if self == Self::Approach { Self::Wait } else { Self::Approach } }
}

/// Only a trusted World method can construct a practice outcome.
#[derive(Debug, Clone, Copy)]
pub struct PracticeOutcome {
    cue: Cue,
    attempted: Choice,
    succeeded: bool,
}
impl PracticeOutcome {
    pub(crate) fn new(cue: Cue, attempted: Choice, succeeded: bool) -> Self {
        Self { cue, attempted, succeeded }
    }
    pub fn succeeded(&self) -> bool { self.succeeded }
}

/// A co-present and consented mentor may offer a demonstration.
#[derive(Debug, Clone, Copy)]
pub struct Lesson {
    cue: Cue,
    action: Choice,
    from: AgentId,
}
impl Lesson {
    pub(crate) fn new(cue: Cue, action: Choice, from: AgentId) -> Self {
        Self { cue, action, from }
    }
    pub fn mentor(&self) -> AgentId { self.from }
}

struct InternalLearner {
    weights: [f64; 3],
    encounters: u64,
}
impl InternalLearner {
    fn new() -> Self { Self { weights: [0.0; 3], encounters: 0 } }
    fn choose(&self, cue: Cue) -> Choice {
        let xs = cue.features();
        let v: f64 = self.weights.iter().zip(xs.iter()).map(|(a, b)| a * b).sum();
        if v > 0.0 { Choice::Approach } else { Choice::Wait }
    }
    fn assimilate(&mut self, cue: Cue, target: Choice) {
        let xs = cue.features();
        if self.choose(cue) != target {
            // Generic error-driven adaptation.  Does not encode which cues
            // mean "Approach"; that relation must be encountered.
            for (w, x) in self.weights.iter_mut().zip(xs.iter()) {
                *w += 0.25 * target.sign() * *x;
            }
        }
        self.encounters += 1;
    }
}

/// A SKIN surface for an internal learner. World cannot inspect or assign
/// weights; it can only supply a selected, checked exterior encounter.
pub struct LearningSkin { core: InternalLearner }
impl Default for LearningSkin { fn default() -> Self { Self::new() } }
impl LearningSkin {
    pub fn new() -> Self { Self { core: InternalLearner::new() } }
    pub fn act(&self, cue: Cue) -> Choice { self.core.choose(cue) }
    pub fn encounter_outcome(&mut self, outcome: PracticeOutcome) {
        let correct = if outcome.succeeded { outcome.attempted } else { outcome.attempted.opposite() };
        self.core.assimilate(outcome.cue, correct);
    }
    pub fn encounter_lesson(&mut self, lesson: Lesson) {
        self.core.assimilate(lesson.cue, lesson.action);
    }
    pub fn experience_count(&self) -> u64 { self.core.encounters }
}
