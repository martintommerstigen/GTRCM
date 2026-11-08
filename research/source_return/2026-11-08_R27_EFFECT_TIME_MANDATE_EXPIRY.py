#!/usr/bin/env python3
"""Isolated holdout: effect-time expiry and author-declared expiry in active Store/Engine.
No real browser, no live mailbox, no UI sends. Synthetic identities only.
"""
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile

SOURCE = Path("/home/olliver/GTRCM-newborn-bootstrap/browser-test/rolf_mailbox.py")
spec = importlib.util.spec_from_file_location("source_return_r27_mailbox", SOURCE)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class Clock:
    def __init__(self, value=1000.0):
        self.value = value
    def __call__(self):
        return self.value
    def advance(self, seconds):
        self.value += seconds

class FakeAdapter:
    def __init__(self, clock, payload, delay):
        self.clock, self.payload, self.delay = clock, payload, delay
        self.sent_at = None
        self.sent = False
    def snapshot(self):
        msgs = [{"role":"user","key":"anchor-001","text":"Synthetic prior user message."}]
        if self.sent:
            msgs.append({"role":"user","key":"synthetic-send-001","text":self.payload["message"]})
        return {"url":self.payload["url"],"title":self.payload["title"],
                "messages":msgs,"busy":False,"draft":"","schema_ok":True,
                "limit_signals":[]}
    def open(self, url, title):
        self.clock.advance(self.delay)
        return self.snapshot()
    def send(self, payload, snapshot):
        self.sent_at = self.clock()
        self.sent = True
        return self.snapshot()
    def confirm(self, url, title):
        return self.snapshot()

def run_case(label, initial, delay, mode, authored_expiry):
    clock = Clock(initial)
    with tempfile.TemporaryDirectory(prefix="eik-r27-expiry-") as tmp:
        s = mod.Store(tmp, clock=clock)
        try:
            mid = "ROLF-20261108-SYNTHETIC-EXPIRY-01"
            url = "https://chatgpt.com/c/11111111-1111-4111-8111-111111111111"
            s.register(url, "Synthetic Destination", "Fictional Destination")
            p = {"id":mid, "author":"Fictional Branch A", "url":url,
                 "title":"Synthetic Destination", "context_last_user_key":"anchor-001",
                 "valid_until":authored_expiry,
                 "message":f"[Avsender: Fictional Branch A. Meldings-ID: {mid}. Mottaker: Fictional Destination. Ikke 🍪/Martin.]\\nThis is synthetic content for an isolated expiry test."}
            s.submit(p, ready=(mode=="submit_ready"))
            if mode=="approve":
                s.approve(mid, "anchor-001", actor="Fictional Branch A")
            adapter = FakeAdapter(clock, p, delay)
            tick = mod.Engine(s, adapter).tick()
            row = s.get(mid)
            auth = json.loads(row["authorization"]) if row["authorization"] else None
            return {"case":label, "mode":mode,"author_expiry":authored_expiry,
                    "authorized_expiry":auth["valid_until"] if auth else None,
                    "clock_after":clock(), "send_at":adapter.sent_at,
                    "send_after_author_expiry":adapter.sent_at is not None and adapter.sent_at >= authored_expiry,
                    "send_after_stored_expiry":adapter.sent_at is not None and adapter.sent_at >= auth["valid_until"],
                    "status":row["status"],"event":tick["event"]}
        finally:
            s.close()

def main():
    results = [
        run_case("positive_fast",1000,0,"submit_ready",1005),
        run_case("negative_expired_at_tick",1006,0,"submit_ready",1005),
        run_case("holdout_expires_during_open",1000,10,"submit_ready",1005),
        run_case("holdout_approve_overrides_shorter_author_expiry",1000,6,"approve",1005),
        run_case("holdout_approve_expires_during_open",1000,3601,"approve",1005)
    ]
    assert results[0]["status"]=="sent" and not results[0]["send_after_author_expiry"]
    assert results[1]["status"]=="paused" and results[1]["send_at"] is None
    assert results[2]["status"]=="sent" and results[2]["send_after_stored_expiry"]
    assert results[3]["status"]=="sent" and results[3]["send_after_author_expiry"]
    assert results[4]["status"]=="sent" and results[4]["send_after_stored_expiry"]
    report={"date":"2026-11-08","source":str(SOURCE),
            "source_sha256":hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
            "scope":"isolated fake adapter, temporary SQLite, no real UI or active mailbox",
            "results":results}
    print(json.dumps(report,indent=2,ensure_ascii=False))
    Path(__file__).with_name("2026-11-08_R27_EFFECT_TIME_MANDATE_EXPIRY_RESULT.json").write_text(
        json.dumps(report,indent=2,ensure_ascii=False)+"\\n",encoding="utf-8")
if __name__=="__main__":
    main()
