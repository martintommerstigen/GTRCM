#!/usr/bin/env python3
"""R27 independent crash ambiguity holdout; actual Store/Engine, simulated adapter only."""
import importlib.util, json, tempfile, hashlib
from pathlib import Path

SOURCE = "/home/olliver/GTRCM-newborn-bootstrap/browser-test/rolf_mailbox.py"
spec = importlib.util.spec_from_file_location("mailbox_holdout", SOURCE)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
URL = "https://chatgpt.com/c/11111111-1111-1111-1111-111111111111"
MID = "ROLF-20261108-SOURCE-RETURN-CRASH-01"
MSG = f"[Avsender: ⌁ Kilde-retur. Meldings-ID: {MID}. Mottaker: Synthetic contact. Ikke 🍪/Martin.]\n\nIsolated crash ambiguity holdout; never send."
PAYLOAD = dict(id=MID, author="⌁ Kilde-retur", url=URL, title="Synthetic contact", message=MSG, context_last_user_key="anchor", valid_until=1100)

def snapshot(visible=False):
    messages = [dict(role="user", key="anchor", text="Synthetic earlier contact")]
    if visible:
        messages.append(dict(role="user", key="delivered-key", text=MSG))
    return dict(url=URL, title="Synthetic contact", messages=messages, busy=False, draft="", schema_ok=True, limit_signals=[])

def scenario(crash_at):
    now = [1000.0]
    external = {"count": 0, "visible": False}
    with tempfile.TemporaryDirectory(prefix="rolf-crash-holdout-") as td:
        s = m.Store(Path(td), clock=lambda: now[0])
        s.register(URL, "Synthetic contact", "Synthetic contact")
        s.submit(PAYLOAD, ready=True)
        class Adapter:
            def open(self, url, title):
                return snapshot(external["visible"])
            def send(self, p, before):
                external["count"] += 1
                return snapshot(external["visible"])
            def confirm(self, url, title):
                return snapshot(external["visible"])
        def fault(phase):
            if phase == crash_at:
                raise RuntimeError("simulated_worker_crash")
        first = m.Engine(s, Adapter(), stable_seconds=0, fault=fault).tick()
        before = s.get(MID)
        first_events = [(r["event"], r["detail"]) for r in s.db.execute("SELECT event,detail FROM events ORDER BY seq")]
        # Reinstantiate the engine, but the UI still does not reveal the remote effect.
        second = m.Engine(s, Adapter(), stable_seconds=0).tick()
        after = s.get(MID)
        # Alternative recovery actions are counterfactual, not real browser operations.
        no_retry_total = external["count"]
        blind_retry_total = external["count"] + 1
        # Idempotent endpoint is a *hypothetical* capability, not the UI.
        idem_total = 1
        observation = dict(first_event=first["event"], first_reason=first.get("reason"),
                           persisted_status=before["status"], persisted_reason=before["reason"],
                           persisted_events=first_events, ui_visible=False,
                           restart_event=second["event"], restart_status=after["status"],
                           restart_reason=after["reason"])
        s.close()
        return dict(crash_at=crash_at, actual_remote_effects=external["count"],
                    observation=observation, no_retry_total=no_retry_total,
                    blind_retry_total=blind_retry_total, hypothetical_idempotent_total=idem_total)

if __name__ == "__main__":
    a = scenario("before_insert")
    b = scenario("after_click_before_receipt")
    assert a["actual_remote_effects"] == 0 and b["actual_remote_effects"] == 1
    assert a["observation"] == b["observation"], (a["observation"], b["observation"])
    assert (a["blind_retry_total"], b["blind_retry_total"]) == (1, 2)
    assert (a["no_retry_total"], b["no_retry_total"]) == (0, 1)
    out = dict(date="2026-11-08", kind="isolated_actual_store_engine_simulated_adapter",
               question="Can crash recovery ensure both eventual delivery and no duplicates from an identical local journal and temporarily invisible remote effect?",
               answer="No; the same observation has two different remote histories. A blind retry duplicates one, while no retry loses the other.",
               scenarios=[a,b], external_idempotency="hypothetical_only",
               actual_chat_messages_sent=0, production_modified=False)
    outpath = Path(__file__).with_name("2026-11-08_R27_CRASH_AMBIGUITY_HOLDOUT_RESULT.json")
    outpath.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(dict(ok=True, worlds=len(out["scenarios"]), observation_equal=True,
                          effects=[a["actual_remote_effects"],b["actual_remote_effects"]],
                          no_retry=[a["no_retry_total"],b["no_retry_total"]],
                          blind_retry=[a["blind_retry_total"],b["blind_retry_total"]],
                          result=str(outpath)), ensure_ascii=False))