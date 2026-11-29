# Armenes eget forslag, kjørt på Riss R28 (koden urørt; samme strømmer for utforsking, uavgjort og bortfall)
import json, random, statistics
from collections import deque
STEPS, REVERSAL, SEEDS = 120, 60, 240
def run(seed, mode, delay=3, p=None, dropout=.15, exploration=.20):
    r_explore = random.Random((seed+1)*23); r_tie = random.Random((seed+1)*47)
    r_dropout = random.Random((seed+1)*59); r_cred = random.Random((seed+1)*97)
    values=[0.,0.]; pending=deque(); rewards=[]; hist=[]; hits=0; n=0
    for t in range(STEPS):
        if r_explore.random() < exploration: action = r_explore.randrange(2)
        elif values[0]==values[1]: action = r_tie.randrange(2)
        else: action = int(values[1] > values[0])
        hist.append(action)
        useful = int(t >= REVERSAL); reward = int(action==useful)
        observed = None if r_dropout.random() < dropout else reward
        pending.append((t+delay, action, observed))
        while pending and pending[0][0] <= t:
            _, orig, out = pending.popleft()
            if mode=="none" or out is None: continue
            if mode=="matched": cred = orig
            elif mode=="latest_action": cred = action
            elif mode=="recent10": cred = r_cred.choice(hist[-10:])
            elif mode=="regime":
                start = REVERSAL if t >= REVERSAL else 0
                cred = r_cred.choice(hist[start:])
            elif mode=="agree_p": cred = orig if r_cred.random() < p else 1-orig
            else: raise ValueError(mode)
            n += 1; hits += (cred==orig)
            values[cred] += .25*(out-values[cred])
        rewards.append(reward)
    return dict(total=sum(rewards), pre=sum(rewards[:REVERSAL]), post=sum(rewards[REVERSAL:]), hits=hits, n=n)
def grid(mode, delay, p=None):
    rs=[run(s,mode,delay,p) for s in range(SEEDS)]
    tot=[r["total"] for r in rs]
    return dict(total=round(statistics.mean(tot),2), sd=round(statistics.stdev(tot),2),
                se=round(statistics.stdev(tot)/len(tot)**.5,2),
                pre=round(statistics.mean(r["pre"] for r in rs),2), post=round(statistics.mean(r["post"] for r in rs),2),
                treff=round(sum(r["hits"] for r in rs)/max(1,sum(r["n"] for r in rs)),3))
out={}
for d in (3,10):
    la=grid("latest_action",d)
    out[d]={"matched":grid("matched",d),"latest_action":la,"recent10":grid("recent10",d),
            "regime":grid("regime",d),"agree_p":grid("agree_p",d,p=la["treff"]),"none":grid("none",d)}
print(json.dumps(out,indent=1,ensure_ascii=False))
json.dump(out,open("neste_resultat.json","w"),indent=1,ensure_ascii=False)
