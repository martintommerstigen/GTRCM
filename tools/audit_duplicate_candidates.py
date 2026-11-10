#!/usr/bin/env python3
"""Analyze inventory files.jsonl without claiming semantic equivalence.

Outputs identical-blob groups and review candidates by title tokens.
Usage: python3 tools/audit_duplicate_candidates.py inventory/files.jsonl --out inventory
"""
import argparse, collections, json, pathlib, re
STOP={"test","tests","experiment","experiments","gtrcm","research","2026","11","10","2025","audit","python","py","md","json","r","the","and","from","with","of","in","to","for","no","go","exact"}
def tokens(path):
    base=pathlib.PurePosixPath(path).stem.lower()
    return set(t for t in re.findall(r"[a-z]{3,}",base) if t not in STOP)
def main():
    p=argparse.ArgumentParser();p.add_argument("manifest");p.add_argument("--out",default="inventory")
    a=p.parse_args();out=pathlib.Path(a.out);out.mkdir(parents=True,exist_ok=True)
    snapshots={}
    for line in pathlib.Path(a.manifest).read_text().splitlines():
        x=json.loads(line)
        snapshots[(x["branch"],x["commit"])]=x
    # Historical snapshots must not inflate current branch-head counts.
    branch_index=pathlib.Path(a.manifest).with_name("branches.json")
    if not branch_index.exists():
        raise SystemExit("Missing branches.json; current branch heads are unknown")
    current={(b["name"],b["commit"]["sha"]) for b in json.loads(branch_index.read_text())}
    snapshots={k:v for k,v in snapshots.items() if k in current}
    rows=[{"branch":s["branch"],**f} for s in snapshots.values() if s.get("complete") for f in s["files"]]
    sha=collections.defaultdict(list)
    for r in rows:sha[r["blob_sha"]].append({"branch":r["branch"],"path":r["path"]})
    identical=[{"sha":k,"occurrences":len(v),"locations":v} for k,v in sha.items() if len(v)>1]
    identical.sort(key=lambda x:(-x["occurrences"],x["sha"]))
    (out/"identical_blobs.json").write_text(json.dumps(identical,indent=2))
    # Avoid quadratic pairs: index by tokens; pair only different blobs.
    representative={}
    for r in rows:representative.setdefault(r["blob_sha"],r)
    inv=collections.defaultdict(set)
    for k,r in representative.items():
        if r["path"].endswith((".py",".rs",".wgsl")):
            for t in tokens(r["path"]):inv[t].add(k)
    pairs=collections.Counter()
    for t,blobs in inv.items():
        if len(blobs)>200:continue
        ordered=sorted(blobs)
        for i,x in enumerate(ordered):
            for y in ordered[i+1:]:pairs[(x,y)]+=1
    candidates=[]
    for (x,y),shared in pairs.items():
        ax=tokens(representative[x]["path"]);ay=tokens(representative[y]["path"])
        similarity=len(ax&ay)/len(ax|ay) if ax|ay else 0
        if shared>=2 and similarity>=0.35:
            candidates.append({"similarity":round(similarity,3),"shared_tokens":sorted(ax&ay),
                               "a":representative[x]["path"],"b":representative[y]["path"],
                               "sha_a":x,"sha_b":y,"status":"REVIEW_ONLY"})
    candidates.sort(key=lambda x:(-x["similarity"],x["a"],x["b"]))
    (out/"candidate_same_question.json").write_text(json.dumps(candidates[:5000],indent=2))
    print(json.dumps({"branch_snapshots":len(snapshots),"file_occurrences":len(rows),
                      "unique_content_blobs":len(sha),"identical_content_groups":len(identical),
                      "same_question_review_candidates_saved":min(len(candidates),5000),
                      "warning":"Different blobs with similar titles are NOT proven duplicate tests"},indent=2))
if __name__=="__main__":main()
