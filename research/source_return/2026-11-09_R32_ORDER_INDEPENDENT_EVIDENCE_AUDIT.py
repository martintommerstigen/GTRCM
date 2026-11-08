#!/usr/bin/env python3
"""R32: read-only, order-independent evidence audit. Never sends messages."""
from __future__ import annotations
from pathlib import Path
from collections import defaultdict, Counter
from itertools import permutations
import hashlib, json

ROOT = Path("/home/olliver/GTRCM-newborn-bootstrap")
DATA = ROOT / "browser-test"
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def load(path):
    try: return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError, UnicodeError): return None

def classify(path, obj):
    if not isinstance(obj,dict) or not isinstance(obj.get("id"),str) or not obj["id"].startswith("ROLF-"): return None
    name = path.name
    if name.endswith("_job.json") or path.parent.name in ("pending","sent","needs_review"):
        return "job"
    if name.endswith("_sent.json"): return "receipt"
    if name.endswith("_response.json"): return "reply"
    return None

def audit(entries):
    """entries = [(path, object)] -> stable canonical summary, independent of discovery order."""
    by_id = defaultdict(list)
    for path,obj in entries:
        path=Path(path)
        kind=classify(path,obj)
        if kind is None: continue
        payload=obj.get("message","") if kind=="job" else obj.get("response","") if kind=="reply" else ""
        if not isinstance(payload,str): payload=json.dumps(payload,ensure_ascii=False,sort_keys=True)
        target=obj.get("url") or obj.get("target") or ""
        if not isinstance(target,str): target=""
        evidence={
            "kind":kind,"file":path.name,"file_hash":sha(json.dumps(obj,sort_keys=True,ensure_ascii=False)),
            "payload_hash":sha(payload) if payload else None,
            "target":target,"event_at":obj.get("at"),"verified":obj.get("verified") is True,
            "completed":obj.get("completed") is True,
            "message":payload if kind=="job" else "",
        }
        by_id[obj["id"]].append(evidence)
    output=[]
    for mid,docs in sorted(by_id.items()):
        docs.sort(key=lambda d:(d["kind"],d["file_hash"],d["file"]))
        jobs=[d for d in docs if d["kind"]=="job"]
        sends=[d for d in docs if d["kind"]=="receipt"]
        replies=[d for d in docs if d["kind"]=="reply"]
        # A matching ID alone never proves same authored event, nor causal response.
        job_signatures={(d["target"],d["payload_hash"]) for d in jobs}
        job_texts=[d["message"] for d in jobs]
        wrapper_candidate=any(a!=b and a in b and a for a in job_texts for b in job_texts)
        distinct_receipts={(d["target"],d["verified"]) for d in sends}
        distinct_replies={(d["target"],d["payload_hash"]) for d in replies if d["completed"]}
        flags=[]
        if len(job_signatures)>1: flags.append("job_variants")
        if wrapper_candidate: flags.append("possible_wrapper_not_verified")
        if len(distinct_receipts)>1: flags.append("receipt_variants")
        if len(distinct_replies)>1: flags.append("reply_variants")
        if sends and not jobs: flags.append("orphan_receipt")
        if replies and not jobs: flags.append("orphan_reply")
        if sends and not any(d["verified"] for d in sends): flags.append("unverified_receipt")
        output.append({
            "id":mid,"evidence_count":len(docs),"job_variants":len(job_signatures),
            "receipt_variants":len(distinct_receipts),"reply_variants":len(distinct_replies),
            "flags":flags,"artifacts":[{k:v for k,v in d.items() if k!="message"} for d in docs],
            "reply_document_present":bool(replies),"reply_causally_verified":False,
        })
    return output

def holdout():
    base="/tmp/synthetic"
    def p(name): return Path(base)/name
    msg="[Avsender: 🪡 Søm. Mottaker: 🌱 Spire.] Hello"
    job=lambda m:{"id":"ROLF-HOLDOUT-1","url":"https://chatgpt.com/c/example","message":m}
    r={"id":"ROLF-HOLDOUT-1","url":"https://chatgpt.com/c/example","verified":True,"at":"2026-11-09T00:00:00Z"}
    q={"id":"ROLF-HOLDOUT-1","url":"https://chatgpt.com/c/example","completed":True,"response":"Received"}
    entries=[(p("a_job.json"),job(msg)),(p("copy_job.json"),job(msg)),
             (p("changed_job.json"),job(msg+" DIFFERENT")),
             (p("receipt_sent.json"),r),(p("reply_response.json"),q)]
    signatures={sha(json.dumps(audit(perm),sort_keys=True,ensure_ascii=False)) for perm in permutations(entries)}
    assert len(signatures)==1, len(signatures)
    a=audit(entries)[0]
    assert a["evidence_count"]==5 and a["job_variants"]==2
    assert "job_variants" in a["flags"] and "possible_wrapper_not_verified" in a["flags"]
    assert a["reply_document_present"] and not a["reply_causally_verified"]
    # Negative control: strip the actual source body from an alleged wrapper;
    # no verified forwarding relation may be inferred from its name.
    forged=entries[:2]+[(p("wrapper_job.json"),job("forwarded, original omitted"))]+entries[3:]
    b=audit(forged)[0]
    assert "possible_wrapper_not_verified" not in b["flags"]
    # Identical duplicate is not a new payload.
    c=audit(entries[:2])[0]
    assert c["job_variants"]==1 and c["evidence_count"]==2
    # Same id but two incompatible receipts must be flagged in both orders.
    alt=dict(r,url="https://chatgpt.com/c/other")
    e=entries+[(p("second_sent.json"),alt)]
    assert all("receipt_variants" in audit(v)[0]["flags"] for v in [e,list(reversed(e))])
    return {"permutations_checked":120,"stable_canonical_outputs":len(signatures),"assertions":7}

def real_audit():
    paths=list(DATA.glob("*.json"))
    for k in ("pending","sent","needs_review"):
        d=ROOT/"transport"/k
        if d.is_dir(): paths+=list(d.glob("*.json"))
    rows=audit((p,load(p)) for p in paths)
    flags=Counter(f for row in rows for f in row["flags"])
    return {"scanned_files":len(paths),"ids":len(rows),"flags":dict(flags),
            "job_variants":[{"id":x["id"],"count":x["job_variants"],"wrapper_candidate":"possible_wrapper_not_verified" in x["flags"]} for x in rows if x["job_variants"]>1][:30],
            "receipt_variants":[x["id"] for x in rows if x["receipt_variants"]>1][:30],
            "reply_variants":[x["id"] for x in rows if x["reply_variants"]>1][:30]}

if __name__=="__main__":
    result={"holdout":holdout(),"archive":real_audit(),
            "limits":"No browser delivery proof, no causal reply proof, no model-weight or subjective-experience inference."}
    print(json.dumps(result,indent=2,ensure_ascii=False,sort_keys=True))
