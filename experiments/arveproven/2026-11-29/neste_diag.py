# Diagnose: hvorfor er latest_action dårligere enn agree_p med samme treffrate? Lås-inn per fase.
import random, statistics
from collections import deque, Counter
STEPS, REVERSAL, SEEDS = 120, 60, 240
def run(seed, mode, delay=3, p=.747):
    r_explore = random.Random((seed+1)*23); r_tie = random.Random((seed+1)*47)
    r_dropout = random.Random((seed+1)*59); r_cred = random.Random((seed+1)*97)
    values=[0.,0.]; pending=deque(); ch=[]; snap={}
    for t in range(STEPS):
        if r_explore.random() < .2: a = r_explore.randrange(2)
        elif values[0]==values[1]: a = r_tie.randrange(2)
        else: a = int(values[1] > values[0])
        ch.append(a); useful=int(t>=REVERSAL); rew=int(a==useful)
        obs = None if r_dropout.random() < .15 else rew
        pending.append((t+delay,a,obs))
        while pending and pending[0][0] <= t:
            _,o,out = pending.popleft()
            if out is None: continue
            c = o if mode=="matched" else (a if mode=="latest_action" else (o if r_cred.random()<p else 1-o))
            values[c] += .25*(out-values[c])
        if t in (19,59,79,119): snap[t]=tuple(round(v,2) for v in values)
    g = lambda lo,hi: round(sum(ch[lo:hi])/(hi-lo))  # flertallsvalg i vinduet
    return g(40,60), g(100,120), snap
for mode in ("matched","latest_action","agree_p"):
    rs=[run(s,mode) for s in range(SEEDS)]
    c=Counter((a,b) for a,b,_ in rs)
    print(mode, "flertall (slutt før skifte, slutt etter):", dict(sorted(c.items())))
    s59=[r[2][59] for r in rs]; s119=[r[2][119] for r in rs]
    print("  verdier t59 snitt", [round(statistics.mean(v[i] for v in s59),2) for i in (0,1)],
          " t119 snitt", [round(statistics.mean(v[i] for v in s119),2) for i in (0,1)])
