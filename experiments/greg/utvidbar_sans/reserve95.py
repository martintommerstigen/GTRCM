from pathlib import Path
import os,sys,datetime
p=Path.home()/'Dokumenter/Greg-forskning/SKRIVER.md'
s=p.read_text();a,b=s.split('## Nå\n',1);c,d=b.split('## Historikk',1)
now=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
owner='A (ChatGPT GTRCM gjennomgang)'
if sys.argv[1]=='take':
    if not c.strip().startswith('(ingen)'):raise SystemExit('Skriver opptatt: '+c.strip())
    line=f'{owner} — {now} — G95 helhetskobling; tilbakeføring A-20261227-utvidbar-sans/rollback-G95.sh'
    d+=f'\n- {now} A tok reservasjon for G95.\n'
elif sys.argv[1]=='release':
    if not c.strip().startswith(owner) or 'G95' not in c:raise SystemExit('Not our reservation')
    line='(ingen) — G95 '+sys.argv[2]
    d+=f'\n- {now} A: G95 {sys.argv[2]}. Rollback eies av A; ny reservasjon før bruk.\n'
else:raise SystemExit('bad action')
q=p.with_suffix('.g94.tmp');q.write_text(a+'## Nå\n\n'+line+'\n\n## Historikk'+d);os.replace(q,p)
