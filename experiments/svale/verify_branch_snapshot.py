#!/usr/bin/env python3
"""Read-only GTRCM branch snapshot verifier for successive SB researchers.

No network, secret access, downloads, force pushes, or branch mutations.
Usage:
  python3 verify_branch_snapshot.py branch_heads_2026_10_28.json
  python3 verify_branch_snapshot.py branch_heads_2026_10_28.json --repo /path/to/clone
  python3 verify_branch_snapshot.py branch_heads_2026_10_28.json --fresh fresh_branches.json
A 'missing local commit' is not 'GitHub source absent': shallow/disconnected clone
or separate root histories require re-fetching that source by its original SHA.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

HEX40 = re.compile(r"^[0-9a-f]{40}$")
VALID_BRANCH = re.compile(r"^(?!/)(?!.*//)(?!.*\.\.)(?!.*@\{)(?!.*\.$)[A-Za-z0-9_.\-/]+$")


def entries(payload):
    if isinstance(payload, dict) and "branches" in payload:
        rows=payload["branches"]
    elif isinstance(payload,list):
        rows=payload
    else:
        raise ValueError("Expected object with 'branches' or GitHub branch-list array")
    found={}
    for line_no,row in enumerate(rows,1):
        name=row.get("name") or row.get("branch")
        commit=row.get("commit") or {}
        sha=row.get("sha") or (commit.get("sha") if isinstance(commit,dict) else None)
        if not isinstance(name,str) or not VALID_BRANCH.fullmatch(name):
            raise ValueError(f"Illegal Git branch at entry {line_no}: {name!r}")
        if not isinstance(sha,str) or not HEX40.fullmatch(sha):
            raise ValueError(f"Illegal SHA for {name!r}: {sha!r}")
        if name in found:
            raise ValueError(f"Duplicate branch name: {name!r}")
        found[name]=sha
    if isinstance(payload,dict) and "branch_count" in payload:
        if payload["branch_count"]!=len(found):
            raise ValueError("Declared branch count does not match unique entries")
    if not found:
        raise ValueError("Empty branch snapshot is not a useful historical audit")
    return found


def check_clone(repo,branch_heads):
    repo=Path(repo).resolve()
    cmd=["git","-C",str(repo)]
    version=subprocess.run(cmd+["rev-parse","--git-dir"],capture_output=True,text=True)
    if version.returncode:
        raise RuntimeError("The specified path is not a Git clone: "+version.stderr)
    present=[]
    missing=[]
    for name,sha in branch_heads.items():
        valid=subprocess.run(cmd+["cat-file","-e",sha+"^{commit}"],capture_output=True)
        if valid.returncode:
            missing.append(name)
        else:
            present.append(name)
    return {"present_commit_objects":len(present),
            "missing_local_commit_objects":missing,
            "note":"Missing locally does NOT imply absent on GitHub; retrieve exact SHA/ref."}


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("snapshot",type=Path)
    p.add_argument("--repo",help="Optional local Git clone; read-only commit object check")
    p.add_argument("--fresh",type=Path,help="Optional NEW GitHub REST branches JSON")
    p.add_argument("--json",action="store_true",help="Machine-readable stdout")
    args=p.parse_args(argv)
    old=entries(json.loads(args.snapshot.read_text(encoding="utf-8")))
    fingerprint=hashlib.sha256("".join(name+" "+old[name]+"\n" for name in sorted(old)).encode()).hexdigest()
    out={"branch_count":len(old),
         "unique_prefix_count":len({name.split("/")[0] for name in old}),
         "snapshot_fingerprint_sha256":fingerprint,
         "repo":str(args.repo or "(not checked)"),
         "side_effects":"none"}
    if args.repo:
        out["local_git"]=check_clone(args.repo,old)
    if args.fresh:
        new=entries(json.loads(args.fresh.read_text(encoding="utf-8")))
        added=sorted(set(new)-set(old))
        gone=sorted(set(old)-set(new))
        changed=sorted(name for name in set(old)&set(new) if old[name]!=new[name])
        out["fresh_comparison"]={"new_branches":added,"missing_from_new_response":gone,
                                 "head_moved":changed,"unchanged":len(set(old)&set(new))-len(changed),
                                 "note":"A missing branch may be an API pagination artifact; compare full responses."}
    if args.json:
        print(json.dumps(out,sort_keys=True,ensure_ascii=False,indent=2))
    else:
        print("PASS: "+str(out["branch_count"])+" unique SHA-identified branches")
        print("Snapshot SHA256:",fingerprint)
        if args.repo:
            print("Local Git objects present:",out["local_git"]["present_commit_objects"])
            print("Local missing objects:",len(out["local_git"]["missing_local_commit_objects"]))
        if args.fresh:
            print(json.dumps(out["fresh_comparison"],ensure_ascii=False,indent=2))
    return 0


if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,RuntimeError,OSError,json.JSONDecodeError) as exc:
        print("FAIL: "+str(exc),file=sys.stderr)
        sys.exit(2)
