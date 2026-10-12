"""Headless RustWorld Commons RC1: local-only, authenticated, persistent policy gateway.

No network listener. No actual RFP3/RFP4 transport. Authenticated messages are a
*new application envelope*, not an extension silently asserted for old RFP packets.
Bootstrapping and key exchange happen in a trusted host process. All actors are
represented by *identities bound to sessions*, not client-supplied node IDs.

Dangers of use outside a local laboratory are listed in SECURITY.md.
"""
from __future__ import annotations
from collections import defaultdict
from copy import deepcopy
from dataclasses import asdict
import hashlib
import hmac
import json
import os
from pathlib import Path
import secrets
import sqlite3
import stat
import time

from care_contract import World, Room, Artifact, Denied

VERSION = 1
MAX_PACKET = 4096
MAX_LABEL_BYTES = 128
SESSION_SECONDS = 3600
SESSION_ACTIONS = 1024

# The outside world is not allowed to create people, guardians, rooms or
# ownership through the request surface. Those setup functions are host-only.
ACTIONS = {
    'enter': 1, 'invite': 2, 'revoke': 2, 'room_view': 1,
    'take': 1, 'place': 1, 'lend': 2,
    'offer_membership': 4, 'accept_membership': 1,
    'guardian_accept_placement': 2, 'approve_exit': 2,
    'withdraw_membership': 1, 'authorize_independence': 2,
    'revoke_independence': 2, 'offer_mentoring': 1,
    'endorse_mentoring': 2, 'accept_mentoring': 1,
    'demonstrate': 2, 'offer_care_transfer': 2,
    'accept_care_transfer': 2,
}


def _json(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False)


def _unique_pairs(pairs):
    d = {}
    for key, value in pairs:
        if key in d:
            raise ValueError('duplicate JSON key')
        d[key] = value
    return d


def _reject_constant(x):
    raise ValueError('nonfinite JSON constant')


def _load_json(raw):
    return json.loads(raw, object_pairs_hook=_unique_pairs, parse_constant=_reject_constant)


def _pair_list(v):
    return [list(x) for x in sorted(v)]


def serialize_world(w: World) -> dict:
    """Explicit data representation. No pickle, executable data or session keys."""
    return {
        'rooms': {n: {'kind': r.kind, 'privacy': r.privacy, 'supervised': r.supervised,
            'steward': r.steward, 'visitors': sorted(r.visitors), 'members': r.members,
            'occupants': sorted(r.occupants), 'items': sorted(r.items)}
            for n, r in sorted(w.rooms.items())},
        'people': sorted(w.people), 'location': dict(sorted(w.location.items())),
        'guardian': dict(sorted(w.guardian.items())),
        'independent': _pair_list(w.independent),
        'objects': {n: asdict(x) for n, x in sorted(w.objects.items())},
        'borrow_grants': _pair_list(w.borrow_grants),
        'offers': [[x[0], x[1], list(v)] for x,v in sorted(w.offers.items())],
        'approved_exit': _pair_list(w.approved_exit),
        'mentor_offers': _pair_list(w.mentor_offers),
        'mentor_endorsed': _pair_list(w.mentor_endorsed),
        'mentor_pairs': _pair_list(w.mentor_pairs),
        'care_transfer_offers': [list(x) for x in sorted(w.care_transfer_offers)],
        'events': [list(x) for x in w.events],
    }


def restore_world(s: dict) -> World:
    w = World()
    w.people = {a: True for a in s['people']}
    w.rooms = {}
    for name, r in s['rooms'].items():
        w.rooms[name] = Room(r['kind'], r['privacy'], r['supervised'], r['steward'],
             set(r['visitors']), dict(r['members']), set(r['occupants']), set(r['items']))
    w.location = s['location'].copy()
    w.guardian = s['guardian'].copy()
    w.independent = set(tuple(p) for p in s['independent'])
    w.objects = {name: Artifact(**d) for name, d in s['objects'].items()}
    w.borrow_grants = set(tuple(p) for p in s['borrow_grants'])
    w.offers = {(a, room): tuple(value) for a, room, value in s['offers']}
    w.approved_exit = set(tuple(p) for p in s['approved_exit'])
    w.mentor_offers = set(tuple(p) for p in s['mentor_offers'])
    w.mentor_endorsed = set(tuple(p) for p in s['mentor_endorsed'])
    w.mentor_pairs = set(tuple(p) for p in s['mentor_pairs'])
    w.care_transfer_offers = set(tuple(x) for x in s['care_transfer_offers'])
    w.events = [tuple(x) for x in s['events']]
    # Sessions are deliberately ephemeral. A restart requires host re-binding.
    return w


class JournalCorrupt(RuntimeError):
    pass


class Journal:
    """HMAC-chained full snapshots in SQLite, transactional and fail-closed.

    The secret is external and must be retained across restarts. This detects
    changed existing rows, but not unauthorized truncation of the final rows
    when there is no external anchor. For a production system the last digest
    must also be anchored externally with backups and recovery protocols.
    """
    def __init__(self, file: str | Path, secret: bytes):
        if not isinstance(secret, bytes) or len(secret) < 32:
            raise ValueError('a separate >=32-byte journal key is required')
        self.secret = secret
        file = Path(file)
        file.parent.mkdir(parents=True, exist_ok=True)
        if file.is_symlink():
            raise PermissionError('database must not be a symbolic link')
        if file.exists():
            if not file.is_file() or (file.stat().st_mode & 0o077):
                raise PermissionError('database must be a private regular file')
        else:
            try:
                fd = os.open(file, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
                os.close(fd)
            except FileExistsError:
                raise PermissionError('database appeared during initialization')
        self.db = sqlite3.connect(str(file))
        self.db.execute('PRAGMA synchronous=FULL')
        self.db.execute('PRAGMA journal_mode=DELETE')  # Avoid loose WAL sidecars in this toy.
        self.db.execute('''CREATE TABLE IF NOT EXISTS revisions (
            n INTEGER PRIMARY KEY, prev TEXT NOT NULL, digest TEXT NOT NULL,
            actor TEXT NOT NULL, reason TEXT NOT NULL, state TEXT NOT NULL)''')
        self.db.commit()
        try:
            self.read_verified()
        except Exception:
            self.db.close()
            raise

    def close(self):
        self.db.close()

    def _signature(self, n, prev, actor, reason, state):
        canonical = _json([n, prev, actor, reason, state])
        return hmac.new(self.secret, canonical.encode(), hashlib.sha256).hexdigest()

    def read_verified(self):
        prev = 'GENESIS'
        expected = 1
        last = None
        for n, prior, digest, actor, reason, state in self.db.execute(
                'SELECT n,prev,digest,actor,reason,state FROM revisions ORDER BY n'):
            if n != expected or prior != prev or not hmac.compare_digest(
                    digest, self._signature(n, prior, actor, reason, state)):
                raise JournalCorrupt(f'invalid revision {n}')
            last = _load_json(state)
            prev, expected = digest, expected + 1
        return last

    def append(self, actor, reason, world):
        state = _json(serialize_world(world))
        last = self.db.execute('SELECT n,digest FROM revisions ORDER BY n DESC LIMIT 1').fetchone()
        n, prev = (last[0]+1, last[1]) if last else (1, 'GENESIS')
        sig = self._signature(n, prev, actor, reason, state)
        with self.db:
            self.db.execute('INSERT INTO revisions VALUES (?,?,?,?,?,?)',
                            (n, prev, sig, actor, reason, state))
        return n

    @property
    def revision(self):
        row = self.db.execute('SELECT MAX(n) FROM revisions').fetchone()
        return row[0] or 0


class TrustedSkin:
    """Simulated authenticated SKIN. It owns a key issued by trusted setup."""
    def __init__(self, sid: str, agent: str, key: bytes):
        self._sid, self._agent, self._key = sid, agent, key
        self._seq = 0

    def signed_packet(self, action: str, *args):
        self._seq += 1
        body = {'version': VERSION, 'session': self._sid, 'agent': self._agent,
                'sequence': self._seq, 'action': action, 'args': list(args)}
        mac = hmac.new(self._key, _json(body).encode(), hashlib.sha256).hexdigest()
        return _json({'body': body, 'mac': mac}).encode('utf-8')


class Gateway:
    """Local-only policy dispatcher. No socket. No capability to mutate CORE."""
    def __init__(self, journal: Journal):
        self.journal = journal
        state = journal.read_verified()
        self.world = restore_world(state) if state is not None else World()
        self._sessions = {}   # session id -> (agent, key, World session, last seq)

    def setup(self, method, *args, **kwargs):
        """Trusted bootstrap. NEVER expose this method on a network route."""
        allowed = {'bootstrap_agent', 'add_room', 'add_object', 'protect'}
        if method not in allowed: raise ValueError('unsupported bootstrap')
        old = deepcopy(self.world)
        try:
            result = getattr(self.world, method)(*args, **kwargs)
            self.journal.append('HOST', f'bootstrap:{method}', self.world)
            return result
        except Exception:
            self.world = old
            raise

    def bind_trusted_skin(self, agent: str) -> TrustedSkin:
        if agent not in self.world.people:
            raise ValueError('agent not established')
        sid = secrets.token_hex(24)
        key = secrets.token_bytes(32)
        session = self.world.open_trusted_session(agent)
        self._sessions[sid] = [agent, key, session, 0, time.monotonic() + SESSION_SECONDS]
        return TrustedSkin(sid, agent, key)

    def revoke_skin(self, skin: TrustedSkin):
        found = self._sessions.pop(skin._sid, None)
        if found: self.world.sessions.pop(found[2], None)

    def receive(self, packet: bytes):
        if not isinstance(packet, bytes) or len(packet) > MAX_PACKET:
            return {'ok': False, 'error': 'invalid_packet'}
        try:
            decoded = _load_json(packet.decode('utf-8', 'strict'))
            if type(decoded) is not dict or set(decoded) != {'body', 'mac'}:
                raise ValueError('bad envelope')
            body, mac = decoded['body'], decoded['mac']
            if type(body) is not dict or set(body) != {
                'version', 'session', 'agent', 'sequence', 'action', 'args'}:
                raise ValueError('bad body')
            if type(body['session']) is not str or len(body['session']) != 48:
                raise ValueError('bad session')
            found = self._sessions.get(body['session'])
            if found is None:
                return {'ok': False, 'error': 'unknown_session'}
            agent, key, session, last, deadline = found
            if time.monotonic() >= deadline or last >= SESSION_ACTIONS:
                self._sessions.pop(body['session'], None)
                self.world.sessions.pop(session, None)
                return {'ok': False, 'error': 'session_expired'}
            if type(mac) is not str or len(mac) != 64:
                raise ValueError('bad mac')
            expected = hmac.new(key, _json(body).encode(), hashlib.sha256).hexdigest()
            if not hmac.compare_digest(expected, mac):
                return {'ok': False, 'error': 'unauthenticated'}
            # The authenticated peer still cannot impersonate another agent.
            if body['agent'] != agent or body['version'] != VERSION:
                return {'ok': False, 'error': 'denied'}
            seq = body['sequence']
            if type(seq) is not int or seq != last + 1:
                return {'ok': False, 'error': 'replayed_or_out_of_order'}
            # Authenticated seq is consumed even if the command is denied.
            found[3] = seq
            action, args = body['action'], body['args']
            if type(action) is not str or action not in ACTIONS or type(args) is not list:
                return {'ok': False, 'error': 'unsupported_action'}
            if len(args) != ACTIONS[action] or any(
                    type(x) is not str or not x or len(x.encode()) > MAX_LABEL_BYTES for x in args):
                return {'ok': False, 'error': 'invalid_arguments'}
            old = deepcopy(self.world)
            try:
                result = getattr(self.world, action)(session, *args)
                if action not in {'room_view'}:
                    self.journal.append(agent, action, self.world)
                return {'ok': True, 'result': result, 'revision': self.journal.revision}
            except Denied as e:
                self.world = old
                return {'ok': False, 'error': e.reason}
            except Exception:
                self.world = old
                return {'ok': False, 'error': 'operation_failed'}
        except (ValueError, UnicodeError, KeyError, TypeError, OverflowError):
            return {'ok': False, 'error': 'invalid_packet'}

    def public_snapshot(self):
        return self.world.public_observer_snapshot()
