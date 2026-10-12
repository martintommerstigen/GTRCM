"""Katteluka: blind vs sensing vs closed-loop vs recorded sensory replay.
Independent REP/DEM toy of four *chosen* state coordinates, not GTRCM GEN.
"""
from math import tanh
from statistics import pvariance
import json

INIT = (.22, -.11, .39, -.31)
N = 2600

def run(sense=.3, motor=.6, tape=None, blocked=None):
    x, z = INIT, .23
    trace, inputs, worlds = [], [], []
    for t in range(N):
        u = tape[t] if tape is not None else sense*tanh(z)
        y = tuple(tanh(x[i]+.27*(x[(i-1)%4]-x[(i+1)%4])+(u if i==0 else 0)) for i in range(4))
        a = motor*tanh(6*(y[1]-x[1]))
        if t == blocked: a = 0.
        z = tanh(.92*z+a)
        x = y
        trace.append(x); inputs.append(u); worlds.append(z)
    return trace, inputs, worlds

def stats(r):
    x = [v[0] for v in r[0][700:]]
    z = r[2][700:]
    return [round(pvariance(x),6),round(pvariance(z),6),sum(a*b<0 for a,b in zip(x,x[1:]))]

def main():
    blind=run(sense=0)
    still=run(motor=0)
    loop=run()
    replay=run(tape=loop[1])
    stopped_loop=run(blocked=1000)
    stopped_replay=run(tape=loop[1],blocked=1000)
    assert loop[0]==replay[0] and loop[2]==replay[2]
    assert stopped_replay[0]==replay[0]
    assert stopped_loop[0][1000]==loop[0][1000]
    assert stopped_loop[0][1001]!=loop[0][1001]
    result={
      'steps':N,
      'metrics_columns':['core0_variance','world_variance','core0_sign_changes'],
      'blind':stats(blind),'immobile':stats(still),
      'closed_loop':stats(loop),'replay':stats(replay),
      'unperturbed_replay_exact':loop[0]==replay[0],
      'closed_loop_motor_block_next_core_max_difference': max(abs(a-b) for a,b in zip(stopped_loop[0][1001],loop[0][1001])),
      'replay_motor_block_next_core_max_difference': max(abs(a-b) for a,b in zip(stopped_replay[0][1001],replay[0][1001])),
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))

if __name__ == '__main__':main()
