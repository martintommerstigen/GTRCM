#!/usr/bin/env python3
"""Isolated CAS/revocation interleaving probe. Imports actual Store; no live DB/browser."""
import importlib.util
import json
import tempfile
from pathlib import Path

SOURCE = "/home/olliver/GTRCM-newborn-bootstrap/browser-test/rolf_mailbox.py"
spec = importlib.util.spec_from_file_location("rolf_mailbox_cas_probe", SOURCE)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
URL = "https://chatgpt.com/c/11111111-1111-1111-1111-111111111111"
MID = "ROLF-20261108-CAS-ISOLATED-01"
PAYLOAD = {
    "id": MID, "url": URL, "title": "Isolated contact", "author": "⌁ Test",
    "message": "[Avsender: ⌁ Test. Meldings-ID: " + MID +
               ". Mottaker: Isolated contact. Ikke 🍪/Martin.]\\n\\nCAS interleaving simulation.",
    "context_last_user_key": "anchor", "valid_until": 1005,
}

def setup(tmp, now):
    a = m.Store(Path(tmp), clock=lambda: now[0])
    a.register(URL, "Isolated contact", "Test")
    a.submit(PAYLOAD, ready=True)
    with a.db:
        a.db.execute("ALTER TABLE jobs ADD COLUMN mandate_version INTEGER NOT NULL DEFAULT 1")
        a.db.execute("ALTER TABLE jobs ADD COLUMN revoked INTEGER NOT NULL DEFAULT 0")
    b = m.Store(Path(tmp), clock=lambda: now[0])
    return a, b

def claim(store, version=1):
    with store.db:
        cur = store.db.execute(
            """UPDATE jobs SET status='delivery_unknown',reason='CAS durable intent',
               updated=? WHERE id=? AND status='ready' AND mandate_version=?
               AND revoked=0 AND CAST(json_extract(authorization,'$.valid_until') AS REAL)>?""",
            (store.clock(), MID, version, store.clock()))
        if cur.rowcount:
            store.event(MID, "cas_claim", {"version": version})
        return cur.rowcount == 1

def revoke(store):
    with store.db:
        cur = store.db.execute(
            """UPDATE jobs SET revoked=1,mandate_version=mandate_version+1,
               status=CASE WHEN status='ready' THEN 'paused' ELSE status END,
               updated=? WHERE id=? AND revoked=0""",
            (store.clock(), MID))
        if cur.rowcount:
            store.event(MID, "revoked", {"before_external_effect": True})
        return cur.rowcount == 1

def fence(store, version=1):
    r = store.get(MID)
    return (r["status"] == "delivery_unknown" and
            r["revoked"] == 0 and r["mandate_version"] == version and
            store.clock() < json.loads(r["authorization"])["valid_until"])

def run(name):
    with tempfile.TemporaryDirectory(prefix="rolf-cas-isolated-") as tmp:
        now = [1000.0]
        a, b = setup(tmp, now)
        clicks = 0
        checks = []
        if name == "normal":
            checks = [claim(a), fence(a)]
            if all(checks): clicks += 1
        elif name == "revoke_before_claim":
            checks = [revoke(b), claim(a), fence(a)]
        elif name == "revoke_after_claim_before_fence":
            checks = [claim(a), revoke(b), fence(a)]
        elif name == "revoke_after_fence_before_click":
            checks = [claim(a), fence(a), revoke(b)]
            if checks[0] and checks[1]: clicks += 1
        elif name == "two_workers_claim":
            checks = [claim(a), claim(b)]
            if fence(a): clicks += 1
        elif name == "expired_before_claim":
            now[0] = 1006
            checks = [claim(a), fence(a)]
        elif name == "stale_version_after_revoke":
            checks = [revoke(b), claim(a, version=1)]
        elif name == "crash_after_claim":
            checks = [claim(a), claim(b)]
        elif name == "revoke_after_claim_then_original_receipt":
            checks = [claim(a), revoke(b)]
            a.receipt(MID, {"key": "synthetic-visible-key"})
        else:
            raise ValueError(name)
        r = a.get(MID)
        events = [x[0] for x in a.db.execute("SELECT event FROM events ORDER BY seq")]
        out = {"case": name, "checks": checks, "simulated_clicks": clicks,
               "final_status": r["status"], "revoked": bool(r["revoked"]),
               "mandate_version": r["mandate_version"], "events": events}
        a.close(); b.close()
        return out

if __name__ == "__main__":
    names = ["normal", "revoke_before_claim", "revoke_after_claim_before_fence",
             "revoke_after_fence_before_click", "two_workers_claim",
             "expired_before_claim", "stale_version_after_revoke",
             "crash_after_claim", "revoke_after_claim_then_original_receipt"]
    rows = [run(n) for n in names]
    by = {r["case"]: r for r in rows}
    assert [by[n]["simulated_clicks"] for n in names] == [1,0,0,1,1,0,0,0,0]
    assert by["revoke_after_fence_before_click"]["revoked"]
    assert by["revoke_after_fence_before_click"]["simulated_clicks"] == 1
    assert by["two_workers_claim"]["checks"] == [True, False]
    assert by["revoke_after_claim_then_original_receipt"]["final_status"] == "sent"
    assert by["revoke_after_claim_then_original_receipt"]["revoked"]
    print(json.dumps({"source": SOURCE, "cases": rows}, ensure_ascii=False, indent=2))


[executed on device: Greg (59e04d52-5731-4d40-979f-9ab0df034684)]