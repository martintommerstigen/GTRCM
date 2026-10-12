//! Relational care and agency in a *test* RustWorld.
//!
//! This crate owns external rooms, objects, access decisions and event history.
//! It has NO CORE-state API. Nothing here writes skills, thoughts or values to a 525.
//! It does not implement RFP3/RFP4 bytes, network authentication, or Hugin.
//! A `Session` is a simulated authenticated SKIN identity created at bootstrap;
//! never expose `open_trusted_session` to a network client.

use std::collections::{BTreeMap, BTreeSet};

pub mod learning;
pub mod rfp3;

#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub struct AgentId(pub u128);
#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub struct RoomId(pub u64);
#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub struct ObjectId(pub u64);
#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub struct SessionId(u64); // opaque to network callers

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum RoomKind { Home, Square, Nursery, School, Workshop, Office }
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Entry { Open, Private, MembersOnly }
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Risk { Ordinary, RequiresSupervision }
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Role { Learner, Worker, Visitor }
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ExitPolicy { SelfDirected, GuardianAgreement }
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Error {
    UnknownSession, UnknownAgent, UnknownRoom, UnknownObject,
    NotAuthorized, ConsentNeeded, SupervisionNeeded, NotPresent,
    AlreadyHeld, NotHeld, NotOffered, CannotAssignRole, NotInRole,
    DependentNeedsSupervisor, CareTransferNotOffered,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct Membership { pub role: Role, pub exit: ExitPolicy }

#[derive(Debug, Clone)]
struct Room {
    id: RoomId,
    kind: RoomKind,
    entry: Entry,
    risk: Risk,
    steward: Option<AgentId>,
    occupants: BTreeSet<AgentId>,
    guests: BTreeSet<AgentId>,
    memberships: BTreeMap<AgentId, Membership>,
    objects: BTreeSet<ObjectId>,
}

#[derive(Debug, Clone)]
struct Person {
    label: String, // Lab-only label, NOT authenticated RFP identity.
    location: Option<RoomId>,
    held: BTreeSet<ObjectId>,
}

#[derive(Debug, Clone)]
struct Artifact {
    label: String,
    located_in: Option<RoomId>,
    held_by: Option<AgentId>,
    owner: Option<AgentId>, // object ownership is independent of visitor access
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub enum EventKind {
    Enter { room: RoomId },
    Invite { visitor: AgentId, room: RoomId },
    Revoke { visitor: AgentId, room: RoomId },
    Take { object: ObjectId },
    LeaveObject { object: ObjectId, room: RoomId },
    GuardedPassage { ward: AgentId, room: RoomId },
    IndependentPassage { ward: AgentId, room: RoomId },
    OfferMembership { subject: AgentId, room: RoomId, membership: Membership },
    Enroll { student: AgentId, room: RoomId, membership: Membership },
    WithdrawMembership { room: RoomId },
    OfferGuidance { learner: AgentId },
    EndorseGuidance { mentor: AgentId, learner: AgentId },
    AcceptGuidance { mentor: AgentId },
    ShareExperience { learner: AgentId, object: ObjectId },
    WithdrawGuidance { other: AgentId },
    ProposeCareTransfer { ward: AgentId, successor: AgentId },
    AcceptCareTransfer { ward: AgentId, previous: AgentId },
    Demonstrate { learner: AgentId, cue: learning::Cue, action: learning::Choice },
    WorkshopTrial { cue: learning::Cue, choice: learning::Choice, succeeded: bool },
}
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Event { pub index: u64, pub actor: AgentId, pub kind: EventKind }

/// Deliberately redacted. Hugin can *optionally* render public summaries, but
/// receives neither private room contents nor CORE internals from this API.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct PublicWorldSnapshot {
    pub room_count: usize,
    pub agent_count: usize,
    pub event_count: usize,
}
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct RoomView {
    pub room: RoomId,
    pub kind: RoomKind,
    pub occupants: Vec<AgentId>,
    pub objects: Vec<(ObjectId, String)>,
}

/// World policy is an *external* protective apparatus, not a teacher inside CORE.
/// Everything about authorization here is a toy contract to test locally.
pub struct World {
    agents: BTreeMap<AgentId, Person>,
    rooms: BTreeMap<RoomId, Room>,
    artifacts: BTreeMap<ObjectId, Artifact>,
    sessions: BTreeMap<SessionId, AgentId>,
    next_id: u64,
    guardians: BTreeMap<AgentId, AgentId>, // ward -> guardian; care relationship
    independent: BTreeSet<(AgentId, RoomId)>,
    guardian_exit_approvals: BTreeSet<(AgentId, RoomId)>,
    borrow_grants: BTreeSet<(ObjectId, AgentId)>,
    membership_offers: BTreeMap<(AgentId, RoomId), Membership>,
    guide_offers: BTreeSet<(AgentId, AgentId)>,
    guide_endorsements: BTreeSet<(AgentId, AgentId)>,
    guide_pairs: BTreeSet<(AgentId, AgentId)>,
    care_transfer_offers: BTreeSet<(AgentId, AgentId, AgentId)>, // ward, previous, successor
    events: Vec<Event>,
}

impl Default for World { fn default() -> Self { Self::new() } }
impl World {
    pub fn new() -> Self {
        Self {
            agents: BTreeMap::new(), rooms: BTreeMap::new(),
            artifacts: BTreeMap::new(), sessions: BTreeMap::new(),
            next_id: 1, guardians: BTreeMap::new(),
            independent: BTreeSet::new(), guardian_exit_approvals: BTreeSet::new(),
            borrow_grants: BTreeSet::new(), membership_offers: BTreeMap::new(),
            guide_offers: BTreeSet::new(), guide_endorsements: BTreeSet::new(),
            guide_pairs: BTreeSet::new(), care_transfer_offers: BTreeSet::new(), events: Vec::new(),
        }
    }

    fn allocate(&mut self) -> u64 { let id = self.next_id; self.next_id += 1; id }
    fn record(&mut self, actor: AgentId, kind: EventKind) {
        self.events.push(Event { index: self.events.len() as u64, actor, kind });
    }
    fn actor(&self, session: SessionId) -> Result<AgentId, Error> {
        self.sessions.get(&session).copied().ok_or(Error::UnknownSession)
    }

    /// Trusted simulation setup only. Real RFP messages MUST be authenticated
    /// by a separate ingress before a session can be bound to an AgentId.
    pub fn bootstrap_agent(&mut self, label: &str) -> AgentId {
        let agent = AgentId(self.allocate() as u128);
        self.agents.insert(agent, Person { label: label.to_owned(), location: None, held: BTreeSet::new() });
        agent
    }
    /// Not a network endpoint; returns an opaque simulation-only identity.
    pub fn open_trusted_session(&mut self, agent: AgentId) -> Result<SessionId, Error> {
        if !self.agents.contains_key(&agent) { return Err(Error::UnknownAgent); }
        let session = SessionId(self.allocate());
        self.sessions.insert(session, agent);
        Ok(session)
    }
    pub fn close_session(&mut self, session: SessionId) { self.sessions.remove(&session); }

    /// Bootstrap a habitat. `steward` is the invited owner/institutional authority,
    /// NEVER a CORE setter, a claim in a packet, or a universal administrator.
    pub fn bootstrap_room(&mut self, kind: RoomKind, entry: Entry, risk: Risk,
                          steward: Option<AgentId>) -> Result<RoomId, Error> {
        if let Some(s) = steward {
            if !self.agents.contains_key(&s) { return Err(Error::UnknownAgent); }
        }
        let id = RoomId(self.allocate());
        self.rooms.insert(id, Room { id, kind, entry, risk, steward,
            occupants: BTreeSet::new(), guests: BTreeSet::new(),
            memberships: BTreeMap::new(), objects: BTreeSet::new() });
        Ok(id)
    }

    /// A care relationship cannot form a cycle (A cares for B, B for A).
    fn guardian_chain_reaches(&self, start: AgentId, target: AgentId) -> bool {
        let mut current = start;
        let mut visited = BTreeSet::new();
        while visited.insert(current) {
            if current == target { return true; }
            match self.guardians.get(&current) {
                Some(&next) => current = next,
                None => break,
            }
        }
        false
    }

    /// Trusted setup of a protective, revocable care relationship.
    pub fn bootstrap_guardian(&mut self, ward: AgentId, guardian: AgentId) -> Result<(), Error> {
        if !self.agents.contains_key(&ward) || !self.agents.contains_key(&guardian) {
            return Err(Error::UnknownAgent);
        }
        if ward == guardian || self.guardian_chain_reaches(guardian, ward) {
            return Err(Error::NotAuthorized);
        }
        self.guardians.insert(ward, guardian);
        Ok(())
    }

    pub fn bootstrap_object(&mut self, room: RoomId, label: &str) -> Result<ObjectId, Error> {
        let id = ObjectId(self.allocate());
        let place = self.rooms.get_mut(&room).ok_or(Error::UnknownRoom)?;
        let owner = place.steward;
        place.objects.insert(id);
        self.artifacts.insert(id, Artifact {
            label: label.to_owned(), located_in: Some(room), held_by: None, owner,
        });
        Ok(id)
    }

    pub fn invite(&mut self, session: SessionId, visitor: AgentId, room: RoomId) -> Result<(), Error> {
        let host = self.actor(session)?;
        if !self.agents.contains_key(&visitor) { return Err(Error::UnknownAgent); }
        let place = self.rooms.get_mut(&room).ok_or(Error::UnknownRoom)?;
        if place.steward != Some(host) { return Err(Error::NotAuthorized); }
        place.guests.insert(visitor);
        self.record(host, EventKind::Invite { visitor, room });
        Ok(())
    }
    pub fn revoke(&mut self, session: SessionId, visitor: AgentId, room: RoomId) -> Result<(), Error> {
        let host = self.actor(session)?;
        let place = self.rooms.get(&room).ok_or(Error::UnknownRoom)?;
        if place.steward != Some(host) { return Err(Error::NotAuthorized); }
        if self.guardian_cannot_leave(visitor, room) { return Err(Error::DependentNeedsSupervisor); }
        // Never forcibly eject a protected dependent from supervised space
        // into undefined location. A safe, explicit escort is required.
        let current = self.rooms.get(&room).ok_or(Error::UnknownRoom)?;
        if current.risk == Risk::RequiresSupervision &&
            current.occupants.contains(&visitor) &&
            self.guardians.contains_key(&visitor) &&
            !self.independent.contains(&(visitor, room)) {
            return Err(Error::SupervisionNeeded);
        }
        let place = self.rooms.get_mut(&room).ok_or(Error::UnknownRoom)?;
        place.guests.remove(&visitor);
        // Revocation applies also to continued physical presence.
        if place.occupants.remove(&visitor) {
            if let Some(a) = self.agents.get_mut(&visitor) { a.location = None; }
        }
        self.record(host, EventKind::Revoke { visitor, room });
        Ok(())
    }

    fn may_enter(&self, actor: AgentId, room: RoomId) -> Result<(), Error> {
        let place = self.rooms.get(&room).ok_or(Error::UnknownRoom)?;
        let admitted = match place.entry {
            Entry::Open => true,
            Entry::Private => place.steward == Some(actor) || place.guests.contains(&actor),
            Entry::MembersOnly => place.steward == Some(actor) || place.guests.contains(&actor)
                                  || place.memberships.contains_key(&actor),
        };
        if !admitted { return Err(Error::ConsentNeeded); }
        if place.risk == Risk::RequiresSupervision {
            if let Some(&guardian) = self.guardians.get(&actor) {
                if !self.independent.contains(&(actor, room)) && !place.occupants.contains(&guardian) {
                    return Err(Error::SupervisionNeeded);
                }
            }
        }
        Ok(())
    }

    fn guardian_cannot_leave(&self, guardian: AgentId, room: RoomId) -> bool {
        let Some(place) = self.rooms.get(&room) else { return false };
        if place.risk != Risk::RequiresSupervision { return false; }
        self.guardians.iter().any(|(ward, g)| *g == guardian &&
            place.occupants.contains(ward) &&
            !self.independent.contains(&(*ward, room)))
    }

    pub fn enter(&mut self, session: SessionId, room: RoomId) -> Result<(), Error> {
        let actor = self.actor(session)?;
        self.may_enter(actor, room)?;
        if let Some(old) = self.agents.get(&actor).and_then(|p| p.location) {
            if old != room && self.guardian_cannot_leave(actor, old) {
                return Err(Error::DependentNeedsSupervisor);
            }
        }
        if let Some(old_room) = self.agents.get(&actor).ok_or(Error::UnknownAgent)?.location {
            if let Some(old) = self.rooms.get_mut(&old_room) { old.occupants.remove(&actor); }
        }
        self.rooms.get_mut(&room).ok_or(Error::UnknownRoom)?.occupants.insert(actor);
        self.agents.get_mut(&actor).ok_or(Error::UnknownAgent)?.location = Some(room);
        self.record(actor, EventKind::Enter { room });
        Ok(())
    }

    pub fn recognize_independent_passage(&mut self, session: SessionId, ward: AgentId,
                                         room: RoomId) -> Result<(), Error> {
        let guardian = self.actor(session)?;
        if self.guardians.get(&ward) != Some(&guardian) { return Err(Error::NotAuthorized); }
        if !self.rooms.contains_key(&room) { return Err(Error::UnknownRoom); }
        // Recognition reflects an external responsibility decision. It is NOT
        // a hidden "maturity += 1" mutation inside CORE.
        self.independent.insert((ward, room));
        self.record(guardian, EventKind::IndependentPassage { ward, room });
        Ok(())
    }

    /// A guardian can revise external risk boundaries. Do not revoke a permit
    /// while a dependent is already alone in a dangerous room.
    pub fn revoke_independent_passage(&mut self, session: SessionId, ward: AgentId,
                                      room: RoomId) -> Result<(), Error> {
        let guardian = self.actor(session)?;
        if self.guardians.get(&ward) != Some(&guardian) { return Err(Error::NotAuthorized); }
        let place = self.rooms.get(&room).ok_or(Error::UnknownRoom)?;
        if place.risk == Risk::RequiresSupervision && place.occupants.contains(&ward)
            && !place.occupants.contains(&guardian) {
            return Err(Error::SupervisionNeeded);
        }
        self.independent.remove(&(ward, room));
        Ok(())
    }

    /// A school/workplace steward may OFFER, not unilaterally force, an
    /// employment/school role. Actual learner admission rules are institutional
    /// agreements, not a numerically assigned "brain age" inside CORE.
    pub fn offer_membership(&mut self, session: SessionId, member: AgentId,
                            room: RoomId, membership: Membership) -> Result<(), Error> {
        let steward = self.actor(session)?;
        if !self.agents.contains_key(&member) { return Err(Error::UnknownAgent); }
        let place = self.rooms.get(&room).ok_or(Error::UnknownRoom)?;
        if place.steward != Some(steward) { return Err(Error::NotAuthorized); }
        if !matches!(place.kind, RoomKind::School | RoomKind::Nursery | RoomKind::Office | RoomKind::Workshop) {
            return Err(Error::CannotAssignRole);
        }
        if membership.role == Role::Worker && membership.exit != ExitPolicy::SelfDirected {
            return Err(Error::CannotAssignRole); // do not bind workers to mandatory placement.
        }
        self.membership_offers.insert((member, room), membership);
        self.record(steward, EventKind::OfferMembership { subject: member, room, membership });
        Ok(())
    }

    fn activate_membership(&mut self, member: AgentId, room: RoomId,
                           membership: Membership, signer: AgentId) -> Result<(), Error> {
        let place = self.rooms.get_mut(&room).ok_or(Error::UnknownRoom)?;
        place.memberships.insert(member, membership);
        self.membership_offers.remove(&(member, room));
        self.record(signer, EventKind::Enroll { student: member, room, membership });
        Ok(())
    }

    /// Accept a self-directed learning/job role through one's own SKIN session.
    pub fn accept_membership(&mut self, session: SessionId, room: RoomId) -> Result<(), Error> {
        let member = self.actor(session)?;
        let offer = *self.membership_offers.get(&(member, room)).ok_or(Error::NotOffered)?;
        if offer.exit == ExitPolicy::GuardianAgreement { return Err(Error::ConsentNeeded); }
        self.activate_membership(member, room, offer, member)
    }

    /// A protected novice's school place can be accepted by a responsible guardian.
    /// This never forces any internal CORE transition or asserts actual attendance.
    pub fn guardian_accept_placement(&mut self, session: SessionId, ward: AgentId,
                                     room: RoomId) -> Result<(), Error> {
        let guardian = self.actor(session)?;
        if self.guardians.get(&ward) != Some(&guardian) { return Err(Error::NotAuthorized); }
        let offer = *self.membership_offers.get(&(ward, room)).ok_or(Error::NotOffered)?;
        if offer.role != Role::Learner || offer.exit != ExitPolicy::GuardianAgreement {
            return Err(Error::CannotAssignRole);
        }
        self.activate_membership(ward, room, offer, guardian)
    }

    pub fn approve_ward_exit(&mut self, session: SessionId, ward: AgentId, room: RoomId) -> Result<(), Error> {
        let guardian = self.actor(session)?;
        if self.guardians.get(&ward) != Some(&guardian) { return Err(Error::NotAuthorized); }
        let place = self.rooms.get(&room).ok_or(Error::UnknownRoom)?;
        if !place.memberships.contains_key(&ward) { return Err(Error::NotInRole); }
        self.guardian_exit_approvals.insert((ward, room));
        Ok(())
    }
    pub fn withdraw_membership(&mut self, session: SessionId, room: RoomId) -> Result<(), Error> {
        let actor = self.actor(session)?;
        let place = self.rooms.get(&room).ok_or(Error::UnknownRoom)?;
        let membership = *place.memberships.get(&actor).ok_or(Error::NotInRole)?;
        if self.guardian_cannot_leave(actor, room) { return Err(Error::DependentNeedsSupervisor); }
        if place.risk == Risk::RequiresSupervision &&
            place.occupants.contains(&actor) &&
            self.guardians.contains_key(&actor) &&
            !self.independent.contains(&(actor, room)) {
            return Err(Error::SupervisionNeeded);
        }
        if membership.exit == ExitPolicy::GuardianAgreement &&
            !self.guardian_exit_approvals.remove(&(actor, room)) {
                return Err(Error::ConsentNeeded);
        }
        let place = self.rooms.get_mut(&room).ok_or(Error::UnknownRoom)?;
        place.memberships.remove(&actor);
        // Revoked room credentials must also end ordinary continued presence.
        if place.entry == Entry::MembersOnly && place.steward != Some(actor)
            && !place.guests.contains(&actor) && place.occupants.remove(&actor) {
            if let Some(a) = self.agents.get_mut(&actor) { a.location = None; }
        }
        self.record(actor, EventKind::WithdrawMembership { room });
        Ok(())
    }

    pub fn room_view(&self, session: SessionId, room: RoomId) -> Result<RoomView, Error> {
        let actor = self.actor(session)?;
        let place = self.rooms.get(&room).ok_or(Error::UnknownRoom)?;
        if place.occupants.contains(&actor) {
            let objects = place.objects.iter().filter_map(|id| {
                let item = self.artifacts.get(id)?;
                // Room access does not confer unlimited inventory inspection.
                let visible = place.entry != Entry::Private || place.steward == Some(actor)
                    || item.owner.is_none() || self.borrow_grants.contains(&(*id, actor));
                if visible { Some((*id, item.label.clone())) } else { None }
            }).collect();
            Ok(RoomView { room: place.id, kind: place.kind,
                occupants: place.occupants.iter().copied().collect(), objects })
        } else {
            Err(Error::NotPresent)
        }
    }
    /// Custody/education responsibility may be handed between generations,
    /// but is not inherited by naming or code lineage. A handover requires
    /// an existing caregiver to offer AND the successor to accept.
    /// Real deployments need separate qualification, safeguarding and auditing.
    pub fn propose_care_transfer(&mut self, session: SessionId, ward: AgentId,
                                 successor: AgentId) -> Result<(), Error> {
        let previous = self.actor(session)?;
        if self.guardians.get(&ward) != Some(&previous) { return Err(Error::NotAuthorized); }
        if !self.agents.contains_key(&successor) || successor == ward || successor == previous {
            return Err(Error::UnknownAgent);
        }
        self.care_transfer_offers.insert((ward, previous, successor));
        self.record(previous, EventKind::ProposeCareTransfer { ward, successor });
        Ok(())
    }

    pub fn accept_care_transfer(&mut self, session: SessionId, ward: AgentId,
                                previous: AgentId) -> Result<(), Error> {
        let successor = self.actor(session)?;
        if self.guardians.get(&ward) != Some(&previous) ||
            !self.care_transfer_offers.contains(&(ward, previous, successor)) {
            return Err(Error::CareTransferNotOffered);
        }
        if self.guardian_chain_reaches(successor, ward) {
            return Err(Error::NotAuthorized);
        }
        // Avoid leaving a ward in a risky space where only the outgoing
        // caregiver was present to supervise them.
        if let Some(room) = self.agents.get(&ward).and_then(|p| p.location) {
            let place = self.rooms.get(&room).ok_or(Error::UnknownRoom)?;
            if place.risk == Risk::RequiresSupervision &&
                !self.independent.contains(&(ward, room)) && !place.occupants.contains(&successor) {
                return Err(Error::SupervisionNeeded);
            }
        }
        self.guardians.insert(ward, successor);
        self.care_transfer_offers.retain(|(w, _, _)| *w != ward);
        // Prior caregiver-specific approvals cannot silently transfer.
        self.guardian_exit_approvals.retain(|(w, _)| *w != ward);
        self.guide_endorsements.retain(|(_, learner)| *learner != ward);
        self.record(successor, EventKind::AcceptCareTransfer { ward, previous });
        Ok(())
    }

    /// Entering a private room grants no right to remove its owner's things.
    pub fn grant_borrow(&mut self, session: SessionId, object: ObjectId,
                        borrower: AgentId) -> Result<(), Error> {
        let actor = self.actor(session)?;
        let item = self.artifacts.get(&object).ok_or(Error::UnknownObject)?;
        if item.owner != Some(actor) { return Err(Error::NotAuthorized); }
        if !self.agents.contains_key(&borrower) { return Err(Error::UnknownAgent); }
        self.borrow_grants.insert((object, borrower));
        Ok(())
    }
    pub fn revoke_borrow(&mut self, session: SessionId, object: ObjectId,
                         borrower: AgentId) -> Result<(), Error> {
        let actor = self.actor(session)?;
        let item = self.artifacts.get(&object).ok_or(Error::UnknownObject)?;
        if item.owner != Some(actor) { return Err(Error::NotAuthorized); }
        self.borrow_grants.remove(&(object, borrower));
        Ok(())
    }

    pub fn take_object(&mut self, session: SessionId, object: ObjectId) -> Result<(), Error> {
        let actor = self.actor(session)?;
        let room = self.agents.get(&actor).ok_or(Error::UnknownAgent)?.location.ok_or(Error::NotPresent)?;
        let item = self.artifacts.get(&object).ok_or(Error::UnknownObject)?;
        if item.held_by.is_some() { return Err(Error::AlreadyHeld); }
        if item.located_in != Some(room) { return Err(Error::NotPresent); }
        if let Some(owner) = item.owner {
            if owner != actor && !self.borrow_grants.contains(&(object, actor)) {
                return Err(Error::ConsentNeeded);
            }
        }
        // Viewing a room is NOT permission to borrow private artifacts.
        self.rooms.get_mut(&room).ok_or(Error::UnknownRoom)?.objects.remove(&object);
        let item = self.artifacts.get_mut(&object).ok_or(Error::UnknownObject)?;
        item.located_in = None;
        item.held_by = Some(actor);
        // Toy first-claim rule: retaining an unowned found object establishes
        // a local ownership relation, not emotional importance.
        if item.owner.is_none() { item.owner = Some(actor); }
        self.agents.get_mut(&actor).ok_or(Error::UnknownAgent)?.held.insert(object);
        self.record(actor, EventKind::Take { object });
        Ok(())
    }
    pub fn place_object(&mut self, session: SessionId, object: ObjectId) -> Result<(), Error> {
        let actor = self.actor(session)?;
        let room = self.agents.get(&actor).ok_or(Error::UnknownAgent)?.location.ok_or(Error::NotPresent)?;
        if self.artifacts.get(&object).ok_or(Error::UnknownObject)?.held_by != Some(actor) {
            return Err(Error::NotHeld);
        }
        self.artifacts.get_mut(&object).ok_or(Error::UnknownObject)?.held_by = None;
        self.artifacts.get_mut(&object).ok_or(Error::UnknownObject)?.located_in = Some(room);
        self.agents.get_mut(&actor).ok_or(Error::UnknownAgent)?.held.remove(&object);
        self.rooms.get_mut(&room).ok_or(Error::UnknownRoom)?.objects.insert(object);
        self.record(actor, EventKind::LeaveObject { object, room });
        Ok(())
    }

    /// A first-generation 525 may offer help; this gives no authority to edit
    /// another agent's inner state, and no automatic "skill taught" effect.
    pub fn offer_guidance(&mut self, session: SessionId, learner: AgentId) -> Result<(), Error> {
        let mentor = self.actor(session)?;
        if mentor == learner || !self.agents.contains_key(&learner) { return Err(Error::UnknownAgent); }
        self.guide_offers.insert((mentor, learner));
        self.record(mentor, EventKind::OfferGuidance { learner });
        Ok(())
    }
    pub fn endorse_guidance(&mut self, session: SessionId, mentor: AgentId,
                            learner: AgentId) -> Result<(), Error> {
        let guardian = self.actor(session)?;
        if self.guardians.get(&learner) != Some(&guardian) { return Err(Error::NotAuthorized); }
        if !self.guide_offers.contains(&(mentor, learner)) { return Err(Error::NotOffered); }
        self.guide_endorsements.insert((mentor, learner));
        self.record(guardian, EventKind::EndorseGuidance { mentor, learner });
        Ok(())
    }
    pub fn accept_guidance(&mut self, session: SessionId, mentor: AgentId) -> Result<(), Error> {
        let learner = self.actor(session)?;
        if !self.guide_offers.contains(&(mentor, learner)) { return Err(Error::NotOffered); }
        if self.guardians.contains_key(&learner) && !self.guide_endorsements.contains(&(mentor, learner)) {
            return Err(Error::ConsentNeeded);
        }
        self.guide_offers.remove(&(mentor, learner));
        self.guide_endorsements.remove(&(mentor, learner));
        self.guide_pairs.insert((mentor, learner));
        self.record(learner, EventKind::AcceptGuidance { mentor });
        Ok(())
    }
    pub fn withdraw_guidance(&mut self, session: SessionId, other: AgentId) -> Result<(), Error> {
        let actor = self.actor(session)?;
        self.guide_pairs.retain(|(mentor, learner)| !((*mentor == actor && *learner == other)
            || (*mentor == other && *learner == actor)));
        self.guide_offers.retain(|(mentor, learner)| !((*mentor == actor && *learner == other)
            || (*mentor == other && *learner == actor)));
        self.guide_endorsements.remove(&(actor, other));
        self.guide_endorsements.remove(&(other, actor));
        self.record(actor, EventKind::WithdrawGuidance { other });
        Ok(())
    }
    pub fn share_experience(&mut self, session: SessionId, learner: AgentId,
                            object: ObjectId) -> Result<(), Error> {
        let mentor = self.actor(session)?;
        if !self.guide_pairs.contains(&(mentor, learner)) { return Err(Error::ConsentNeeded); }
        let mentor_room = self.agents.get(&mentor).ok_or(Error::UnknownAgent)?.location;
        let learner_room = self.agents.get(&learner).ok_or(Error::UnknownAgent)?.location;
        if mentor_room.is_none() || mentor_room != learner_room { return Err(Error::NotPresent); }
        let artifact = self.artifacts.get(&object).ok_or(Error::UnknownObject)?;
        if artifact.located_in != mentor_room && artifact.held_by != Some(mentor)
            && artifact.held_by != Some(learner) { return Err(Error::NotPresent); }
        // Only an EVENT: both cores may receive the encounter via their SKINs.
        // No skill is created or transferred by this function.
        self.record(mentor, EventKind::ShareExperience { learner, object });
        Ok(())
    }

    /// Safe, *specified* workshop discrimination task, not a moral rule or
    /// learned CORE behavior. The environment supplies consequences only.
    pub fn workshop_trial(&mut self, session: SessionId, cue: learning::Cue,
                          choice: learning::Choice)
                          -> Result<learning::PracticeOutcome, Error> {
        let actor = self.actor(session)?;
        let room = self.agents.get(&actor).ok_or(Error::UnknownAgent)?.location
            .ok_or(Error::NotPresent)?;
        if self.rooms.get(&room).ok_or(Error::UnknownRoom)?.kind != RoomKind::Workshop {
            return Err(Error::NotAuthorized);
        }
        // The puzzle's answer exists IN THE WORLD, not in the learner's CORE.
        let expected = if cue.left > cue.right {
            learning::Choice::Approach
        } else {
            learning::Choice::Wait
        };
        let succeeded = choice == expected;
        self.record(actor, EventKind::WorkshopTrial { cue, choice, succeeded });
        Ok(learning::PracticeOutcome::new(cue, choice, succeeded))
    }

    /// A demonstrated choice becomes an external sensory encounter, NOT a
    /// direct skill write into another CORE. Consent and co-presence required.
    pub fn demonstrate(&mut self, session: SessionId, learner: AgentId,
                       cue: learning::Cue, action: learning::Choice)
                       -> Result<learning::Lesson, Error> {
        let mentor = self.actor(session)?;
        if !self.guide_pairs.contains(&(mentor, learner)) { return Err(Error::ConsentNeeded); }
        let a = self.agents.get(&mentor).ok_or(Error::UnknownAgent)?.location;
        let b = self.agents.get(&learner).ok_or(Error::UnknownAgent)?.location;
        if a.is_none() || a != b { return Err(Error::NotPresent); }
        self.record(mentor, EventKind::Demonstrate { learner, cue, action });
        Ok(learning::Lesson::new(cue, action, mentor))
    }

    pub fn events(&self) -> &[Event] { &self.events }
    pub fn snapshot_for_optional_hugin(&self) -> PublicWorldSnapshot {
        PublicWorldSnapshot { room_count: self.rooms.len(), agent_count: self.agents.len(),
                              event_count: self.events.len() }
    }

    pub fn label_for_lab(&self, session: SessionId) -> Result<&str, Error> {
        let actor = self.actor(session)?;
        Ok(&self.agents.get(&actor).ok_or(Error::UnknownAgent)?.label)
    }
}

/// Simulated RFP *adapter boundary*: receive only already VERIFIED SKIN
/// sessions. The actual binary RFP3/RFP4 formats have no permission fields;
/// packet delivery or a node_id is not an authentication method.
#[derive(Debug, Clone)]
pub enum ExteriorRequest {
    Enter { room: RoomId },
    Take { object: ObjectId },
    Place { object: ObjectId },
    OfferGuidance { learner: AgentId },
    AcceptGuidance { mentor: AgentId },
    ShareExperience { learner: AgentId, object: ObjectId },
}
pub fn receive_from_verified_skin(world: &mut World, session: SessionId,
                                  claimed_node_id: AgentId, request: ExteriorRequest) -> Result<(), Error> {
    // Defense in depth; the issuer of SessionId must already have authenticated
    // the SKIN. A claimed RFP id can NEVER increase privileges by itself.
    if world.actor(session)? != claimed_node_id { return Err(Error::NotAuthorized); }
    match request {
        ExteriorRequest::Enter { room } => world.enter(session, room),
        ExteriorRequest::Take { object } => world.take_object(session, object),
        ExteriorRequest::Place { object } => world.place_object(session, object),
        ExteriorRequest::OfferGuidance { learner } => world.offer_guidance(session, learner),
        ExteriorRequest::AcceptGuidance { mentor } => world.accept_guidance(session, mentor),
        ExteriorRequest::ShareExperience { learner, object } => world.share_experience(session, learner, object),
    }
}
