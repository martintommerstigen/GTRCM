#!/usr/bin/env python3
"""Isolated race probes against actual Store/Engine; never opens browser or live DB."""
import importlib.util
import json
import tempfile
from pathlib import Path

SOURCE = "/home/olliver/GTRCM-newborn-bootstrap/browser-test/rolf_mailbox.py"
spec = importlib.util.spec_from_file_location("rolf_mailbox_probe", SOURCE)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
URL = "https://chatgpt.com/c/11111111-1111-1111-1111-111111111111"
MID = "ROLF-20261108-SOURCE-RETURN-RACE-01"
ANCHOR = {"role": "user", "key": "anchor", "text": "Original contact"}
def snapshot(sent=False):
    messages = [ANCHOR]
    if sent:
        messages.append({"role": "user", "key": "sent-key", "text": PAYLOAD["message"]})
    return {"url": URL, "title": "Isolated contact", "messages": messages,
            "draft": "", "busy": False, "schema_ok": True, "limit_signals": []}
PAYLOAD = {"id": MID, "url": URL, "title": "Isolated contact", "author": "⌁ Test",
           "message": "[Avsender: ⌁ Test. Meldings-ID: " + MID +
                      ". Mottaker: Isolated contact. Ikke 🍪/Martin.]\n\nTesting a transport race without actual delivery.",
           "context_last_user_key": "anchor", "valid_until": 1005}

def run(mode, guarded=False):
    now = [1000.0]
    with tempfile.TemporaryDirectory(prefix="rolf-race-") as tmp:
        s = m.Store(Path(tmp), clock=lambda: now[0])
        s.register(URL, "Isolated contact", "⌁ Test target")
        s.submit(PAYLOAD, ready=True)
        events = []
        original_set = s.set
        if guarded:
            def cas_set(mid, status, reason="", **fields):
                if status == "delivery_unknown" and s.get(mid)["status"] != "ready":
                    raise m.Blocked("status changed since preflight")
                return original_set(mid, status, reason, **fields)
            s.set = cas_set
        class Adapter:
            clicks = 0
            def open(self, url, title):
                if mode == "pause_during_open":
                    s.set(MID, "paused", "author revoked during navigation")
                if mode == "expire_during_open":
                    now[0] = 1010
                return snapshot()
            def send(self, p, before):
                if mode == "pause_during_send":
                    s.set(MID, "paused", "author revoked after durable intent")
                if guarded and s.get(MID)["status"] != "delivery_unknown":
                    raise m.Blocked("send gate: revoked after intent")
                self.clicks += 1
                return snapshot(True)
            def confirm(self, url, title):
                return snapshot(True)
        adapter = Adapter()
        result = m.Engine(s, adapter).tick()
        row = s.get(MID)
        events = [dict(x) for x in s.db.execute("SELECT event,detail FROM events ORDER BY seq")]
        s.close()
        return {"mode": mode, "guarded": guarded, "engine_event": result["event"],
                "clicks": adapter.clicks, "final_status": row["status"],
                "events": [x["event"] for x in events]}
if __name__ == "__main__":
    cases = [run("normal"), run("pause_during_open"), run("pause_during_send"),
             run("expire_during_open"), run("pause_during_open", True),
             run("pause_during_send", True)]
    assert [c["clicks"] for c in cases] == [1, 1, 1, 1, 0, 0], cases
    print(json.dumps({"source": SOURCE, "cases": cases}, ensure_ascii=False, indent=2))
