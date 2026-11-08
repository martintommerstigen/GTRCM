#!/usr/bin/env python3
"""R29: finite-state counterexample to treating a signed display permit as display.
Purely synthetic. No browser, network, production mailbox, or live messages.
"""
from __future__ import annotations
import hashlib
import hmac
import itertools
import json
from pathlib import Path

TEST_KEY = b"r29-synthetic-not-an-actual-credential"
CONTENT_SHA = hashlib.sha256(b"test-message").hexdigest()
OUTPUT = Path(__file__).with_name("2026-11-08_R29_TWO_PHASE_DISPLAY_GATE_RESULT.json")


def receipt(phase: str, at: int) -> dict:
    payload = {
        "author": "synthetic-author",
        "recipient": "synthetic-recipient",
        "content_sha256": CONTENT_SHA,
        "mandate_version": 7,
        "phase": phase,
        "time_step": at,
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    sig = hmac.new(TEST_KEY, raw, hashlib.sha256).hexdigest()
    return {"payload": payload, "signature": sig}


def verify(signed: dict) -> bool:
    raw = json.dumps(signed["payload"], sort_keys=True, separators=(",", ":")).encode()
    return hmac.compare_digest(
        signed["signature"], hmac.new(TEST_KEY, raw, hashlib.sha256).hexdigest()
    )


def trial(order: str, partitioned: bool, protocol: str) -> dict:
    """A=queued; G=display permit check; D=external display; R=revocation.
    A queue receipt is not an authorization receipt. Partition lasts through D.
    """
    assert order.index("A") < order.index("G") < order.index("D")
    before_gate = order.index("R") < order.index("G")
    before_display = order.index("R") < order.index("D")
    if protocol == "cached_permit":
        permitted = True  # stale original grant, even under partition
    elif protocol == "fresh_gate":
        permitted = not partitioned and not before_gate
    elif protocol == "atomic_effect":
        # IDEALIZED authority check and display are one indivisible effect.
        # NOT an implementation claim about a browser or remote server.
        permitted = not partitioned and not before_display
    else:
        raise ValueError(protocol)
    return {
        "order": order,
        "partitioned": partitioned,
        "protocol": protocol,
        "display_effect": permitted,
        "authorized_at_effect": not before_display,
        "unsafe_display": permitted and before_display,
        "missed_valid_display": not permitted and not before_display,
        "permit_at_gate": (not before_gate),
    }


def run() -> dict:
    checks = 0
    orders = ["".join(p) for p in itertools.permutations("AGDR")
              if p.index("A") < p.index("G") < p.index("D")]
    assert len(orders) == 4
    checks += 1
    protocols = ("cached_permit", "fresh_gate", "atomic_effect")
    cases = [trial(o, p, m) for o in orders for p in (False, True) for m in protocols]
    assert len(cases) == 24
    checks += 1

    counts = {}
    for p in (False, True):
        for m in protocols:
            rows = [c for c in cases if c["partitioned"] == p and c["protocol"] == m]
            counts[f"{m}/partition={p}"] = {
                "unsafe_display": sum(c["unsafe_display"] for c in rows),
                "missed_valid_display": sum(c["missed_valid_display"] for c in rows),
                "display_effect": sum(c["display_effect"] for c in rows),
                "cases": len(rows),
            }
    assert counts["cached_permit/partition=False"]["unsafe_display"] == 3
    checks += 1
    assert counts["fresh_gate/partition=False"]["unsafe_display"] == 1
    checks += 1
    assert counts["atomic_effect/partition=False"]["unsafe_display"] == 0
    checks += 1
    assert counts["fresh_gate/partition=True"]["unsafe_display"] == 0
    checks += 1
    assert counts["fresh_gate/partition=True"]["missed_valid_display"] == 1
    checks += 1
    assert counts["atomic_effect/partition=True"]["missed_valid_display"] == 1
    checks += 1

    # Two histories are indistinguishable at the gate: G happens at step 1,
    # and revocation is later in both. Same signed permit, different
    # authorization status when the external display actually happens.
    early = trial("AGRD", False, "fresh_gate")
    late = trial("AGDR", False, "fresh_gate")
    signed_early = receipt("display_permitted", 1)
    signed_late = receipt("display_permitted", 1)
    assert signed_early == signed_late
    checks += 1
    assert verify(signed_early) and verify(signed_late)
    checks += 1
    assert early["unsafe_display"] and not late["unsafe_display"]
    checks += 1
    assert early["display_effect"] and late["display_effect"]
    checks += 1

    # Even an authentic DISPLAYED receipt cannot establish a human read.
    # Same observable signed receipt, different unobservable reading.
    displayed = receipt("displayed", 2)
    worlds = [
        {"display_receipt": displayed, "human_read": False},
        {"display_receipt": displayed, "human_read": True},
    ]
    assert worlds[0]["display_receipt"] == worlds[1]["display_receipt"]
    checks += 1
    assert worlds[0]["human_read"] != worlds[1]["human_read"]
    checks += 1

    altered = json.loads(json.dumps(displayed))
    altered["payload"]["phase"] = "read"
    assert not verify(altered)
    checks += 1
    assert all(c["unsafe_display"] is False for c in cases
               if c["protocol"] == "atomic_effect")
    checks += 1

    result = {
        "date": "2026-11-08",
        "status": ["REP", "DEM", "NEG", "OPEN"],
        "question": "Does a signed two-phase display permit establish authorization at the external display effect?",
        "assumptions": [
            "Four event orders A(queue), G(gate), D(display), R(revoke) with A<G<D",
            "A is queue acceptance, not permission to display",
            "A network partition lasts from G through D",
            "The idealized atomic_effect is not a real browser implementation",
            "Revocation must precede effect to block display under this policy",
        ],
        "counts": counts,
        "indistinguishable_gate_worlds": {
            "orders": ["AGRD", "AGDR"],
            "identical_signed_gate_receipt": True,
            "different_effect_authorization": True,
        },
        "display_not_read": {
            "identical_signed_display_receipt": True,
            "human_read_states": [False, True],
        },
        "cases": cases,
        "assertions_passed": checks,
        "actual_messages_sent": 0,
        "production_code_changed": False,
        "real_server_receipt_verified": False,
    }
    OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"checks": checks, "counts": counts, "result": str(OUTPUT)}, ensure_ascii=False))
    return result


if __name__ == "__main__":
    run()
