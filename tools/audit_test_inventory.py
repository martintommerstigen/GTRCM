#!/usr/bin/env python3
"""Read-only, resumable GTRCM test inventory. Python 3.10+, stdlib only.

Usage: GITHUB_TOKEN=... python3 tools/audit_test_inventory.py --out inventory
       python3 tools/audit_test_inventory.py --out inventory --max-branches 10
Never executes research scripts or infers PASS from file names.
"""
import argparse, hashlib, json, os, pathlib, re, time, urllib.error, urllib.parse, urllib.request

API="https://api.github.com"
PATTERNS={"micro":r"micro|mikro|individ|antibuild|generator|event|hendelse|atomos",
          "gravity":r"grav|mass|masse|inertia|source|horizon|geometry",
          "quantum":r"born|quant|kvant|phase|fase|gauge|bell|holonomy",
          "time":r"clock|klokk|relativ|lorentz|time|tid|rate",
          "selection":r"select|selekt|law|lov|closure|lukning"}
def request(path,token):
    req=urllib.request.Request(API+path,headers={"Accept":"application/vnd.github+json",
        "Authorization":"Bearer "+token,"X-GitHub-Api-Version":"2022-11-28",
        "User-Agent":"GTRCM-readonly-test-inventory"})
    for retry in range(4):
        try:
            with urllib.request.urlopen(req,timeout=45) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (403,429,502,503) and retry<3:
                time.sleep(2**retry*3);continue
            raise
def pages(path,token):
    page=1
    while True:
        sep="&" if "?" in path else "?"
        rows=request(path+sep+"per_page=100&page="+str(page),token)
        if not isinstance(rows,list):raise RuntimeError("Expected paginated array")
        yield from rows
        if len(rows)<100:break
        page+=1
def classify(path):
    return [name for name,regex in PATTERNS.items() if re.search(regex,path,re.I)]
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--repo",default="martintommerstigen/GTRCM")
    p.add_argument("--out",default="inventory")
    p.add_argument("--max-branches",type=int,default=0)
    a=p.parse_args()
    token=os.environ.get("GITHUB_TOKEN")
    if not token:raise SystemExit("Set GITHUB_TOKEN with read-only repository access")
    out=pathlib.Path(a.out);out.mkdir(parents=True,exist_ok=True)
    owner,repo=a.repo.split("/",1)
    branches=list(pages("/repos/"+owner+"/"+repo+"/branches",token))
    (out/"branches.json").write_text(json.dumps(branches,indent=2),encoding="utf-8")
    selected=branches[:a.max_branches] if a.max_branches else branches
    manifest=out/"files.jsonl"
    done=set()
    if manifest.exists():
        for line in manifest.read_text(encoding="utf-8").splitlines():
            try:
                row=json.loads(line)
                if row.get("complete") is True:
                    done.add((row["branch"],row["commit"]))
            except (ValueError,KeyError):pass
    with manifest.open("a",encoding="utf-8") as f:
        for i,b in enumerate(selected,1):
            name=b["name"];sha=b["commit"]["sha"]
            if (name,sha) in done:continue
            try:
                tree=request("/repos/"+owner+"/"+repo+"/git/trees/"+sha+"?recursive=1",token)
                entries=tree.get("tree",[])
                if tree.get("truncated"):
                    raise RuntimeError("GitHub truncated recursive tree; incomplete branch, must use subtree traversal")
                rows=[{"path":e["path"],"blob_sha":e["sha"],"size":e.get("size"),
                       "areas":classify(e["path"]),"kind":"code" if e["path"].endswith(".py") else "documentation"}
                      for e in entries if e["type"]=="blob" and
                      (e["path"].startswith(("experiments/","research/","tests/","notes/","tools/")) and
                       e["path"].endswith((".py",".md",".json",".rs",".wgsl")))]
                f.write(json.dumps({"branch":name,"commit":sha,"files":rows,"complete":True})+"\n")
                f.flush()
                print(i,len(selected),name,len(rows),flush=True)
            except Exception as exc:
                f.write(json.dumps({"branch":name,"commit":sha,"complete":False,
                                    "error":str(exc),"files":[]})+"\n")
                f.flush()
                print("BLOCKED",name,exc,flush=True)
    # Branch-scoped entries remain separate; shared blob SHA signals duplicate content.
    lines=[json.loads(s) for s in manifest.read_text(encoding="utf-8").splitlines()]
    latest={(x["branch"],x["commit"]):x for x in lines}
    selected_keys={(b["name"],b["commit"]["sha"]) for b in selected}
    latest={k:v for k,v in latest.items() if k in selected_keys}
    complete=[x for x in latest.values() if x["complete"]]
    blobs={}
    for row in complete:
        for item in row["files"]:
            blobs.setdefault(item["blob_sha"],[]).append((row["branch"],item["path"]))
    summary={"discovered_branches":len(branches),"selected_branches":len(selected),
             "complete_snapshots":len(complete),"blocked_snapshots":sum(not x["complete"] for x in latest.values()),
             "file_occurrences":sum(len(x["files"]) for x in complete),
             "unique_blob_sha":len(blobs),"shared_blobs":sum(len(v)>1 for v in blobs.values()),
             "limits":["No source content read","No test executed","No claim equivalence established",
                       "A branch snapshot is not a historical test-run","Do not infer never tested"]}
    (out/"summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
    print(json.dumps(summary,indent=2))
if __name__=="__main__":main()
