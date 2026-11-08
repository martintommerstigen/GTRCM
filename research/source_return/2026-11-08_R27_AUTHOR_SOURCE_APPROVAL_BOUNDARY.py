#!/usr/bin/env python3
"""R27 / Eik source-return: isolated authorization boundary test.

No browser, network, or live mailbox is opened. A temporary SQLite store is
created and discarded. This tests the actual local Store implementation.
"""
import hashlib
import importlib.util
import json
import pathlib
import tempfile
from datetime import datetime, timezone

ROOT = pathlib.Path("/home/olliver/GTRCM-newborn-bootstrap")
ACTIVE = ROOT / "browser-test" / "rolf_mailbox.py"
spec = importlib.util.spec_from_file_location("isolated_rolf_mailbox", ACTIVE)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

DEST = "https://chatgpt.com/c/11111111-1111-4111-8111-111111111111"
SRC_A = "https://chatgpt.com/c/22222222-2222-4222-8222-222222222222"
SRC_B = "https://chatgpt.com/c/33333333-3333-4333-8333-333333333333"
AUTHOR = "Fictional Branch A"
MID = "ROLF-20261108-SYNTHETIC-BOUNDARY-11"

def payload(source=SRC_A, author=AUTHOR, header=AUTHOR):
    return {
        "id": MID, "author": author, "url": DEST, "title": "Fictional Destination",
        "source_url": source, "context_last_user_key": "synthetic-ui-key",
        "message": (
            f"[Avsender: {header}. Meldings-ID: {MID}. "
            "Mottaker: Fictional Destination. Ikke 🍪/Martin.]\n"
            "Synthetic source-binding negative control; no actual send."
        ),
    }

def run_case(fn):
    with tempfile.TemporaryDirectory() as td:
        store = module.Store(td, clock=lambda: 1000.0)
        try:
            store.register(DEST, "Fictional Destination", "Fictional Destination")
            return fn(store)
        finally:
            store.close()

def ready_from(source):
    return run_case(lambda s: s.submit(payload(source), ready=True)["status"])

def draft_approval(s):
    row = s.submit(payload(), ready=False)
    assert row["status"] == "draft"
    s.approve(MID, "synthetic-ui-key", actor=AUTHOR)
    return {"status": s.get(MID)["status"],
            "authorization": json.loads(s.get(MID)["authorization"])["approved_by"]}

def wrong_actor(s):
    s.submit(payload(), ready=False)
    try:
        s.approve(MID, "synthetic-ui-key", actor="Other Branch")
    except ValueError:
        return "rejected"
    return "accepted"

def wrong_header(s):
    try:
        s.submit(payload(header="Other Branch"), ready=True)
    except ValueError:
        return "rejected"
    return "accepted"

def martin_guard(s):
    try:
        s.submit(payload(author="🍪 Martin", header="🍪 Martin"), ready=True)
    except ValueError:
        return "rejected"
    return "accepted"

results = {
    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    "active_code_sha256": hashlib.sha256(ACTIVE.read_bytes()).hexdigest(),
    "source_A_ready": ready_from(SRC_A),
    "source_B_ready": ready_from(SRC_B),
    "claimed_author_approval": run_case(draft_approval),
    "wrong_actor": run_case(wrong_actor),
    "wrong_visible_header": run_case(wrong_header),
    "martin_impersonation": run_case(martin_guard),
    "scope": "temporary SQLite Store only; no Engine.tick, browser, live transport, or outbound message",
}
assert results["source_A_ready"] == results["source_B_ready"] == "ready"
assert results["claimed_author_approval"]["status"] == "ready"
assert results["wrong_actor"] == results["wrong_visible_header"] == results["martin_impersonation"] == "rejected"
out = ROOT / "experiments" / "source_return" / "2026-11-08_R27_AUTHOR_SOURCE_APPROVAL_BOUNDARY_RESULT.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(results, ensure_ascii=False, indent=2))