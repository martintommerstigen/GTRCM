from pathlib import Path
import sys
src=Path(sys.argv[1]); dst=Path(sys.argv[2]); s=src.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rep("    t=path.with_suffix('.next')",'''    # The native route uses the same 709 sequence, separate operative local
    # support. Preserve it when returning to the old desktop route.
    if path.exists():
        existing=json.loads(path.read_text())
        if 'native_meta' in existing:
            extra=existing['native_meta']
            if not isinstance(extra,dict) or len(extra)>136:
                raise ValueError('invalid native support')
            v['native_meta']=extra
            v['native_cursor']=existing.get('native_cursor')
    t=path.with_suffix('.next')''')
rep("def main():\n    proof=req({'op':'proof'})",'''def main():
    # One local writer for the same worker's handoff, regardless of route.
    import fcntl
    writer_lock=os.open(FIELD.parent/'omen-native-writer.lock',os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW,0o600)
    fcntl.flock(writer_lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    proof=req({'op':'proof'})''')
dst.write_text(s)

