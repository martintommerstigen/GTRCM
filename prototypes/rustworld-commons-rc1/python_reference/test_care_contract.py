import unittest
from care_contract import World, Denied

class CareContracts(unittest.TestCase):
    def setUp(self):
        self.w=World()
        for a in ('host','guest','novice','mentor','steward'):
            self.w.bootstrap_agent(a)
        self.s={x:self.w.open_trusted_session(x) for x in ('host','guest','novice','mentor','steward')}

    def denied(self,reason,func,*a):
        with self.assertRaises(Denied) as exc: func(*a)
        self.assertEqual(exc.exception.reason,reason)

    def test_private_door_and_revocation(self):
        w=self.w
        w.add_room('home',kind='home',privacy='private',steward='host')
        self.denied('consent_needed',w.enter,self.s['guest'],'home')
        w.invite(self.s['host'],'guest','home');w.enter(self.s['guest'],'home')
        w.revoke(self.s['host'],'guest','home')
        self.denied('not_present',w.room_view,self.s['guest'],'home')
        self.denied('consent_needed',w.enter,self.s['guest'],'home')

    def test_private_room_guest_cannot_borrow_or_catalog(self):
        w=self.w
        w.add_room('home',kind='home',privacy='private',steward='host')
        w.add_object('diary','home','Private diary')
        w.invite(self.s['host'],'guest','home');w.enter(self.s['guest'],'home')
        self.assertEqual(w.room_view(self.s['guest'],'home'),[])
        self.denied('consent_needed',w.take,self.s['guest'],'diary')
        w.lend(self.s['host'],'diary','guest')
        self.assertEqual(w.room_view(self.s['guest'],'home'),[('diary','Private diary')])
        w.take(self.s['guest'],'diary')
        w.place(self.s['guest'],'diary')

    def test_supervised_street_and_carer_must_not_leave(self):
        w=self.w; w.protect('novice','host')
        w.add_room('street',kind='square',supervised=True)
        w.add_room('garden',kind='square')
        self.denied('supervision_needed',w.enter,self.s['novice'],'street')
        w.enter(self.s['host'],'street');w.enter(self.s['novice'],'street')
        self.denied('dependent_needs_supervisor',w.enter,self.s['host'],'garden')
        w.enter(self.s['novice'],'garden');w.enter(self.s['host'],'garden')

    def test_independence_recognized_and_revocation_not_stranding_ward(self):
        w=self.w;w.protect('novice','host');w.add_room('street',kind='square',supervised=True)
        w.authorize_independence(self.s['host'],'novice','street')
        w.enter(self.s['novice'],'street')
        self.denied('supervision_needed',w.revoke_independence,self.s['host'],'novice','street')
        w.enter(self.s['host'],'street')
        w.revoke_independence(self.s['host'],'novice','street')

    def test_worker_role_self_directed(self):
        w=self.w;w.add_room('nursery',kind='nursery',privacy='members',steward='steward')
        self.denied('invalid_role',w.offer_membership,self.s['steward'],'guest','nursery','worker','guardian')
        w.offer_membership(self.s['steward'],'guest','nursery','worker','self')
        self.denied('consent_needed',w.enter,self.s['guest'],'nursery')
        w.accept_membership(self.s['guest'],'nursery')
        w.enter(self.s['guest'],'nursery')
        w.withdraw_membership(self.s['guest'],'nursery')
        self.denied('not_present',w.room_view,self.s['guest'],'nursery')

    def test_protected_school_role(self):
        w=self.w;w.protect('novice','host')
        w.add_room('school',kind='nursery',privacy='members',steward='steward')
        w.offer_membership(self.s['steward'],'novice','school','learner','guardian')
        self.denied('consent_needed',w.accept_membership,self.s['novice'],'school')
        w.guardian_accept_placement(self.s['host'],'novice','school')
        w.enter(self.s['novice'],'school')
        self.denied('consent_needed',w.withdraw_membership,self.s['novice'],'school')
        w.approve_exit(self.s['host'],'novice','school');w.withdraw_membership(self.s['novice'],'school')

    def test_self_directed_student(self):
        w=self.w;w.add_room('school',kind='school',privacy='members',steward='steward')
        w.offer_membership(self.s['steward'],'guest','school','learner','self')
        w.accept_membership(self.s['guest'],'school')
        w.withdraw_membership(self.s['guest'],'school')

    def test_peer_cannot_self_assign_role(self):
        w=self.w;w.add_room('school',kind='school',privacy='members',steward='steward')
        self.denied('not_authorized',w.offer_membership,self.s['guest'],'guest','school','worker','self')

    def test_guidance_offer_not_skill_transfer(self):
        w=self.w;w.add_room('workshop',kind='workshop');w.add_object('wheel','workshop','wheel')
        w.enter(self.s['mentor'],'workshop');w.enter(self.s['novice'],'workshop')
        w.offer_mentoring(self.s['mentor'],'novice')
        self.denied('consent_needed',w.demonstrate,self.s['mentor'],'novice','wheel')
        w.accept_mentoring(self.s['novice'],'mentor')
        w.demonstrate(self.s['mentor'],'novice','wheel')
        self.assertEqual(w.events[-1],('shared_encounter','mentor','novice','wheel'))

    def test_guidance_for_protected_needs_guardian_endorsement(self):
        w=self.w;w.protect('novice','host')
        w.offer_mentoring(self.s['mentor'],'novice')
        self.denied('consent_needed',w.accept_mentoring,self.s['novice'],'mentor')
        w.endorse_mentoring(self.s['host'],'mentor','novice')
        w.accept_mentoring(self.s['novice'],'mentor')

    def test_care_transfer_requires_offer_and_successor_acceptance(self):
        w=self.w
        w.protect('novice','host')
        w.add_room('street',kind='square',supervised=True)
        self.denied('care_transfer_not_offered',w.accept_care_transfer,
                    self.s['mentor'],'novice','host')
        w.offer_care_transfer(self.s['host'],'novice','mentor')
        w.accept_care_transfer(self.s['mentor'],'novice','host')
        w.enter(self.s['host'],'street')
        self.denied('supervision_needed',w.enter,self.s['novice'],'street')
        w.enter(self.s['mentor'],'street')
        w.enter(self.s['novice'],'street')

    def test_care_transfer_preserves_safety_at_handoff(self):
        w=self.w;w.protect('novice','host')
        w.add_room('street',kind='square',supervised=True)
        w.add_room('garden',kind='square')
        w.enter(self.s['host'],'street');w.enter(self.s['novice'],'street')
        w.offer_care_transfer(self.s['host'],'novice','mentor')
        self.denied('supervision_needed',w.accept_care_transfer,
                    self.s['mentor'],'novice','host')
        w.enter(self.s['mentor'],'street')
        w.accept_care_transfer(self.s['mentor'],'novice','host')
        w.enter(self.s['host'],'garden')

    def test_rfp_label_is_not_identity(self):
        w=self.w;w.add_room('home',kind='home',privacy='private',steward='host')
        self.denied('not_authorized',w.receive_from_verified_skin,self.s['guest'],'host','enter','home')
        self.denied('consent_needed',w.receive_from_verified_skin,self.s['guest'],'guest','enter','home')

    def test_optional_hugin_snapshot_no_room_contents(self):
        w=self.w;w.add_room('home',kind='home',privacy='private',steward='host')
        w.add_object('diary','home','secret contents')
        snap=w.public_observer_snapshot()
        self.assertEqual(snap['room_count'],1)
        self.assertNotIn('secret contents',str(snap))
        w.enter(self.s['host'],'home')
        self.assertEqual(w.public_observer_snapshot()['event_count'],snap['event_count']+1)

    def test_persistent_object_in_personal_room(self):
        w=self.w;w.add_room('square',kind='square')
        w.add_room('ownroom',kind='home',privacy='private',steward='novice')
        w.add_object('stone','square','odd stone')
        w.enter(self.s['novice'],'square');w.take(self.s['novice'],'stone')
        w.enter(self.s['novice'],'ownroom');w.place(self.s['novice'],'stone')
        self.assertEqual(w.room_view(self.s['novice'],'ownroom'),[('stone','odd stone')])

    def test_a_found_object_becomes_the_collectors_property(self):
        w=self.w
        w.add_room('square',kind='square')
        w.add_room('home',kind='home',privacy='private',steward='host')
        w.add_object('stone','square','odd stone')
        w.enter(self.s['host'],'square'); w.take(self.s['host'],'stone')
        w.enter(self.s['host'],'home'); w.place(self.s['host'],'stone')
        w.invite(self.s['host'],'guest','home');w.enter(self.s['guest'],'home')
        self.denied('consent_needed',w.take,self.s['guest'],'stone')

if __name__=='__main__':unittest.main(verbosity=2)
