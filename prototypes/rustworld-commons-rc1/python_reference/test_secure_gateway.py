"""Security and durability tests for local-only gateway; no real network/RFP."""
import json
import os
import sqlite3
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path
from secure_gateway import Gateway, Journal, JournalCorrupt, serialize_world, restore_world, Denied

KEY = b'local-laboratory-key-NOT-A-PRODUCTION-SECRET-64bytes!'

class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db = Path(self.tmp.name)/'world.sqlite'
        self.journal = Journal(self.db, KEY)
        self.addCleanup(self.journal.close)
        self.runtime = Gateway(self.journal)
        for who in ('host', 'child', 'outsider', 'mentor', 'next'):
            self.runtime.setup('bootstrap_agent', who)
        self.runtime.setup('add_room', 'home', kind='home', privacy='private', steward='host')
        self.runtime.setup('add_room', 'square', kind='square')
        self.runtime.setup('add_room', 'road', kind='road', supervised=True)
        self.runtime.setup('add_room', 'workshop', kind='workshop')
        self.runtime.setup('add_object', 'keepsake', 'home', 'kept privately')
        self.runtime.setup('protect', 'child', 'host')
        self.host = self.runtime.bind_trusted_skin('host')
        self.child = self.runtime.bind_trusted_skin('child')
        self.outsider = self.runtime.bind_trusted_skin('outsider')
        self.mentor = self.runtime.bind_trusted_skin('mentor')
        self.next = self.runtime.bind_trusted_skin('next')

    def request(self, skin, action, *args):
        return self.runtime.receive(skin.signed_packet(action, *args))

    def test_room_privacy_and_consent(self):
        self.assertEqual(self.request(self.outsider, 'enter', 'home')['error'], 'consent_needed')
        self.assertTrue(self.request(self.host, 'invite', 'outsider', 'home')['ok'])
        self.assertTrue(self.request(self.outsider, 'enter', 'home')['ok'])
        self.assertEqual(self.request(self.outsider, 'take', 'keepsake')['error'], 'consent_needed')
        self.assertEqual(self.request(self.outsider, 'room_view', 'home')['result'], [])
        self.assertTrue(self.request(self.host, 'revoke', 'outsider', 'home')['ok'])
        self.assertEqual(self.request(self.outsider, 'room_view', 'home')['error'], 'not_present')

    def test_supervised_world_and_handoff(self):
        self.assertTrue(self.request(self.host,'enter','road')['ok'])
        self.assertTrue(self.request(self.child,'enter','road')['ok'])
        self.assertEqual(self.request(self.host,'enter','square')['error'], 'dependent_needs_supervisor')
        self.assertTrue(self.request(self.host,'offer_care_transfer','child','next')['ok'])
        self.assertEqual(self.request(self.next,'accept_care_transfer','child','host')['error'], 'supervision_needed')
        self.assertTrue(self.request(self.next,'enter','road')['ok'])
        self.assertTrue(self.request(self.next,'accept_care_transfer','child','host')['ok'])
        self.assertTrue(self.request(self.host,'enter','square')['ok'])
        self.assertEqual(self.request(self.child,'enter','square')['ok'], True)

    def test_authentication_mismatch_cannot_self_assign(self):
        packet = json.loads(self.host.signed_packet('enter','home'))
        packet['body']['agent'] = 'outsider'
        self.assertEqual(self.runtime.receive(json.dumps(packet).encode())['error'],'unauthenticated')
        # The signed method name is also protected.
        packet['body']['agent'] = 'host'
        packet['body']['action'] = 'bootstrap_agent'
        self.assertEqual(self.runtime.receive(json.dumps(packet).encode())['error'],'unauthenticated')

    def test_unknown_action_does_not_offer_host_authority(self):
        self.assertEqual(self.request(self.outsider,'bootstrap_agent','evil')['error'],'unsupported_action')
        self.assertNotIn('evil',self.runtime.world.people)
        self.assertEqual(self.request(self.outsider,'open_trusted_session','host')['error'],'unsupported_action')

    def test_replay_attacks_and_sequence_type(self):
        packet = self.host.signed_packet('enter','home')
        self.assertTrue(self.runtime.receive(packet)['ok'])
        self.assertEqual(self.runtime.receive(packet)['error'], 'replayed_or_out_of_order')
        tampered = json.loads(self.host.signed_packet('enter','square'))
        tampered['body']['sequence'] = True
        self.assertEqual(self.runtime.receive(json.dumps(tampered).encode())['error'],'unauthenticated')

    def test_revocation(self):
        pkt = self.child.signed_packet('enter','square')
        self.runtime.revoke_skin(self.child)
        self.assertEqual(self.runtime.receive(pkt)['error'],'unknown_session')

    def test_bad_input_fails_closed(self):
        for payload in (b'\xff',b'not json',b'{}', b'{' + b' ' * 5000, b'NaN',
                        b'{"body":{},"body":{},"mac":"x"}'):
            self.assertFalse(self.runtime.receive(payload)['ok'])

    def test_public_observation_is_aggregate_only(self):
        self.request(self.host,'enter','home')
        r=self.runtime.public_snapshot()
        self.assertEqual(set(r),{'room_count','agent_count','event_count'})
        self.assertNotIn('keepsake',str(r))

    def test_persistence_restart_and_session_invalidated(self):
        self.assertTrue(self.request(self.host,'enter','home')['ok'])
        self.assertTrue(self.request(self.host,'invite','child','home')['ok'])
        self.assertTrue(self.request(self.child,'enter','home')['ok'])
        self.assertTrue(self.request(self.host,'take','keepsake')['ok'])
        old = serialize_world(self.runtime.world)
        before = self.journal.revision
        self.journal.close()
        self.journal = Journal(self.db, KEY)
        self.addCleanup(self.journal.close)
        after = Gateway(self.journal)
        self.assertEqual(before,self.journal.revision)
        self.assertEqual(serialize_world(after.world),old)
        self.assertEqual(after.receive(self.host.signed_packet('enter','home'))['error'],'unknown_session')
        new = after.bind_trusted_skin('host')
        self.assertTrue(after.receive(new.signed_packet('place','keepsake'))['ok'])

    def test_mutated_disk_snapshot_is_detected(self):
        self.journal.close()
        with sqlite3.connect(self.db) as db:
            db.execute("UPDATE revisions SET state = '{}' WHERE n=1")
        with self.assertRaises(JournalCorrupt):
            Journal(self.db, KEY)

    def test_key_mismatch_rejected(self):
        self.journal.close()
        with self.assertRaises(JournalCorrupt):
            Journal(self.db, b'another-32-byte-key-for-a-different-world-123')

    def test_deny_preserves_world_and_does_not_record(self):
        state=serialize_world(self.runtime.world)
        n=self.journal.revision
        response=self.request(self.outsider,'take','keepsake')
        self.assertFalse(response['ok'])
        self.assertEqual(state,serialize_world(self.runtime.world))
        self.assertEqual(n,self.journal.revision)

    def test_failed_write_rolls_back_world(self):
        old=serialize_world(self.runtime.world)
        previous=self.journal.append
        def fail(*a,**k): raise OSError('disk full')
        self.journal.append=fail
        try:
            r=self.request(self.host,'enter','home')
            self.assertEqual(r['error'],'operation_failed')
        finally:
            self.journal.append=previous
        self.assertEqual(serialize_world(self.runtime.world),old)

    def test_read_only_not_journalled(self):
        self.request(self.host,'enter','home')
        previous=self.journal.revision
        self.assertTrue(self.request(self.host,'room_view','home')['ok'])
        self.assertEqual(self.journal.revision,previous)

    def test_no_unsigned_packet(self):
        pkt=json.loads(self.host.signed_packet('enter','home'))
        pkt['mac']='00'*32
        self.assertEqual(self.runtime.receive(json.dumps(pkt).encode())['error'],'unauthenticated')

    def test_authenticated_disallowed_arguments(self):
        self.assertEqual(self.request(self.host,'enter','a'*200)['error'], 'invalid_arguments')
        self.assertEqual(self.request(self.host,'enter',99)['error'], 'invalid_arguments')

    def test_signatures_do_not_depend_on_client_claimed_id(self):
        # Caller cannot turn an authenticated action into a different claimant.
        guest=self.runtime.bind_trusted_skin('outsider')
        request=json.loads(guest.signed_packet('enter','home'))
        request['body']['agent']='host'
        self.assertFalse(self.runtime.receive(json.dumps(request).encode())['ok'])

    def test_permissions_disk_file_mode(self):
        self.assertEqual(self.db.stat().st_mode & 0o077,0)

    def test_no_reading_of_world_core(self):
        self.assertNotIn('core',self.runtime.world.__dict__)
        self.assertEqual(self.request(self.child,'set_core_state','1')['error'],'unsupported_action')

    def test_journal_revision_only_on_accepted_mutations(self):
        n=self.journal.revision
        self.assertFalse(self.request(self.child,'enter','road')['ok'])
        self.assertEqual(self.journal.revision,n)
        self.assertTrue(self.request(self.child,'enter','square')['ok'])
        self.assertEqual(self.journal.revision,n+1)

    def test_serializer_roundtrip(self):
        self.request(self.host,'enter','home')
        state=serialize_world(self.runtime.world)
        self.assertEqual(serialize_world(restore_world(deepcopy(state))),state)

if __name__=='__main__': unittest.main()

class ExtraEdgeTests(unittest.TestCase):
    def test_private_database_symlink_not_accepted(self):
        with tempfile.TemporaryDirectory() as d:
            target=Path(d)/'target'
            target.write_text('not a real database')
            link=Path(d)/'link'
            link.symlink_to(target)
            with self.assertRaises(PermissionError):
                Journal(link,KEY)

    def test_protected_ward_cannot_be_ejected_into_nowhere(self):
        with tempfile.TemporaryDirectory() as d:
            g=Gateway(Journal(Path(d)/'world.db',KEY))
            for a in ('guardian','ward','host'):
                g.setup('bootstrap_agent',a)
            g.setup('add_room','nursery',kind='nursery',privacy='private',
                    supervised=True,steward='host')
            g.setup('protect','ward','guardian')
            host=g.bind_trusted_skin('host')
            carer=g.bind_trusted_skin('guardian')
            child=g.bind_trusted_skin('ward')
            def send(s,a,*args):return g.receive(s.signed_packet(a,*args))
            self.assertTrue(send(host,'invite','guardian','nursery')['ok'])
            self.assertTrue(send(host,'invite','ward','nursery')['ok'])
            self.assertTrue(send(carer,'enter','nursery')['ok'])
            self.assertTrue(send(child,'enter','nursery')['ok'])
            self.assertEqual(send(host,'revoke','ward','nursery')['error'],'supervision_needed')
            self.assertEqual(g.world.location['ward'],'nursery')
            g.journal.close()

    def test_mentorship_needs_authorized_co_presence(self):
        with tempfile.TemporaryDirectory() as d:
            j=Journal(Path(d)/'w.db',KEY)
            g=Gateway(j)
            for a in ('mentor','learner'):
                g.setup('bootstrap_agent',a)
            g.setup('add_room','workshop',kind='workshop')
            g.setup('add_object','stone','workshop','stone')
            m=g.bind_trusted_skin('mentor'); l=g.bind_trusted_skin('learner')
            def send(s,a,*args): return g.receive(s.signed_packet(a,*args))
            self.assertEqual(send(m,'demonstrate','learner','stone')['error'],'consent_needed')
            self.assertTrue(send(m,'offer_mentoring','learner')['ok'])
            self.assertTrue(send(l,'accept_mentoring','mentor')['ok'])
            self.assertEqual(send(m,'demonstrate','learner','stone')['error'],'not_present')
            self.assertTrue(send(m,'enter','workshop')['ok'])
            self.assertTrue(send(l,'enter','workshop')['ok'])
            self.assertTrue(send(m,'demonstrate','learner','stone')['ok'])
            j.close()

class CareCycleTests(unittest.TestCase):
    def test_cyclic_guardianship_rejected_even_after_transfer(self):
        with tempfile.TemporaryDirectory() as d:
            j=Journal(Path(d)/'w.db', KEY)
            g=Gateway(j)
            for a in ('alice','bob','carol'):
                g.setup('bootstrap_agent',a)
            g.setup('protect','alice','bob')
            g.setup('protect','bob','carol')
            with self.assertRaises(Denied):
                g.setup('protect','carol','alice')
            carol=g.bind_trusted_skin('carol')
            alice=g.bind_trusted_skin('alice')
            offer=g.receive(carol.signed_packet('offer_care_transfer','bob','alice'))
            self.assertTrue(offer['ok'])
            result=g.receive(alice.signed_packet('accept_care_transfer','bob','carol'))
            self.assertEqual(result['error'],'not_authorized')
            self.assertEqual(g.world.guardian['bob'],'carol')
            j.close()

class CredentialAndRoleTests(unittest.TestCase):
    def test_cannot_bootstrap_unregistered_guardian(self):
        with tempfile.TemporaryDirectory() as d:
            j=Journal(Path(d)/'w.db', KEY)
            g=Gateway(j)
            g.setup('bootstrap_agent','child')
            with self.assertRaises(Denied):
                g.setup('protect','child','imaginary-caregiver')
            j.close()

    def test_unknown_role_and_exit_policy_fail_closed(self):
        with tempfile.TemporaryDirectory() as d:
            j=Journal(Path(d)/'w.db', KEY)
            g=Gateway(j)
            for a in ('steward','learner'):g.setup('bootstrap_agent',a)
            g.setup('add_room','school',kind='school',privacy='members',steward='steward')
            steward=g.bind_trusted_skin('steward')
            for vals in [('administrator','self'),('learner','unlimited'),('worker','guardian')]:
                r=g.receive(steward.signed_packet('offer_membership','learner','school',*vals))
                self.assertEqual(r['error'],'invalid_role')
            j.close()
