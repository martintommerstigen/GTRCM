"""Executable *independent* reference contract for external RustWorld care.

Pure Python stdlib, deliberately NOT an implementation of CORE/RFP security.
Passing these tests DOES NOT establish that the separate Rust crate compiles.
"""
from dataclasses import dataclass, field
from collections import defaultdict

class Denied(Exception):
    def __init__(self, reason):
        self.reason=reason
        super().__init__(reason)

@dataclass
class Room:
    kind: str
    privacy: str = 'open'
    supervised: bool = False
    steward: str | None = None
    visitors: set = field(default_factory=set)
    members: dict = field(default_factory=dict)
    occupants: set = field(default_factory=set)
    items: set = field(default_factory=set)

@dataclass
class Artifact:
    label: str
    room: str | None
    owner: str | None
    held_by: str | None = None

class World:
    def __init__(self):
        self.rooms={}; self.people={}; self.location={}; self.sessions={}
        self.guardian={}; self.independent=set(); self.objects={}; self.borrow_grants=set()
        self.offers={}; self.approved_exit=set()
        self.mentor_offers=set(); self.mentor_endorsed=set(); self.mentor_pairs=set()
        self.care_transfer_offers=set()
        self.events=[]
        self._session_counter=0

    def bootstrap_agent(self, agent):
        self.people[agent]=True
        self.location[agent]=None

    def open_trusted_session(self, agent):
        assert agent in self.people
        self._session_counter+=1
        token='verified-only-'+str(self._session_counter)
        self.sessions[token]=agent
        return token

    def actor(self,session):
        if session not in self.sessions: raise Denied('unknown_session')
        return self.sessions[session]

    def add_room(self,name,*,kind,privacy='open',supervised=False,steward=None):
        self.rooms[name]=Room(kind,privacy,supervised,steward)

    def add_object(self,name,room,label):
        x=self.rooms[room]
        x.items.add(name)
        self.objects[name]=Artifact(label,room,x.steward)

    def guardian_chain_reaches(self, start, target):
        current=start; seen=set()
        while current not in seen:
            if current==target: return True
            seen.add(current)
            current=self.guardian.get(current)
            if current is None: return False
        return False

    def protect(self,ward,guardian):
        if ward not in self.people or guardian not in self.people:
            raise Denied('unknown_agent')
        if ward==guardian or self.guardian_chain_reaches(guardian,ward):
            raise Denied('not_authorized')
        self.guardian[ward]=guardian

    def invite(self,session,visitor,room):
        host=self.actor(session); r=self.rooms[room]
        if host!=r.steward: raise Denied('not_authorized')
        r.visitors.add(visitor)

    def guardian_cannot_leave(self,guardian,room):
        r=self.rooms[room]
        return r.supervised and any(g==guardian and ward in r.occupants and
                 (ward,room) not in self.independent for ward,g in self.guardian.items())

    def enter(self,session,room):
        actor=self.actor(session); r=self.rooms[room]
        if r.privacy=='private' and actor not in r.visitors and actor!=r.steward:
            raise Denied('consent_needed')
        if r.privacy=='members' and actor not in r.visitors and actor!=r.steward and actor not in r.members:
            raise Denied('consent_needed')
        g=self.guardian.get(actor)
        if r.supervised and g and (actor,room) not in self.independent and g not in r.occupants:
            raise Denied('supervision_needed')
        old=self.location[actor]
        if old and old!=room and self.guardian_cannot_leave(actor,old):
            raise Denied('dependent_needs_supervisor')
        if old: self.rooms[old].occupants.discard(actor)
        r.occupants.add(actor); self.location[actor]=room
        self.events.append(('enter',actor,room))

    def revoke(self,session,visitor,room):
        host=self.actor(session); r=self.rooms[room]
        if host!=r.steward: raise Denied('not_authorized')
        if self.guardian_cannot_leave(visitor,room): raise Denied('dependent_needs_supervisor')
        if r.supervised and visitor in r.occupants and visitor in self.guardian and (visitor,room) not in self.independent:
            raise Denied('supervision_needed')  # No forced ejection to nowhere.
        r.visitors.discard(visitor)
        if visitor in r.occupants:
            r.occupants.remove(visitor); self.location[visitor]=None

    def authorize_independence(self,session,ward,room):
        if self.guardian.get(ward)!=self.actor(session): raise Denied('not_authorized')
        self.independent.add((ward,room))

    def revoke_independence(self,session,ward,room):
        guardian=self.actor(session)
        if self.guardian.get(ward)!=guardian: raise Denied('not_authorized')
        r=self.rooms[room]
        if r.supervised and ward in r.occupants and guardian not in r.occupants:
            raise Denied('supervision_needed')
        self.independent.discard((ward,room))

    def room_view(self,session,room):
        agent=self.actor(session); r=self.rooms[room]
        if agent not in r.occupants: raise Denied('not_present')
        return [(name,self.objects[name].label) for name in sorted(r.items)
            if r.privacy!='private' or agent==r.steward or
               self.objects[name].owner is None or (name,agent) in self.borrow_grants]

    def lend(self,session,object,guest):
        if self.objects[object].owner!=self.actor(session): raise Denied('not_authorized')
        self.borrow_grants.add((object,guest))

    def take(self,session,object):
        actor=self.actor(session); item=self.objects[object]
        if item.room!=self.location[actor]: raise Denied('not_present')
        if item.held_by: raise Denied('already_held')
        if item.owner and actor!=item.owner and (object,actor) not in self.borrow_grants:
            raise Denied('consent_needed')
        self.rooms[item.room].items.discard(object)
        item.room=None; item.held_by=actor
        if item.owner is None: item.owner=actor  # toy first-claim ownership rule
        self.events.append(('take',actor,object))

    def place(self,session,object):
        actor=self.actor(session); item=self.objects[object]
        if item.held_by!=actor: raise Denied('not_held')
        room=self.location[actor]
        if not room: raise Denied('not_present')
        item.room=room; item.held_by=None
        self.rooms[room].items.add(object)
        self.events.append(('place',actor,object,room))

    def offer_membership(self,session,target,room,role,exit_policy):
        actor=self.actor(session); r=self.rooms[room]
        if r.steward!=actor: raise Denied('not_authorized')
        if r.kind not in {'nursery','school','office','workshop'}: raise Denied('invalid_institution')
        if role not in {'learner','worker','visitor'} or exit_policy not in {'self','guardian'}:
            raise Denied('invalid_role')
        if role=='worker' and exit_policy!='self': raise Denied('invalid_role')
        self.offers[(target,room)]=(role,exit_policy)

    def accept_membership(self,session,room):
        person=self.actor(session)
        offer=self.offers.get((person,room))
        if not offer: raise Denied('not_offered')
        if offer[1]=='guardian': raise Denied('consent_needed')
        self.rooms[room].members[person]=offer
        self.offers.pop((person,room))

    def guardian_accept_placement(self,session,ward,room):
        if self.guardian.get(ward)!=self.actor(session): raise Denied('not_authorized')
        offer=self.offers.get((ward,room))
        if offer!=('learner','guardian'): raise Denied('invalid_role')
        self.rooms[room].members[ward]=offer
        self.offers.pop((ward,room))

    def approve_exit(self,session,ward,room):
        if self.guardian.get(ward)!=self.actor(session): raise Denied('not_authorized')
        self.approved_exit.add((ward,room))

    def withdraw_membership(self,session,room):
        person=self.actor(session)
        r=self.rooms[room]
        _,policy=r.members[person]
        if self.guardian_cannot_leave(person,room):
            raise Denied('dependent_needs_supervisor')
        if r.supervised and person in r.occupants and person in self.guardian and (person,room) not in self.independent:
            raise Denied('supervision_needed')
        if policy=='guardian' and (person,room) not in self.approved_exit:
            raise Denied('consent_needed')
        self.approved_exit.discard((person,room))
        del self.rooms[room].members[person]
        r=self.rooms[room]
        if r.privacy=='members' and person!=r.steward and person not in r.visitors:
            r.occupants.discard(person)
            if self.location[person]==room: self.location[person]=None

    def offer_mentoring(self,session,learner):
        mentor=self.actor(session)
        self.mentor_offers.add((mentor,learner))

    def endorse_mentoring(self,session,mentor,learner):
        if self.guardian.get(learner)!=self.actor(session): raise Denied('not_authorized')
        if (mentor,learner) not in self.mentor_offers: raise Denied('not_offered')
        self.mentor_endorsed.add((mentor,learner))

    def accept_mentoring(self,session,mentor):
        learner=self.actor(session)
        if (mentor,learner) not in self.mentor_offers: raise Denied('not_offered')
        if learner in self.guardian and (mentor,learner) not in self.mentor_endorsed:
            raise Denied('consent_needed')
        self.mentor_offers.discard((mentor,learner))
        self.mentor_endorsed.discard((mentor,learner))
        self.mentor_pairs.add((mentor,learner))

    def demonstrate(self,session,learner,object):
        mentor=self.actor(session)
        if (mentor,learner) not in self.mentor_pairs: raise Denied('consent_needed')
        room=self.location[mentor]
        if not room or self.location[learner]!=room: raise Denied('not_present')
        item=self.objects[object]
        if item.room!=room and item.held_by not in (mentor,learner): raise Denied('not_present')
        self.events.append(('shared_encounter',mentor,learner,object))
        # There is intentionally no learner.brain, no skills score, no skill += 1.

    def offer_care_transfer(self,session,ward,successor):
        previous=self.actor(session)
        if self.guardian.get(ward)!=previous: raise Denied('not_authorized')
        if successor not in self.people or successor in (ward,previous): raise Denied('unknown_agent')
        self.care_transfer_offers.add((ward,previous,successor))

    def accept_care_transfer(self,session,ward,previous):
        successor=self.actor(session)
        if self.guardian.get(ward)!=previous or (ward,previous,successor) not in self.care_transfer_offers:
            raise Denied('care_transfer_not_offered')
        if self.guardian_chain_reaches(successor,ward): raise Denied('not_authorized')
        room=self.location[ward]
        if room and self.rooms[room].supervised and (ward,room) not in self.independent and successor not in self.rooms[room].occupants:
            raise Denied('supervision_needed')
        self.guardian[ward]=successor
        self.care_transfer_offers={offer for offer in self.care_transfer_offers if offer[0]!=ward}
        self.approved_exit={approval for approval in self.approved_exit if approval[0]!=ward}
        self.mentor_endorsed={pair for pair in self.mentor_endorsed if pair[1]!=ward}
        self.events.append(('care_transfer',previous,successor,ward))

    def public_observer_snapshot(self):
        return {'room_count':len(self.rooms),'agent_count':len(self.people),'event_count':len(self.events)}

    def receive_from_verified_skin(self,session,claimed_actor,action,*args):
        if self.actor(session)!=claimed_actor: raise Denied('not_authorized')
        return {'enter':self.enter,'take':self.take,'place':self.place}[action](session,*args)
