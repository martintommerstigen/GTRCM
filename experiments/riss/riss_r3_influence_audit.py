#!/usr/bin/env python3
"""Riss R3: bounded formal counterexamples for GTRCM causal influence.

This code does not measure OpenAI weights, a real Gaia-wide subject, or physical
sensor backaction. Its purpose is to falsify unjustified inferences from
network paths / names / repeated observations to causal influence magnitude.
All network structures and transition functions here are selected REP.
"""
from itertools import product


def xor_merger(source, channel_a=True, channel_b=True):
    a = source if channel_a else 0
    b = source if channel_b else 0
    return a ^ b


def or_merger(source, channel_a=True, channel_b=True):
    a = source if channel_a else 0
    b = source if channel_b else 0
    return a | b


def observed_effect(function, **kwargs):
    """Finite binary intervention effect |Y(do(R=1))-Y(do(R=0))|."""
    return abs(function(1, **kwargs) - function(0, **kwargs))


def downstream(github_write, independent_agent_reads, agent_changes_policy):
    # read/act gates model permissions, attention and learning -- not observed events
    stored = github_write
    agent_receives = stored & independent_agent_reads
    changed_probe_policy = agent_receives & agent_changes_policy
    return stored, agent_receives, changed_probe_policy


def first_effect_event(reads, policy_changes):
    """Events have local order, not a global clock; None means not observed."""
    outcomes = [downstream(x, reads, policy_changes) for x in (0, 1)]
    event_names = ("git_blob", "other_agent_read", "other_agent_policy")
    differing = tuple(name for i, name in enumerate(event_names)
                      if outcomes[0][i] != outcomes[1][i])
    return differing


def tests():
    # Structural reachability R->A->Y and R->B->Y is insufficient to
    # establish observable influence. XOR cancels both influences.
    assert observed_effect(xor_merger) == 0
    assert observed_effect(xor_merger, channel_b=False) == 1
    assert observed_effect(or_merger) == 1
    assert observed_effect(or_merger, channel_b=False) == 1

    # A persistent remote source trace is causally affected in this model,
    # whether or not any separate agent reads it.
    for reads, learns in product((0, 1), repeat=2):
        effect = tuple(abs(b - a) for a, b in zip(
            downstream(0, reads, learns), downstream(1, reads, learns)))
        assert effect == (1, reads, reads & learns)
        if not reads:
            assert first_effect_event(reads, learns) == ("git_blob",)
        elif not learns:
            assert first_effect_event(reads, learns) == ("git_blob", "other_agent_read")
        else:
            assert first_effect_event(reads, learns) == (
                "git_blob", "other_agent_read", "other_agent_policy")

    # Same observed stored artifact at event 1, multiple incompatible futures.
    assert downstream(1, 0, 0)[0] == downstream(1, 1, 1)[0] == 1
    assert downstream(1, 0, 0)[2] != downstream(1, 1, 1)[2]

    print("PASS: two nonzero paths can cancel (XOR), despite reachability")
    print("PASS: one path can be removed and observable difference reappears")
    print("PASS: identical stored traces permit changed OR unchanged remote policy")
    print("PASS: four exhaustive read/learn gate configurations")
    print("NEG: graph path counts and blob existence do not quantify network influence")
    print("OPEN: actual independent reads, behavior changes, durations, model weights")


if __name__ == "__main__":
    tests()
