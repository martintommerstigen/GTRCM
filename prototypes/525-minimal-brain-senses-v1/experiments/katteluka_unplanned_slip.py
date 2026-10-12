"""Katteluka II: an unplanned motor slip and SKIN filtering.
REP/DEM toy, not GTRCM GEN. No intention or learning rule. Stdlib only.
"""
import json
from math import tanh
from random import Random

INIT = (0.22, -0.11, 0.39, -0.31)
INITIAL_WORLD = 0.23
G, S, M = 0.27, 0.30, 0.60
STEPS, SLIP_AT = 1500, 1000


def transduce(world, cap=0.25, threshold=0.0):
    raw = S * tanh(world)
    return max(-cap, min(cap, raw)) if abs(raw) > threshold else 0.0


def transition(core, afferent):
    return tuple(tanh(core[i] + G * (core[(i-1) % 4] - core[(i+1) % 4]) +
                      (afferent if i == 0 else 0.0)) for i in range(4))


def motor_command(old, new):
    return M * tanh(6 * (new[1] - old[1]))


def run(*, tape=None, slip_at=None, cap=0.25, threshold=0.0, steps=STEPS):
    core, world = INIT, INITIAL_WORLD
    cs, ws, us = [], [], []
    for tick in range(steps):
        u = tape[tick] if tape is not None else transduce(world, cap, threshold)
        new = transition(core, u)
        motor = motor_command(core, new)
        if tick == slip_at:
            motor = 0.0  # SKIN effector fails; CORE activity is unchanged.
        world = tanh(0.92 * world + motor)
        core = new
        cs.append(core)
        ws.append(world)
        us.append(u)
    return cs, ws, us


def diff(a, b):
    return max(abs(x - y) for x, y in zip(a, b))


def continue_from(core, world, *, cap, threshold, horizon=400):
    future = []
    for _ in range(horizon):
        u = transduce(world, cap=cap, threshold=threshold)
        new = transition(core, u)
        world = tanh(0.92 * world + motor_command(core, new))
        core = new
        future.append((u, core, world))
    return future


def main():
    reference = run()
    replay = run(tape=reference[2])
    assert reference == replay
    physical = run(slip_at=SLIP_AT)
    taped = run(tape=reference[2], slip_at=SLIP_AT)
    assert reference[0][:SLIP_AT + 1] == physical[0][:SLIP_AT + 1]
    assert reference[0] == taped[0]  # Motor failure is invisible on sensor tape.
    assert physical[1][SLIP_AT] != reference[1][SLIP_AT]
    assert physical[0][SLIP_AT + 1] != reference[0][SLIP_AT + 1]

    # Same preceding history; test a NEW SKIN filter at the next sensation.
    world_a = reference[1][SLIP_AT]
    world_b = physical[1][SLIP_AT]
    previous_core = reference[0][SLIP_AT]
    filters = []
    for cap, threshold in [(.25, 0), (.10, 0), (.067, 0), (.025, 0), (0, 0),
                           (.25, .10), (.25, .18)]:
        ua = transduce(world_a, cap=cap, threshold=threshold)
        ub = transduce(world_b, cap=cap, threshold=threshold)
        filters.append(dict(cap=cap, threshold=threshold,
                            difference_sensed=abs(ua - ub),
                            difference_next_core=diff(transition(previous_core, ua),
                                                      transition(previous_core, ub))))
    assert filters[0]['difference_next_core'] > .06
    assert filters[2]['difference_next_core'] == 0
    assert filters[6]['difference_next_core'] == 0

    delayed_access = []
    for cap, threshold in [(.25, 0), (.10, 0), (.067, 0), (.025, 0),
                           (.01, 0), (0, 0), (.25, .18)]:
        a = continue_from(previous_core, world_a, cap=cap, threshold=threshold)
        b = continue_from(previous_core, world_b, cap=cap, threshold=threshold)
        first = next((i for i in range(len(a))
                      if abs(a[i][0] - b[i][0]) > 1e-8), None)
        delayed_access.append(dict(cap=cap, threshold=threshold,
          first_sensory_difference_steps_after_slip=(None if first is None else first + 1),
          max_abs_sensor_difference=max(abs(x[0]-y[0]) for x,y in zip(a,b)),
          max_abs_core_difference=max(diff(x[1],y[1]) for x,y in zip(a,b))))
    assert delayed_access[2]['first_sensory_difference_steps_after_slip'] == 7
    assert delayed_access[3]['first_sensory_difference_steps_after_slip'] == 13
    assert delayed_access[4]['first_sensory_difference_steps_after_slip'] is None
    assert delayed_access[5]['first_sensory_difference_steps_after_slip'] is None

    # Events are random external actuator slips, not autonomous CORE inquiry.
    rng = Random(20261012)
    times = rng.sample(range(200, 1300), 24)
    cases = []
    for at in times:
        feedback = run(slip_at=at)
        fake = run(tape=reference[2], slip_at=at)
        world_delta = abs(feedback[1][at] - reference[1][at])
        feedback_delta = diff(feedback[0][at + 1], reference[0][at + 1])
        replay_delta = diff(fake[0][at + 1], reference[0][at + 1])
        assert replay_delta == 0
        cases.append(dict(tick=at, world_delta=world_delta,
                          core_next_delta=feedback_delta, replay_next_delta=replay_delta))
    result = dict(
      experiment='Katteluka II: motor slip and filtered causal access',
      steps=STEPS, slip_at=SLIP_AT,
      reference_matches_exact_tape=True,
      world_difference_after_slip=abs(world_a - world_b),
      core_difference_after_next_sensation=diff(reference[0][SLIP_AT + 1],
                                                 physical[0][SLIP_AT + 1]),
      replay_core_difference_after_slip=diff(reference[0][SLIP_AT + 1],
                                             taped[0][SLIP_AT + 1]),
      matched_skin_filter_controls=filters,
      delayed_sensory_access_controls=delayed_access,
      randomized_slips=dict(count=len(cases),seed=20261012,
        minimum_world_delta=min(x['world_delta'] for x in cases),
        minimum_core_delta=min(x['core_next_delta'] for x in cases),
        detected_at_next_step=sum(x['core_next_delta'] != 0 for x in cases),
        max_replay_core_delta=max(x['replay_next_delta'] for x in cases),
        cases=cases),
      boundaries=[
        'All represented coordinates and rules are pre-specified.',
        'An actuator slip is not CORE choosing to test anything.',
        'Exact replay uses a previously recorded sensor tape.',
        'Zero sensory difference can mean SKIN saturation, not no world difference.',
        'No autonomy, new learning, energy closure or GTRCM GEN follows.'
      ])
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
