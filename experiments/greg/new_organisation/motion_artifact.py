"""Preserve actual learned statistics as a new, immutable research generation."""
import hashlib
import json
import os
from pathlib import Path
from tempfile import mkstemp
from shadow6 import canonical


def save_new(path, artifact):
    path=Path(path)
    blob=canonical(dict(artifact=artifact,sha256=hashlib.sha256(canonical(artifact)).hexdigest()))
    fd,tmp=mkstemp(dir=path.parent,prefix='.motion-')
    try:
        with os.fdopen(fd,'wb') as f:
            f.write(blob);f.flush();os.fsync(f.fileno())
        # Atomic create-only hard link. Existing historical models are never replaced.
        os.link(tmp,path)
        d=os.open(path.parent,os.O_RDONLY)
        try:os.fsync(d)
        finally:os.close(d)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)


def load(path):
    b=json.loads(Path(path).read_bytes())
    if hashlib.sha256(canonical(b['artifact'])).hexdigest()!=b['sha256']:
        raise ValueError('artifact checksum')
    a=b['artifact']
    if a.get('schema')!=1 or 'sufficient' not in a or 'train_end_at' not in a:
        raise ValueError('incomplete motion artifact')
    return a


def research_path(local,path):
    p=Path(path).resolve()
    if p.parent!=local or not p.name.endswith('.local.json'):
        raise ValueError('must use a .local.json research file')
    return p
