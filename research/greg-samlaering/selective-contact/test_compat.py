"""Old route and operational rollback retain learned transfer (test-only state)."""
import importlib.util,json,sys,tempfile
from pathlib import Path
H=Path(__file__).parent;sys.path.insert(0,str(H/'src'))
from native_transfer import Transfer
def load(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
native=load('native_candidate',H/'src/native_worker.py')
legacy=load('legacy_candidate',H/'src/legacy-contact.py')
rollback=load('native_rollback',H/'src/native_worker.rollback.py')
from greg_whole import Whole
from cell_inquiry import Cell
raw=json.loads(Path(sys.argv[1]).read_text())
# This is a schema fixture, not live experience.
raw['native_transfer']={'create:1':[1.,2.,'0'*16,True]}
def compare(p):
 v=json.loads(p.read_text())
 for k in ('rask','meta','native_meta','native_geometry','native_cursor','native_order','native_transfer','seq'):
  assert v[k]==raw[k],k
with tempfile.TemporaryDirectory() as td:
 p=Path(td)/'state.json';p.write_text(json.dumps(raw))
 w,c=Whole(709,root=None),Cell(709)
 w.meta=legacy.Field();legacy.restore_local(w,c,p);legacy.save_local(w,c,p);compare(p)
 b=rollback.restore(Whole(709,root=None),Cell(709),p);rollback.save(b,p);compare(p)
 print('PASS old route and rollback retain exact new and old fields; no live write',flush=True)
