"""Baton per-recipient traffic floor and non-interfering Waker decision gate.

No background polling, browser navigation or message writes. A lane may claim
only the recipient. In-flight attempts never expire into an automatic retry.
All actual transport adapters must re-check live DOM, URL, PID and generation
at the effect boundary. This module alone is not a secure identity provider.
"""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit
import sqlite3, os, re, time, hashlib

CHAT = re.compile(r'^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$')
EVENT = re.compile(r'^[A-Z0-9][A-Z0-9-]{10,127}$')
LANES = frozenset({'heart','teacher','nursery','preschool','brain'})
DECISIONS = frozenset({'available','busy','draft_present','loading','wrong_chat','wrong_project','wrong_window','multiple_composers','disabled','unknown','exhausted'})

@dataclass(frozen=True)
class Recipient:
    chat: str
    scope: str
    lane: str
    label: str

    def __post_init__(self):
        if not CHAT.fullmatch(self.chat): raise ValueError('invalid conversation ID')
        if not (isinstance(self.scope,str) and self.scope.startswith('g-p-') and '/' not in self.scope):
            raise ValueError('invalid project ID')
        if self.lane not in LANES or not isinstance(self.label,str) or not self.label.strip():
            raise ValueError('invalid lane or label')

    @property
    def url(self):return f'https://chatgpt.com/g/{self.scope}/c/{self.chat}'


def exact(url:str, target:Recipient):
    try:
        x=urlsplit(url)
        return (x.scheme=='https' and x.netloc=='chatgpt.com' and x.path==f'/g/{target.scope}/c/{target.chat}'
                and not x.query and not x.fragment and x.username is None and x.password is None)
    except (TypeError,ValueError):return False


def inspect_idle(target:Recipient, snapshot:dict, tab_url:str, owner_ok:bool=True):
    """Pure fail-closed predicate based on ACTUAL UI snapshot, not a stale queue.

    Snapshot fields required: url,title,source_bound,schema_ok,busy,draft,
    composer_count,load_error,limit_signals,messages,visible_chat_composers.
    Ignore adjacent document editable fields. Client must calculate these from DOM.
    """
    if not owner_ok:return 'wrong_window'
    if not exact(tab_url,target):return 'wrong_window'
    if not isinstance(snapshot,dict) or snapshot.get('url')!=target.url:return 'wrong_chat'
    if snapshot.get('title')!=target.label or not snapshot.get('source_bound'):return 'wrong_chat'
    if any('maximum length for this conversation' in str(x).lower() for x in (snapshot.get('limit_signals') or [])):return 'exhausted'
    if not snapshot.get('schema_ok') or snapshot.get('load_error') or snapshot.get('limit_signals'):return 'loading'
    if snapshot.get('busy'):return 'busy'
    if not isinstance(snapshot.get('messages'),list) or not snapshot['messages']:return 'loading'
    if snapshot['messages'][-1].get('role')!='assistant':return 'busy'
    if snapshot.get('draft','').strip():return 'draft_present'
    # The web page may contain a separate editor for a Writing Block. Only
    # ChatGPT's visible *chat* composers count, and exactly one must exist.
    if snapshot.get('visible_chat_composers')!=1:
        return 'multiple_composers'
    return 'available'


class Floor:
    def __init__(self,path):
        self.path=Path(path)
        if self.path.is_symlink() or self.path.parent.is_symlink():raise ValueError('symlink DB denied')
        self.path.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
        if self.path.exists() and self.path.stat().st_mode & 0o077:raise ValueError('DB must be private')
        with self._db() as c:
            c.executescript('''
            CREATE TABLE IF NOT EXISTS recipients(
               chat TEXT PRIMARY KEY,scope TEXT NOT NULL,lane TEXT NOT NULL,label TEXT NOT NULL,
               enabled INTEGER NOT NULL DEFAULT 0 CHECK(enabled IN(0,1)));
            CREATE TABLE IF NOT EXISTS claims(
               chat TEXT PRIMARY KEY REFERENCES recipients(chat),
               message_id TEXT UNIQUE NOT NULL, lane TEXT NOT NULL,
               generation INTEGER NOT NULL, state TEXT NOT NULL,
               created_ns INTEGER NOT NULL, updated_ns INTEGER NOT NULL,
               detail TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS clock(chat TEXT PRIMARY KEY, generation INTEGER NOT NULL);
            CREATE TABLE IF NOT EXISTS events(
               seq INTEGER PRIMARY KEY AUTOINCREMENT,message_id TEXT NOT NULL,
               chat TEXT NOT NULL,state TEXT NOT NULL,at_ns INTEGER NOT NULL,evidence TEXT NOT NULL);
            ''')
        os.chmod(self.path,0o600)

    def _db(self):
        from contextlib import contextmanager
        @contextmanager
        def open_db():
            c=sqlite3.connect(self.path,timeout=10,isolation_level=None)
            c.row_factory=sqlite3.Row
            try:
                c.execute('PRAGMA foreign_keys=ON');c.execute('PRAGMA busy_timeout=10000')
                yield c
            finally:c.close()
        return open_db()

    def register(self,r:Recipient,enabled=False):
        """Trusted local config only. A chat label never authenticates a running instance."""
        with self._db() as c:
            c.execute('BEGIN IMMEDIATE')
            if c.execute('SELECT 1 FROM recipients WHERE chat=?',(r.chat,)).fetchone():
                c.rollback();raise ValueError('endpoint already registered; no silent reassignment')
            c.execute('INSERT INTO recipients VALUES (?,?,?,?,?)',(r.chat,r.scope,r.lane,r.label,int(enabled)))
            c.commit()

    def enable(self,chat,enabled=True):
        """Trusted local operator only, no MCP tool exposed for this method."""
        with self._db() as c:
            c.execute('BEGIN IMMEDIATE')
            if c.execute('UPDATE recipients SET enabled=? WHERE chat=?',(int(enabled),chat)).rowcount!=1:
                c.rollback();raise ValueError('unknown endpoint')
            c.commit()

    def _allowed(self,sender_lane,target_lane,kind):
        return ((sender_lane,target_lane,kind) in {
          ('heart','heart','relay'),
          ('heart','teacher','wake'),
          ('teacher','nursery','teaching'),
          ('teacher','preschool','teaching'),
          ('teacher','teacher','coordination'),
          ('brain','brain','research'),
          ('brain','teacher','education_request'),
        })

    def claim(self,message_id,sender:Recipient,target:Recipient,kind,snapshot,tab_url,owner_ok=True):
        """Claims only an already-open verified recipient; never changes a tab.

        All true senders must use this shared DB. No separate new writer may
        assume it coordinates with legacy writers unless those adopt it too.
        """
        if not isinstance(message_id,str) or not EVENT.fullmatch(message_id):raise ValueError('bad event ID')
        if not self._allowed(sender.lane,target.lane,kind):raise ValueError('route forbidden')
        decision=inspect_idle(target,snapshot,tab_url,owner_ok)
        if decision!='available':return {'status':'blocked','reason':decision,'message_id':message_id}
        with self._db() as c:
            c.execute('BEGIN IMMEDIATE')
            tr=c.execute('SELECT * FROM recipients WHERE chat=?',(target.chat,)).fetchone()
            sr=c.execute('SELECT * FROM recipients WHERE chat=?',(sender.chat,)).fetchone()
            if not sr or not tr or not tr['enabled'] or not sr['enabled']:
                c.rollback();raise ValueError('endpoint absent or disabled')
            if (tr['scope'],tr['lane'],tr['label'])!=(target.scope,target.lane,target.label):
                c.rollback();raise ValueError('recipient altered')
            if (sr['scope'],sr['lane'],sr['label'])!=(sender.scope,sender.lane,sender.label):
                c.rollback();raise ValueError('sender altered')
            if c.execute('SELECT 1 FROM events WHERE message_id=? LIMIT 1',(message_id,)).fetchone():
                c.rollback();raise ValueError('event ID already used; no retry')
            if c.execute('SELECT 1 FROM claims WHERE chat=?',(target.chat,)).fetchone():
                c.rollback();return {'status':'blocked','reason':'recipient_reserved','message_id':message_id}
            g=c.execute('SELECT generation FROM clock WHERE chat=?',(target.chat,)).fetchone()
            generation=(g['generation'] if g else 0)+1
            c.execute('INSERT INTO clock VALUES (?,?) ON CONFLICT(chat) DO UPDATE SET generation=excluded.generation',(target.chat,generation))
            now=time.time_ns()
            c.execute('INSERT INTO claims VALUES (?,?,?,?,?,?,?,?)',
                (target.chat,message_id,sender.lane,generation,'claimed',now,now,'validated current visible recipient, no click'))
            c.execute('INSERT INTO events(message_id,chat,state,at_ns,evidence) VALUES (?,?,?,?,?)',
                (message_id,target.chat,'claimed',now,'exact target, idle and one visible empty composer'))
            c.commit()
            return {'status':'claimed','message_id':message_id,'generation':generation,'target':target.chat}

    def advance(self,message_id,generation,target:Recipient,new_state,evidence,snapshot=None,tab_url=None,owner_ok=True):
        allowed={'claimed':{'cancelled','attempted'},'attempted':{'visible','uncertain'},'visible':{'answered','closed'},
                 'answered':{'closed'},'uncertain':set()}
        if not isinstance(evidence,str) or not 8<=len(evidence)<=1000:raise ValueError('evidence required')
        with self._db() as c:
            c.execute('BEGIN IMMEDIATE')
            claim=c.execute('SELECT * FROM claims WHERE chat=? AND message_id=?',(target.chat,message_id)).fetchone()
            if not claim or claim['generation']!=generation:
                c.rollback();raise ValueError('stale writer or wrong chat')
            if new_state not in allowed.get(claim['state'],set()):
                c.rollback();raise ValueError('invalid transition or unsafe replay')
            if new_state=='attempted':
                if snapshot is None or inspect_idle(target,snapshot,tab_url,owner_ok)!='available':
                    c.rollback();raise ValueError('recipient changed or busy; no click permitted')
            now=time.time_ns()
            c.execute('UPDATE claims SET state=?,updated_ns=?,detail=? WHERE chat=?',
                      (new_state,now,evidence,target.chat))
            c.execute('INSERT INTO events(message_id,chat,state,at_ns,evidence) VALUES(?,?,?,?,?)',
                      (message_id,target.chat,new_state,now,evidence))
            if new_state in {'cancelled','closed'}:
                c.execute('DELETE FROM claims WHERE chat=?',(target.chat,))
            c.commit()
            return {'status':new_state,'message_id':message_id,'generation':generation}

    def snapshot(self):
        with self._db() as c:
            return {'claims':[dict(x) for x in c.execute('SELECT * FROM claims ORDER BY chat')],
                    'events':[dict(x) for x in c.execute('SELECT * FROM events ORDER BY seq')]}
