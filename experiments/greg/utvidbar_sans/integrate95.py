from pathlib import Path
s=Path('G94-original.py').read_text()
assert s.count('from g94_organ import Joint')==1
s=s.replace('from g94_organ import Joint','from g95_organ import Joint')
# First post-migration save sooner, then existing 600s schedule.
a='start = time.monotonic(); minutt = start + 60; lagring = start + 600'
b="start = time.monotonic(); minutt = start + 60; lagring = start + (30 if joint is not None and (restored.get('g94') or {}).get('schema')==1 else 600)"
assert s.count(a)==1
s=s.replace(a,b)
Path('greg_oeyeblikk_g95.py').write_text(s)
Path('greg_oeyeblikk_g95-off.py').write_text(s.replace('G94_ENABLED=True','G94_ENABLED=False',1))
