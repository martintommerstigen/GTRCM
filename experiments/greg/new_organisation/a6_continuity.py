"""Actual snapshot, new state and a process-independent serialized continuation."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from shadow6 import snapshot, initialize, Observer, canonical

rows=snapshot()
a,b=initialize(rows),initialize(rows)
a.resume(rows)
cut=5100+(len(rows)-5100)//2
b.resume(rows[:cut])
with TemporaryDirectory(prefix='a6-continuity-') as td:
    path=Path(td)/'checkpoint'
    b.save(path)
    b=Observer.load(path)
    n=b.resume(rows)
    assert canonical(a.state())==canonical(b.state())
    before=canonical(b.state())
    assert b.resume(rows)==0 and canonical(b.state())==before
    print(json.dumps(dict(total=len(rows), resumed=n, bytes=path.stat().st_size,
                          identical=True, replay_noop=True)))
