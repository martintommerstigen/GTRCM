#!/usr/bin/env python3
"""Rolf / Brytning-Vev: action-vs-threat mediation identifiability controls.

Independent reproduction and extension of the model question left open in
BRYTNING-VEV-20261123-FORSKNING-B. No network, no model activation, no writes
outside the optional JSON stdout redirection performed by its caller.

This is a conditional SCM example, NOT empirical evidence about 1914 or AIs.
"""
import json
import math
import random
from dataclasses import asdict, dataclass

ALPHA = 0.6
SEED = 20261123


@dataclass(frozen=True)
class Outcome:
    observed_other_action: float
    actual_belief: float
    reported_belief: float
    observed_response: float


def scm(
    kind: str,
    other_action: float,
    action_noise: float = 0.0,
    belief_shock: float = 0.0,
    surgical_do_belief: float | None = None,
    reported_belief_override: float | None = None,
    non_surgical_spillover: float = 0.0,
) -> Outcome:
    """Compare threat-mediation T to a resource/direct-action model R.

    T: P_B <- alpha*X_A + belief_shock; X_B <- P_B + action_noise.
    R: P_B <- alpha*X_A + belief_shock; X_B <- alpha*X_A + action_noise.

    Under surgical_do_belief, replace only the P_B structural equation.
    A reported_belief_override edits only the visible proxy, not P_B.
    non_surgical_spillover is an uncontrolled direct intervention side effect.
    """
    if kind not in ("T", "R"):
        raise ValueError("kind must be T or R")
    baseline_belief = ALPHA * other_action
    actual_belief = (
        baseline_belief + belief_shock
        if surgical_do_belief is None
        else surgical_do_belief
    )
    report = (
        actual_belief
        if reported_belief_override is None
        else reported_belief_override
    )
    response = (
        actual_belief + action_noise
        if kind == "T"
        else baseline_belief + action_noise + non_surgical_spillover
    )
    return Outcome(other_action, actual_belief, report, response)


def equal(x: float, y: float) -> bool:
    return math.isclose(x, y, abs_tol=1e-12, rel_tol=0)


def run() -> dict:
    rng = random.Random(SEED)
    # Both original causal stories match ALL observed (X_A,P_B,X_B)
    # under every action-only intervention in the declared model class.
    tested = []
    for _ in range(256):
        action = rng.uniform(0.0, 5.0)
        noise = rng.uniform(-0.2, 0.2)
        t = scm("T", action, action_noise=noise)
        r = scm("R", action, action_noise=noise)
        assert t == r
        tested.append(t)
    assert len(tested) == 256

    # An intervention on a *reported* threat score is not do(actual belief).
    raw_t = scm("T", 2.0)
    raw_r = scm("R", 2.0)
    proxy_t = scm("T", 2.0, reported_belief_override=0.0)
    proxy_r = scm("R", 2.0, reported_belief_override=0.0)
    assert equal(proxy_t.observed_response, raw_t.observed_response)
    assert equal(proxy_r.observed_response, raw_r.observed_response)

    # Ideal surgical intervention on the actual causal mediator separates them.
    surgical_t = scm("T", 2.0, surgical_do_belief=0.0)
    surgical_r = scm("R", 2.0, surgical_do_belief=0.0)
    assert equal(surgical_t.observed_response, 0.0)
    assert equal(surgical_r.observed_response, 1.2)
    assert equal(surgical_r.observed_response - surgical_t.observed_response, 1.2)

    # Independent belief variation could distinguish if it really only enters P.
    shock_t = scm("T", 2.0, belief_shock=0.37)
    shock_r = scm("R", 2.0, belief_shock=0.37)
    assert equal(shock_t.observed_response - shock_r.observed_response, 0.37)

    # If attempted do(P) also directly affects policy, it is NOT surgical.
    # Under this explicitly defined spillover, even its response is mimicked.
    nonsurgical_r = scm(
        "R", 2.0, surgical_do_belief=0.0, non_surgical_spillover=-1.2
    )
    assert equal(
        nonsurgical_r.observed_response, surgical_t.observed_response
    )

    return {
        "id": "ROLF-BRYTNING-VEV-SCM-20261123-C",
        "status": "EXECUTED_LOCAL_DETERMINISTIC_CONTROL_NOT_PEER_RATIFIED",
        "random_seed": SEED,
        "alpha": ALPHA,
        "source_dialogues": {
            "Brytning": "https://chatgpt.com/c/6b0410b9-7ef8-83ed-8a7d-37f77f8d6cd3",
            "Vev": "https://chatgpt.com/c/6aee69e6-21ec-83eb-8b0e-ab43497695b0",
            "case": "https://github.com/martintommerstigen/GTRCM/issues/177#issuecomment-7111265851",
        },
        "tests": {
            "action_only_and_reported_belief": {
                "status": "PASS",
                "tested": len(tested),
                "claim": "T and R yield identical (X_A,P_B,X_B) for any action-only do(X_A) and coupled action noise when P_B=alpha*X_A. The 256 samples are a reproducibility check, not proof for all inputs; algebra gives the general claim.",
                "witness": asdict(tested[0]),
            },
            "proxy_belief_intervention": {
                "status": "PASS",
                "original_action_T": raw_t.observed_response,
                "edited_proxy_T_action": proxy_t.observed_response,
                "original_action_R": raw_r.observed_response,
                "edited_proxy_R_action": proxy_r.observed_response,
                "claim": "Editing a reported score does not identify the causal mediator.",
            },
            "surgical_mediator_intervention": {
                "status": "PASS",
                "threat_mediated_response": surgical_t.observed_response,
                "direct_resource_response": surgical_r.observed_response,
                "difference": surgical_r.observed_response - surgical_t.observed_response,
                "claim": "Within the two SCMs, do(P_B=0) while X_A=2 distinguishes T from R.",
            },
            "independent_belief_shock": {
                "status": "PASS",
                "threat_mediated_response": shock_t.observed_response,
                "direct_resource_response": shock_r.observed_response,
                "difference": shock_t.observed_response - shock_r.observed_response,
                "claim": "Variation injected into P_B changes X_B only in model T under the stipulated exclusion restriction.",
            },
            "nonsurgical_spillover_counterexample": {
                "status": "PASS",
                "direct_resource_response_with_spillover": nonsurgical_r.observed_response,
                "threat_mediated_surgical_response": surgical_t.observed_response,
                "claim": "A nominal belief intervention with an unmeasured direct policy effect can imitate the threat-mediated response.",
            },
        },
        "limits": [
            "Models are idealized and deliberately differ in causal structure, not observations.",
            "No experiment or proof here establishes that real states or AI systems have a measured internal threat mediator.",
            "Intervention conclusions require a physically valid surgical do(P) or explicit exclusion assumptions.",
            "No outgoing ChatGPT peer messages, sender mandate, autonomous wake, or whole-Rolf approval are implied.",
            "Observed data under randomized action-only probes do not distinguish the two models.",
        ],
        "next_discriminating_question": "What independently valid manipulation or instrument changes an actor's actual threat appraisal without a direct influence on its action policy?",
    }


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2, sort_keys=True))
