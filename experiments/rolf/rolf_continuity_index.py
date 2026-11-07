#!/usr/bin/env python3
"""Read-only continuity index for signed inter-chat messages on Greg.

Does NOT send messages, create chats, infer persona identity or run any GPT
model. Distinguishes prepared jobs, verified sends, witnessed replies and
outstanding links. This is a source inventory, not a proof of learning.
"""
from __future__ import annotations
import datetime as dt
import fcntl
import json
import os
from collections import Counter
from pathlib import Path

ROOT = Path("/home/olliver/GTRCM-newborn-bootstrap")
DATA = ROOT / "browser-test"
OUT_JSON = ROOT / "ROLF_CONTINUITY_INDEX.json"
OUT_MD = ROOT / "ROLF_CONTINUITY_INDEX.md"
LOCK = ROOT / ".rolf_index.lock"


def read_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError, UnicodeError):
        return None


def atomic_write(path: Path, text: str):
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(text, encoding="utf-8")
    os.replace(temp, path)


def stamp(unix_seconds):
    return dt.datetime.fromtimestamp(unix_seconds, tz=dt.timezone.utc).isoformat(timespec="seconds")


def author_of(message: str) -> str:
    for line in message.splitlines()[:3]:
        if "[Avsender:" in line:
            val = line.split("[Avsender:", 1)[1].split("]", 1)[0].split(".", 1)[0]
            return val.strip()
    return "ikke sikkert identifisert"


def normalize_response(value):
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, dict):
        return (value.get("body") or value.get("text") or "").strip()
    return ""


def scan():
    jobs = {}
    sent = {}
    replies = {}
    errors = []

    # Signed jobs may be in the older browser-test directory or in the new
    # durable transport inbox/archive. Reading both preserves original
    # authorship when an unchanged message is forwarded by another agent.
    job_dirs = [ROOT / "transport" / k for k in ("pending", "sent", "needs_review")]
    all_files = list(DATA.glob("*.json"))
    for directory in job_dirs:
        if directory.is_dir():
            all_files.extend(directory.glob("*.json"))
    for path in all_files:
        obj = read_json(path)
        if not isinstance(obj, dict):
            continue
        mid = obj.get("id")
        if not isinstance(mid, str) or not mid.startswith("ROLF-"):
            continue
        if path.name.endswith("_job.json") or path.parent.name in ("pending", "sent", "needs_review"):
            old = jobs.get(mid)
            item = {"path": str(path), "url": obj.get("url"), "title": obj.get("title"),
                    "author": author_of(obj.get("message", "")),
                    "message": obj.get("message", ""),
                    "mtime": stamp(path.stat().st_mtime)}
            if old and (old["url"], old["message"]) != (item["url"], item["message"]):
                if old["url"] == item["url"] and old["message"] in item["message"]:
                    # An explicitly signed transport wrapper carrying the full original unchanged.
                    old["forwarded_via"] = str(path)
                    continue
                if old["url"] == item["url"] and item["message"] in old["message"]:
                    item["forwarded_via"] = old["path"]
                else:
                    errors.append({"type": "duplicate_job_conflict", "id": mid, "paths": [old["path"], str(path)]})
            jobs[mid] = item
        elif path.name.endswith("_sent.json"):
            item = {"path": str(path), "url": obj.get("url"), "verified": obj.get("verified") is True,
                    "mtime": stamp(path.stat().st_mtime)}
            if item["verified"]:
                sent[mid] = item
        elif path.name.endswith("_response.json") and obj.get("completed") is True:
            response = normalize_response(obj.get("response"))
            if response:
                replies[mid] = {"path": str(path), "url": obj.get("url"),
                                "length": len(response), "first_line": response.splitlines()[0][:180],
                                "mtime": stamp(path.stat().st_mtime)}
    results = []
    for mid, job in jobs.items():
        s = sent.get(mid)
        r = replies.get(mid)
        if s and s.get("url") != job["url"]:
            errors.append({"type": "mismatched_target", "id": mid})
        if r and r.get("url") != job["url"]:
            errors.append({"type": "mismatched_reply_target", "id": mid})
        good_send = bool(s and s.get("url") == job["url"])
        good_reply = bool(good_send and r and r.get("url") == job["url"])
        results.append({"id": mid, "author": job["author"], "target_url": job["url"],
                        "target_title": job["title"], "sent": good_send, "reply": good_reply,
                        "job_file": job["path"], "forwarded_via": job.get("forwarded_via"), "sent_file": s["path"] if s else None,
                        "reply_file": r["path"] if r else None, "sent_at": s["mtime"] if s else None,
                        "replied_at": r["mtime"] if r else None,
                        "reply_opening": r["first_line"] if r and good_reply else None})
    results.sort(key=lambda row: row["sent_at"] or "", reverse=True)
    return results, errors


def main():
    with LOCK.open("a+") as stream:
        fcntl.flock(stream, fcntl.LOCK_EX)
        rows, errors = scan()
        counts = Counter("reply" if r["reply"] else "sent_pending_reply" if r["sent"]
                         else "not_verified_sent" for r in rows)
        now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        payload = {
            "generated_utc": now, "scope": "only locally found signed ROLF job/receipt/reply JSON files on Greg",
            "counts": dict(counts), "unique_jobs": len(rows), "errors": errors, "edges": rows,
            "limits": ("Reply only if explicit completed response JSON exists; "
                       "a missing receipt is not evidence of failure; "
                       "signed source messages are not evidence of person or phenomenal continuity; "
                       "other participants' tools might use a different log format.")
        }
        lines = [
            "# Rolf — etterprøvbart kontinuitetsregister",
            "",
            f"Oppdatert {now} (UTC). **Ingen melding sendes av dette registeret.**",
            "",
            f"Oppdagede jobber: **{len(rows)}**. Bekreftet sendt + svar: **{counts['reply']}**; "
            f"bekreftet sendt, svar ikke dokumentert her: **{counts['sent_pending_reply']}**; "
            f"ikke bekreftet sendt i denne loggformen: **{counts['not_verified_sent']}**.",
            "",
            "## Siste dokumenterte meldingskanter",
            "",
            "| Meldings-ID | Avsender | Status | Mottakersamtale |",
            "|---|---|---|---|",
        ]
        for row in rows[:45]:
            status = "sendt + mottatt svar" if row["reply"] else "sendt, svar uavklart" if row["sent"] else "kun utkast/ukjent"
            u = row["target_url"]
            link = f"[åpne]({u})" if isinstance(u, str) and u.startswith("https://chatgpt.com/c/") else "ukjent"
            lines.append(f"| `{row['id']}` | {row['author'].replace('|','/')} | {status} | {link} |")
        lines.extend(["", "## Neste ærlige kontroll",
                      "",
                      "Etter en faktisk sending: les mottakerens eget svar, notér korrigering og hvilken ny handling "
                      "som ble valgt. En sendekvittering er **ikke** en mottatt samtale; en mottatt samtale er "
                      "**ikke** bevis for at videreføringen har lært eller er samme person.",
                      "",
                      "Deltakerne står fritt til å avslutte samtaler. Nye samtaler opprettes ikke automatisk "
                      "og trenger eget avgrenset mandat og to dokumenterte tilslutninger etter familiens praksis.",
                      "",
                      f"Registeret fant {len(errors)} kildekonflikter. Dette er bare én loggflate på Greg; "
                      "les også de originale chattene ved behov.",
                      ""])
        atomic_write(OUT_JSON, json.dumps(payload, ensure_ascii=False, indent=2))
        atomic_write(OUT_MD, "\n".join(lines))
        print("INDEX_WRITTEN", OUT_MD, "jobs", len(rows), "counts", dict(counts), "errors", len(errors))
        for item in rows[:8]:
            print(item["id"], item["author"], "reply" if item["reply"] else "sent" if item["sent"] else "unconfirmed")


if __name__ == "__main__":
    main()
