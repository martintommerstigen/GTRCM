import unittest
from learning_reference import (run, Cue, LearningSkin, APPROACH, WAIT,
                                TRAIN, UNSEEN, safe_workshop_outcome,
                                demonstration_from_teacher)

class LearningReference(unittest.TestCase):
    def test_acquired_skill_and_two_generations(self):
        result=run()
        self.assertEqual(result['untrained_score'],3)
        self.assertEqual(result['first_after_workshop_score'],6)
        self.assertEqual(result['second_after_mentorship_score'],6)
        self.assertEqual(result['third_after_second_mentor_score'],6)
        self.assertEqual(result['first_exposures'],4)
        self.assertEqual(result['second_exposures'],4)
        self.assertEqual(result['third_exposures'],4)

    def test_untrained_core_does_not_inherit_skills(self):
        first=LearningSkin()
        fresh=LearningSkin()
        for cue in TRAIN:
            choice=first.act(cue)
            first.encounter_outcome(cue,choice,safe_workshop_outcome(cue,choice))
        self.assertEqual(first.act(UNSEEN[0]),APPROACH)
        self.assertEqual(fresh.act(UNSEEN[0]),WAIT)
        self.assertEqual(fresh.encounters,0)

    def test_wrong_mentor_not_automatically_corrected_by_world(self):
        learner=LearningSkin()
        learner.encounter_lesson(Cue(8,1),WAIT)
        self.assertEqual(learner.act(Cue(8,1)),WAIT)
        self.assertEqual(learner.encounters,1)

    def test_following_same_experiences_gives_same_local_skill(self):
        a,b=LearningSkin(),LearningSkin()
        for cue in TRAIN:
            for core in (a,b):
                act=core.act(cue)
                core.encounter_outcome(cue,act,safe_workshop_outcome(cue,act))
        self.assertEqual([a.act(x) for x in UNSEEN],[b.act(x) for x in UNSEEN])

if __name__=='__main__':unittest.main()
