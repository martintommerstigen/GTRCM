"""Deterministic, randomized state-machine audit, not an exhaustive proof."""
from pathlib import Path
from random import Random
import tempfile
import unittest
from secure_gateway import Gateway, Journal, serialize_world

KEY=b'invariant-check-only-private-key-not-for-production-12345'


def assert_consistent(test, world):
    for person, room in world.location.items():
        if room is not None:
            test.assertIn(person, world.rooms[room].occupants)
    for room_id, room in world.rooms.items():
        for person in room.occupants:
            test.assertEqual(world.location[person], room_id)
        for obj in room.items:
            test.assertEqual(world.objects[obj].room, room_id)
            test.assertIsNone(world.objects[obj].held_by)
        for ward in room.occupants:
            guardian = world.guardian.get(ward)
            if guardian and room.supervised and (ward,room_id) not in world.independent:
                test.assertIn(guardian, room.occupants)
    for item_id, item in world.objects.items():
        if item.held_by is not None:
            test.assertIsNone(item.room)
        if item.room is not None:
            test.assertIn(item_id, world.rooms[item.room].items)
    for ward, guardian in world.guardian.items():
        test.assertFalse(world.guardian_chain_reaches(guardian,ward))


class InvariantAudit(unittest.TestCase):
    def test_randomized_500_attempts_and_recovery(self):
        rng=Random(20261012)
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'world.db'
            journal=Journal(path,KEY)
            gateway=Gateway(journal)
            for p in ('owner','novice','guest','helper'):
                gateway.setup('bootstrap_agent',p)
            gateway.setup('protect','novice','owner')
            gateway.setup('add_room','home',kind='home',privacy='private',steward='owner')
            gateway.setup('add_room','road',kind='square',supervised=True)
            gateway.setup('add_room','square',kind='square')
            gateway.setup('add_object','box','home','box')
            gateway.setup('add_object','stone','square','stone')
            skins={p:gateway.bind_trusted_skin(p) for p in ('owner','novice','guest','helper')}
            actions=[
                ('enter',['home']),('enter',['road']),('enter',['square']),
                ('invite',['guest','home']),('invite',['novice','home']),
                ('revoke',['guest','home']),('revoke',['novice','home']),
                ('take',['box']),('take',['stone']),('place',['box']),('place',['stone']),
                ('lend',['box','guest']),('offer_mentoring',['novice']),
                ('accept_mentoring',['helper']),('offer_care_transfer',['novice','helper']),
                ('accept_care_transfer',['novice','owner']),
                ('authorize_independence',['novice','road']),
                ('revoke_independence',['novice','road'])]
            accepted=0
            for _ in range(500):
                who=rng.choice(list(skins))
                action,args=rng.choice(actions)
                r=gateway.receive(skins[who].signed_packet(action,*args))
                accepted+=int(r['ok'])
                assert_consistent(self,gateway.world)
            before=serialize_world(gateway.world)
            revision=journal.revision
            journal.close()
            reopened=Journal(path,KEY)
            back=Gateway(reopened)
            self.assertEqual(before,serialize_world(back.world))
            self.assertEqual(reopened.revision,revision)
            self.assertGreater(accepted,30)
            reopened.close()

if __name__=='__main__':unittest.main()
