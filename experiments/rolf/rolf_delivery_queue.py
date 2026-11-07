#!/usr/bin/env python3
"""Bounded durable outbox for *already authored* Rolf inter-chat messages.

Does not write conversational content or create chats. Runs at most one
verified UI send per tick; never retries a possibly successful send
without independent verification. Shares browser lock with other agents.
"""
from __future__ import annotations
import datetime as dt
import fcntl
import json
import os
import pathlib
import re
import subprocess

ROOT=pathlib.Path("/home/olliver/GTRCM-newborn-bootstrap")
P=ROOT/"browser-test"
BASE=ROOT/"transport"
PENDING=BASE/"pending"
SENT=BASE/"sent"
REVIEW=BASE/"needs_review"
META=BASE/"state.json"
LOG=BASE/"ROLF_DELIVERY_EVENTS.jsonl"
WORKER_LOCK=BASE/"worker.lock"
SENDER=P/"rolf_generic_transport.py"
KNOWN_IDS={
 "6aef4806-d27c-83eb-994d-f6258b660f98", # Lodd
 "6aee69e6-21ec-83eb-8b0e-ab43497695b0", # Vev
 "6aef341a-d850-83ed-a3b2-c735a215bce3", # Søm
 "6aef828e-0150-83eb-bbac-061f79a8fd4a", # Siv
 "6aef3ac4-86bc-83ed-a4df-89e947bc5a34", # Spire
 "6aec4b1c-bfbc-83ed-a965-b577901ec727", # Riss
 "6aef00a2-02d0-83ed-84a9-b2648808819a", # Varde
}


def emit(event, item, extra=None):
    entry={"at":dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
           "event":event,"job":item}
    if extra is not None:entry["detail"]=extra
    with LOG.open("a",encoding="utf8") as f:
        f.write(json.dumps(entry,ensure_ascii=False)+"\n")


def change_state(item,status):
    old={}
    try:old=json.loads(META.read_text(encoding="utf8"))
    except (OSError,ValueError):pass
    key=f"{item}:{status}"
    if old.get("last")!=key:
        emit(status,item)
    META.write_text(json.dumps({"last":key,"at":dt.datetime.now(dt.timezone.utc).isoformat()}))


def validate(obj):
    if not isinstance(obj,dict):return "invalid_json"
    mid=obj.get("id")
    url=obj.get("url")
    msg=obj.get("message")
    if not isinstance(mid,str) or not re.fullmatch(r"ROLF-[0-9]{8}-[A-Z0-9-]{5,100}",mid):
        return "invalid_message_id"
    if not isinstance(url,str) or not url.startswith("https://chatgpt.com/c/"):
        return "invalid_target"
    if url.removeprefix("https://chatgpt.com/c/").split("?")[0].strip("/") not in KNOWN_IDS:
        return "unknown_chat_no_auto_discovery"
    if not isinstance(msg,str) or not (30<=len(msg)<=8000):
        return "invalid_message_length"
    if mid not in msg or "[Avsender:" not in msg or "Ikke 🍪/Martin" not in msg:
        return "missing_provenance"
    if obj.get("send_only") is not True or not isinstance(obj.get("title"),str):
        return "not_send_only_or_missing_title"
    if obj.get("output","").startswith(str(P)) is not True:
        return "bad_response_path"
    return None


def deliver():
    for d in [BASE,PENDING,SENT,REVIEW]:
        d.mkdir(parents=True,exist_ok=True)
    with WORKER_LOCK.open("a+") as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:
            print("QUEUE_WORKER_BUSY");return
        queue=sorted(PENDING.glob("*.json"),key=lambda p:p.stat().st_mtime)
        if not queue:
            print("QUEUE_EMPTY");return
        jobpath=queue[0]
        try:obj=json.loads(jobpath.read_text(encoding="utf8"))
        except (OSError,ValueError):
            change_state(jobpath.name,"BAD_JSON_NEEDS_REVIEW")
            os.replace(jobpath,REVIEW/jobpath.name)
            return
        reason=validate(obj)
        if reason:
            change_state(jobpath.name,"INVALID_"+reason)
            os.replace(jobpath,REVIEW/jobpath.name)
            return
        response=pathlib.Path(obj["output"])
        receipt=response.with_name(response.stem+"_sent.json")
        if receipt.exists():
            try:ack=json.loads(receipt.read_text(encoding="utf8"))
            except (OSError,ValueError):ack={}
            if ack.get("id")==obj["id"] and ack.get("url")==obj["url"] and ack.get("verified") is True:
                change_state(jobpath.name,"ALREADY_RECEIPTED")
                os.replace(jobpath,SENT/jobpath.name)
                print("ALREADY_SENT",obj["id"])
                return
            change_state(jobpath.name,"RECEIPT_CONFLICT_NEEDS_REVIEW")
            os.replace(jobpath,REVIEW/jobpath.name)
            return
        try:
            proc=subprocess.run(["/usr/bin/python3",str(SENDER),str(jobpath)],
                                capture_output=True,text=True,timeout=55)
            result=proc.stdout+"\n"+proc.stderr
        except subprocess.TimeoutExpired:
            change_state(jobpath.name,"TIMEOUT_MAY_HAVE_SENT_NEEDS_REVIEW")
            os.replace(jobpath,REVIEW/jobpath.name)
            print("TIMEOUT_REVIEW",obj["id"]);return
        if "SENT_CONFIRMED "+obj["id"] in result and receipt.exists():
            ack=json.loads(receipt.read_text(encoding="utf8"))
            if ack.get("verified") and ack.get("url")==obj["url"] and ack.get("id")==obj["id"]:
                os.replace(jobpath,SENT/jobpath.name)
                change_state(jobpath.name,"SENT_CONFIRMED")
                print("QUEUE_SENT",obj["id"])
                return
        if "BUSY_LOCK" in result:
            change_state(jobpath.name,"BUSY_LOCK_RETRY_LATER")
            print("RETRY_LATER_LOCK",obj["id"])
            return
        if "STOP_PRECHECK" in result and '"duplicate": true' in result.lower():
            change_state(jobpath.name,"DUPLICATE_VISIBLE_NEEDS_REVIEW")
            os.replace(jobpath,REVIEW/jobpath.name)
            print("DUPLICATE_REVIEW",obj["id"])
            return
        if "STOP_PRECHECK" in result:
            change_state(jobpath.name,"PRECHECK_BLOCKED_RETRY_LATER")
            print("RETRY_LATER_PRECHECK",obj["id"])
            return
        # An insertion, click, unconfirmed delivery or other failure may have
        # reached the UI. Never blindly send the same job again.
        change_state(jobpath.name,"UNKNOWN_SEND_OUTCOME_NEEDS_REVIEW")
        os.replace(jobpath,REVIEW/jobpath.name)
        print("REVIEW_REQUIRED",obj["id"],repr(result[-600:]))


if __name__=="__main__":
    deliver()
