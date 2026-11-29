# Fire mulige skjulte utfordringer, regnet ut FØR fase 1 og forseglet (sha256). En uavhengig velger nummer blindt.
import json, random, statistics, importlib.util
from collections import deque
spec = importlib.util.spec_from_file_location("r28", "/home/claude/arv/riss_r28.py"); r28 = importlib.util.module_from_spec(spec); spec.loader.exec_module(r28)
MODES = ("matched","shuffled","none_random_tie","latest_action")
def exp2(seed, mode, delay=3, dropout=.15, exploration=.20, period=None, reward_indep=False):
    # samme som Riss R28, men med valgfri hyppig reversering og valgfri belønning uavhengig av handling
    r_explore = random.Random((seed+1)*23); r_tie = random.Random((seed+1)*47)
    r_dropout = random.Random((seed+1)*59); r_shuf = random.Random((seed+1)*71); r_rew = random.Random((seed+1)*83)
    values=[0.,0.]; pending=deque(); rewards=[]
    for t in range(r28.STEPS):
        if r_explore.random() < exploration: action = r_explore.randrange(2)
        elif values[0]==values[1]: action = r_tie.randrange(2)
        else: action = int(values[1] > values[0])
        useful = (t//period)%2 if period else int(t >= r28.REVERSAL)
        reward = (int(r_rew.random()<0.5) if reward_indep else int(action==useful))
        observed = None if r_dropout.random() < dropout else reward
        pending.append((t+delay, action, observed))
        while pending and pending[0][0] <= t:
            _, orig, out = pending.popleft()
            if mode=="none_random_tie" or out is None: continue
            cred = orig if mode=="matched" else (r_shuf.randrange(2) if mode=="shuffled" else action)
            values[cred] += .25*(out-values[cred])
        rewards.append(reward)
    return sum(rewards)
def grid(**kw): return {m: round(statistics.mean(exp2(s,m,**kw) for s in range(r28.SEEDS)),2) for m in MODES}
res = {
 "0_kontroll_R28": grid(),
 "1_utforsking_0.5": grid(exploration=.5),
 "2_reversering_hvert_15_steg": grid(period=15),
 "3_forsinkelse_10": grid(delay=10),
 "4_belonning_uavhengig_av_handling": grid(reward_indep=True),
}
print(json.dumps(res, ensure_ascii=False, indent=1))
json.dump(res, open("/home/claude/arv/utfordringer_resultat.json","w"), ensure_ascii=False, indent=1)
