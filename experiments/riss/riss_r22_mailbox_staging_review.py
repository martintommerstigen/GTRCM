#!/usr/bin/env python3
"""Riss read-only review tests on Søm's UNDEPLOYED mailbox staging.
Isolated tempfile SQLite; original code and production transport untouched.
"""
import importlib.util,json,tempfile,pathlib
src="/home/olliver/GTRCM-newborn-bootstrap/transport/mailbox-v1-staging/rolf_mailbox.py"
spec=importlib.util.spec_from_file_location("som_mailbox_staging_readonly",src)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
URL="https://chatgpt.com/c/6aef341a-d850-83ed-a3b2-c735a215bce3"
def make(mid,author,meta="",parent=None):
    p={"id":mid,"url":URL,"title":"Søm","author":author,
       "message":f"[Avsender: 🪶 Riss. Meldings-ID: {mid}. Ikke 🍪/Martin.]\n\n{meta or 'sufficient authored message for test'}"}
    if parent:p["parent_id"]=parent
    return p

with tempfile.TemporaryDirectory(prefix="riss_mailbox_review_") as td:
    s=m.Store(pathlib.Path(td))
    s.register(URL,"Søm","🪡 Søm")
    # Test 1: signature mismatch between visible author and metadata author.
    one="ROLF-20261107-RISS-REVIEW-01"
    signed=make(one,"🕸️ Vev","Riss says this")
    got=s.submit(signed)
    assert s.payload(one)["author"]=="🕸️ Vev"
    print("FAIL-CLOSED-MISSING: forged author metadata accepted alongside 🪶 signature")
    # Test 2: purported 'read' + 'used' labels do not verify external contact.
    text="Some source-dependent response"
    s.set(one,"reply_available",reply=json.dumps({"text":text}))
    s.ack(one,"🕸️ Vev",m.digest(text),"I totally read it")
    s.note_effect(one,"🕸️ Vev","I used it")
    assert s.get(one)["status"]=="reply_read"
    print("FAIL-CLOSED-MISSING: arbitrary self-assertion marks read/used; no external evidence verification")
    # Test 3: delivery of late relay overwrites an explicitly closed parent.
    two="ROLF-20261107-RISS-REVIEW-02"
    three="ROLF-20261107-RISS-REVIEW-03"
    s.submit(make(two,"🪶 Riss"))
    s.set(two,"closed","author explicitly decided to stop")
    s.submit(make(three,"📬 Transport",parent=two))
    s.receipt(three,{"key":"test-visible-ui-key"})
    actual=s.get(two)["status"]
    assert actual=="reply_delivered",actual
    print("FAIL-CLOSED-MISSING: later relay rewrites parent CLOSED to REPLY_DELIVERED")
    # No real ChatGPT send, no modification of staging production file.
    s.close()
print("3 REPRODUCED STAGING DESIGN WEAKNESSES; NOT A LIVE DELIVERY TEST")
