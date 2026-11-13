#!/usr/bin/env python3
"""Eik R44 — macro connectivity birth from hidden fine mediator.

Fine world
----------
A -- M -- B is ALWAYS one connected three-carrier path.

Endpoint response bits a,b are physical. The middle carrier M has a macro
visibility/individuation bit v.

Reversible local response:
    v' = v XOR (a XOR b)
    a',b' = a,b

The endpoint difference is symmetric under exchanging A and B. The update is
an involution.

Macro projection
----------------
A and B are always represented as macro participants.
M is included only when v=1.
Only fine edges between macro-visible participants are retained.

Thus:
  v=0  -> macro sees A and B as two disconnected components;
  v=1  -> macro sees A-M-B as one connected component.

When a != b, one reversible fine event toggles between these macro regimes.

Interpretation
--------------
An apparently new macro relation need not be created between truly unrelated
fine components. A previously non-individuated mediator can become operative at
the macro boundary. This gives an exact finite model of "constitutive but not
currently individuated" microstructure.

Status: REP / exact DER / exhaustive DEM / OPEN.
"""

from itertools import product
import json

# State = (a,b,v)
STATES = tuple(product((0, 1), repeat=3))


def step(s):
    a, b, v = s
    return (a, b, v ^ (a ^ b))


def reflect(s):
    a, b, v = s
    return (b, a, v)


def macro_signature(s):
    a, b, v = s
    if v == 0:
        # Two visible endpoints, no visible mediator/path.
        return {
            "visible_participants": 2,
            "connected_components": 2,
            "visible_edges": 0,
        }
    return {
        "visible_participants": 3,
        "connected_components": 1,
        "visible_edges": 2,
    }


def verify():
    assert len({step(s) for s in STATES}) == len(STATES)
    assert all(step(step(s)) == s for s in STATES)

    # Endpoint exchange is gauge-like for this rule.
    assert all(step(reflect(s)) == reflect(step(s)) for s in STATES)

    changed = []
    unchanged = []
    for s in STATES:
        before = macro_signature(s)
        after = macro_signature(step(s))
        a, b, _ = s

        if a != b:
            assert before != after
            changed.append({
                "state": list(s),
                "next": list(step(s)),
                "macro_before": before,
                "macro_after": after,
            })
        else:
            assert before == after
            unchanged.append(list(s))

    assert len(changed) == 4
    assert len(unchanged) == 4

    # Explicit macro connectivity birth and death witnesses.
    birth = (0, 1, 0)
    death = step(birth)
    assert macro_signature(birth)["connected_components"] == 2
    assert macro_signature(death)["connected_components"] == 1
    assert step(death) == birth

    result = {
        "status": "PASS",
        "fine_carriers": 3,
        "fine_edges": 2,
        "fine_connected_components_always": 1,
        "full_update_bijective": True,
        "full_update_involution": True,
        "endpoint_reflection_equivariant": True,
        "macro_changing_states": len(changed),
        "macro_unchanged_control_states": len(unchanged),
        "birth_witness": {
            "before": list(birth),
            "after": list(death),
            "macro_before": macro_signature(birth),
            "macro_after": macro_signature(death),
        },
        "claim": (
            "Macro connectivity can be born or die reversibly even though the "
            "fine relational substrate stays connected and unchanged in topology. "
            "The new macro relation is activation/individuation of a constitutive "
            "mediator, not ex-nihilo creation of fine connectivity."
        ),
        "gtrcm_consequence": (
            "A larger individuation may acquire a new operative relation because "
            "previously unindividuated fine structure becomes consequential. "
            "Macro disconnectedness therefore does not establish ontological "
            "absence of relation at finer scales."
        ),
        "not_claimed": [
            "real hidden mediators have this three-bit form",
            "all apparent contact birth has a hidden finer mediator",
            "there is a unique finest substrate",
            "macro visibility is phenomenal awareness",
        ],
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
