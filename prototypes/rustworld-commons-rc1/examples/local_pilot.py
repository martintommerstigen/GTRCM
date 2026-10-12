"""Headless local demonstration of rights, care, objects, and restart.

This does not run a public server or a real 525/RFP connection.
"""
import json
from pathlib import Path
import sys
import tempfile
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'python_reference'))
from secure_gateway import Gateway, Journal
from learning_reference import run as learning_demo


def main():
    with tempfile.TemporaryDirectory() as temp:
        key = b'demonstration-only-secret-do-not-use-to-protect-real-data'
        path = Path(temp)/'world.sqlite'
        journal = Journal(path, key)
        world = Gateway(journal)
        for agent in ['resident', 'guest', 'young', 'mentor', 'successor']:
            world.setup('bootstrap_agent', agent)
        world.setup('add_room','my_room',kind='home',privacy='private',steward='resident')
        world.setup('add_room','square',kind='square')
        world.setup('add_room','street',kind='street',supervised=True)
        world.setup('add_room','workshop',kind='workshop')
        world.setup('add_object','notebook','my_room','somebody’s important notebook')
        world.setup('protect','young','resident')
        skins={x:world.bind_trusted_skin(x) for x in ('resident','guest','young','mentor','successor')}
        def send(agent,action,*args):
            return world.receive(skins[agent].signed_packet(action,*args))
        assert not send('guest','enter','my_room')['ok']
        assert send('resident','invite','guest','my_room')['ok']
        assert send('guest','enter','my_room')['ok']
        assert send('guest','room_view','my_room')['result']==[]
        assert not send('guest','take','notebook')['ok']
        assert send('resident','enter','my_room')['ok']
        assert send('resident','take','notebook')['ok']
        assert send('resident','place','notebook')['ok']
        assert send('resident','enter','street')['ok']
        assert send('young','enter','street')['ok']
        assert not send('resident','enter','square')['ok']
        assert send('resident','offer_care_transfer','young','successor')['ok']
        assert not send('successor','accept_care_transfer','young','resident')['ok']
        assert send('successor','enter','street')['ok']
        assert send('successor','accept_care_transfer','young','resident')['ok']
        before=world.public_snapshot()
        journal.close()
        journal=Journal(path,key)
        world=Gateway(journal)
        assert world.world.guardian['young']=='successor'
        assert world.world.objects['notebook'].room=='my_room'
        assert not world._sessions  # Restart requires fresh, trusted SKIN binding
        after=world.public_snapshot()
        journal.close()
        result={'world_before_restart':before,'world_after_restart':after,
                'persistence_survived': before==after,
                'session_keys_survived':False,
                'learning_toy':learning_demo(),
                'scope':'local-only: no real RFP transport, 525, physical care or public listener'}
        print(json.dumps(result, indent=2,ensure_ascii=False))
        return result

if __name__=='__main__':main()
