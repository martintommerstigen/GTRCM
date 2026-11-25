"""Existing project-lane fixture resource model, revised after Søm's counterexample.

No browser access, no transport API, no authorization to send. Observations are
numbered at DISPATCH. Park lease is global to the profile and binds owner,
slot, recipient, activation generation and observation ticket. All methods
that inspect/mutate state use one lock. This is a *local linearizable model*;
only the Qt integration's final callback can actually dispose the page.
"""
from dataclasses import dataclass
import re,threading,fcntl,os
from pathlib import Path
PROJECT=re.compile(r"g-p-[a-z0-9-]{20,120}$")
CHAT=re.compile(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$")
def valid_target(project,chat,url):
    if not isinstance(project,str) or not PROJECT.fullmatch(project):return False
    if not isinstance(chat,str) or not CHAT.fullmatch(chat):return False
    return url==f"https://chatgpt.com/g/{project}/c/{chat}"

@dataclass(frozen=True)
class Ticket:
    profile: str
    slot: str
    chat: str
    generation: int
    sequence: int

@dataclass(frozen=True)
class ParkLease:
    owner: str
    ticket: Ticket
    lease_id: int

@dataclass
class Slot:
    id:str
    kind:str
    project:str|None=None
    chat:str|None=None
    url:str|None=None
    state:str='parked'
    generation:int=0
    sequence:int=0
    applied_sequence:int=0
    reserved:bool=False
    composer_empty:bool=False
    model_busy:bool=True
    identity_verified:bool=False
    verified_generation:int=-1
    authorisation:str='NONE'
    target_id:str|None=None

class ProfileOwner:
    """Advisory cross-process exclusive profile ownership (fixture only)."""
    def __init__(self,lock_path):self.path=Path(lock_path);self.fd=None
    def __enter__(self):
        if self.path.is_symlink():raise ValueError('symlink profile lock')
        fd=os.open(self.path,os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW,0o600)
        try:fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BaseException:os.close(fd);raise
        self.fd=fd;return self
    def __exit__(self,*_):
        if self.fd is not None:
            fcntl.flock(self.fd,fcntl.LOCK_UN);os.close(self.fd);self.fd=None

class ProjectLanes:
    def __init__(self,projects,free=2,profile='disposable-project-fixture'):
        if free!=2:raise ValueError('exactly two free slots')
        if len(set(projects))!=len(projects) or any(not isinstance(x,str) or not PROJECT.fullmatch(x) for x in projects):
            raise ValueError('invalid or duplicate project')
        self.profile=profile
        self.slots={f'project-{n}':Slot(f'project-{n}','project',project=p) for n,p in enumerate(projects)}
        self.slots.update({f'free-{n}':Slot(f'free-{n}','free') for n in range(free)})
        self.lock=threading.RLock()
        self.profile_lease=None
        self.lease_sequence=0
    def _invalidate_lease(self):
        self.profile_lease=None
    def activate(self,slot,project,chat,url,*,allow_free=False):
        with self.lock:
            s=self.slots[slot]
            if self.profile_lease:raise ValueError('profile_lease_active')
            if s.kind=='project' and s.project!=project:raise ValueError('wrong project slot')
            if s.kind=='free' and not allow_free:raise ValueError('free slot requires explicit choice')
            if s.state!='parked':raise ValueError('park first, never silently replace')
            if not valid_target(project,chat,url):raise ValueError('exact chat/project/url mismatch')
            if any(x.state!='parked' and x.chat==chat for x in self.slots.values()):
                raise ValueError('duplicate active chat')
            if s.kind=='free':s.project=project
            s.chat=chat;s.url=url;s.state='loading';s.generation+=1
            s.sequence=0;s.applied_sequence=0;s.identity_verified=False;s.verified_generation=-1
            s.composer_empty=False;s.model_busy=True;s.reserved=False;s.authorisation='NONE';s.target_id=None
            return s.generation
    def _assert_selected_target(self,s,targets,target_id):
        """Invalidate any old park lease if source-bound selection no longer matches."""
        try:
            if s.target_id is not None and target_id!=s.target_id:
                raise ValueError('target_changed')
            return select_recipient_target(targets,project=s.project,chat=s.chat,target_id=target_id)
        except ValueError:
            self._invalidate_lease()
            s.identity_verified=False
            s.state='blocked'
            raise
    def begin_target_observation(self,slot,targets,*,target_id):
        """Bind exact external target at DISPATCH, then issue monotonic ticket.

        Requires caller's source-bound list; does NOT confer send authority.
        """
        with self.lock:
            s=self.slots[slot]
            if s.state=='parked':raise ValueError('parked slot')
            self._assert_selected_target(s,targets,target_id)
            t=self.begin_observation(slot)
            s.target_id=target_id
            return t
    def inspect_target(self,ticket,targets,*,target_id,composer_count,
                       composer_empty,model_busy,reserved,source_title_ok):
        """Fail closed at readback; revalidation is mandatory before park."""
        with self.lock:
            s=self.slots[ticket.slot]
            if ticket.profile!=self.profile or ticket.generation!=s.generation or ticket.sequence!=s.sequence or s.target_id!=target_id:
                raise ValueError('target_observation_stale')
            self._assert_selected_target(s,targets,target_id)
            return self.inspect(ticket.slot,s.url,s.project,s.chat,composer_count=composer_count,
                 composer_empty=composer_empty,model_busy=model_busy,reserved=reserved,
                 source_title_ok=source_title_ok,ticket=ticket)
    def reserve_target_park(self,ticket,targets,*,target_id,owner,external_reservation=False):
        with self.lock:
            s=self.slots[ticket.slot]
            self._assert_selected_target(s,targets,target_id)
            return self.reserve_park(ticket.slot,owner=owner,ticket=ticket,external_reservation=external_reservation)
    def commit_target_park(self,ticket,lease,targets,*,target_id,external_reservation=False):
        """Target recheck and local CAS in same lock acquisition, no yielding.

        This cannot prove a browser's remote DOM is stable after the check.
        """
        with self.lock:
            s=self.slots[ticket.slot]
            self._assert_selected_target(s,targets,target_id)
            return self.commit_park(ticket.slot,lease,external_reservation=external_reservation,observed_ticket=ticket)
    def begin_observation(self,slot):
        """A new probe starts NOW, not when its asynchronous callback arrives."""
        with self.lock:
            s=self.slots[slot]
            if s.state=='parked':raise ValueError('parked slot')
            s.sequence+=1
            self._invalidate_lease()
            # Once a more recent probe is dispatched, an earlier idle result
            # is no longer sufficient for any park operation.
            s.identity_verified=False
            s.state='loading'
            return Ticket(self.profile,slot,s.chat,s.generation,s.sequence)
    def inspect(self,slot,observed_url,observed_project,observed_chat,*,composer_count,
                composer_empty,model_busy,reserved,source_title_ok,ticket=None,generation=None):
        with self.lock:
            if ticket is None:raise ValueError('observation ticket required')
            s=self.slots[slot]
            if (ticket.profile!=self.profile or ticket.slot!=slot or ticket.chat!=s.chat or
                    ticket.generation!=s.generation or ticket.sequence!=s.sequence or
                    s.state=='parked' or s.applied_sequence>=ticket.sequence):
                raise ValueError('stale or duplicate observation')
            self._invalidate_lease()
            s.applied_sequence=ticket.sequence
            s.reserved=reserved is not False;s.composer_empty=composer_empty is True
            s.model_busy=model_busy is not False
            valid=(valid_target(s.project,s.chat,s.url) and observed_url==s.url and
                   observed_project==s.project and observed_chat==s.chat and
                   type(composer_count) is int and composer_count==1 and source_title_ok is True)
            s.identity_verified=bool(valid)
            s.verified_generation=s.generation if valid else -1
            s.state='verified' if valid else 'blocked'
            return s.state
    def reserve_park(self,slot,*,owner,ticket,external_reservation=False):
        with self.lock:
            s=self.slots[slot]
            if not isinstance(owner,str) or not owner:raise ValueError('missing owner')
            if self.profile_lease:raise ValueError('profile_lease_active')
            if ticket.profile!=self.profile or ticket.slot!=slot or ticket.chat!=s.chat or ticket.generation!=s.generation:
                raise ValueError('identity_or_generation_changed')
            if ticket.sequence!=s.sequence or ticket.sequence!=s.applied_sequence:raise ValueError('observation_not_latest')
            if s.reserved or external_reservation is not False:raise ValueError('recipient_reserved')
            if s.state!='verified' or not s.identity_verified:raise ValueError('identity_unverified')
            if not s.composer_empty or s.model_busy:raise ValueError('composer_or_model_busy')
            self.lease_sequence+=1
            lease=ParkLease(owner,ticket,self.lease_sequence)
            self.profile_lease=lease
            return lease
    def commit_park(self,slot,lease,*,external_reservation=False,observed_ticket=None):
        """Single synchronous CAS. Qt must dispose the page in SAME callback,
        without yielding after commit. An unobserved live DOM change remains
        a known limitation; this is not a guarantee about ChatGPT state."""
        with self.lock:
            s=self.slots[slot]
            if not self.profile_lease or self.profile_lease!=lease:raise ValueError('lost_lease')
            if observed_ticket is not None and observed_ticket!=lease.ticket:raise ValueError('different_observation')
            t=lease.ticket
            if t.profile!=self.profile or t.slot!=slot or t.chat!=s.chat or t.generation!=s.generation or t.sequence!=s.sequence or s.applied_sequence!=t.sequence:
                self._invalidate_lease()
                raise ValueError('stale_observation_at_commit')
            if external_reservation is not False or s.reserved:
                self._invalidate_lease();raise ValueError('recipient_reserved_at_commit')
            if s.state!='verified' or not s.identity_verified or not s.composer_empty or s.model_busy:
                self._invalidate_lease();raise ValueError('not_idle_at_commit')
            s.state='parked';s.chat=None;s.url=None;s.identity_verified=False
            s.verified_generation=-1;s.composer_empty=False;s.model_busy=True
            if s.kind=='free':s.project=None
            s.target_id=None
            s.authorisation='NONE'
            self._invalidate_lease()
            return 'parked'
    def cancel_park(self,lease):
        with self.lock:
            if self.profile_lease==lease:self._invalidate_lease()
    def park(self,slot,*,reservation_check,observed_generation):
        """Legacy *direct* park explicitly denied: caller must issue+inspect ticket."""
        raise ValueError('use reserve_park+commit_park; stale DOM unsafe')
    def status(self):
        with self.lock:
            return {'slots':[{k:getattr(s,k) for k in ('id','kind','project','chat','state','generation','sequence','authorisation')}
                             for s in self.slots.values()],
                    'send_capability':False,'profile_owner':'EXTERNAL_OWNER_MUST_HOLD_FLOCK',
                    'profile_lease':None if self.profile_lease is None else self.profile_lease.owner}

def select_recipient_target(targets, *, project, chat, target_id):
    """Pure fail-closed selection; no navigation, dispatch or authority."""
    if not isinstance(project,str) or not re.fullmatch(r'g-p-[0-9a-f]{32}(?:-[a-z0-9-]{1,120})?',project):
        raise ValueError('invalid project')
    if not isinstance(chat,str) or not re.fullmatch(r'[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}',chat):
        raise ValueError('invalid chat')
    if not isinstance(target_id,str) or not target_id or not isinstance(targets,list):
        raise ValueError('missing target binding')
    if any(not isinstance(t,dict) for t in targets):
        raise ValueError('malformed target list')
    url=f'https://chatgpt.com/g/{project}/c/{chat}'
    hits=[t for t in targets if t.get('type')=='page' and t.get('url')==url]
    if len(hits)!=1 or hits[0].get('id')!=target_id or sum(t.get('id')==target_id for t in targets)!=1:
        raise ValueError('ambiguous or changed target')
    return target_id
