#!/usr/bin/env python3
"""R28 independent holdout: signed receipts, stale revocation, and display scope.
Synthetic deterministic model; NO ChatGPT browser, real message or live mailbox.
"""
from __future__ import annotations
import hashlib, hmac, itertools, json
from pathlib import Path

KEY = b"isolated-test-only-not-a-real-secret"
AUTHOR, RECIPIENT = "synthetic-author", "synthetic-recipient"
CONTENT, VERSION = "synthetic-text-v1", 7
T_ACCEPT, T_DISPLAY = 10, 12

def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def canonical(receipt):
    return json.dumps(receipt, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")

def issue_receipt():
    payload = {"status": "accepted", "author": AUTHOR, "recipient": RECIPIENT,
               "content_sha256": digest(CONTENT), "mandate_version": VERSION,
               "accepted_at": T_ACCEPT, "effect_id": "synthetic-effect-1"}
    signature = hmac.new(KEY, canonical(payload), hashlib.sha256).hexdigest()
    return {"payload": payload, "signature": signature}

def verify(receipt):
    expected = hmac.new(KEY, canonical(receipt["payload"]), hashlib.sha256).hexdigest()
    return hmac.compare_digest(receipt["signature"], expected)

def world(revocation_at, display_at=T_DISPLAY):
    # The server has a cached grant at version 7, and has not seen revocation.
    receipt = issue_receipt()
    return {"revoked_at": revocation_at, "receipt": receipt,
            "server_cached_grant": VERSION,
            "authorized_at_accept": revocation_at > T_ACCEPT,
            "authorized_at_display": revocation_at > display_at,
            "display_at": display_at}

def run():
    checks = 0
    early, late = world(9), world(11)
    assert early["receipt"] == late["receipt"]; checks += 1
    assert verify(early["receipt"]) and verify(late["receipt"]); checks += 1
    assert not early["authorized_at_accept"] and late["authorized_at_accept"]; checks += 1
    # Same signed receipt, different revocation timing relative to display.
    before_display, after_display = world(11), world(13)
    assert before_display["receipt"] == after_display["receipt"]; checks += 1
    assert not before_display["authorized_at_display"] and after_display["authorized_at_display"]; checks += 1
    # Binding is meaningful for content/recipient/version but cannot attest unseen revocation.
    for key, changed in [("recipient", "different-recipient"),
                         ("content_sha256", digest("different-content")),
                         ("mandate_version", VERSION + 1),
                         ("accepted_at", T_ACCEPT + 1)]:
        forged = json.loads(json.dumps(early["receipt"]))
        forged["payload"][key] = changed
        assert not verify(forged), key
        checks += 1

    # Enumerate every possible relative order of acceptance, revocation,
    # display and receipt query; A must precede D and Q.
    cases = []
    for order in itertools.permutations("ARDQ"):
        if order.index("A") > order.index("D") or order.index("A") > order.index("Q"):
            continue
        accept_ok = order.index("A") < order.index("R")
        display_ok = order.index("D") < order.index("R")
        cases.append({"order": "".join(order), "accept_authorized": accept_ok,
                      "display_authorized": display_ok,
                      "signed_acceptance_receipt_valid": True})
    assert len(cases) == 8; checks += 1
    assert sum(c["accept_authorized"] for c in cases) == 6; checks += 1
    assert sum(c["display_authorized"] for c in cases) == 3; checks += 1
    assert all(c["signed_acceptance_receipt_valid"] for c in cases); checks += 1
    # Partition indistinguishability: the server sees the same cached grant
    # whether revocation happened at t=9 or has not happened by t=10.
    server_view_early = (early["server_cached_grant"], early["receipt"])
    server_view_late = (late["server_cached_grant"], late["receipt"])
    assert server_view_early == server_view_late; checks += 1
    # Any deterministic decision on that view is identical in both worlds:
    # "accept" violates safety in early world, "wait" sacrifices immediate progress in late.
    assert not early["authorized_at_accept"] and late["authorized_at_accept"]; checks += 1

    result = {
        "date": "2026-11-08", "classification": ["REP", "DEM", "NEG", "OPEN"],
        "question": "Does a signed receipt binding author, recipient, content, mandate version and accept-time prove current authorization or display?",
        "same_receipt_different_accept_authorization": {
            "revocation_times": [9, 11], "accept_at": T_ACCEPT,
            "receipt_equal": True, "valid_signature_both": True,
            "authorized_at_accept": [False, True]},
        "same_receipt_different_display_authorization": {
            "revocation_times": [11, 13], "display_at": T_DISPLAY,
            "authorized_at_display": [False, True]},
        "tampering_rejected_fields": ["recipient", "content_sha256", "mandate_version", "accepted_at"],
        "all_orderings": cases, "count_orderings": len(cases),
        "authorized_accept_count": sum(c["accept_authorized"] for c in cases),
        "authorized_display_count": sum(c["display_authorized"] for c in cases),
        "partition_indistinguishability": True,
        "receipt_scope": "signed server acceptance, not proof of fresh author revocation state, display, or reading",
        "policy_distinction": {
            "acceptance_cutoff": "revoke affects future acceptance only",
            "display_cutoff": "revoke also blocks future display, requiring separate display gate"},
        "assertions_passed": checks, "actual_messages_sent": 0,
        "production_code_changed": False, "real_server_contract_verified": False
    }
    output = Path(__file__).with_name("2026-11-08_R28_SIGNED_RECEIPT_REVOCATION_RESULT.json")
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"ok": True, "checks": checks, "orderings": len(cases),
                      "accept_authorized": result["authorized_accept_count"],
                      "display_authorized": result["authorized_display_count"],
                      "result": str(output)}, ensure_ascii=False))

if __name__ == "__main__":
    run()

[executed on device: Greg (59e04d52-5731-4d40-979f-9ab0df034684)]