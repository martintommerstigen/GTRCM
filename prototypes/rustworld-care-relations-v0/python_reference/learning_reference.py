"""Independent stdlib reproduction of src/learning.rs' elementary adaptation rule.

These tests do not compile or execute Rust, do not demonstrate code synthesis,
parenting competence, or a GTRCM GEN result. Only a synthetic two-signal task.
"""
from dataclasses import dataclass

APPROACH, WAIT = 1, -1

@dataclass(frozen=True)
class Cue:
    left: int
    right: int
    def features(self):
        return (self.left / 16.0, self.right / 16.0, 1.0)

class LearningSkin:
    def __init__(self):
        self._weights=[0.0,0.0,0.0]
        self.encounters=0
    def act(self, cue):
        return APPROACH if sum(w * x for w,x in zip(self._weights,cue.features())) > 0 else WAIT
    def assimilate(self, cue, target):
        if self.act(cue) != target:
            self._weights=[w+0.25*target*x for w,x in zip(self._weights,cue.features())]
        self.encounters+=1
    def encounter_outcome(self, cue, attempted, succeeded):
        self.assimilate(cue, attempted if succeeded else -attempted)
    def encounter_lesson(self, cue, demonstrated):
        self.assimilate(cue, demonstrated)


def safe_workshop_outcome(cue, choice):
    expected=APPROACH if cue.left>cue.right else WAIT
    return choice==expected


def demonstration_from_teacher(first, second, cues):
    """Local simulation: authorization already checked independently by World."""
    for cue in cues:
        second.encounter_lesson(cue, first.act(cue))

TRAIN=[Cue(9,1),Cue(1,9),Cue(7,2),Cue(2,7)]
UNSEEN=[Cue(14,2),Cue(2,14),Cue(13,3),Cue(3,13),Cue(10,4),Cue(4,10)]


def run():
    first,second,third,untrained=[LearningSkin() for _ in range(4)]
    assert first.act(UNSEEN[0])==WAIT
    for cue in TRAIN:
        attempt=first.act(cue)
        first.encounter_outcome(cue,attempt,safe_workshop_outcome(cue,attempt))
    demonstration_from_teacher(first,second,TRAIN)
    demonstration_from_teacher(second,third,TRAIN)
    def score(agent): return sum(agent.act(c)==(APPROACH if c.left>c.right else WAIT) for c in UNSEEN)
    return {'untrained_score':score(untrained),'first_after_workshop_score':score(first),
            'second_after_mentorship_score':score(second),
            'third_after_second_mentor_score':score(third),
            'test_cues':len(UNSEEN),
            'first_exposures':first.encounters,'second_exposures':second.encounters,'third_exposures':third.encounters}

if __name__=='__main__':
    import json
    print(json.dumps(run(),indent=2))
