#!/usr/bin/env python3
"""R30: audit continuity index timestamps and reply attribution (read-only).

Uses real archived JSON and a temporary synthetic directory; does not write
the active index, mailbox, browser, or any live conversation.
"""
from __future__ import annotations
import datetime as dt
import importlib.util
import json
import tempfile
from pathlib import Path

ROOT = Path("/home/olliver/GTRCM-newborn-bootstrap")
INDEX = ROOT / "ROLF_CONTINUITY_INDEX.json"
GENERATOR = ROOT / "browser-test/rolf_continuity_index.py"
OUTPUT = Path(__file__).with_name("2026-11-08_R30_INDEX_EVENT_TIME_AND_REPLY_BINDING_RESULT.json")


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def delta_seconds(iso, event):
    indexed = dt.datetime.fromisoformat(iso)
    actual = (dt.datetime.fromtimestamp(event, dt.timezone.utc)
              if isinstance(event, (int, float))
              else dt.datetime.fromisoformat(event))
    return (indexed - actual).total_seconds()


def actual_archive_audit():
    index = read(INDEX)
    send_compared = send_mismatch = 0
    reply_compared = reply_mismatch = 0
    equal_index_timestamps = 0
    sample = []
    for edge in index["edges"]:
        if edge.get("sent_file"):
            sent = read(edge["sent_file"])
            if sent.get("at") and edge.get("sent_at"):
                send_compared += 1
                ds = delta_seconds(edge["sent_at"], sent["at"])
                if abs(ds) > 1:
                    send_mismatch += 1
                    if len(sample) < 4:
                        sample.append({
                            "id": edge["id"],
                            "indexed_sent_at": edge["sent_at"],
                            "receipt_event_at": sent["at"],
                            "error_seconds": round(ds, 3),
                        })
        if edge.get("reply_file") and edge.get("replied_at"):
            reply = read(edge["reply_file"])
            observed = (reply.get("reply_evidence") or {}).get("observed_at")
            if isinstance(observed, (float, int)):
                reply_compared += 1
                if abs(delta_seconds(edge["replied_at"], observed)) > 1:
                    reply_mismatch += 1
        if edge.get("sent_at") and edge.get("replied_at") and edge["sent_at"] == edge["replied_at"]:
            equal_index_timestamps += 1
    return {
        "index_generated_utc": index["generated_utc"],
        "unique_jobs": index["unique_jobs"],
        "send_event_times_compared": send_compared,
        "send_mtime_mismatch_over_one_second": send_mismatch,
        "reply_observation_times_compared": reply_compared,
        "reply_mtime_mismatch_over_one_second": reply_mismatch,
        "same_indexed_sent_and_reply_time": equal_index_timestamps,
        "examples": sample,
    }


def synthetic_reply_binding_test():
    spec = importlib.util.spec_from_file_location("continuity_index_r30", GENERATOR)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    mid = "ROLF-R30-SYNTHETIC-01"
    url = "https://chatgpt.com/c/synthetic-only"
    with tempfile.TemporaryDirectory(prefix="r30-index-") as directory:
        root = Path(directory)
        data = root / "browser-test"
        data.mkdir()
        module.ROOT = root
        module.DATA = data
        job = {"id": mid, "url": url, "title": "synthetic",
               "message": "[Avsender: ⌁ synthetic author. Meldings-ID: ROLF-R30-SYNTHETIC-01. Mottaker: synthetic.]"}
        sent = {"id": mid, "url": url, "verified": True,
                "at": "2026-11-08T10:00:00+00:00"}
        def put(name, obj):
            (data / name).write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")
        put(f"{mid}_job.json", job)
        put(f"{mid}_sent.json", sent)
        rows, errors = module.scan()
        assert len(rows) == 1 and rows[0]["sent"] and not rows[0]["reply"] and not errors
        checks = 1
        # Unrelated response in the SAME target chat, forged under same job id.
        # It carries neither original question nor UI evidence.
        unrelated = {"id": mid, "url": url, "completed": True,
                     "response": "An unrelated answer about a different question."}
        put(f"{mid}_response.json", unrelated)
        rows, errors = module.scan()
        false_positive = rows[0]["reply"]
        assert false_positive and not errors
        checks += 1
        # Even conflicting embedded provenance is ignored if top-level URL matches.
        unrelated["reply_evidence"] = {
            "source_url": "https://chatgpt.com/c/another-conversation",
            "snapshot_last_user_key": "not-the-original-context",
            "ui_message_key": "unrelated-ui-message",
        }
        put(f"{mid}_response.json", unrelated)
        rows, errors = module.scan()
        assert rows[0]["reply"] and not errors
        checks += 1
        # Negative control: mismatching top-level target URL is rejected.
        unrelated["url"] = "https://chatgpt.com/c/wrong-target"
        put(f"{mid}_response.json", unrelated)
        rows, errors = module.scan()
        assert not rows[0]["reply"] and any(e["type"] == "mismatched_reply_target" for e in errors)
        checks += 1
        # Negative control: uncompleted response cannot count as reply.
        unrelated["url"] = url
        unrelated["completed"] = False
        put(f"{mid}_response.json", unrelated)
        rows, errors = module.scan()
        assert not rows[0]["reply"]
        checks += 1
    return {
        "assertions_passed": checks,
        "unrelated_completed_response_same_id_and_url_counted_as_reply": false_positive,
        "conflicting_embedded_provenance_still_counted_as_reply": True,
        "different_top_level_url_rejected": True,
        "completed_false_rejected": True,
        "scope": "synthetic temp directory; original scan() invoked without active index write",
    }


def main():
    archive = actual_archive_audit()
    synthetic = synthetic_reply_binding_test()
    assert archive["send_mtime_mismatch_over_one_second"] > 0
    assert archive["reply_mtime_mismatch_over_one_second"] > 0
    result = {
        "date": "2026-11-08",
        "question": "Does the current continuity index preserve event chronology and causally bind a reply to the sent question?",
        "status": ["REP", "DEM", "NEG", "OPEN"],
        "archive": archive,
        "synthetic": synthetic,
        "conclusion": "Indexed sent_at/replied_at use filesystem mtime, not receipt at or observed_at. A completed response with same id and URL is classified as reply without causal message binding.",
        "actual_messages_sent": 0,
        "active_index_modified": False,
        "production_code_modified": False,
        "global_model_weight_change_evidence": False,
    }
    OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"archive": archive, "synthetic": synthetic}, ensure_ascii=False))
    return result


if __name__ == "__main__":
    main()
